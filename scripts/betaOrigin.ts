/** One bare HTTPS DNS origin on the standard port, provided by the build environment. */
export function betaOrigin(raw?: string): string {
  if (raw && /^https:\/\/[a-z0-9.-]+\/?$/i.test(raw)) {
    const url = new URL(raw);
    const host = url.hostname;
    if (url.origin === raw.toLowerCase().replace(/\/$/, "") && host.length <= 253 &&
        /^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$/.test(host) &&
        !/\.(localhost|local)$/.test(host))
      return url.origin;
  }
  throw new Error("Set LEETCOACH_API_ORIGIN to one HTTPS DNS origin without a path or port.");
}
