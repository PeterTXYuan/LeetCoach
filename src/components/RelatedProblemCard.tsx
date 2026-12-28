import { mathText } from "../mathText";
import type { RelatedProblem } from "../api/relatedProblems";
import { Icon, openProblem } from "./Controls";

export function RelatedProblemCard({ problem, single }: { problem: RelatedProblem; single: boolean }) {
  return <article className={single ? "related" : "related soft"} aria-label={problem.title}>
    <h4>{problem.title}</h4>
    <div className="small"><strong className={"difficulty-" + problem.difficulty}>{problem.difficulty}</strong>
      {" · "}{problem.hasGuide === true ? "Coach guide available" : problem.hasGuide === false
        ? "No Coach guide" : "Coach coverage unknown"}</div>
    {problem.reason && <p>{mathText(problem.reason)}</p>}
    <button className={single ? "primary-action" : "secondary-action"} type="button"
      aria-label={"Open on LeetCode: " + problem.title} onClick={() => openProblem(problem.slug)}>
      Open on LeetCode <Icon name="external"/>
    </button>
  </article>;
}
