import type { ProblemApproach } from "../api/problemAnalysis";
import { Icon } from "./Controls";

type Props = {
  approaches: ProblemApproach[];
  selectedApproachId: string | null;
  onSelectApproach: (approachId: string) => void;
  currentNumber?: number;
};

export function ApproachSelector({ approaches, selectedApproachId, onSelectApproach, currentNumber }: Props) {
  const single = approaches.length === 1;
  return <div className="approach-selector" id="strategies" tabIndex={-1}>
    <div className="row">
      <h2>{single ? "Strategy" : "Strategies"}</h2>
      {selectedApproachId && <button className="text-action" aria-label="Close selected approach"
        onClick={() => {
          onSelectApproach(selectedApproachId);
          document.getElementById("strategies")?.focus();
        }}>Close</button>}
    </div>
    {!selectedApproachId && <p>{single
      ? "Reveal the pattern and main idea, then choose which steps to see."
      : "Choose a path to reveal its name and main idea."}
      {currentNumber && !single && " Hints currently use Approach " + currentNumber + "."}</p>}
    {!(single && selectedApproachId) && <div className="approach-button-group">
      {approaches.map((approach, index) => {
        const active = selectedApproachId === approach.id;
        return <button key={approach.id} aria-pressed={active} className="approach-button"
          onClick={() => {
            onSelectApproach(approach.id);
            if (single) document.getElementById("strategies")?.focus();
          }}>
          {active && <Icon name="check"/>}{single ? "Reveal strategy" : "Approach " + (index + 1)}
        </button>;
      })}
    </div>}
    {!single && <p className="small">Switching hides open guidance. Saved work stays available.</p>}
  </div>;
}
