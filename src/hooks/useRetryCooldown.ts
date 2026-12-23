import { useEffect, useState } from "react";

/** Re-enable manual actions only. Expiry never triggers another request. */
export function useRetryCooldown(retryAt?: number) {
  const [, refresh] = useState(0);
  useEffect(() => {
    if (!retryAt || retryAt <= Date.now()) return;
    const timer = setTimeout(() => refresh((count) => count + 1), retryAt - Date.now());
    return () => clearTimeout(timer);
  }, [retryAt]);
  return Boolean(retryAt && retryAt > Date.now());
}
