import { allowed, readChoice, serviceFetch } from "../privacy";
import { backendBaseUrl, betaBuild } from "./origin";

// Only this slug-free, non-billable GET may be retried while the service starts.
const probe = backendBaseUrl + "/api/ai/availability";
type Wake = { choice: string; controller: AbortController; done: Promise<void>; readers: number };
let current: Wake | undefined;
let lastReady: { choice: string; at: number } | undefined;

function aborted() {
  return new DOMException("Cancelled", "AbortError");
}

function wait(ms: number, signal: AbortSignal) {
  return new Promise<void>((resolve, reject) => {
    if (signal.aborted) return reject(aborted());
    const stop = () => { clearTimeout(timer); reject(aborted()); };
    const timer = setTimeout(() => {
      signal.removeEventListener("abort", stop);
      resolve();
    }, ms);
    signal.addEventListener("abort", stop, { once: true });
  });
}

async function wake(choice: string, controller: AbortController) {
  const { signal } = controller;
  const deadline = setTimeout(() => controller.abort(), 90000);
  try {
    for (let attempt = 0; ; attempt++) {
      if (signal.aborted || choice !== readChoice()) throw aborted();
      let response: Response | undefined;
      try {
        response = await serviceFetch(probe, { signal });
      } catch {
        if (signal.aborted || choice !== readChoice()) throw aborted();
      }
      if (response?.ok && response.headers.get("Content-Type")?.includes("application/json")) {
        const body = await response.json();
        const mode = response.headers.get("X-LeetCoach-AI");
        if ((mode !== "groq" && mode !== "off") || body?.ai !== mode ||
            !/^[0-9a-f]{64}$/.test(response.headers.get("X-LeetCoach-Revision") ?? "") ||
            !/^[0-9a-f]{64}$/.test(response.headers.get("X-LeetCoach-Contract") ?? "")) {
          throw new Error("Invalid release response");
        }
        if (signal.aborted || choice !== readChoice()) throw aborted();
        lastReady = { choice, at: Date.now() };
        return;
      }
      if (response && !response.ok && ![502, 503, 504].includes(response.status)) {
        throw new Error("Service unavailable");
      }
      const delay = response?.headers.get("Retry-After");
      const retryAt = delay && /^\d+$/.test(delay) ? Date.now() + Number(delay) * 1000 :
        Date.parse(delay ?? "") || 0;
      if (retryAt > Date.now() + 90000) throw new Error("Service unavailable");
      await wait(Math.max(retryAt - Date.now(), Math.min(10000, 1000 * 2 ** attempt) +
        Math.random() * 500), signal);
    }
  } finally {
    clearTimeout(deadline);
  }
}

// A mounted Coach has already fetched analysis. Recheck before spending after a long idle.
export function needsWarmup() {
  return betaBuild && lastReady !== undefined && Date.now() - lastReady.at >= 12 * 60000;
}

export async function ensureWarm(signal?: AbortSignal) {
  if (!betaBuild) return;
  const choice = readChoice();
  if (signal?.aborted || !allowed(choice)) throw aborted();
  if (lastReady?.choice === choice && !needsWarmup()) return;
  if (!current || current.choice !== choice || current.controller.signal.aborted) {
    current?.controller.abort();
    const controller = new AbortController();
    const done = wake(choice, controller).finally(() => {
      if (current?.controller === controller) current = undefined;
    });
    current = { choice, controller, done, readers: 0 };
  }
  const pending = current;
  pending.readers++;
  let stop: () => void;
  const cancelled = new Promise<never>((_, reject) => {
    stop = () => reject(aborted());
    signal?.addEventListener("abort", stop, { once: true });
  });
  try {
    await Promise.race([pending.done, cancelled]);
    if (choice !== readChoice() || signal?.aborted) throw aborted();
  } finally {
    signal?.removeEventListener("abort", stop!);
    if (--pending.readers === 0) pending.controller.abort();
  }
}
