import { useCallback, useEffect, useRef, useState } from "react";
import { betaBuild } from "../api/origin";
import { coachingStatus } from "../api/problemAnalysis";
import { fetchAvailability } from "../api/aiRequest";
import { useRetryCooldown } from "./useRetryCooldown";

type Kind = "hint" | "linked";
export type Quota = { until: number; denied: (until: number) => void };

type Mode = "unknown" | "available" | "notice" | "off" | "restored";

// Only explicit provider status changes the whole panel. A transport error,
// a throttled request and a per-operation budget are not an AI shutdown.
export function useAiAvailability(slug: string | undefined, visible: boolean,
  reconcile: (slug: string, revision: string | null, off: boolean) => void) {
  const [mode, setMode] = useState<Mode>("unknown");
  const [foreground, setForeground] = useState(!document.hidden);
  const [feedback, setFeedback] = useState("");
  const [attempt, setAttempt] = useState(0);
  const resume = useRef(false);
  const checkedAttempt = useRef(0);
  const sequence = useRef(0);
  const release = useRef<string | null>(null);
  const [deadlines, setDeadlines] = useState({ hint: 0, linked: 0 });
  const hintLimited = useRetryCooldown(deadlines.hint);
  const linkedLimited = useRetryCooldown(deadlines.linked);
  const checkQuota = mode !== "off" && mode !== "notice" && (hintLimited || linkedLimited);
  function quotaFor(kind: Kind): Quota {
    return { until: deadlines[kind], denied: until => {
      // An earlier status response cannot override a newer server denial.
      sequence.current++;
      setDeadlines(current => ({ ...current, [kind]: until }));
    } };
  }
  const disabled = useCallback(() => {
    sequence.current++;
    setMode(previous => previous === "off" ? previous : "notice");
  }, []);
  const accept = useCallback((key: string, revision: string | null, provider: string | null) => {
    release.current = revision;
    if (provider === "groq") setFeedback("");
    else setFeedback(text => text === "Checking availability…" ? "" : text);
    reconcile(key, revision, provider === "off");
    sequence.current++;
    if (provider === "off") {
      setMode(previous => previous === "unknown" || previous === "off" ? "off" : "notice");
    } else if (provider === "groq") {
      setMode(previous => previous === "unknown" || previous === "available" ? "available" : "restored");
    }
  }, [reconcile]);
  useEffect(() => {
    const changed = () => setForeground(!document.hidden);
    document.addEventListener("visibilitychange", changed);
    return () => document.removeEventListener("visibilitychange", changed);
  }, []);

  useEffect(() => {
    if (!foreground || !visible || (mode !== "notice" && mode !== "restored")) return;
    const timer = setTimeout(() => setMode(mode === "notice" ? "off" : "available"), mode === "notice" ? 2800 : 4500);
    return () => clearTimeout(timer);
  }, [mode, visible, foreground]);

  const [refresh, setRefresh] = useState(0);
  useEffect(() => {
    if (!slug || !visible || !foreground) {
      resume.current = mode === "off" || mode === "available";
      return;
    }
    if (mode === "unknown" && !checkQuota) return;
    const activeSlug = slug;
    let pending: AbortController | undefined;
    async function check(manual = false) {
      if (document.hidden || pending) return;
      if (manual) setFeedback("Checking availability…");
      const token = ++sequence.current;
      const controller = pending = new AbortController();
      const timeout = setTimeout(() => controller.abort(), 5000);
      try {
        const response = await fetchAvailability(checkQuota, controller.signal);
        if (!response.ok) return;
        const body = await response.json();
        if (controller.signal.aborted || token !== sequence.current ||
          (body?.ai !== "off" && body?.ai !== "groq")) return;
        const { revision } = coachingStatus(response.headers);
        const oldContract = release.current?.split("|")[2];
        if (oldContract && revision && oldContract !== revision.split("|")[2]) {
          setRefresh(n => n + 1);
          return;
        }
        if (manual && body.ai === "off") setFeedback("Still off. We’ll keep checking.");
        if (checkQuota && body.ai === "groq" && body.quota) {
          const now = Date.now();
          const released = {
            hint: hintLimited && body.quota.hint === true,
            linked: linkedLimited && body.quota.linked === true
          };
          if (released.hint || released.linked) setDeadlines(current => ({
            hint: released.hint ? now : current.hint,
            linked: released.linked ? now : current.linked
          }));
        }
        accept(activeSlug, revision ?? release.current, body.ai);
      } catch { /* Keep the last known state on network or service failures. */ }
      finally {
        if (manual && sequence.current === token) setFeedback("Couldn’t check. We’ll try again shortly.");
        clearTimeout(timeout);
        pending = undefined;
      }
    }
    // A panel left open overnight must let both free services sleep.
    let activeUntil = Date.now() + 180000;
    let checks = 0;
    const active = () => {
      const idle = Date.now() >= activeUntil;
      activeUntil = Date.now() + 180000;
      if (idle) { checks = 0; void check(); }
    };
    const checkOnReturn = () => { active(); void check(); };
    const timer = setInterval(() => {
      if (betaBuild && Date.now() >= activeUntil) return;
      // Probe early recovery promptly, then at most once per minute.
      if (betaBuild && checkQuota && ++checks > 2 && checks % 4 !== 0) return;
      void check();
    }, mode === "off" || checkQuota ? 15000 : 60000);
    window.addEventListener("pointerdown", active);
    window.addEventListener("keydown", active);
    window.addEventListener("wheel", active);
    window.addEventListener("focus", checkOnReturn);
    window.addEventListener("online", checkOnReturn);
    if (checkedAttempt.current !== attempt) {
      checkedAttempt.current = attempt;
      void check(true);
    } else if (resume.current || (mode === "restored" && checkQuota)) void check();
    resume.current = false;
    return () => {
      clearInterval(timer);
      window.removeEventListener("pointerdown", active);
      window.removeEventListener("keydown", active);
      window.removeEventListener("wheel", active);
      pending?.abort();
      window.removeEventListener("focus", checkOnReturn);
      window.removeEventListener("online", checkOnReturn);
      sequence.current++;
    };
  }, [slug, visible, foreground, accept, attempt, mode, checkQuota, hintLimited, linkedLimited]);
  return { mode, accept, disabled, refresh, feedback, check: () => setAttempt(n => n + 1),
    hintQuota: quotaFor("hint"), linkedQuota: quotaFor("linked") };
}
