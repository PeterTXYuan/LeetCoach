// @vitest-environment jsdom
import { IDBFactory } from "fake-indexeddb";
import { webcrypto } from "node:crypto";
import { afterEach, beforeEach } from "vitest";
import { readLocal, writeLocal, removeLocalKey } from "../src/localData";
import { expect, it, vi } from "vitest";
import { boundedSnapshot, emptyWorkspace, parseWorkspaces, workspaceBytes, workspaceLifetime,
  saveWorkspaces, workspaceStorageKey, type CoachWorkspace } from "../src/coachWorkspaceStorage";
import { chooseSharing, serviceFetch } from "../src/privacy";

afterEach(() => vi.unstubAllGlobals());

beforeEach(() => {
  vi.stubGlobal("indexedDB", new IDBFactory());
  vi.stubGlobal("crypto", webcrypto);
});

function workspace(slug: string, index = 0): CoachWorkspace {
  const code = "界".repeat(20000);
  return { ...emptyWorkspace(), selectedApproachId: "map", updatedAt: Date.now() - index,
    expiresAt: Date.now() + workspaceLifetime - index, revision: "v2",
    hintsByApproach: { map: { visibleHintCount: 1,
      response: { slug, approachId: "map", hints: ["a"], isAiGenerated: true } } },
    guidanceByApproach: { map: { java: { slug, approachId: "map", language: "java", policyVersion: 9,
      isAiGenerated: true, generationId: "example", kind: "linked", notice: "test",
      level1: code, level2: code, level3: code,
      solution: { code, explanation: "test", timeComplexity: "O(n)", spaceComplexity: "O(n)" },
      usage: null, verification: { status: "NOT_RUN", summary: "test" } } } } };
}

it("bounds UTF-8 bytes, keeps recent preferences before whole linked bundles, and hides answers", () => {
  const rows = Object.fromEntries(Array.from({ length: 55 }, (_, i) => ["p" + i, workspace("p" + i, i * 1000)]));
  const saved = boundedSnapshot(rows);
  expect(new TextEncoder().encode(JSON.stringify(saved)).length).toBeLessThanOrEqual(workspaceBytes);
  expect(Object.keys(saved)).toHaveLength(50);
  expect(saved.p50).toBeUndefined();
  expect(saved.p49.selectedApproachId).toBe("map");
  expect(saved.p49.guidanceByApproach).toEqual({});
  expect(saved.p0.guidanceByApproach?.map.java?.solution?.code).toHaveLength(20000);
  expect(saved.p0.guidanceByApproach?.map.java).not.toHaveProperty("usage");
  expect(saved.p0.hintsByApproach.map.visibleHintCount).toBe(0);
});

it("drops expired entries, old generated data and offline examples", () => {
  const legacy = workspace("legacy");
  delete legacy.expiresAt;
  const mock = workspace("mock");
  mock.hintsByApproach.map.response.isAiGenerated = false;
  const rows = parseWorkspaces({ legacy, mock, expired: { ...workspace("expired"), expiresAt: Date.now() } });
  expect(Object.keys(rows)).toEqual(["legacy", "mock"]);
  expect(rows.legacy.selectedApproachId).toBe("map");
  expect(rows.legacy.hintsByApproach).toEqual({});
  expect(rows.legacy.guidanceByApproach).toEqual({});
  expect(rows.mock.hintsByApproach).toEqual({});
});

it("merges unrelated edits and fences stale panel writes and requests", async () => {
  const choice = chooseSharing(true);
  const disk: Record<string, unknown> = {};
  const send = vi.fn();
  vi.stubGlobal("fetch", send);
  vi.stubGlobal("chrome", { storage: { local: { get: async () => structuredClone(disk),
    set: async (values: object) => Object.assign(disk, values) } } });
  try {
    await Promise.all([saveWorkspaces({ one: workspace("one") }, choice, false),
      saveWorkspaces({ two: workspace("two") }, choice, false)]);
    const encrypted = disk[workspaceStorageKey] as string;
    expect(encrypted).toMatch(/^lc1:/);
    expect(encrypted).not.toContain("selectedApproachId");
    const saved = await readLocal(chrome.storage.local, workspaceStorageKey);
    expect(Object.keys(saved.value).sort()).toEqual(["one", "two"]);
    chooseSharing(false);
    expect(() => serviceFetch("http://localhost:8000/api/problems/two-sum", {})).toThrow();
    expect(send).not.toHaveBeenCalled();
    chooseSharing(true);
    delete disk[workspaceStorageKey];
    await saveWorkspaces({ stale: workspace("stale") }, choice, false);
    expect(disk).toEqual({});
  } finally { vi.unstubAllGlobals(); }
});

it("migrates old maps, checks the encrypted size, binds keys and forgets ciphertext on erase", async () => {
  const choice = chooseSharing(true);
  const rows = Object.fromEntries(Array.from({ length: 20 }, (_, i) => ["p" + i, workspace("p" + i, i)]));
  const disk: Record<string, unknown> = { [workspaceStorageKey]: rows };
  const area = { get: async () => disk, set: async (values: object) => Object.assign(disk, values) };
  vi.stubGlobal("chrome", { storage: { local: area } });
  const { loadWorkspaces } = await import("../src/coachWorkspaceStorage");
  const loaded = await loadWorkspaces(choice);
  expect(loaded.persistence).toBe("saved");
  const encrypted = disk[workspaceStorageKey] as string;
  expect(encrypted).toMatch(/^lc1:/);
  expect(encrypted.length).toBeLessThanOrEqual(workspaceBytes);
  expect((await loadWorkspaces(choice)).workspaces).toEqual(loaded.workspaces);
  disk.other = encrypted;
  await expect(readLocal(chrome.storage.local, "other")).rejects.toThrow();
  await removeLocalKey();
  await expect(loadWorkspaces(choice)).rejects.toThrow();
  expect(disk[workspaceStorageKey]).toBe(encrypted);
  vi.stubGlobal("indexedDB", undefined);
  await expect(writeLocal(chrome.storage.local, "other", rows)).rejects.toThrow();
  expect(disk.other).toBe(encrypted);
});
