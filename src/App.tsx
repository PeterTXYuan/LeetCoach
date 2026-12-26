import { backendBaseUrl } from "./api/origin";
import { allowed, choiceKey, chooseSharing, clientKey, localOperation, readChoice, themeKey } from "./privacy";
import { PrivacyPanel, type PrivacyAction } from "./components/PrivacyPanel";
import { readLocal, writeLocal, removeLocalKey } from "./localData";
import { useEffect, useMemo, useRef, useState } from "react";
import { AnalysisStatus } from "./components/AnalysisStatus";
import { ApproachDetails } from "./components/ApproachDetails";
import { ApproachSelector } from "./components/ApproachSelector";
import { GenerateAnswer } from "./components/GenerateAnswer";
import { HintPanel } from "./components/HintPanel";
import { ProblemHeader } from "./components/ProblemHeader";
import { PracticePanel } from "./components/PracticePanel";
import { RecognitionSignals } from "./components/RecognitionSignals";
import { SectionNav, type SectionId, type SectionOption } from "./components/SectionNav";
import { StarterCode } from "./components/StarterCode";
import { ThinkingProcess } from "./components/ThinkingProcess";
import { useApproachHints } from "./hooks/useApproachHints";
import { useRetryCooldown } from "./hooks/useRetryCooldown";
import { useGuidanceBundle } from "./hooks/useGuidanceBundle";
import { useCoachWorkspaces } from "./hooks/useCoachWorkspaces";
import { collapseWorkspaceDisclosure, emptySolution, emptyStarter, workspaceStorageKey } from "./coachWorkspaceStorage";
import { useActiveProblem, type ActiveProblemState } from "./useActiveProblem";
import { useProblemAnalysis, type ProblemAnalysisState } from "./useProblemAnalysis";

const leetCodeProblemsUrl = "https://leetcode.com/problemset/";


const globalSections: SectionOption[] = [
  { id: "progress", label: "Progress" },
  { id: "about", label: "About" }
];
const problemSections: SectionOption[] = [
  { id: "coach", label: "Coach" },
  { id: "practice", label: "Practice" },
  ...globalSections
];

type Theme = "light" | "dark";
type DetectedProblem = Extract<ActiveProblemState, { status: "detected" }>;

function getInitialTheme(): Theme {
  let savedTheme: string | null = null;
  try { savedTheme = localStorage.getItem(themeKey); } catch { /* Use system theme. */ }

  if (savedTheme === "light" || savedTheme === "dark") {
    return savedTheme;
  }

  return window.matchMedia?.("(prefers-color-scheme: dark)").matches
    ? "dark"
    : "light";
}

function openLeetCode() {
  if (typeof chrome !== "undefined" && chrome.tabs?.create) {
    chrome.tabs.create({ url: leetCodeProblemsUrl });
    return;
  }

  window.open(leetCodeProblemsUrl, "_blank", "noopener,noreferrer");
}

export default function App() {
  const [theme, setTheme] = useState<Theme>(getInitialTheme);
  const [choice, setChoice] = useState(readChoice);
  const [checked, setChecked] = useState(false);
  const [showPrivacy, setShowPrivacy] = useState(false);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  const [problem, setProblem] = useState<string>();
  const active = allowed(choice) && checked && !busy;
  const decision = useRef(0);
  const origins = ["https://leetcode.com/*", backendBaseUrl + "/*"];

  const changeTheme = (next: Theme) => {
    setTheme(next);
    try { localStorage.setItem(themeKey, next); }
    catch { setMessage("Could not save this theme."); }
  };

  const decide = async (action: PrivacyAction) => {
    const attempt = ++decision.current;
    setBusy(true);
    setMessage("");
    setShowPrivacy(false);
    try {
      if (action === "allow") {
        if (typeof chrome !== "undefined" && chrome.permissions?.contains &&
            !(await chrome.permissions.contains({ origins }))) {
          setMessage("Restore LeetCoach site access in Chrome, then try again.");
          return;
        }
        if (decision.current === attempt) setChoice(chooseSharing(true));
        return;
      }

      // Invalidate the old grant synchronously, before waiting for queued disk writes.
      setChoice("");
      setProblem(undefined);
      const pending = "clearing|" + crypto.randomUUID();
      if (action === "forget") {
        if (!problem || readChoice() !== choice) throw new Error();
        localStorage.setItem(choiceKey, pending);
      } else if (action === "erase") {
        localStorage.removeItem(choiceKey);
        localStorage.removeItem(themeKey);
        setTheme(getInitialTheme());
      } else {
        localStorage.removeItem(choiceKey);
        chooseSharing(false);
        setChoice("declined");
      }
      await localOperation(async () => {
        const storage = typeof chrome !== "undefined" ? chrome.storage?.local : undefined;
        if (action === "forget" && problem) {
          if (!storage) throw new Error();
          const saved = (await readLocal(storage, workspaceStorageKey)).value ?? {};
          delete saved[problem];
          await writeLocal(storage, workspaceStorageKey, saved);
        } else if (action === "erase") {
          if (!storage) throw new Error();
          await storage.remove([workspaceStorageKey, clientKey]);
          await removeLocalKey();
        } else if (storage) {
          await storage.remove(clientKey);
        }
      });
      if (action === "forget" && decision.current === attempt && localStorage.getItem(choiceKey) === pending) {
        setChoice(chooseSharing(true));
        setMessage("This problem’s workspace was deleted.");
      } else if (action === "erase") setMessage("Local LeetCoach data deleted.");
    } catch {
      setMessage(action === "allow" ? "Could not save consent. Sharing stays off."
        : "Sharing stopped in this panel. Local changes could not be confirmed. Retry or clear extension data in Chrome.");
    } finally {
      if (decision.current === attempt) setBusy(false);
    }
  };

  useEffect(() => {
    const refresh = () => {
      setChoice(readChoice());
      setShowPrivacy(false);
      setTheme(getInitialTheme());
    };
    const removed = () => { void decide("decline"); };
    window.addEventListener("storage", refreshChoice);
    function refreshChoice(event: StorageEvent) {
      if (!event.key || event.key === choiceKey) refresh();
      else if (event.key === themeKey) setTheme(getInitialTheme());
    }
    const permissions = typeof chrome !== "undefined" ? chrome.permissions : undefined;
    permissions?.onRemoved?.addListener(removed);
    let mounted = true;
    if (allowed(readChoice()) && permissions?.contains) {
      void permissions.contains({ origins }).catch(() => false).then((ok) => {
        if (!mounted) return;
        if (!ok) removed();
        setChecked(true);
      });
    } else setChecked(true);
    return () => {
      mounted = false;
      window.removeEventListener("storage", refreshChoice);
      // The installed Chrome typings only declare addListener on this event.
      (permissions?.onRemoved as chrome.events.Event<typeof removed> | undefined)?.removeListener(removed);
    };
  }, []);

  return (
    <main className="app-shell" data-theme={theme}>
      <header className="top-bar" aria-label="LeetCoach controls">
        <span className="brand-mark">LeetCoach</span>
        {active && <button className="privacy-link" aria-expanded={showPrivacy}
          onClick={() => { setShowPrivacy(!showPrivacy); setMessage(""); }}>
          {showPrivacy ? "Back" : "Privacy"}
        </button>}
        <div className="theme-toggle" aria-label="Theme selector">
          <button
            className={theme === "light" ? "theme-option active" : "theme-option"}
            type="button"
            onClick={() => changeTheme("light")}
          >
            Light
          </button>
          <button
            className={theme === "dark" ? "theme-option active" : "theme-option"}
            type="button"
            onClick={() => changeTheme("dark")}
          >
            Dark
          </button>
        </div>
      </header>

      {message && <p className="storage-warning" role="status">{message}</p>}
      {!checked || busy ? <p role="status">Checking privacy settings...</p> :
        (!active || showPrivacy) && <PrivacyPanel key={problem} active={active}
          declined={choice === "declined"} problem={problem} disabled={busy} onAction={decide} />}
      {active && <div className="coaching-session" hidden={showPrivacy}>
        <CoachingSession key={choice} choice={choice} onProblem={setProblem} />
      </div>}
    </main>
  );
}

function CoachingSession({ choice, onProblem }: { choice: string; onProblem: (slug?: string) => void }) {
  const activeProblem = useActiveProblem();
  useEffect(() => {
    onProblem(activeProblem.status === "detected" ? activeProblem.slug : undefined);
  }, [activeProblem, onProblem]);
  const hasProblem = activeProblem.status === "detected";
  const [lastDetectedProblem, setLastDetectedProblem] = useState<DetectedProblem | null>(null);
  const [awaySection, setAwaySection] = useState<"progress" | "about" | null>(null);
  const { ready: workspaceReady, persistence, workspaceFor, updateWorkspace, updateHints, reconcile } = useCoachWorkspaces(choice);
  const handledNavigationRevision = useRef(0);

  useEffect(() => {
    if (activeProblem.status !== "detected") return;
    setLastDetectedProblem(activeProblem);
    setAwaySection(null);
  }, [activeProblem]);

  useEffect(() => {
    if (!workspaceReady || activeProblem.status === "checking" ||
        !activeProblem.navigationRevision ||
        handledNavigationRevision.current === activeProblem.navigationRevision) return;
    handledNavigationRevision.current = activeProblem.navigationRevision;
    const slugs = new Set<string>();
    if (lastDetectedProblem && lastDetectedProblem.tabId === activeProblem.tabId) {
      slugs.add(lastDetectedProblem.slug);
    }
    if (activeProblem.status === "detected") slugs.add(activeProblem.slug);
    for (const slug of slugs) updateWorkspace(slug, (current) =>
      current.expiresAt ? collapseWorkspaceDisclosure(current) : current);
  }, [activeProblem, lastDetectedProblem, updateWorkspace, workspaceReady]);

  const workspaceProblem = activeProblem.status === "detected"
    ? activeProblem
    : lastDetectedProblem;
  const workspaceSlug = workspaceProblem?.slug;
  const workspace = workspaceFor(workspaceSlug);
  const activeSection: SectionId = hasProblem
    ? workspace?.activeSection ?? "coach"
    : awaySection ?? (workspace?.activeSection === "about" ? "about" : "progress");
  const showSections = activeProblem.status !== "checking" && (!hasProblem || workspaceReady);

  const handleSelectSection = (section: SectionId) => {
    if (workspaceSlug && workspaceReady) {
      updateWorkspace(workspaceSlug, (current) => current.activeSection === section
        ? current
        : { ...current, activeSection: section });
    }
    if (!hasProblem && (section === "progress" || section === "about")) {
      setAwaySection(section);
    }
  };

  const { analysisState: problemAnalysis, retry: retryProblemAnalysis } =
    useProblemAnalysis(workspaceReady ? workspaceSlug : undefined, reconcile);
  const visibleProblemAnalysis: ProblemAnalysisState =
    problemAnalysis.status === "success" && problemAnalysis.analysis.slug !== workspaceSlug
      ? { status: "loading" }
      : problemAnalysis;
  const approaches = visibleProblemAnalysis.status === "success"
    ? visibleProblemAnalysis.analysis.approaches
    : [];
  const storedSelectedApproachId = workspace?.selectedApproachId ?? null;
  const selectedApproachId = approaches.some((approach) => approach.id === storedSelectedApproachId)
    ? storedSelectedApproachId
    : null;
  const isThinkingExpanded = workspace?.isThinkingExpanded ?? false;

  useEffect(() => {
    if (!workspaceReady || !workspaceSlug || visibleProblemAnalysis.status !== "success" ||
        !storedSelectedApproachId || selectedApproachId) return;
    updateWorkspace(workspaceSlug, (current) => current.selectedApproachId === storedSelectedApproachId
      ? { ...current, selectedApproachId: null, isThinkingExpanded: false }
      : current);
  }, [workspaceReady, workspaceSlug, visibleProblemAnalysis.status,
    storedSelectedApproachId, selectedApproachId, updateWorkspace]);

  const primaryApproachId = approaches.find((approach) => approach.isPrimary)?.id ?? null;
  const approachHints = useApproachHints({
    slug: workspaceReady && visibleProblemAnalysis.status === "success" ? workspaceSlug : undefined,
    selectedApproachId,
    primaryApproachId,
    hintsByApproach: workspace?.hintsByApproach,
    updateHints,
    disclosureRevision: workspace?.disclosureRevision ?? 0
  });
  const hintApproachId = approachHints.hintState.status === "success"
    ? approachHints.hintState.response.approachId
    : selectedApproachId ?? primaryApproachId;
  const hintApproachNumber = approaches.findIndex((approach) => approach.id === hintApproachId) + 1;
  const starterApproachId = selectedApproachId ?? primaryApproachId;
  const starterApproachNumber = approaches.findIndex((approach) => approach.id === starterApproachId) + 1;
  const guidance = useGuidanceBundle(workspace ?? undefined, updateWorkspace);
  const solutionSaved = selectedApproachId
    ? workspace?.solutionByApproach[selectedApproachId] ?? emptySolution() : emptySolution();
  const solutionLanguage = solutionSaved.language;
  const answerBundle = guidance.bundleFor(selectedApproachId, solutionLanguage);
  const answerStatus = workspaceSlug
    ? guidance.statusFor(workspaceSlug, selectedApproachId, solutionLanguage, "answer") : { status: "idle" as const };
  const answerCoolingDown = useRetryCooldown(answerStatus.retryAt);
  const answerVisible = Boolean(solutionSaved.visibleByLanguage[solutionLanguage] && answerBundle?.solution);
  const answerResponse = answerBundle?.solution && workspaceSlug && selectedApproachId ? {
    slug: workspaceSlug, approachId: selectedApproachId, language: solutionLanguage,
    isAiGenerated: answerBundle.isAiGenerated,
    warning: answerBundle.kind === "linked"
      ? "AI-generated answers can be wrong. Review and test this solution before submitting it."
      : "Offline curated full answer; it was prepared separately from this starter code.",
    ...answerBundle.solution
  } : null;
  const solutionState = answerVisible && answerResponse
    ? { status: "success" as const, response: answerResponse }
    : answerStatus.status === "loading" ? { status: "loading" as const }
    : answerStatus.status === "not_found" ? { status: "not_found" as const }
    : answerStatus.status === "error" ? { status: "error" as const,
        message: answerStatus.message ?? "Unable to generate guidance. Please retry." }
    : { status: "idle" as const };
  const requestAnswer = (force: boolean) => {
    if (workspaceSlug && selectedApproachId)
      void guidance.request(workspaceSlug, selectedApproachId, solutionLanguage, "answer", force);
  };
  const changeSolutionLanguage = (language: typeof solutionLanguage) => {
    if (!workspaceSlug || !selectedApproachId) return;
    guidance.cancelDisclosure(workspaceSlug, selectedApproachId, solutionLanguage, "answer");
    updateWorkspace(workspaceSlug, (current) => {
      const previous = current.solutionByApproach[selectedApproachId] ?? emptySolution();
      return { ...current, solutionByApproach: { ...current.solutionByApproach,
        [selectedApproachId]: { ...previous, language } } };
    });
  };
  const hideAnswer = () => {
    if (!workspaceSlug || !selectedApproachId) return;
    guidance.cancelDisclosure(workspaceSlug, selectedApproachId, solutionLanguage, "answer");
    updateWorkspace(workspaceSlug, (current) => {
      const previous = current.solutionByApproach[selectedApproachId] ?? emptySolution();
      return { ...current,
        solutionByApproach: { ...current.solutionByApproach,
        [selectedApproachId]: { ...previous,
          visibleByLanguage: { ...previous.visibleByLanguage, [solutionLanguage]: false } } } };
    });
  };

  const selectedApproach = useMemo(() => {
    if (visibleProblemAnalysis.status !== "success" || !selectedApproachId) {
      return null;
    }

    return (
      visibleProblemAnalysis.analysis.approaches.find(
        (approach) => approach.id === selectedApproachId
      ) ?? null
    );
  }, [visibleProblemAnalysis, selectedApproachId]);

  const clearSelectedApproach = () => {
    if (workspaceSlug) updateWorkspace(workspaceSlug, (current) => ({
      ...collapseWorkspaceDisclosure(current), selectedApproachId: null
    }));
  };

  const handleSelectApproach = (approachId: string) => {
    if (approachId === selectedApproachId) {
      clearSelectedApproach();
      return;
    }

    if (workspaceSlug) updateWorkspace(workspaceSlug, (current) => ({
      ...collapseWorkspaceDisclosure(current), selectedApproachId: approachId
    }));
  };

  return (
    <>
      {persistence !== "saved" && <p className="storage-warning" role="status">
        {persistence === "memory"
          ? "Storage unavailable. Changes stay in this panel only."
          : "Storage is limited. Only settings are saved. Guidance stays in this panel."}
      </p>}
      {(activeProblem.status === "checking" || (hasProblem && !workspaceReady))
        ? <p className="analysis-message" role="status">
            {hasProblem ? "Restoring Coach workspace..." : "Checking the active tab..."}
          </p>
        : <SectionNav
            sections={hasProblem ? problemSections : globalSections}
            activeSection={activeSection}
            onSelect={handleSelectSection}
          />}

      {/* Keep the last problem workspace mounted while another browser tab is active. */}
      {workspaceReady && workspaceProblem && (
        <div className="coach-page" role="tabpanel" id="section-panel-coach"
          aria-labelledby="section-tab-coach" hidden={!hasProblem || activeSection !== "coach"} tabIndex={0}>
          <ProblemHeader title={workspaceProblem.title} />
          <section
            className={
              visibleProblemAnalysis.status === "success"
                ? "guide-content"
                : "guide-card"
            }
            aria-label="Problem guidance"
          >
            <AnalysisStatus
              analysisState={visibleProblemAnalysis}
              onRetry={retryProblemAnalysis}
            >
              {visibleProblemAnalysis.status === "success" && (
                <div className="analysis-stack">
                  <HintPanel
                    approachNumber={hintApproachNumber || undefined}
                    hintState={approachHints.hintState}
                    failureMessage={approachHints.failureMessage}
                    coolingDown={approachHints.coolingDown}
                    onRequestFirstHint={approachHints.requestFirstHint}
                    onResetHints={approachHints.resetHints}
                    onRetryHints={approachHints.retryHints}
                    onRegenerateHints={approachHints.regenerateHints}
                    regenerationStatus={approachHints.regenerationStatus}
                    onShowNextHint={approachHints.showNextHint}
                    visibleHintCount={approachHints.visibleHintCount}
                  />
                  {visibleProblemAnalysis.analysis.slug === workspaceSlug && (
                    <StarterCode
                      key={JSON.stringify([workspaceSlug, selectedApproachId, workspace?.disclosureRevision])}
                      slug={visibleProblemAnalysis.analysis.slug}
                      approachId={starterApproachId}
                      approachNumber={starterApproachNumber || undefined}
                      saved={starterApproachId ? workspace?.starterByApproach[starterApproachId] ?? emptyStarter() : undefined}
                      linkedBundles={starterApproachId ? workspace?.guidanceByApproach?.[starterApproachId] : undefined}
                      linkedStatus={(language) => guidance.statusFor(workspaceSlug ?? "", starterApproachId, language, "starter")}
                      onRequestLinked={(language, force) => {
                        if (workspaceSlug && starterApproachId)
                          void guidance.request(workspaceSlug, starterApproachId, language, "starter", force);
                      }}
                      onHideLinked={() => {
                        if (workspaceSlug && starterApproachId) {
                          const language = (workspace?.starterByApproach[starterApproachId] ?? emptyStarter()).language;
                          guidance.cancelDisclosure(workspaceSlug, starterApproachId, language, "starter");
                        }
                      }}
                      onSave={(update) => {
                        if (!workspaceSlug || !starterApproachId) return;
                        updateWorkspace(workspaceSlug, (current) => ({
                          ...current,
                          starterByApproach: {
                            ...current.starterByApproach,
                            [starterApproachId]: update(current.starterByApproach[starterApproachId] ?? emptyStarter())
                          }
                        }));
                      }}
                    />
                  )}
                  <section className="strategy-card" aria-label="Solution strategies">
                    <ApproachSelector
                      approaches={visibleProblemAnalysis.analysis.approaches}
                      onSelectApproach={handleSelectApproach}
                      selectedApproachId={selectedApproachId}
                    />
                    {selectedApproach && (
                      <>
                        <ApproachDetails
                          approach={selectedApproach}
                          onClose={clearSelectedApproach}
                        />
                        {selectedApproach.recognitionSignals && visibleProblemAnalysis.analysis.slug === workspaceSlug && (
                          <RecognitionSignals
                            slug={visibleProblemAnalysis.analysis.slug}
                            signals={selectedApproach.recognitionSignals}
                            isRevealed={Boolean(workspace?.recognitionRevealedByApproach[selectedApproach.id])}
                            onToggle={() => workspaceSlug && updateWorkspace(workspaceSlug, (current) => ({
                              ...current,
                              recognitionRevealedByApproach: {
                                ...current.recognitionRevealedByApproach,
                                [selectedApproach.id]: !current.recognitionRevealedByApproach[selectedApproach.id]
                              }
                            }))}
                          />
                        )}
                        <GenerateAnswer
                          language={solutionLanguage}
                          onLanguageChange={changeSolutionLanguage}
                          onGenerate={() => requestAnswer(false)}
                          onRetry={() => requestAnswer(false)}
                          onRegenerate={() => requestAnswer(true)}
                          regenerationStatus={answerVisible && answerStatus.status === "loading"
                            ? { status: "loading" } : answerVisible && answerStatus.status === "error"
                              ? { status: "error", message: answerStatus.message } : null}
                          onHide={hideAnswer}
                          solutionState={solutionState}
                          coolingDown={answerCoolingDown}
                          verification={answerBundle?.verification}
                          warnings={answerBundle?.warnings}
                        />
                        <ThinkingProcess
                          approach={selectedApproach}
                          isExpanded={isThinkingExpanded}
                          onToggle={() => workspaceSlug && updateWorkspace(workspaceSlug,
                            (current) => ({
                              ...current, isThinkingExpanded: !current.isThinkingExpanded
                            }))}
                        />
                      </>
                    )}
                  </section>
                  </div>
                )}
              </AnalysisStatus>
          </section>
        </div>
      )}

      {workspaceReady && workspaceProblem && (
        <section className="practice-page" role="tabpanel" id="section-panel-practice"
          aria-labelledby="section-tab-practice" hidden={!hasProblem || activeSection !== "practice"} tabIndex={0}>
          <ProblemHeader title={workspaceProblem.title} titleId="practice-problem-title" />
          <PracticePanel slug={workspaceProblem.slug} isActive={hasProblem && activeSection === "practice"} />
        </section>
      )}
      <section className="guide-card section-page" role="tabpanel" id="section-panel-progress"
        aria-labelledby="section-tab-progress" hidden={!showSections || activeSection !== "progress"} tabIndex={0}>
        <h2>Progress</h2>
        <p>Your learning progress will appear here in a future update.</p>
        {!hasProblem && (
          <>
            <p>{activeProblem.status === "checking"
              ? "Checking the active tab..."
              : "Open a LeetCode problem to use Coach and Practice."}</p>
            <button className="secondary-action" type="button" onClick={openLeetCode}>Open LeetCode</button>
          </>
        )}
      </section>
      <section className="guide-card section-page" role="tabpanel" id="section-panel-about"
        aria-labelledby="section-tab-about" hidden={!showSections || activeSection !== "about"} tabIndex={0}>
        <h2>About LeetCoach</h2>
        <p>Learn the pattern before the answer. LeetCoach helps you work through LeetCode problems with guidance you reveal at your own pace.</p>
        <ul>
          <li>Reveal hints one step at a time.</li>
          <li>Build your solution with progressive starter code.</li>
          <li>Explore approaches and their thinking process.</li>
          <li>View a full answer when you are ready.</li>
        </ul>
        <p>LeetCoach covers 1,005 problems. Open Privacy to manage problem sharing and local data.</p>
      </section>
    </>
  );
}
