import { mathText } from "../mathText";
import { ApproachBadge, CodeBlock, Icon, LanguageSelect, languageNames, ReplaceAction } from "./Controls";
import type { SolutionLanguage } from "../api/approachSolution";
import type { GuidanceWarning } from "../api/guidanceBundle";
import type { ApproachSolutionState } from "../hooks/useApproachSolution";

type GenerateAnswerProps = {
  solutionState: ApproachSolutionState;
  approachNumber?: number;
  coolingDown?: boolean;
  retryReady?: boolean;
  language: SolutionLanguage;
  blocked?: boolean;
  transitioning?: boolean;
  persisted?: boolean;
  cached?: boolean;
  storedLanguages?: string[];
  onGenerate: () => void;
  onRetry: () => void;
  onRegenerate: () => void;
  regenerationStatus: { status: "idle" | "loading" | "error"; message?: string } | null;
  onLanguageChange: (language: SolutionLanguage) => void;
  onHide: () => void;
  verification?: { status: "PASS" | "NOT_RUN"; summary: string };
  warnings?: GuidanceWarning[];
};

export function GenerateAnswer({
  solutionState, approachNumber, language, onLanguageChange, onGenerate, onRetry, onRegenerate,
  regenerationStatus, onHide, verification, warnings, coolingDown, retryReady, blocked, transitioning, persisted, cached, storedLanguages
}: GenerateAnswerProps) {
  const busy = solutionState.status === "loading" || regenerationStatus?.status === "loading";
  const label = languageNames[language];
  const visibleWarnings = warnings?.filter(w => w.scope === "solution" || w.scope === "bundle") ?? [];
  const answer = solutionState.status === "success" ? solutionState.response : null;
  if (blocked && !storedLanguages?.length) return null;
  return <section className="card generate-answer" aria-labelledby="generate-answer-title">
    <div className="row">
      <div className="line">
        <h2 id="generate-answer-title">Full answer</h2>
        <ApproachBadge number={approachNumber} label="Full answer"/>
      </div>
      {answer && <button className="text-action" onClick={onHide}>Hide answer</button>}
    </div>
    <LanguageSelect value={language} onChange={onLanguageChange}/>
    {!answer && !busy && (cached || !blocked) && <>
      <p className="small">{cached ? "This reveals the entire " + label + " solution without a new request." :
        "This reveals the entire solution. AI also creates the three matching starter levels."}</p>
      {(cached || solutionState.status === "idle") &&
        <button className="secondary-action full" disabled={(coolingDown || transitioning) && !cached}
          onClick={onGenerate}><Icon name="lock"/>{cached ? persisted ? "Reveal saved answer" : "Reveal answer" :
            "Generate and reveal answer"} in {label}</button>}
    </>}
    {blocked && !cached && <p>Available languages here: {storedLanguages?.join(", ")}.</p>}
    {coolingDown && solutionState.status !== "error" && !regenerationStatus &&
      <p>Starter Code and answers share a cooldown. Please wait to generate again.</p>}
    {busy && <p role="status">{answer ? "Generating a new answer..." : "Generating answer..."}</p>}
    {solutionState.status === "not_found" && <p role="alert">A full answer is unavailable for this approach and language.</p>}
    {solutionState.status === "unsupported_language" && <p role="alert">This language is not supported by the LeetCoach backend.</p>}
    {solutionState.status === "error" && !blocked && <div>
      {retryReady ? <p className="retry-ready" role="status">You can try again now.</p>
        : <p role="alert">{solutionState.message}</p>}
      {!cached && <button className="secondary-action" onClick={onRetry} disabled={coolingDown || transitioning}>Retry</button>}
    </div>}
    {answer && <article className="generated-answer reveal-motion" aria-label="Generated answer">
      <div className="nudge" role="note">
        <strong>{answer.isAiGenerated ? "AI-generated" : "Offline example"} · {verification?.status === "PASS" ?
          "Representative checks passed" : "Not tested"}</strong>
        <p>{answer.warning}</p>
        {verification && <p className="small">{verification.summary}</p>}
      </div>
      {!!visibleWarnings.length && <div className="nudge" role="note" aria-label="Full answer warnings">
        <strong>Review this generated answer before using it.</strong>
        <ul>{visibleWarnings.map(w => <li key={w.scope + w.code}>{mathText(w.message)}</li>)}</ul>
      </div>}
      <CodeBlock label={label} code={answer.code} key={answer.code}/>
      <dl className="solution-details">
        <dt>Explanation</dt><dd>{mathText(answer.explanation)}</dd>
        <dt>Time Complexity</dt><dd>{mathText(answer.timeComplexity)}</dd>
        <dt>Space Complexity</dt><dd>{mathText(answer.spaceComplexity)}</dd>
      </dl>
      {!blocked && <ReplaceAction key={"replace:" + answer.code} label="Regenerate answer" disabled={busy || !!coolingDown || !!transitioning}
        impact={"Replace the " + label + " answer and all three matching starter levels together?"} onConfirm={onRegenerate}/>}
      {regenerationStatus?.status === "error" && (retryReady
        ? <p className="retry-ready" role="status">You can regenerate this answer again.</p>
        : <p role="alert">{regenerationStatus.message}</p>)}
    </article>}
  </section>;
}
