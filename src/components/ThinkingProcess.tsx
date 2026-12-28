import { mathText } from "../mathText";
import type { ProblemApproach } from "../api/problemAnalysis";
import { Icon } from "./Controls";

type Props = { approach: ProblemApproach; count: number; onChange: (count: number) => void };

export function ThinkingProcess({ approach, count, onChange }: Props) {
  const steps = approach.thinkingSteps;
  const total = steps.length;
  if (!total) return null;
  const open = count > 0;
  function reveal(next: number) {
    onChange(next);
    if (next === total) document.getElementById("thinking-toggle")?.focus();
  }
  return <section className="thinking-process" aria-labelledby="thinking-toggle">
    <button className="disclosure" aria-expanded={open} aria-controls="thinking-steps" id="thinking-toggle"
      aria-label={open ? "Hide thinking process" : "Show thinking process"}
      onClick={() => onChange(open ? 0 : 1)}>
      <span><Icon name="steps"/>Thinking process</span>
      {open ? <span className="small">{count} of {total} · Hide</span> : <Icon name="down"/>}
    </button>
    <div id="thinking-steps" hidden={!open}>
      <ol className="thinking-steps" aria-live="polite">
        {steps.slice(0, count).map((step, index) => <li key={index}>{mathText(step)}</li>)}
      </ol>
      <p className="reflection">{count === total ? "Can you explain the idea without looking back?"
        : count % 2 ? "Try this on a small example. What changes?" : "What do you expect the next step to do?"}</p>
      {count < total && <div className="actions">
        <button className="primary-action" onClick={() => reveal(count + 1)}>Next step <Icon name="arrow"/></button>
        {count + 1 < total && <button className="text-action" onClick={() => reveal(total)}>Show remaining steps</button>}
      </div>}
    </div>
  </section>;
}
