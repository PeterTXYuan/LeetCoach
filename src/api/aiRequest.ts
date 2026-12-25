/** Only locally authored messages may reach the panel. */
export class AiRequestError extends Error {
  constructor(message: string, readonly retryAt?: number) {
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
    return new AiRequestError("AI is switched off for this beta. You can still use Recognition Signals and Thinking Process.");
  if (status === 429 || status === 503) {
    const header = response.headers?.get("Retry-After")?.trim() ?? "";
    const delay = /^\d+$/.test(header) ? Number(header) * 1000 : Date.parse(header) - Date.now();
    const retryAt = Date.now() + (delay > 0 && delay <= 86400000 ? delay : status === 429 ? 60000 : 30000);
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
  const controller = new AbortController();
  const cancel = () => controller.abort();
  if (options.signal?.aborted) throw new DOMException("Cancelled", "AbortError");
  options.signal?.addEventListener("abort", cancel, { once: true });
  const timer = setTimeout(cancel, timeoutMs);
  const cancelled = new Promise<never>((_, reject) => {
    controller.signal.addEventListener("abort", () => reject(options.signal?.aborted
      ? new DOMException("Cancelled", "AbortError")
      : new AiRequestError("AI generation timed out. Please try again.")), { once: true });
  });
  async function read() {
    let response: Response;
    try {
      response = await fetch(url, { ...options, cache: "no-store", signal: controller.signal });
    } catch {
      throw new AiRequestError("Could not connect to the guidance service. Please try again.");
    }
    if (response.status === 404) return null;
    if (!response.ok) {
      let reason: unknown;
      if (response.status === 502 || response.status === 503) {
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
