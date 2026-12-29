// @vitest-environment jsdom
import { act, cleanup, render, renderHook, screen } from "@testing-library/react";
import { afterEach, beforeEach, expect, it, vi } from "vitest";
import { choiceKey, chooseSharing, readChoice } from "../src/privacy";
import { PrivacyPanel } from "../src/components/PrivacyPanel";
import { ensureWarm } from "../src/api/serviceWake";
import { fetchProblemAnalysis } from "../src/api/problemAnalysis";
import { LoadingMessage } from "../src/components/AnalysisStatus";
import { useAiAvailability } from "../src/hooks/useAiAvailability";

vi.mock("../src/api/origin", () => ({ betaBuild: true, backendBaseUrl: "https://host.example.test" }));
const probe = "https://host.example.test/api/ai/availability";
const send = vi.fn();
function ready() {
  return Response.json({ ai: "off" }, { headers: {
    "X-LeetCoach-AI": "off", "X-LeetCoach-Revision": "a".repeat(64), "X-LeetCoach-Contract": "b".repeat(64)
  } });
}

beforeEach(() => {
  vi.useFakeTimers();
  send.mockReset();
  vi.stubGlobal("fetch", send);
  chooseSharing(true);
});

afterEach(() => {
  cleanup();
  chooseSharing(false);
  vi.unstubAllGlobals();
  vi.useRealTimers();
});

it("requires fresh consent for the hosted notice and keeps an existing decline", async () => {
  localStorage.setItem(choiceKey, "v1|https://host.example.test|" + crypto.randomUUID());
  expect(readChoice()).toBe("");
  await expect(ensureWarm()).rejects.toThrow();
  render(<PrivacyPanel active={false} declined={false} disabled={false} onAction={vi.fn()} />);
  const card = screen.getByRole("region", { name: "Allow problem sharing?" });
  expect(card.textContent).toContain("host.example.test");
  expect(card.textContent).toContain("Render hosts the service");
  expect(card.textContent).toContain("Groq processes catalog details only when AI is enabled and you ask for AI help.");
  expect(card.textContent).toContain("Neon stores protected versions");
  expect(card.textContent).toContain("With AI off, we use neither Groq nor Neon.");
  expect(send).not.toHaveBeenCalled();
  chooseSharing(false);
  expect(readChoice()).toBe("declined");
  expect(chooseSharing(true)).toMatch(/^v2\|https:\/\/host\.example\.test\|/);
  localStorage.setItem(choiceKey, "v2|https://elsewhere.example.test|" + crypto.randomUUID());
  expect(readChoice()).toBe("");
});

it("shares a single slug-free wake, tolerates HTML and transient faults, and drops stale analysis", async () => {
  send.mockResolvedValueOnce(new Response("<html>Starting</html>"))
    .mockResolvedValueOnce(new Response("", { status: 503, headers: { "Retry-After": "5" } }))
    .mockImplementationOnce(ready)
    .mockResolvedValueOnce(Response.json({ slug: "two-sum", approaches: [] }));
  const old = new AbortController();
  const discarded = expect(fetchProblemAnalysis("old", old.signal)).rejects.toMatchObject({ name: "AbortError" });
  const current = fetchProblemAnalysis("two-sum");
  old.abort();
  await discarded;
  await vi.advanceTimersByTimeAsync(5000);
  expect(send.mock.calls.map(call => call[0])).toEqual([probe, probe]);
  await vi.advanceTimersByTimeAsync(2500);
  expect((await current)?.slug).toBe("two-sum");
  expect(send.mock.calls.map(call => call[0])).toEqual([probe, probe, probe,
    "https://host.example.test/api/problems/two-sum"]);
});

it("stops on consent withdrawal, denials, malformed status, or a 90-second wake deadline", async () => {
  send.mockResolvedValueOnce(new Response("", { status: 502 }));
  const cancelled = expect(fetchProblemAnalysis("two-sum")).rejects.toThrow();
  chooseSharing(false);
  await vi.advanceTimersByTimeAsync(2000);
  await cancelled;
  expect(send).toHaveBeenCalledTimes(1);
  chooseSharing(true);
  send.mockResolvedValueOnce(new Response("", { status: 429 }))
    .mockResolvedValueOnce(Response.json({ ai: "off" }));
  await expect(ensureWarm()).rejects.toThrow();
  await expect(ensureWarm()).rejects.toThrow();
  expect(send).toHaveBeenCalledTimes(3);
  send.mockImplementation(async () => new Response("please wait"));
  const bound = expect(ensureWarm()).rejects.toThrow();
  await vi.advanceTimersByTimeAsync(90000);
  await bound;
  const calls = send.mock.calls.length;
  await vi.advanceTimersByTimeAsync(60000);
  expect(send).toHaveBeenCalledTimes(calls);
  expect(send.mock.calls.every(call => call[0] === probe)).toBe(true);
});

it("changes only delayed loading copy and stops polling an idle foreground panel", async () => {
  render(<LoadingMessage>Loading pattern analysis...</LoadingMessage>);
  expect(screen.getByRole("status").textContent).toContain("Loading pattern");
  await act(async () => vi.advanceTimersByTimeAsync(4000));
  expect(screen.getByRole("status").textContent).toContain("about a minute");
  send.mockImplementation(ready);
  const reconcile = vi.fn();
  const hook = renderHook(() => useAiAvailability("two-sum", true, reconcile));
  act(() => hook.result.current.accept("two-sum", null, "off"));
  await act(async () => vi.advanceTimersByTimeAsync(4 * 60000));
  const count = send.mock.calls.length;
  expect(count).toBeGreaterThan(0);
  await act(async () => vi.advanceTimersByTimeAsync(16 * 60000));
  expect(send).toHaveBeenCalledTimes(count);
  await act(async () => { window.dispatchEvent(new Event("pointerdown")); });
  expect(send).toHaveBeenCalledTimes(count + 1);
  expect(send.mock.calls.every(call => call[0] === probe)).toBe(true);
});
