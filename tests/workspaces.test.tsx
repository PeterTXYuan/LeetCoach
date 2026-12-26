// @vitest-environment jsdom
import { choiceKey, chooseSharing, clientKey, readChoice, themeKey } from "../src/privacy";
import React from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { act, cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import App from "../src/App";
import { emptyWorkspace, parseWorkspaces, solutionPolicyVersion, workspaceStorageKey } from "../src/coachWorkspaceStorage";

// Inspect the logical records here. privacyStorage exercises the encrypted disk format.
vi.mock("../src/localData", () => ({
  readLocal: async (area: chrome.storage.StorageArea, key: string) => ({ value: (await area.get(key))[key] }),
  writeLocal: (area: chrome.storage.StorageArea, key: string, value: unknown) => area.set({ [key]: value }),
  removeLocalKey: vi.fn()
}));

const revision = "a".repeat(64);
const fresh = () => ({ revision: "http://localhost:8000|" + revision, expiresAt: Date.now() + 86400000 });
const json = (data: unknown) => ({ headers: new Headers({ "X-LeetCoach-Revision": revision }), ok: true, status: 200, json: async () => data } as Response);
const fetchMock = vi.fn();
let disk: Record<string, unknown>;
let currentUrl: string;
let currentTabId: number;
let storageGet: ReturnType<typeof vi.fn>;
let storageSet: ReturnType<typeof vi.fn>;

const catalogs = {
  "two-sum": [
    { id: "brute-force", name: "Brute Force", isPrimary: false },
    { id: "hash-map", name: "Hash Map", isPrimary: true }
  ],
  "valid-parentheses": [
    { id: "stack", name: "Stack", isPrimary: true }
  ]
};

function hintRequests() {
  return fetchMock.mock.calls.filter(([url]) => String(url).endsWith("/hints")).length;
}

function starterRequests() {
  return fetchMock.mock.calls.filter(([url]) => String(url).endsWith("/guidance")).length;
}

function starter(slug = "two-sum", approachId = "hash-map", language = "python", codes?: string[]) {
  return { slug, approachId, language, policyVersion: 8, isAiGenerated: false, usedFallback: false,
    notice: "Complete the TODOs.", ...Object.fromEntries([1, 2, 3].map((level) => [
      `level${level}`, codes?.[level - 1] ?? `// TODO: ${slug} ${approachId} ${language} ${level}`
    ])) };
}

function solutionRequests() {
  return fetchMock.mock.calls.filter(([url]) => String(url).endsWith("/guidance")).length;
}

function bundle(slug: string, approachId: string, language: string, codes?: string[]) {
  const scaffold = starter(slug, approachId, language, codes);
  const answer = solution(slug, approachId, language);
  return { ...scaffold, policyVersion: 9, generationId: `${slug}-${approachId}-${language}`,
    kind: "linked", isAiGenerated: true,
    solution: { code: answer.code, explanation: answer.explanation,
      timeComplexity: answer.timeComplexity, spaceComplexity: answer.spaceComplexity },
    verification: { status: "NOT_RUN", summary: "Test fixture" } };
}

function solution(slug: string, approachId: string, language: string) {
  return { slug, approachId, language, isAiGenerated: true,
    warning: "Full solution revealed. Try solving the problem yourself first.",
    code: `${slug} ${approachId} ${language} full solution`, explanation: "How the approach works.",
    timeComplexity: "O(n)", spaceComplexity: "O(n)" };
}

function storedWorkspace(slug: string) {
  return (disk[workspaceStorageKey] as Record<string, any> | undefined)?.[slug];
}

beforeEach(() => {
  chooseSharing(true);
  localStorage.setItem("leetcoach-theme", "light");
  disk = {};
  currentUrl = "https://leetcode.com/problems/two-sum/";
  currentTabId = 1;
  storageGet = vi.fn(async (key: string) => ({ [key]: disk[key] }));
  storageSet = vi.fn(async (items: Record<string, unknown>) => {
    Object.assign(disk, structuredClone(items));
  });
  const activated = { addListener: vi.fn(), removeListener: vi.fn() };
  const updated = { addListener: vi.fn(), removeListener: vi.fn() };
  vi.stubGlobal("chrome", {
    tabs: {
      query: vi.fn(async () => [{
        id: currentTabId,
        url: currentUrl,
        title: currentUrl.includes("valid-parentheses")
          ? "Valid Parentheses - LeetCode" : "Two Sum - LeetCode"
      }]),
      onActivated: activated, onUpdated: updated
    },
    storage: { local: { get: storageGet, set: storageSet,
      remove: vi.fn(async (keys: string | string[]) => {
        for (const key of [keys].flat()) delete disk[key];
      }) } }
  });
  fetchMock.mockReset().mockImplementation(async (url: string) => {
    const path = new URL(url).pathname;
    const parts = path.split("/");
    const slug = parts[3] as keyof typeof catalogs;
    if (path.endsWith("/hints")) {
      const approachId = parts.includes("approaches")
        ? parts[5]
        : catalogs[slug].find((approach) => approach.isPrimary)!.id;
      return json({
        slug, approachId, isAiGenerated: true,
        hints: [1, 2, 3].map((index) => `${slug} ${approachId} hint ${index}`)
      });
    }
    if (path.endsWith("/related")) {
      return json({ slug, easier: [], similar: [], harder: [] });
    }
    if (path.endsWith("/guidance")) {
      const body = JSON.parse(fetchMock.mock.lastCall![1].body as string);
      return json(bundle(slug, parts[5], body.language));
    }
    if (path.endsWith("/solution")) {
      const body = JSON.parse(fetchMock.mock.lastCall![1].body as string);
      return json(solution(slug, parts[5], body.language));
    }
    return json({
      slug,
      approaches: catalogs[slug].map((approach, index) => ({
        ...approach, pattern: approach.name, summary: "Summary",
        displayOrder: index + 1, thinkingSteps: [`Think about ${approach.id}`],
        recognitionSignals: { quote: "problem clue", bullets: [`Recognize ${slug} ${approach.id}`] }
      }))
    });
  });
  vi.stubGlobal("fetch", fetchMock);
});

afterEach(() => { vi.useRealTimers(); cleanup(); vi.unstubAllGlobals(); });

async function mount() {
  const view = render(<App />);
  await screen.findByRole("button", { name: "Approach 1" });
  return view;
}

async function activate(url: string, tabId = url.includes("two-sum") ? 1 : url.includes("valid-parentheses") ? 2 : 3) {
  currentUrl = url;
  currentTabId = tabId;
  const refresh = vi.mocked(chrome.tabs.onActivated.addListener).mock.calls[0][0];
  await act(async () => {
    refresh({ tabId, windowId: 1 });
    await Promise.resolve();
  });
}

async function navigate(url: string, tabId = currentTabId) {
  currentUrl = url;
  const refresh = vi.mocked(chrome.tabs.onUpdated.addListener).mock.calls[0][0];
  await act(async () => {
    refresh(tabId, { status: "complete", url }, { id: tabId, url } as chrome.tabs.Tab);
    await Promise.resolve();
  });
}

function click(name: string) {
  fireEvent.click(screen.getByRole("button", { name, exact: true }));
}

function section(name: string) {
  fireEvent.click(screen.getByRole("tab", { name, exact: true }));
}

describe("persistent Coach workspaces", () => {
  it("uses Chrome's URL update even if a tab query still reports the previous problem", async () => {
    await mount();
    const queriesBeforeNavigation = vi.mocked(chrome.tabs.query).mock.calls.length;
    const updated = vi.mocked(chrome.tabs.onUpdated.addListener).mock.calls[0][0];
    await act(async () => {
      updated(1, { url: "https://leetcode.com/problems/valid-parentheses/" }, {
        id: 1, url: "https://leetcode.com/problems/valid-parentheses/",
        title: "Two Sum - LeetCode"
      } as chrome.tabs.Tab);
      await Promise.resolve();
    });
    await screen.findByRole("heading", { name: "Valid Parentheses" });
    expect(vi.mocked(chrome.tabs.query).mock.calls.length).toBe(queriesBeforeNavigation);
    expect(fetchMock.mock.calls.some(([url]) => String(url).endsWith("/valid-parentheses"))).toBe(true);
    click("Get first hint");
    await screen.findByText("valid-parentheses stack hint 1");
    await act(async () => {
      updated(1, { title: "20. Valid Parentheses - LeetCode" }, {
        id: 1, url: "https://leetcode.com/problems/valid-parentheses/",
        title: "20. Valid Parentheses - LeetCode"
      } as chrome.tabs.Tab);
    });
    expect(screen.getByRole("heading", { name: "20. Valid Parentheses" })).toBeTruthy();
    expect(screen.getByText("valid-parentheses stack hint 1")).toBeTruthy();
  });

  it("ignores a pending old tab query after a newer URL update", async () => {
    await mount();
    let resolveQuery!: (tabs: chrome.tabs.Tab[]) => void;
    vi.mocked(chrome.tabs.query).mockImplementationOnce(() => new Promise((resolve) => {
      resolveQuery = resolve;
    }));
    const activated = vi.mocked(chrome.tabs.onActivated.addListener).mock.calls[0][0];
    const updated = vi.mocked(chrome.tabs.onUpdated.addListener).mock.calls[0][0];
    await act(async () => { activated({ tabId: 1, windowId: 1 }); });
    await act(async () => {
      updated(1, { url: "https://leetcode.com/problems/valid-parentheses/" }, {
        id: 1, url: "https://leetcode.com/problems/valid-parentheses/",
        title: "Two Sum - LeetCode"
      } as chrome.tabs.Tab);
      resolveQuery([{ id: 1, url: "https://leetcode.com/problems/two-sum/",
        title: "Two Sum - LeetCode" } as chrome.tabs.Tab]);
      await Promise.resolve();
    });
    await screen.findByRole("heading", { name: "Valid Parentheses" });
  });

  it("shows soft warnings beside the affected level and answer, then clears them on regeneration", async () => {
    await mount();
    click("Approach 2");
    fetchMock.mockImplementationOnce(() => json({
      ...bundle("two-sum", "hash-map", "python"),
      warnings: [
        { scope: "level1", code: "NO_USEFUL_SETUP", message: "Level 1 is very minimal." },
        { scope: "solution", code: "POSSIBLE_EMPTY_ANSWER", message: "Review the empty result." }
      ],
      verification: { status: "NOT_RUN", summary: "No isolated runner." }
    }));
    click("Get starter code");
    click("Generate Starter Code");
    await screen.findByText("Level 1 is very minimal.");
    expect(screen.queryByText("Review the empty result.")).toBeNull();
    fireEvent.click(screen.getByRole("button", { name: /Level 2/ }));
    expect(screen.queryByText("Level 1 is very minimal.")).toBeNull();
    click("Generate answer in Python");
    await screen.findByText("Review the empty result.");
    expect(screen.getByText(/Representative checks: not tested. No isolated runner/)).toBeTruthy();
    click("Regenerate answer");
    await waitFor(() => expect(screen.queryByText("Review the empty result.")).toBeNull());
    expect(starterRequests()).toBe(2);
  });

  it("withholds a failed first bundle without promising previous content or revealing it on retry", async () => {
    await mount();
    click("Approach 2");
    click("Get starter code");
    fetchMock.mockResolvedValueOnce({ status: 502, ok: false,
      json: async () => ({ detail: { reason: "CORRECTNESS_FIXTURE_FAILED", message: "private" } }) });
    click("Generate Starter Code");
    await screen.findByText(/failed its checks/);
    expect(screen.queryByText(/previous|private/i)).toBeNull();
    expect(storedWorkspace("two-sum")?.guidanceByApproach).toEqual({});
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    expect(screen.queryByText("// TODO: two-sum hash-map python 1")).toBeNull();
    expect(starterRequests()).toBe(2);
  });

  it.each(["failure", "mock", "missing", "malformed"])("retains a good answer on %s during refresh", async (kind) => {
    await mount();
    click("Approach 2");
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    const old = structuredClone(storedWorkspace("two-sum").guidanceByApproach);
    const replacement = { ...bundle("two-sum", "hash-map", "python"), generationId: "unusable" };
    fetchMock.mockResolvedValueOnce(kind === "missing" ? { status: 404, ok: false } :
      json({ ...replacement, ...(kind === "failure" ? { verification: { status: "FAIL", summary: "Wrong" } }
        : kind === "mock" ? { kind: "starterOnlyMock", isAiGenerated: false } : { level3: "" }) }));
    click("Regenerate answer");
    await screen.findByText(/previous guidance is still available/);
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
    expect(storedWorkspace("two-sum").guidanceByApproach).toEqual(old);
    expect(starterRequests()).toBe(2);
  });

  it("drops failed and inconsistent historical bundles individually on hydration", async () => {
    disk[workspaceStorageKey] = { "two-sum": { ...fresh(),
      selectedApproachId: "hash-map", activeSection: "coach", isThinkingExpanded: false,
      hintsByApproach: {}, guidanceByApproach: { "hash-map": {
        python: { ...bundle("two-sum", "hash-map", "python"), verification: { status: "FAIL", summary: "bad" } },
        cpp: { ...bundle("two-sum", "hash-map", "cpp"), warnings: [
          { scope: "solution", code: "CORRECTNESS_FIXTURE_FAILED", message: "bad" }] },
        javascript: { ...bundle("two-sum", "hash-map", "javascript"), kind: "starterOnlyMock", isAiGenerated: false },
        java: bundle("two-sum", "hash-map", "java")
      } }
    } };
    await mount();
    expect(Object.keys(storedWorkspace("two-sum").guidanceByApproach["hash-map"])).toEqual(["java"]);
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    expect(starterRequests()).toBe(1);
  });

  it("honors Retry-After without auto-retry and leaves static guidance available", async () => {
    await mount();
    click("Approach 2");
    vi.useFakeTimers();
    fetchMock.mockResolvedValueOnce({ ok: false, status: 429, headers: new Headers({ "Retry-After": "7" }) });
    await act(async () => click("Generate answer in Python"));
    expect(screen.getByText(/limit reached.*Try again after/)).toBeTruthy();
    const retry = screen.getByRole("button", { name: "Retry" }) as HTMLButtonElement;
    expect(retry.disabled).toBe(true);
    click("Show thinking process");
    expect(screen.getByText("Think about hash-map")).toBeTruthy();
    click("Reveal recognition signals");
    expect(screen.getByText("Recognize two-sum hash-map")).toBeTruthy();
    await act(async () => vi.advanceTimersByTimeAsync(7000));
    expect(retry.disabled).toBe(false);
    expect(starterRequests()).toBe(1);
    await act(async () => click("Retry"));
    expect(starterRequests()).toBe(2);
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
  });

  it("times out stalled response bodies and ignores their late completion", async () => {
    await mount();
    click("Approach 2");
    vi.useFakeTimers();
    let finish!: (body: unknown) => void;
    fetchMock.mockResolvedValueOnce({ status: 200, ok: true,
      json: () => new Promise((resolve) => { finish = resolve; }) });
    await act(async () => click("Generate answer in Python"));
    const signal = fetchMock.mock.lastCall![1].signal;
    await act(async () => vi.advanceTimersByTimeAsync(35000));
    expect(signal.aborted).toBe(true);
    expect(screen.getByText(/timed out/)).toBeTruthy();
    expect(starterRequests()).toBe(1);
    await act(async () => click("Get starter code"));
    await act(async () => click("Generate Starter Code"));
    await act(async () => finish({ ...bundle("two-sum", "hash-map", "python"), generationId: "late" }));
    expect(screen.queryByRole("article", { name: "Generated answer" })).toBeNull();
    expect(storedWorkspace("two-sum").guidanceByApproach["hash-map"].python.generationId).not.toBe("late");
  });

  it("keeps editorial guidance available when beta AI is deliberately disabled", async () => {
    await mount();
    click("Approach 2");
    fetchMock.mockResolvedValueOnce({ status: 503, ok: false,
      json: async () => ({ detail: { reason: "AI_DISABLED" } }) });
    click("Generate answer in Python");
    expect(await screen.findByText(/AI is switched off/)).toBeTruthy();
    click("Show thinking process");
    expect(screen.getByRole("button", { name: "Hide thinking process" })).toBeTruthy();
  });

  it("bounds hint waiting and keeps previously revealed hints on an outage or invalid refresh", async () => {
    await mount();
    vi.useFakeTimers();
    fetchMock.mockImplementationOnce(() => new Promise(() => {}));
    click("Get first hint");
    await act(async () => vi.advanceTimersByTimeAsync(25000));
    expect(screen.getByText(/timed out/)).toBeTruthy();
    expect(screen.queryByText(/previous hints/)).toBeNull();
    await act(async () => click("Retry loading hints"));
    click("Show next hint");
    const saved = structuredClone(storedWorkspace("two-sum").hintsByApproach);
    fetchMock.mockResolvedValueOnce({ status: 503, ok: false });
    await act(async () => click("Regenerate hints"));
    expect(screen.getByText(/temporarily unavailable.*previous hints/)).toBeTruthy();
    expect(screen.getByText("two-sum hash-map hint 2")).toBeTruthy();
    await act(async () => vi.advanceTimersByTimeAsync(30000));
    expect(hintRequests()).toBe(3);
    fetchMock.mockResolvedValueOnce(json({ slug: "two-sum", approachId: "hash-map",
      isAiGenerated: true, hints: [null, "tip", "tip"] }));
    await act(async () => click("Regenerate hints"));
    expect(screen.getByText(/unusable guidance/)).toBeTruthy();
    expect(storedWorkspace("two-sum").hintsByApproach).toEqual(saved);
    expect(screen.getByText("two-sum hash-map hint 2")).toBeTruthy();
  });

  it("labels offline hints and prevents a mock refresh from replacing AI hints", async () => {
    await mount();
    const mock = json({ slug: "two-sum", approachId: "hash-map", isAiGenerated: false,
      hints: ["Offline one", "Offline two", "Offline three"] });
    click("Get first hint");
    await screen.findByText("two-sum hash-map hint 1");
    fetchMock.mockResolvedValueOnce(mock);
    click("Regenerate hints");
    await screen.findByText(/Offline examples cannot replace/);
    expect(screen.getByText("two-sum hash-map hint 1")).toBeTruthy();
    expect(screen.queryByText("Offline one")).toBeNull();
    click("Approach 1");
    fetchMock.mockResolvedValueOnce(json({ ...await mock.json(), approachId: "brute-force" }));
    click("Get first hint");
    await screen.findByText("Offline example hints.");
    expect(screen.getByText("Offline one")).toBeTruthy();
    const restored = parseWorkspaces(disk[workspaceStorageKey])["two-sum"];
    expect(Object.keys(restored.hintsByApproach)).toEqual(["hash-map"]);
  });

  it("requires a fresh reveal after switching away and back during a pending answer", async () => {
    await mount();
    click("Approach 2");
    let finish!: (response: Response) => void;
    fetchMock.mockImplementationOnce(() => new Promise((resolve) => { finish = resolve; }));
    click("Generate answer in Python");
    for (const value of ["cpp", "python"])
      fireEvent.change(screen.getByLabelText("Language"), { target: { value } });
    await act(async () => finish(json(bundle("two-sum", "hash-map", "python"))));
    expect(screen.queryByRole("article", { name: "Generated answer" })).toBeNull();
    click("Generate answer in Python");
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
    expect(starterRequests()).toBe(1);
  });

  it("shares one Policy 9 bundle between Starter Code and the hidden full answer", async () => {
    await mount();
    click("Approach 2");
    click("Get starter code");
    click("Generate Starter Code");
    await screen.findByText("// TODO: two-sum hash-map python 1");
    expect(screen.queryByRole("article", { name: "Generated answer" })).toBeNull();
    expect(starterRequests()).toBe(1);
    fireEvent.click(screen.getByRole("button", { name: /Level 2/ }));
    expect(screen.getByText("// TODO: two-sum hash-map python 2")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: /Level 3/ }));
    expect(screen.getByText("// TODO: two-sum hash-map python 3")).toBeTruthy();
    expect(starterRequests()).toBe(1);
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    expect(starterRequests()).toBe(1);
    await waitFor(() => expect(storedWorkspace("two-sum")?.guidanceByApproach["hash-map"].python.policyVersion).toBe(9));
    expect(storedWorkspace("two-sum")?.starterByApproach["hash-map"].batches).toEqual({});
    expect(storedWorkspace("two-sum")?.solutionByApproach["hash-map"].responses).toEqual({});
  });

  it("joins simultaneous Starter and Answer clicks to one pending request", async () => {
    await mount();
    click("Approach 2");
    let resolve!: (value: Response) => void;
    fetchMock.mockImplementationOnce(() => new Promise((done) => { resolve = done; }));
    click("Get starter code");
    click("Generate Starter Code");
    click("Generate answer in Python");
    expect(starterRequests()).toBe(1);
    await act(async () => resolve(json(bundle("two-sum", "hash-map", "python"))));
    expect(await screen.findByText("// TODO: two-sum hash-map python 1")).toBeTruthy();
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
  });

  it("hiding Starter Code during generation keeps other guidance intact", async () => {
    await mount();
    click("Approach 2");
    let resolve!: (value: Response) => void;
    fetchMock.mockImplementationOnce(() => new Promise((done) => { resolve = done; }));
    click("Get starter code");
    click("Generate Starter Code");
    click("Hide starter code");
    await act(async () => resolve(json(bundle("two-sum", "hash-map", "python"))));
    expect(screen.queryByText("// TODO: two-sum hash-map python 1")).toBeNull();
    click("Generate answer in Python");
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
    expect(starterRequests()).toBe(1);
    click("Generate Starter Code");
    expect(screen.getByText("// TODO: two-sum hash-map python 1")).toBeTruthy();
    expect(starterRequests()).toBe(1);
  });

  it("atomically replaces all four outputs from either Regenerate button", async () => {
    await mount();
    click("Approach 2");
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    click("Get starter code");
    click("Generate Starter Code");
    await screen.findByText("// TODO: two-sum hash-map python 1");
    const firstId = storedWorkspace("two-sum")?.guidanceByApproach["hash-map"].python.generationId;
    let resolve!: (value: Response) => void;
    fetchMock.mockImplementationOnce(() => new Promise((done) => { resolve = done; }));
    click("Regenerate starter code");
    expect((screen.getByRole("button", { name: "Regenerating starter code..." }) as HTMLButtonElement).disabled).toBe(true);
    await act(async () => resolve(json({ ...bundle("two-sum", "hash-map", "python",
      ["New L1", "New L2", "New L3"]), generationId: "replacement", solution: {
      code: "New full answer", explanation: "New explanation", timeComplexity: "O(n)", spaceComplexity: "O(n)"
    } })));
    await screen.findByText("New L1");
    expect(screen.getByText("New full answer")).toBeTruthy();
    expect(storedWorkspace("two-sum")?.guidanceByApproach["hash-map"].python.generationId).not.toBe(firstId);
    click("Regenerate answer");
    await screen.findByText("two-sum hash-map python full solution");
    expect(screen.getByText("// TODO: two-sum hash-map python 1")).toBeTruthy();
    expect(starterRequests()).toBe(3);
  });

  it("retains the previous bundle and both visible sections after a failed regeneration", async () => {
    await mount();
    click("Approach 2");
    click("Get starter code");
    click("Generate Starter Code");
    await screen.findByText("// TODO: two-sum hash-map python 1");
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    const old = structuredClone(storedWorkspace("two-sum")?.guidanceByApproach["hash-map"].python);
    fetchMock.mockRejectedValueOnce(new Error("Offline"));
    click("Regenerate starter code");
    await screen.findByText(/Unable to regenerate starter code/);
    expect(screen.getByText("// TODO: two-sum hash-map python 1")).toBeTruthy();
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
    expect(storedWorkspace("two-sum")?.guidanceByApproach["hash-map"].python).toEqual(old);
  });

  it("keeps languages independent and does not auto-request on language or level changes", async () => {
    await mount();
    click("Approach 2");
    click("Get starter code");
    click("Generate Starter Code");
    await screen.findByText("// TODO: two-sum hash-map python 1");
    fireEvent.change(screen.getByLabelText("Starter language"), { target: { value: "java" } });
    expect(screen.queryByText("// TODO: two-sum hash-map python 1")).toBeNull();
    expect(starterRequests()).toBe(1);
    click("Generate Starter Code");
    await screen.findByText("// TODO: two-sum hash-map java 1");
    expect(starterRequests()).toBe(2);
    fireEvent.change(screen.getByLabelText("Starter language"), { target: { value: "python" } });
    expect(screen.getByText("// TODO: two-sum hash-map python 1")).toBeTruthy();
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    expect(starterRequests()).toBe(2);
    fireEvent.change(screen.getByLabelText("Language"), { target: { value: "java" } });
    expect(screen.queryByText("two-sum hash-map python full solution")).toBeNull();
    expect(starterRequests()).toBe(2);
    click("Generate answer in Java");
    await screen.findByText("two-sum hash-map java full solution");
    expect(starterRequests()).toBe(2);
  });

  it("invalidates old independent caches while retaining hints, selection, and preferences", async () => {
    const original = {
      ...fresh(),
      selectedApproachId: "hash-map", isThinkingExpanded: false, activeSection: "coach",
      hintsByApproach: { "hash-map": { response: { slug: "two-sum", approachId: "hash-map",
        isAiGenerated: true, hints: ["Saved hint"] }, visibleHintCount: 1 } },
      starterByApproach: { "hash-map": { language: "java", level: 2, isExpanded: true,
        isVisible: true, batches: { "java:8": starter("two-sum", "hash-map", "java") } } },
      solutionByApproach: { "hash-map": { policyVersion: solutionPolicyVersion, language: "cpp",
        visibleByLanguage: { cpp: true }, responses: { cpp: solution("two-sum", "hash-map", "cpp") } } }
    };
    const parsed = parseWorkspaces({ "two-sum": original })["two-sum"];
    expect(parsed.selectedApproachId).toBe("hash-map");
    expect(parsed.hintsByApproach["hash-map"].response.hints).toEqual(["Saved hint"]);
    expect(parsed.starterByApproach["hash-map"]).toMatchObject({ language: "java", level: 2, batches: {} });
    expect(parsed.solutionByApproach["hash-map"]).toMatchObject({ language: "cpp", responses: {} });
    expect(parsed.guidanceByApproach).toEqual({});
  });

  it("hydrates only complete Policy 9 bundles and never reveals them on remount", async () => {
    disk[workspaceStorageKey] = { "two-sum": { ...fresh(),
      selectedApproachId: "hash-map", isThinkingExpanded: false, activeSection: "coach",
      hintsByApproach: {}, starterByApproach: { "hash-map": { language: "python", level: 1,
        isExpanded: true, isVisible: true, batches: {} } },
      solutionByApproach: { "hash-map": { policyVersion: solutionPolicyVersion, language: "python",
        visibleByLanguage: { python: true }, responses: {} } },
      guidanceByApproach: { "hash-map": { python: bundle("two-sum", "hash-map", "python"),
        java: { ...bundle("two-sum", "hash-map", "java"), policyVersion: 8 } } }
    } };
    expect(parseWorkspaces(disk[workspaceStorageKey])["two-sum"].guidanceByApproach?.["hash-map"].java)
      .toBeUndefined();
    await mount();
    expect(screen.queryByText("// TODO: two-sum hash-map python 1")).toBeNull();
    expect(screen.queryByText("two-sum hash-map python full solution")).toBeNull();
    click("Get starter code");
    click("Generate Starter Code");
    expect(screen.getByText("// TODO: two-sum hash-map python 1")).toBeTruthy();
    click("Generate answer in Python");
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
    expect(starterRequests()).toBe(0);
  });
  it("keeps Coach disclosure and section across extension and browser tab switches", async () => {
    await mount();
    click("Approach 1");
    click("Get first hint");
    await screen.findByText("two-sum brute-force hint 1");
    click("Show next hint");
    expect(screen.getByText("two-sum brute-force hint 2")).toBeTruthy();
    click("Show thinking process");
    section("Practice");
    await screen.findByRole("heading", { name: "Easier" });
    expect(storedWorkspace("two-sum")?.activeSection).toBe("practice");
    section("Coach");
    expect(screen.getByText("two-sum brute-force hint 2")).toBeTruthy();
    expect(screen.getByText("Think about brute-force")).toBeTruthy();
    section("Practice");

    await activate("https://leetcode.com/problems/valid-parentheses/");
    await screen.findByRole("heading", { name: "Valid Parentheses" });
    expect(screen.getByRole("tab", { name: "Coach" }).getAttribute("aria-selected")).toBe("true");
    click("Get first hint");
    await screen.findByText("valid-parentheses stack hint 1");
    expect(hintRequests()).toBe(2);
    await waitFor(() => expect(storedWorkspace("valid-parentheses")?.hintsByApproach.stack).toBeTruthy());
    expect(storedWorkspace("two-sum")?.hintsByApproach["brute-force"].visibleHintCount).toBe(0);

    await activate("https://leetcode.com/problems/two-sum/");
    await waitFor(() => expect(screen.getByRole("tab", { name: "Practice" }).getAttribute("aria-selected")).toBe("true"));
    section("Coach");
    expect(screen.getByText("two-sum brute-force hint 2")).toBeTruthy();
    expect(screen.getByText("Think about brute-force")).toBeTruthy();
    expect(screen.getByRole("button", { name: "Close selected approach" })).toBeTruthy();
    expect(hintRequests()).toBe(2);
  });

  it("reopens the side panel with selection and cache but no revealed guidance", async () => {
    const view = await mount();
    click("Approach 1");
    click("Get first hint");
    await screen.findByText("two-sum brute-force hint 1");
    click("Show next hint");
    click("Show thinking process");
    section("Practice");
    await waitFor(() => expect(storedWorkspace("two-sum")?.activeSection).toBe("practice"));
    await waitFor(() => expect(storedWorkspace("two-sum")?.hintsByApproach["brute-force"].visibleHintCount).toBe(0));
    view.unmount();

    // Workspace hydration can restore Practice before problem analysis finishes.
    const respond = fetchMock.getMockImplementation()!;
    let resume!: () => void;
    const delayed = new Promise<void>((resolve) => { resume = resolve; });
    fetchMock.mockImplementation(async (url: string) => {
      if (url.endsWith("/two-sum")) await delayed;
      return respond(url);
    });
    render(<App />);
    await waitFor(() => expect(screen.getByRole("tab", { name: "Practice" }).getAttribute("aria-selected")).toBe("true"));
    section("Coach");
    expect(screen.queryByRole("button", { name: "Close selected approach" })).toBeNull();
    await act(async () => resume());
    await screen.findByRole("button", { name: "Close selected approach" });
    expect(screen.queryByText("two-sum brute-force hint 2")).toBeNull();
    expect(screen.queryByText("Think about brute-force")).toBeNull();
    expect(hintRequests()).toBe(1);
    click("Get first hint");
    expect(screen.getByText("two-sum brute-force hint 1")).toBeTruthy();
    expect(hintRequests()).toBe(1);
    expect(storageGet).toHaveBeenCalledWith(workspaceStorageKey);
  });

  it("keeps generated batches separate from disclosure state and from other approaches", async () => {
    await mount();
    click("Get first hint");
    await screen.findByText("two-sum hash-map hint 1");
    click("Show next hint");
    click("Approach 1");
    click("Get first hint");
    await screen.findByText("two-sum brute-force hint 1");
    expect(hintRequests()).toBe(2);

    click("Reset revealed hints");
    expect(screen.queryByText("two-sum brute-force hint 1")).toBeNull();
    await waitFor(() => expect(storedWorkspace("two-sum")?.hintsByApproach["brute-force"].visibleHintCount).toBe(0));
    expect(storedWorkspace("two-sum")?.hintsByApproach["brute-force"].response.hints).toHaveLength(3);
    click("Get first hint");
    expect(screen.getByText("two-sum brute-force hint 1")).toBeTruthy();
    expect(hintRequests()).toBe(2);

    click("Close selected approach");
    expect(screen.queryByText("two-sum hash-map hint 2")).toBeNull();
    expect(screen.queryByText("two-sum brute-force hint 1")).toBeNull();
    await waitFor(() => expect(storedWorkspace("two-sum")?.hintsByApproach["brute-force"].visibleHintCount).toBe(0));
    click("Approach 1");
    expect(screen.queryByText("two-sum brute-force hint 1")).toBeNull();
    click("Get first hint");
    expect(screen.getByText("two-sum brute-force hint 1")).toBeTruthy();
    expect(hintRequests()).toBe(2);
  });

  it("keeps a same-problem workspace mounted through a non-LeetCode tab", async () => {
    await mount();
    click("Approach 1");
    click("Get first hint");
    await screen.findByText("two-sum brute-force hint 1");
    const coach = screen.getByRole("tabpanel", { name: "Coach" });
    await activate("https://example.com/");
    await screen.findByText("Open a LeetCode problem to use Coach and Practice.");
    expect(coach.isConnected).toBe(true);
    await activate("https://leetcode.com/problems/two-sum/");
    expect(screen.getByRole("tabpanel", { name: "Coach" })).toBe(coach);
    expect(screen.getByText("two-sum brute-force hint 1")).toBeTruthy();
    expect(hintRequests()).toBe(1);
  });

  it("preserves disclosures across browser tab switches between different problems", async () => {
    await mount();
    click("Approach 2");
    click("Get first hint");
    await screen.findByText("two-sum hash-map hint 1");
    click("Get starter code");
    click("Generate Starter Code");
    await screen.findByText("// TODO: two-sum hash-map python 1");
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    click("Reveal recognition signals");
    click("Show thinking process");

    await activate("https://leetcode.com/problems/valid-parentheses/");
    await screen.findByRole("heading", { name: "Valid Parentheses" });
    click("Get first hint");
    await screen.findByText("valid-parentheses stack hint 1");

    await activate("https://leetcode.com/problems/two-sum/");
    expect(screen.getByText("two-sum hash-map hint 1")).toBeTruthy();
    expect(screen.getByText("// TODO: two-sum hash-map python 1")).toBeTruthy();
    expect(screen.getByText("two-sum hash-map python full solution")).toBeTruthy();
    expect(screen.getByText("Recognize two-sum hash-map")).toBeTruthy();
    expect(screen.getByText("Think about hash-map")).toBeTruthy();
    expect([hintRequests(), starterRequests(), solutionRequests()]).toEqual([2, 1, 1]);
    await activate("https://leetcode.com/problems/valid-parentheses/");
    expect(screen.getByText("valid-parentheses stack hint 1")).toBeTruthy();
  });

  it("shares one slug's runtime disclosure across browser tabs but collapses it on panel remount", async () => {
    const view = await mount();
    click("Approach 2");
    click("Reveal recognition signals");
    expect(screen.getByText("Recognize two-sum hash-map")).toBeTruthy();
    await activate("https://leetcode.com/problems/two-sum/", 4);
    expect(screen.getByText("Recognize two-sum hash-map")).toBeTruthy();
    view.unmount();

    render(<App />);
    await screen.findByRole("button", { name: "Close selected approach" });
    expect(screen.queryByText("Recognize two-sum hash-map")).toBeNull();
    expect(screen.getByRole("button", { name: "Reveal recognition signals" })).toBeTruthy();
  });

  it("collapses on same-tab navigation and reload while keeping cached responses", async () => {
    await mount();
    click("Approach 2");
    click("Get first hint");
    await screen.findByText("two-sum hash-map hint 1");
    click("Get starter code");
    click("Generate Starter Code");
    await screen.findByText("// TODO: two-sum hash-map python 1");
    click("Generate answer in Python");
    await screen.findByText("two-sum hash-map python full solution");
    click("Reveal recognition signals");
    click("Show thinking process");

    await navigate("https://leetcode.com/problems/valid-parentheses/", 1);
    await screen.findByRole("heading", { name: "Valid Parentheses" });
    await navigate("https://leetcode.com/problems/two-sum/", 1);
    await screen.findByRole("heading", { name: "Two Sum" });
    await waitFor(() => expect(screen.queryByText("two-sum hash-map hint 1")).toBeNull());
    expect(screen.queryByText("// TODO: two-sum hash-map python 1")).toBeNull();
    expect(screen.queryByText("two-sum hash-map python full solution")).toBeNull();
    expect(screen.queryByText("Recognize two-sum hash-map")).toBeNull();
    expect(screen.queryByText("Think about hash-map")).toBeNull();
    expect(screen.getByRole("button", { name: "Close selected approach" })).toBeTruthy();
    click("Get first hint");
    expect(screen.getByText("two-sum hash-map hint 1")).toBeTruthy();
    expect([hintRequests(), starterRequests(), solutionRequests()]).toEqual([1, 1, 1]);

    await navigate("https://leetcode.com/problems/two-sum/", 1);
    expect(screen.queryByText("two-sum hash-map hint 1")).toBeNull();
    click("Get first hint");
    expect(screen.getByText("two-sum hash-map hint 1")).toBeTruthy();
    expect(hintRequests()).toBe(1);
  });

  it("ignores pending guidance that finishes after disclosure collapses", async () => {
    await mount();
    click("Approach 2");
    let resolveHint!: (value: Response) => void;
    let resolveBundle!: (value: Response) => void;
    fetchMock
      .mockImplementationOnce(() => new Promise((resolve) => { resolveHint = resolve; }))
      .mockImplementationOnce(() => new Promise((resolve) => { resolveBundle = resolve; }));
    click("Get first hint");
    const hintSignal = fetchMock.mock.lastCall![1].signal as AbortSignal;
    click("Get starter code");
    click("Generate Starter Code");
    const bundleSignal = fetchMock.mock.lastCall![1].signal as AbortSignal;
    click("Generate answer in Python");
    expect(starterRequests()).toBe(1);

    click("Approach 1");
    expect(hintSignal.aborted).toBe(true);
    expect(bundleSignal.aborted).toBe(false);
    await act(async () => {
      resolveHint(json({ slug: "two-sum", approachId: "hash-map", hints: ["Late hint"] }));
      resolveBundle(json(bundle("two-sum", "hash-map", "python", ["Late starter", "Late guided", "Late strong"])));
    });
    click("Approach 2");
    expect(screen.queryByText("Late hint")).toBeNull();
    expect(screen.queryByText("Late starter")).toBeNull();
    expect(screen.queryByText("two-sum hash-map python full solution")).toBeNull();
    expect(storedWorkspace("two-sum")?.hintsByApproach["hash-map"]).toBeUndefined();
    expect(storedWorkspace("two-sum")?.guidanceByApproach["hash-map"].python.level1).toBe("Late starter");
  });

  it("does not save a late hint response under a different problem", async () => {
    await mount();
    let resolveHint!: (value: Response) => void;
    fetchMock.mockImplementationOnce(() => new Promise((resolve) => { resolveHint = resolve; }));
    click("Get first hint");
    const signal = fetchMock.mock.lastCall![1].signal as AbortSignal;
    await activate("https://leetcode.com/problems/valid-parentheses/");
    await screen.findByRole("heading", { name: "Valid Parentheses" });
    expect(signal.aborted).toBe(true);
    await act(async () => resolveHint(json({
      slug: "two-sum", approachId: "hash-map", hints: ["Stale hint"]
    })));
    expect(storedWorkspace("two-sum")?.hintsByApproach["hash-map"]).toBeUndefined();
    await activate("https://leetcode.com/problems/two-sum/");
    click("Get first hint");
    await screen.findByText("two-sum hash-map hint 1");
    expect(hintRequests()).toBe(2);
  });

  it("waits for storage hydration before showing Coach or writing defaults", async () => {
    let resolveGet!: (value: Record<string, unknown>) => void;
    storageGet.mockImplementationOnce(() => new Promise((resolve) => { resolveGet = resolve; }));
    const saved = {
      "two-sum": {
        ...fresh(), selectedApproachId: "brute-force", isThinkingExpanded: true,
        activeSection: "coach", hintsByApproach: {
          "brute-force": {
            response: { slug: "two-sum", approachId: "brute-force", isAiGenerated: true, hints: ["Saved first", "Saved second"] },
            visibleHintCount: 2
          }
        }
      }
    };
    render(<App />);
    await screen.findByText("Restoring Coach workspace...");
    expect(screen.queryByRole("button", { name: "Approach 1" })).toBeNull();
    expect(storageSet).not.toHaveBeenCalled();
    expect(hintRequests()).toBe(0);
    await act(async () => resolveGet({ [workspaceStorageKey]: saved }));
    expect(await screen.findByRole("button", { name: "Close selected approach" })).toBeTruthy();
    expect(screen.queryByText("Saved second")).toBeNull();
    expect(screen.queryByText("Think about brute-force")).toBeNull();
    click("Get first hint");
    expect(screen.getByText("Saved first")).toBeTruthy();
    expect(hintRequests()).toBe(0);
  });

  it("falls back safely for corrupted or obsolete storage", async () => {
    disk[workspaceStorageKey] = {
      "two-sum": {
        selectedApproachId: "hash-map", isThinkingExpanded: true,
        activeSection: "coach", hintsByApproach: {
          "hash-map": {
            response: { slug: "other-problem", approachId: "hash-map", hints: ["Wrong"] },
            visibleHintCount: 1
          }
        }
      }
    };
    expect(parseWorkspaces(disk[workspaceStorageKey])["two-sum"].hintsByApproach).toEqual({});
    const view = await mount();
    expect(screen.getByRole("tab", { name: "Coach" }).getAttribute("aria-selected")).toBe("true");
    expect(screen.getByRole("button", { name: "Close selected approach" })).toBeTruthy();
    click("Get first hint");
    await screen.findByText("two-sum hash-map hint 1");
    expect(screen.queryByText("Wrong")).toBeNull();
    view.unmount();
  });

  it("does not erase saved data when the storage read fails", async () => {
    const saved = {
      "two-sum": {
        ...fresh(), selectedApproachId: "brute-force", isThinkingExpanded: true,
        activeSection: "practice", hintsByApproach: {}
      }
    };
    disk[workspaceStorageKey] = structuredClone(saved);
    storageGet.mockRejectedValueOnce(new Error("Storage unavailable"));
    await mount();
    expect(screen.getByText(/Changes stay in this panel only/)).toBeTruthy();
    click("Get first hint");
    expect(await screen.findByText("two-sum hash-map hint 1")).toBeTruthy();
    expect(hintRequests()).toBe(1);
    expect(storageSet).not.toHaveBeenCalled();
    expect(disk[workspaceStorageKey]).toEqual(saved);
  });

  it("discards an approach ID that no longer exists in the canonical analysis", async () => {
    disk[workspaceStorageKey] = {
      "two-sum": {
        selectedApproachId: "old-approach", isThinkingExpanded: true,
        activeSection: "coach", hintsByApproach: {}
      }
    };
    await mount();
    expect(screen.queryByRole("button", { name: "Close selected approach" })).toBeNull();
    await waitFor(() => expect(storedWorkspace("two-sum")?.selectedApproachId).toBeNull());
    expect(storedWorkspace("two-sum")?.isThinkingExpanded).toBe(false);
  });

  it("still works in memory when chrome.storage.local is missing", async () => {
    vi.stubGlobal("chrome", { tabs: chrome.tabs });
    await mount();
    click("Get first hint");
    expect(await screen.findByText("two-sum hash-map hint 1")).toBeTruthy();
    click("Show next hint");
    expect(screen.getByText("two-sum hash-map hint 2")).toBeTruthy();
    expect(hintRequests()).toBe(1);
  });
});

describe("privacy controls", () => {
  it.each([null, "v0|http://localhost:8000|" + crypto.randomUUID(),
    "v1|https://other.test|" + crypto.randomUUID()])("requires opt-in for a new grant %s", async (old) => {
    localStorage.removeItem(choiceKey);
    if (old) localStorage.setItem(choiceKey, old);
    currentUrl = "https://leetcode.com/problems/two-sum/description/?secret=private#editor";
    const panel = render(<App />);
    click("Decline");
    await screen.findByText("Problem sharing is off");
    panel.unmount();
    render(<App />);
    await screen.findByText("Problem sharing is off");
    expect(chrome.tabs.query).not.toHaveBeenCalled();
    expect(storageGet).not.toHaveBeenCalled();
    expect(fetchMock).not.toHaveBeenCalled();
    click("Allow problem sharing");
    await screen.findByText("Approach 1");
    expect(fetchMock.mock.calls).toHaveLength(1);
    expect(fetchMock.mock.calls[0]).toEqual(["http://localhost:8000/api/problems/two-sum",
      expect.objectContaining({ cache: "no-store", credentials: "omit", referrerPolicy: "no-referrer", redirect: "error" })]);
    expect(storageSet).not.toHaveBeenCalled();
    click("Approach 1");
    click("Generate answer in Python");
    await waitFor(() => expect(storedWorkspace("two-sum")?.guidanceByApproach["brute-force"]).toBeTruthy());
    expect(JSON.parse(fetchMock.mock.lastCall![1].body)).toEqual({ language: "python" });
    expect(JSON.stringify([disk, fetchMock.mock.calls])).not.toMatch(/secret|#editor|LeetCode/);
  });

  it("stops pending requests on revocation, removes the daily ID and retains saved settings", async () => {
    disk[clientKey] = { id: "daily" };
    await mount();
    click("Approach 2");
    await waitFor(() => expect(storedWorkspace("two-sum")?.selectedApproachId).toBe("hash-map"));
    let finish!: (response: Response) => void;
    fetchMock.mockImplementationOnce(() => new Promise(resolve => { finish = resolve; }));
    click("Generate answer in Python");
    const signal = fetchMock.mock.lastCall![1].signal;
    click("Privacy");
    click("Stop sharing");
    await screen.findByText("Problem sharing is off");
    expect(signal.aborted).toBe(true);
    expect(disk[clientKey]).toBeUndefined();
    await act(async () => finish(json(bundle("two-sum", "hash-map", "python"))));
    expect(storedWorkspace("two-sum").selectedApproachId).toBe("hash-map");
    expect(storedWorkspace("two-sum").guidanceByApproach).toEqual({});
    expect(readChoice()).toBe("declined");
  });

  it("checks site permissions before tab access and stops on permission loss", async () => {
    const onRemoved = { addListener: vi.fn(), removeListener: vi.fn() };
    const contains = vi.fn().mockResolvedValueOnce(false).mockResolvedValue(true);
    vi.stubGlobal("chrome", { ...chrome, permissions: { onRemoved, contains } });
    render(<App />);
    await screen.findByText("Problem sharing is off");
    expect(chrome.tabs.query).not.toHaveBeenCalled();
    expect(fetchMock).not.toHaveBeenCalled();
    click("Allow problem sharing");
    await screen.findByText("Approach 1");
    await act(async () => onRemoved.addListener.mock.calls[0][0]());
    await screen.findByText("Problem sharing is off");
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });

  it("clears local data after an outstanding write and stays empty after reopening", async () => {
    disk[clientKey] = { id: "daily" };
    const view = await mount();
    let release!: () => void;
    storageSet.mockImplementationOnce((items) => new Promise<void>(resolve => {
      release = () => { Object.assign(disk, items); resolve(); };
    }));
    click("Approach 1");
    await waitFor(() => expect(release).toBeTypeOf("function"));
    click("Privacy");
    click("Delete all local data");
    click("Confirm deletion");
    await act(async () => release());
    await screen.findByText("Local LeetCoach data deleted.");
    expect(disk).toEqual({});
    expect(localStorage.getItem(themeKey)).toBeNull();
    expect(readChoice()).toBe("");
    view.unmount();
    render(<App />);
    await screen.findByText("Allow problem sharing");
    expect(fetchMock).toHaveBeenCalledTimes(1);
    click("Allow problem sharing");
    await screen.findByText("Approach 1");
    expect(screen.queryByText("Brute Force")).toBeNull();
    expect(disk).toEqual({});
  });

  it("forgets just this problem and keeps the rest collapsed", async () => {
    disk[workspaceStorageKey] = { "valid-parentheses": { ...emptyWorkspace(), ...fresh(), selectedApproachId: "stack" } };
    await mount();
    click("Approach 1");
    await waitFor(() => expect(storedWorkspace("two-sum")).toBeTruthy());
    click("Privacy");
    click("Forget this problem");
    click("Confirm deletion");
    await screen.findByText("Approach 1");
    expect(screen.queryByText("Brute Force")).toBeNull();
    expect(storedWorkspace("two-sum")).toBeUndefined();
    expect(storedWorkspace("valid-parentheses").selectedApproachId).toBe("stack");
  });

  it("never renews consent when another panel revoked during deletion", async () => {
    await mount();
    storageGet.mockImplementationOnce(async () => {
      chooseSharing(false);
      window.dispatchEvent(new StorageEvent("storage", { key: choiceKey }));
      return {};
    });
    click("Privacy");
    click("Forget this problem");
    click("Confirm deletion");
    await screen.findByText("Problem sharing is off");
    expect(readChoice()).toBe("declined");
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });

  it("reports an unsuccessful deletion and keeps requests disabled", async () => {
    await mount();
    vi.mocked(chrome.storage.local.remove).mockRejectedValueOnce(new Error("denied"));
    click("Privacy");
    click("Delete all local data");
    click("Confirm deletion");
    await screen.findByText(/could not be confirmed/);
    expect(screen.queryByText("Local LeetCoach data deleted.")).toBeNull();
    expect(readChoice()).toBe("");
  });

  it("retains choices but discards cached hints and linked answers on a release change", async () => {
    const view = await mount();
    click("Approach 1");
    click("Get first hint");
    await screen.findByText("two-sum brute-force hint 1");
    click("Generate answer in Python");
    await waitFor(() => expect(storedWorkspace("two-sum")?.guidanceByApproach["brute-force"]).toBeTruthy());
    view.unmount();
    storedWorkspace("two-sum").revision = "http://localhost:8000|" + "b".repeat(64);
    await mount();
    await waitFor(() => expect(storedWorkspace("two-sum").guidanceByApproach).toEqual({}));
    expect(storedWorkspace("two-sum").hintsByApproach).toEqual({});
    expect(screen.getByRole("heading", { name: "Brute Force" })).toBeTruthy();
    click("Generate answer in Python");
    click("Get first hint");
    await screen.findByText("two-sum brute-force hint 1");
    expect(solutionRequests()).toBe(2);
    expect(hintRequests()).toBe(2);
  });

  it("saves choices only on quota failure and keeps the revealed answer available in memory", async () => {
    await mount();
    click("Approach 1");
    await waitFor(() => expect(storedWorkspace("two-sum")).toBeTruthy());
    storageSet.mockRejectedValueOnce(new Error("QUOTA_BYTES"));
    click("Generate answer in Python");
    await screen.findByText(/Only settings are saved/);
    expect(screen.getByText("two-sum brute-force python full solution")).toBeTruthy();
    expect(storedWorkspace("two-sum").guidanceByApproach).toEqual({});
    expect(storedWorkspace("two-sum").selectedApproachId).toBe("brute-force");
    storageSet.mockRejectedValueOnce(new Error("Still full"));
    click("Approach 2");
    await screen.findByText(/Changes stay in this panel only/);
    expect(screen.getByRole("heading", { name: "Hash Map" })).toBeTruthy();
  });
});
