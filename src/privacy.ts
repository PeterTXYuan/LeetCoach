import { backendBaseUrl, betaBuild } from "./api/origin";

export const choiceKey = "leetcoach-sharing";
export const themeKey = "leetcoach-theme";
export const clientKey = "leetcoach-ai-client";
// Prior hosted grants predate the Render and Neon disclosures. Keep declines and local data.
const scope = (betaBuild ? "v2|" : "v1|") + backendBaseUrl + "|";

export function readChoice(): string {
  try {
    const value = localStorage.getItem(choiceKey);
    if (value === "declined") return value;
    if (value?.startsWith(scope) && /^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/.test(value.slice(scope.length))) return value;
  } catch { /* An unreadable decision never grants access. */ }
  return "";
}

export function allowed(choice: string) {
  return choice.startsWith(scope);
}

export function chooseSharing(accept: boolean) {
  const choice = accept ? scope + crypto.randomUUID() : "declined";
  localStorage.setItem(choiceKey, choice);
  return choice;
}

// Serialize local ID writes, workspace writes and deletion, including other panels.
// Local storage events stop other mounted panels. A rotated grant fences older writes.
let queue: Promise<unknown> = Promise.resolve();
export function localOperation<T>(operation: () => Promise<T>): Promise<T> {
  const run = async (): Promise<T> => {
    if (!navigator.locks) return operation();
    return await navigator.locks.request("leetcoach-data", operation);
  };
  const result = queue.then(run, run);
  queue = result.catch(() => {});
  return result;
}

export function serviceFetch(url: string, options: RequestInit) {
  const availability = backendBaseUrl + "/api/ai/availability";
  if (!allowed(readChoice()) || (!url.startsWith(backendBaseUrl + "/api/problems/") &&
      url !== availability && url !== availability + "?quota=true") ||
      options.signal?.aborted) throw new DOMException("Sharing unavailable", "AbortError");
  return fetch(url, { ...options, cache: "no-store", credentials: "omit",
    redirect: "error", referrerPolicy: "no-referrer" });
}
