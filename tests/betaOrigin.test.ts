import { expect, it } from "vitest";
import { betaOrigin } from "../scripts/betaOrigin";
import { parseLeetCodeProblemUrl } from "../src/problemUrl";

it("normalizes the single HTTPS host used for permissions and fetch", () => {
  expect(betaOrigin("https://API.example.test/")).toBe("https://api.example.test");
});

it.each([undefined, "", "http://api.example.test", "https://localhost", "https://api.localhost",
  "https://127.1", "https://[::1]", "https://0x7f000001", "https://a.test:8443", "https://*.test",
  "https://user:key@a.test", "https://a.test/x", "https://a.test?key=test", "https://a.test#x"
])("rejects unsafe beta configuration %s", (origin) => expect(() => betaOrigin(origin)).toThrow());

it("does not forward arbitrary path segments as problem identifiers", () => {
  for (const slug of ["a%2Fb", "a%40b", "-unknown", "a".repeat(256)]) {
    expect(parseLeetCodeProblemUrl(`https://leetcode.com/problems/${slug}/`).isSupported).toBe(false);
  }
});
