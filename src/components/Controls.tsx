import { useEffect, useRef, useState } from "react";
import type { SolutionLanguage } from "../api/approachSolution";

const shapes = {
  branch: <><circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M6 7v10M18 7q0 6-8 6H6"/></>,
  external: <path d="M12 4h8v8M9 15 20 4M7 5H4v15h15v-4"/>,
  code: <path d="m7 7-5 5 5 5m10-10 5 5-5 5m-3-14-4 18"/>,
  shield: <path d="M12 2 4 5v6q0 6 8 11 8-5 8-11V5Z M9 11l2 2 4-4"/>,
  bulb: <path d="M9 18h6M10 21h4M8 14a6 6 0 1 1 8 0l-1 2H9Z"/>,
  lock: <><rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></>,
  book: <path d="M12 6q-5-3-10-2v15q5-1 10 2 5-3 10-2V4q-5-1-10 2v15"/>,
  steps: <path d="M3 5h1m-1 7h1m-1 7h1M9 5h12M9 12h12M9 19h12"/>,
  arrow: <path d="M4 12h15m-6-6 6 6-6 6"/>,
  check: <path d="m4 12 5 5L20 6"/>,
  down: <path d="m6 9 6 6 6-6"/>,
  copy: <><rect x="8" y="8" width="12" height="13" rx="2"/><path d="M16 5V3H3v12h2"/></>,
  refresh: <path d="M4 4v6h6M4 10a8 8 0 1 1 2 8"/>
};

export function Icon({ name }: { name: keyof typeof shapes }) {
  return <svg className="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"
    strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.8" aria-hidden="true">{shapes[name]}</svg>;
}

export function ApproachBadge({ number, label }: { number?: number; label: string }) {
  return number ? <span className="hint-approach-badge" aria-label={label + " for Approach " + number}>
    <Icon name="branch"/>Approach {number}</span> : null;
}

export const languageNames = { python: "Python", java: "Java", javascript: "JavaScript", cpp: "C++" };

export function LanguageSelect({ starter, value, onChange }: {
  starter?: boolean; value: SolutionLanguage; onChange: (next: SolutionLanguage) => void;
}) {
  return <label className="language-row">{starter ? "Starter language" : "Language"}
    <span className="language-select-control">
      <select className="language-select" value={value} onChange={e => onChange(e.target.value as SolutionLanguage)}>
        {Object.entries(languageNames).map(([key, label]) => <option key={key} value={key}>{label}</option>)}
      </select>
      <Icon name="down" />
    </span>
  </label>;
}

export function CodeBlock({ label, code }: { label: string; code: string }) {
  const [message, setMessage] = useState("");
  useEffect(() => {
    if (!message) return;
    const timer = setTimeout(() => setMessage(""), 3000);
    return () => clearTimeout(timer);
  }, [message]);
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(code);
      setMessage("Copied");
    } catch {
      setMessage("Select the code to copy it manually.");
    }
  };
  return <div className="code-frame">
    <div className="row"><strong className="code-language">{label}</strong><button className="text-action" type="button" onClick={copy}>
      <Icon name="copy"/>Copy</button></div>
    <span role="status">{message}</span>
    <pre className="code-block" tabIndex={0} aria-label={label}><code>{code}</code></pre>
  </div>;
}

export function ReplaceAction({ label, impact, disabled, onConfirm }: {
  label: string; impact: string; disabled: boolean; onConfirm: () => void;
}) {
  const [open, setOpen] = useState(false);
  const trigger = useRef<HTMLButtonElement>(null);
  return <div className="replace">
    <button ref={trigger} className="quiet" type="button" disabled={disabled}
      aria-expanded={open} onClick={() => setOpen(!open)}><Icon name="refresh"/>{label}</button>
    {open && <div className="confirm" role="group" aria-label="Confirm replacement">
      <p>{impact}</p>
      <div className="actions">
        <button type="button" className="secondary-action" onClick={() => {
          setOpen(false);
          trigger.current?.focus();
        }}>Cancel</button>
        <button type="button" className="primary-action" disabled={disabled} onClick={() => {
          setOpen(false);
          onConfirm();
        }}>Confirm replacement</button>
      </div>
    </div>}
  </div>;
}

export function openProblem(slug?: string) {
  const url = "https://leetcode.com/" + (slug ? "problems/" + encodeURIComponent(slug) + "/" : "problemset/");
  if (typeof chrome !== "undefined" && chrome.tabs?.create) chrome.tabs.create({ url });
  else window.open(url, "_blank", "noopener,noreferrer");
}
