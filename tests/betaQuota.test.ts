import { afterEach, expect, it, vi } from "vitest";
import { requestAiJson } from "../src/api/aiRequest";

vi.mock("../src/api/origin", () => ({ betaBuild: true }));

afterEach(() => {
  vi.unstubAllGlobals();
  vi.useRealTimers();
});

it("uses one daily anonymous handle for hints and guidance and respects a daily denial", async () => {
  vi.useFakeTimers();
  vi.setSystemTime(new Date("2026-03-01T23:59:50Z"));
  const saved = {};
  const set = vi.fn(async (value) => Object.assign(saved, value));
  vi.stubGlobal("chrome", { storage: { local: { get: async () => saved, set } } });
  const send = vi.fn().mockImplementation(async () => new Response("{}", { status: 200 }));
  vi.stubGlobal("fetch", send);
  const hint = () => requestAiJson("/hints", {}, 25000);
  await Promise.all([hint(), requestAiJson("/guidance", {
    method: "POST", headers: { "Content-Type": "application/json" }
  }, 35000)]);
  const id = (n: number) => send.mock.calls[n][1].headers.get("X-LeetCoach-Install");
  expect(id(0)).toMatch(/^[0-9a-f]{32}$/);
  expect(id(1)).toBe(id(0));
  expect(set).toHaveBeenCalledTimes(1);
  expect(send.mock.calls[1][1].headers.get("content-type")).toBe("application/json");
  send.mockResolvedValueOnce(new Response(JSON.stringify({ detail: { reason: "AI_DAILY_BUDGET" } }),
    { status: 429, headers: { "Retry-After": "10" } }));
  await expect(hint()).rejects.toMatchObject({
    retryAt: Date.now() + 10000, message: expect.stringMatching(/Daily AI allowance/)
  });
  expect(id(2)).toBe(id(0));
  await vi.advanceTimersByTimeAsync(11000);
  expect(send).toHaveBeenCalledTimes(3);
  await hint();
  expect(id(3)).not.toBe(id(0));
});
