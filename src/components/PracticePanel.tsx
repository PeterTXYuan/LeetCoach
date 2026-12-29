import { useRelatedProblems } from "../hooks/useRelatedProblems";
import { RelatedProblemCard } from "./RelatedProblemCard";
import { LoadingMessage } from "./AnalysisStatus";

const groups = [
  { key: "easier", label: "Easier" },
  { key: "similar", label: "Similar" },
  { key: "harder", label: "Harder" }
] as const;

export function PracticePanel({ slug, isActive, onReturn }: {
  slug: string; isActive: boolean; onReturn?: () => void;
}) {
  const { state, retry } = useRelatedProblems(slug, isActive);
  const count = state.status === "success" ? groups.reduce((n, g) => n + state.response[g.key].length, 0) : 0;
  return <section className="card practice" aria-labelledby="related-problems-title">
    <h2 id="related-problems-title">Related problems</h2>
    {(state.status === "idle" || state.status === "loading") && <LoadingMessage>Loading related problems...</LoadingMessage>}
    {state.status === "not_found" && <p>Related problems are not available for this problem yet.</p>}
    {state.status === "error" && <div role="alert">
      <p>Unable to load related problems. Please try again.</p>
      <button className="secondary-action" onClick={retry}>Retry related problems</button>
    </div>}
    {state.status === "success" && (count === 0 ? <>
      <p>No related problems yet. Try a second pass from memory. Which clue helped you choose a strategy?</p>
      <button className="primary-action" onClick={onReturn}>Return to Coach</button>
    </> : <>
      {groups.map(({ key, label }) => state.response[key].length > 0 &&
        <section className="related-group" key={key} aria-labelledby={"related-" + key}>
          <h3 id={"related-" + key}>{label}</h3>
          {state.response[key].map(problem => <RelatedProblemCard key={problem.slug} problem={problem} single={count === 1}/>)}
        </section>)}
      <p className="small">Opens in a new tab. Your current problem stays open.</p>
    </>)}
  </section>;
}
