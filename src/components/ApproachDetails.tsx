import { mathText } from "../mathText";
import type { ProblemApproach } from "../api/problemAnalysis";

export function ApproachDetails({ approach }: { approach: ProblemApproach }) {
  const normalize = (s: string) => s.trim().replace(/\s+/g, " ").toLowerCase();
  return <section className="selected-approach reveal-motion" aria-label={approach.name}>
    <h3 className="approach-title">{approach.name}</h3>
    {normalize(approach.name) !== normalize(approach.pattern) &&
      <span className="pattern">Pattern · {approach.pattern}</span>}
    <p>{mathText(approach.summary)}</p>
  </section>;
}
