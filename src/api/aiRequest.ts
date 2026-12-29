import { readLocal, writeLocal } from "../localData";
import { allowed, clientKey, localOperation, readChoice, serviceFetch } from "../privacy";
import { backendBaseUrl, betaBuild } from "./origin";
import { ensureWarm, needsWarmup } from "./serviceWake";

// A daily random handle keeps an install in the same bucket across network changes.
// Network and global accounting still apply when local storage is unavailable.

async function installHandle(choice: string, create = true) {
  try {
    const day = Math.floor(Date.now() / 86400000);
    const { value: saved, legacy } = await readLocal(chrome.storage.local, clientKey);
    if (!legacy && saved?.day === day && typeof saved.id === "string" && /^[0-9a-f]{32}$/.test(saved.id))
      return saved.id as string;
    if (!create || readChoice() !== choice) return undefined;
    const id = crypto.randomUUID().replace(/-/g, "");
    await writeLocal(chrome.storage.local, clientKey, { day, id });
    return id;
  } catch {
    return undefined;
  }
}

// Only a daily denial warrants checking the existing client bucket. Never
// mint an identifier for background traffic, or send problem information.
export async function fetchAvailability(quota: boolean, signal: AbortSignal) {
  const choice = readChoice();
  const url = backendBaseUrl + "/api/ai/availability";
  if (!allowed(choice) || signal.aborted) throw new DOMException("Cancelled", "AbortError");
  const id = quota && betaBuild ? await localOperation(() => installHandle(choice, false)) : undefined;
  if (readChoice() !== choice) throw new DOMException("Cancelled", "AbortError");
  return serviceFetch(url + (quota && (!betaBuild || id) ? "?quota=true" : ""), {
    signal, headers: id ? { "X-LeetCoach-Install": id } : undefined
  });
}

/** Only locally authored messages may reach the panel. */
export class AiRequestError extends Error {
  constructor(message: string, readonly retryAt?: number, readonly disabled = false, readonly daily = false) {
    super(message);
  }
}

export function aiFailure(error: unknown) {
  return error instanceof AiRequestError ? error :
    new AiRequestError("The service returned unusable guidance. Please try again.");
}

export const failedAnswerMessage = "The new answer failed its checks. The entire generation was discarded.";

function serviceError(response: Response, reason?: unknown) {
  const status = response.status;
  if (status === 503 && reason === "AI_DISABLED")
    return new AiRequestError("AI is switched off.", undefined, true);
  if (status === 429 || status === 503) {
    const header = response.headers?.get("Retry-After")?.trim() ?? "";
    const delay = /^\d+$/.test(header) ? Number(header) * 1000 : Date.parse(header) - Date.now();
    const retryAt = Date.now() + (delay > 0 && delay <= 86400000 ? delay : status === 429 ? 60000 : 30000);
    if (status === 429 && (reason === "AI_DAILY_BUDGET" || reason === "AI_DAILY_REQUESTS"))
      return new AiRequestError("Daily AI allowance reached. Try again after " +
        new Date(retryAt).toLocaleString() + ". Recognition Signals and Thinking Process are still available.", retryAt, false, true);
    const issue = status === 429 ? "AI request limit reached." : "AI guidance is temporarily unavailable.";
    return new AiRequestError(`${issue} Try again after ${new Date(retryAt).toLocaleTimeString()}.`, retryAt);
  }
  if (status === 504 || status === 408) return new AiRequestError("AI generation timed out. Please try again.");
  if (reason === "CORRECTNESS_FIXTURE_FAILED" || reason === "UNFINISHED_SOLUTION")
    return new AiRequestError(failedAnswerMessage);
  if (reason === "TOKEN_LIMIT_TRUNCATION")
    return new AiRequestError("The response was cut short. Try generating again.");
  if (status === 502) return aiFailure(null);
  return new AiRequestError("Unable to load AI guidance. Please try again later.");
}

/** One attempt. Bound the entire wait, including body reads and transports ignoring abort. */
export async function requestAiJson(url: string, options: RequestInit, timeoutMs: number): Promise<unknown> {
  if (needsWarmup()) {
    try { await ensureWarm(options.signal ?? undefined); }
    catch { throw new AiRequestError("Could not connect to the guidance service. Please try again."); }
  }
  const controller = new AbortController();
  const cancel = () => controller.abort();
  if (options.signal?.aborted) throw new DOMException("Cancelled", "AbortError");
  options.signal?.addEventListener("abort", cancel, { once: true });
  const timer = setTimeout(cancel, timeoutMs + (betaBuild ? 10000 : 0));
  const cancelled = new Promise<never>((_, reject) => {
    controller.signal.addEventListener("abort", () => reject(options.signal?.aborted
      ? new DOMException("Cancelled", "AbortError")
      : new AiRequestError("AI generation timed out. Please try again.")), { once: true });
  });
  async function read() {
    let response: Response;
    try {
      if (betaBuild) {
        const choice = readChoice();
        if (!allowed(choice)) throw new Error("Sharing unavailable");
        const id = await localOperation(() => installHandle(choice));
        if (readChoice() !== choice || controller.signal.aborted) throw new DOMException("Cancelled", "AbortError");
        const headers = new Headers(options.headers);
        if (!id) throw new Error("Daily handle unavailable");
        headers.set("X-LeetCoach-Install", id);
        headers.set("X-LeetCoach-Action", crypto.randomUUID().replace(/-/g, ""));
        options = { ...options, method: "POST", headers };
      }
      response = await serviceFetch(url, { ...options, cache: "no-store", signal: controller.signal });
    } catch {
      throw new AiRequestError("Could not connect to the guidance service. Please try again.");
    }
    if (response.status === 404) return null;
    if (!response.ok) {
      let reason: unknown;
      if (response.status === 429 || response.status === 502 || response.status === 503) {
        try { reason = (await response.json())?.detail?.reason; } catch { /* Non-JSON gateway error. */ }
      }
      throw serviceError(response, reason);
    }
    const data: unknown = await response.json();
    if (data === null) throw aiFailure(null);
    return data;
  }
  try {
    return await Promise.race([read(), cancelled]);
  } finally {
    clearTimeout(timer);
    options.signal?.removeEventListener("abort", cancel);
  }
}
