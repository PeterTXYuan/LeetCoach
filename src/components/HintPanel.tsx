import { mathText } from "../mathText";
import { useRef } from "react";
import { ApproachBadge, Icon, ReplaceAction } from "./Controls";
import type { ApproachHintsState } from "../hooks/useApproachHints";

type HintPanelProps = {
  blocked?: boolean;
  transitioning?: boolean;
  persisted?: boolean;
  approachNumber?: number;
  hintState: ApproachHintsState;
  failureMessage?: string;
  retryReady?: boolean;
  coolingDown?: boolean;
  onRequestFirstHint: () => void;
  onResetHints: () => void;
  onRetryHints: () => void;
  onRegenerateHints: () => void;
  regenerationStatus: "idle" | "loading" | "not_found" | "error";
  onShowNextHint: () => void;
  visibleHintCount: number;
};

export function HintPanel({
  approachNumber, blocked, transitioning, persisted,
  hintState,
  failureMessage,
  retryReady,
  coolingDown,
  onRequestFirstHint,
  onResetHints,
  onRetryHints,
  onRegenerateHints,
  regenerationStatus,
  onShowNextHint,
  visibleHintCount
}: HintPanelProps) {
  const focus = useRef<HTMLHeadingElement>(null);
  const saved = hintState.status === "success" ? hintState.response : null;
  const visible = saved?.hints.slice(0, visibleHintCount) ?? [];
  const more = saved && visible.length < saved.hints.length;
  const busy = regenerationStatus === "loading";
  const retry = hintState.status === "not_found" || hintState.status === "error";
  if (blocked && !saved) return null;
  return <section className="hint-panel card" aria-labelledby="hint-panel-title">
    <div className="row">
      <div className="line"><h2 id="hint-panel-title" ref={focus} tabIndex={-1}>Hints</h2>
        <ApproachBadge number={approachNumber} label="Hints"/></div>
      {visible.length > 0 && <button className="text-action" onClick={() => {
        onResetHints(); focus.current?.focus();
      }}>Hide hints</button>}
    </div>
    {hintState.status === "loading" ? <p role="status">Loading hints…</p> :
      retry ? <>
        {retryReady ? <p className="retry-ready" role="status">You can try again now.</p>
          : <p role="alert">{failureMessage ?? "Hints are not available for this approach yet."}</p>}
        <button className="secondary-action" disabled={coolingDown || transitioning} onClick={onRetryHints}>Retry loading hints</button>
      </> : !visible.length ? <>
        <p>Start with one small question. The next clue stays hidden.</p>
        <button className="primary-action" disabled={transitioning && !saved} onClick={() => {
          onRequestFirstHint(); focus.current?.focus();
        }}>{saved ? persisted ? "Show saved hint" : "Show first hint" : "Get first hint"} <Icon name="arrow"/></button>
        <p className="small">AI hints can be mistaken.</p>
      </> : null}
    <ol className="hint-list" aria-live="polite" aria-relevant="additions">
      {visible.map((hint, i) => <li className="nudge reveal-motion" key={i + hint}>
        <strong>Hint {i + 1} of {saved?.hints.length}</strong><div>{mathText(hint)}</div>
      </li>)}
    </ol>
    {!!visible.length && saved && <>
      <p className="small">{saved.isAiGenerated === false ? "Offline example hints." : saved.isAiGenerated
        ? "AI hints can be mistaken." : "Saved hints from an earlier version. Source unknown."}</p>
      <p className="reflection">{more ? "What can you try with this clue?" : "All hints revealed. What will you try next?"}</p>
      <div className="actions">
        {more && <button className="primary-action" disabled={busy} onClick={() => {
          onShowNextHint();
          if (visible.length + 1 === saved.hints.length) focus.current?.focus();
        }}>Show hint {visible.length + 1} <Icon name="arrow"/></button>}
        {!blocked && <ReplaceAction label="New hint set" onConfirm={onRegenerateHints}
          impact="Replace all three hints for this approach and start again at hint 1?" disabled={busy || !!coolingDown || !!transitioning}/>}
      </div>
      {busy && <p role="status">Generating new hints…</p>}
      {regenerationStatus === "error" && (retryReady
        ? <p className="retry-ready" role="status">You can request new hints again.</p>
        : <p role="alert">Could not regenerate hints. {failureMessage} Your previous hints are still available.</p>)}
    </>}
  </section>;
}
