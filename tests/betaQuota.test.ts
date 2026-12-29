// @vitest-environment jsdom
import { IDBFactory } from "fake-indexeddb";
import { webcrypto } from "node:crypto";
import { beforeEach } from "vitest";
import { chooseSharing, serviceFetch } from "../src/privacy";
import { afterEach, expect, it, vi } from "vitest";
import { fetchAvailability, requestAiJson } from "../src/api/aiRequest";

beforeEach(() => {
  vi.stubGlobal("indexedDB", new IDBFactory());
  vi.stubGlobal("crypto", webcrypto);
});

vi.mock("../src/api/origin", () => ({ betaBuild: true, backendBaseUrl: "https://api.example.test" }));

afterEach(() => {
  vi.unstubAllGlobals();
  vi.useRealTimers();
});

it("uses one daily pseudonymous handle for hints and guidance and respects a daily denial", async () => {
  chooseSharing(true);
  vi.useFakeTimers({ toFake: ["Date", "setTimeout", "clearTimeout"] });
  vi.setSystemTime(new Date("2026-03-01T23:59:50Z"));
  const saved = {};
  const set = vi.fn(async (value) => Object.assign(saved, value));
  vi.stubGlobal("chrome", { storage: { local: { get: async () => saved, set } } });
  const send = vi.fn().mockImplementation(async () => new Response("{}", { status: 200 }));
  vi.stubGlobal("fetch", send);
  const hint = () => requestAiJson("https://api.example.test/api/problems/two-sum/hints", {}, 25000);
  await Promise.all([hint(), requestAiJson("https://api.example.test/api/problems/two-sum/approaches/hash-map/guidance", {
    method: "POST", headers: { "Content-Type": "application/json" }
  }, 35000)]);
  const id = (n: number) => send.mock.calls[n][1].headers.get("X-LeetCoach-Install");
  expect(id(0)).toMatch(/^[0-9a-f]{32}$/);
  expect(id(1)).toBe(id(0));
  expect(send.mock.calls[0][1].method).toBe("POST");
  const action = (n: number) => send.mock.calls[n][1].headers.get("X-LeetCoach-Action");
  expect(action(0)).toMatch(/^[0-9a-f]{32}$/);
  expect(action(1)).not.toBe(action(0));
  expect(JSON.stringify(saved)).not.toContain(id(0));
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

it("keeps probes internal and only reuses the current daily ID for an explicit quota check", async () => {
  chooseSharing(true);
  const saved = {};
  const set = vi.fn(async value => Object.assign(saved, value));
  vi.stubGlobal("chrome", { storage: { local: { get: async () => saved, set } } });
  const send = vi.fn().mockImplementation(async () => new Response("{}"));
  vi.stubGlobal("fetch", send);
  const signal = new AbortController().signal;
  for (const probe of ["ready", "health"]) {
    expect(() => serviceFetch("https://api.example.test/" + probe, {})).toThrow();
  }
  await fetchAvailability(false, signal);
  expect(send.mock.calls[0][1].headers).toBeUndefined();
  expect(set).not.toHaveBeenCalled();
  await requestAiJson("https://api.example.test/api/problems/two-sum/hints", {}, 25000);
  const handle = send.mock.calls[1][1].headers.get("X-LeetCoach-Install");
  await fetchAvailability(true, signal);
  expect(send.mock.calls[2]).toEqual(["https://api.example.test/api/ai/availability?quota=true", {
    headers: { "X-LeetCoach-Install": handle }, signal, credentials: "omit", cache: "no-store",
    redirect: "error", referrerPolicy: "no-referrer"
  }]);
  await fetchAvailability(false, signal);
  expect(send.mock.calls[3][1].headers).toBeUndefined();
  expect(set).toHaveBeenCalledTimes(1);
  chooseSharing(false);
  await expect(fetchAvailability(true, signal)).rejects.toThrow();
  expect(send).toHaveBeenCalledTimes(4);
});

it("fences an AI request waiting for its identifier if consent is revoked", async () => {
  chooseSharing(true);
  const send = vi.fn();
  const set = vi.fn();
  const get = vi.fn(async () => { chooseSharing(false); return {}; });
  vi.stubGlobal("chrome", { storage: { local: { get, set } } });
  vi.stubGlobal("fetch", send);
  const call = () => requestAiJson("https://api.example.test/api/problems/two-sum/hints", {}, 25000);
  await expect(call()).rejects.toThrow();
  await expect(call()).rejects.toThrow();
  expect(get).toHaveBeenCalledTimes(1);
  expect(send).not.toHaveBeenCalled();
  expect(set).not.toHaveBeenCalled();
});
