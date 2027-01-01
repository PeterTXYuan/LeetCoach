import { mathText } from "../mathText";
import { useRef, useState } from "react";
import { ApproachBadge, CodeBlock, Icon, LanguageSelect, languageNames, ReplaceAction } from "./Controls";
import type { SolutionLanguage } from "../api/approachSolution";
import { starterCodePolicyVersion, starterLevel, type GuidanceLevel } from "../api/starterCode";
import { emptyStarter, starterBatchKey, type SavedStarter } from "../coachWorkspaceStorage";
import { useStarterCode } from "../hooks/useStarterCode";
import type { GuidanceBundle } from "../api/guidanceBundle";
import { useRetryCooldown } from "../hooks/useRetryCooldown";
import type { BundleStatus } from "../hooks/useGuidanceBundle";

const levels: { value: GuidanceLevel; label: string; description: string }[] = [
  { value: 1, label: "Kickstart", description: "Get a useful first setup step and design the main algorithm yourself." },
  { value: 2, label: "Guided", description: "Use the initial flow and decide the key conditions and updates." },
  { value: 3, label: "Strong Scaffold", description: "Most structure is in place, but important decisions and result logic remain yours." }
];

type StarterCodeProps = {
  slug: string;
  approachId: string | null;
  approachNumber?: number;
  blocked?: boolean;
  transitioning?: boolean;
  persisted?: boolean;
  saved?: SavedStarter;
  onSave?: (update: (current: SavedStarter) => SavedStarter) => void;
  linkedBundles?: Partial<Record<SolutionLanguage, GuidanceBundle>>;
  linkedStatus?: (language: SolutionLanguage) => BundleStatus;
  onRequestLinked?: (language: SolutionLanguage, force: boolean) => void;
  onHideLinked?: () => void;
};

export function StarterCode({ slug, approachId, approachNumber, blocked, transitioning, persisted, saved, onSave,
  linkedBundles, linkedStatus, onRequestLinked, onHideLinked }: StarterCodeProps) {
  const button = useRef<HTMLButtonElement>(null);
  const [localSaved, setLocalSaved] = useState<SavedStarter>(emptyStarter);
  const settings = saved ?? localSaved;
  const updateSettings = (update: (current: SavedStarter) => SavedStarter) => {
    if (onSave) onSave(update);
    else setLocalSaved(update);
  };
  const { language, level, isExpanded } = settings;
  const candidate = settings.batches[starterBatchKey(language)];
  const legacyCached = candidate?.policyVersion === starterCodePolicyVersion &&
    candidate.slug === slug && candidate.approachId === approachId ? starterLevel(candidate, level) : undefined;
  const linked = linkedBundles?.[language];
  const cached = onRequestLinked
    ? linked && linked.slug === slug && linked.approachId === approachId
      ? { ...linked, level, levelName: levels[level - 1].label,
          code: linked[`level${level}`], usedFallback: false }
      : undefined
    : legacyCached;
  const levelWarnings = onRequestLinked && cached
    ? linked?.warnings?.filter((warning) => warning.scope === `level${level}` || warning.scope === "bundle") ?? []
    : [];
  // Older Policy 9 bundles inferred an answer leak from a missing TODO label.
  // Keep the saved code and show minimal setup as guidance, not a safety alert.
  const setupNote = levelWarnings.find(w => w.scope === "level1" && w.code === "NO_USEFUL_SETUP");
  const visibleWarnings = levelWarnings.filter(w => w !== setupNote &&
    !(w.scope === "level1" && w.code === "MISSING_MEANINGFUL_TODO"));
  const { state, generate, clear } = useStarterCode({ slug, approachId, language,
    onResult: (response) => {
      if (response.policyVersion !== starterCodePolicyVersion ||
          response.slug !== slug || response.approachId !== approachId) return;
      updateSettings((current) => ({
        ...current, isVisible: true,
        batches: { ...current.batches, [starterBatchKey(response.language)]: response }
      }));
    }
  });
  const linkedState = linkedStatus?.(language);
  const coolingDown = useRetryCooldown(linkedState?.retryAt);
  const currentStatus = onRequestLinked ? linkedState ?? { status: "idle" } : state;
  const hideResult = () => {
    if (!onRequestLinked) clear();
    else onHideLinked?.();
    updateSettings((current) => ({ ...current, isVisible: false }));
  };
  const chooseLanguage = (next: SolutionLanguage) => {
    onHideLinked?.();
    updateSettings((current) => ({ ...current, language: next,
      isVisible: Boolean(onRequestLinked ? linkedBundles?.[next] : current.batches[starterBatchKey(next)]) }));
  };
  const chooseLevel = (next: GuidanceLevel) => {
    updateSettings((current) => ({ ...current, level: next,
      isVisible: Boolean(onRequestLinked ? linkedBundles?.[current.language] : current.batches[starterBatchKey(current.language)]) }));
  };
  const handleGenerate = () => {
    if (cached) {
      updateSettings((current) => ({ ...current, isVisible: true }));
    } else if (onRequestLinked) onRequestLinked(language, false);
    else void generate();
  };

  const label = languageNames[language];
  const busy = currentStatus.status === "loading";
  const visible = settings.isVisible && cached;
  const hasOther = Object.values(linkedBundles ?? {}).some(Boolean);
  if (blocked && !hasOther) return null;
  return <section className="starter-card card" aria-labelledby="starter-code-title">
    <div className="row">
      <h2 id="starter-code-title" aria-label="Starter Code">
        <button className="disclosure" type="button" ref={button} aria-expanded={isExpanded}
          aria-label={isExpanded ? "Close starter code options" : "Get starter code"}
          aria-controls="starter-code-options" onClick={() => {
            if (isExpanded) hideResult();
            updateSettings(current => ({ ...current, isExpanded: !current.isExpanded }));
          }}><span><Icon name="code"/>Starter code</span><Icon name="down"/></button>
      </h2>
      <ApproachBadge number={approachNumber} label="Starter code"/>
      {(visible || busy) && <button className="text-action" type="button" onClick={() => {
        hideResult(); button.current?.focus();
      }}>Hide starter code</button>}
    </div>
    {!isExpanded && <p className="small">{blocked ? "Previously generated levels are available." :
      "Choose a language and how much to reveal."}</p>}
    <div id="starter-code-options" hidden={!isExpanded}>
      <LanguageSelect starter value={language} onChange={chooseLanguage}/>
      <fieldset className="starter-levels" aria-describedby="starter-level-description">
        <legend>Guidance level</legend>
        <div className="starter-level-options">
          {levels.map(option => <button key={option.value} type="button"
            aria-label={"Level " + option.value + " " + option.label} aria-pressed={level === option.value}
            className="starter-level" onClick={() => chooseLevel(option.value)}>
            <strong>Level {option.value}</strong><span>{option.label}</span>
          </button>)}
        </div>
      </fieldset>
      <p className="small" id="starter-level-description">{levels[level - 1].description}</p>
      {!approachId && <p>Choose an approach to generate starter code.</p>}
      {cached ? <p className="small">{persisted ? "Saved on this device." : "Available in this panel."} Switch levels without a new request.</p>
        : blocked ? <p>Available languages here: {Object.keys(linkedBundles ?? {}).map(k => languageNames[k as SolutionLanguage]).join(", ")}.</p>
        : onRequestLinked && <p className="small">Creates all three levels and a hidden answer for {label} when AI is enabled.</p>}
      {!visible && !busy && (!!cached || (!blocked && currentStatus.status !== "error")) &&
        <button className="primary-action" type="button" disabled={!approachId || ((coolingDown || transitioning) && !cached)}
          onClick={handleGenerate}>{cached ? persisted ? "Show saved code" : "Show code" : "Generate Starter Code"}</button>}
      {coolingDown && currentStatus.status !== "error" && <p>Starter Code and answers share a cooldown. Please wait to generate again.</p>}
      {busy && <p role="status">Generating starter code...</p>}
      {currentStatus.status === "not_found" && <p role="alert">Starter code is not available for this problem and approach yet.</p>}
      {currentStatus.status === "invalid_options" && <p role="alert">This language or guidance level is not supported. Choose another option and generate again.</p>}
      {currentStatus.status === "error" && !blocked && <div>
        {linkedState?.retryAt && !coolingDown ? <p className="retry-ready" role="status">You can try again now.</p>
          : <p role="alert">{visible ? "Unable to regenerate starter code. " : ""}{linkedState?.message ??
            (visible ? "Your previous scaffold is still available." : "Unable to load starter code. Please try again.")}</p>}
        {!visible && !cached && <button className="secondary-action" type="button" disabled={coolingDown || transitioning}
          onClick={handleGenerate}>Retry starter code</button>}
      </div>}
      {visible && <article className="starter-result reveal-motion" aria-label="Generated starter code">
        <p className="small">{linked?.kind === "linked" && "AI-generated starter code may contain mistakes. "}{mathText(cached.notice)}</p>
        {setupNote && <p className="small">{mathText(setupNote.message)}</p>}
        {visibleWarnings.length > 0 && <div className="nudge" role="note" aria-label="Starter code warnings">
          <strong>Review this scaffold before running it.</strong>
          <ul>{visibleWarnings.map(w => <li key={w.scope + w.code}>{w.code === "MISSING_MEANINGFUL_TODO"
            ? "The comments may not clearly identify the unfinished step." : mathText(w.message)}</li>)}</ul>
        </div>}
        <CodeBlock label={label + " · Level " + cached.level + " — " + cached.levelName} code={cached.code}
          key={language + level + linked?.generationId}/>
        {!blocked && <ReplaceAction key={linked?.generationId ?? language} label={cached.usedFallback ? "Try AI generation again" : "Regenerate starter code"}
          impact={linked?.kind === "linked" ? "Replace all three " + label + " starter levels and the full answer together?" : "Replace all three starter levels?"}
          disabled={busy || coolingDown || !!transitioning} onConfirm={() => onRequestLinked ? onRequestLinked(language, true) : void generate()}/>}
      </article>}
    </div>
  </section>;
}
