import { mathText } from "../mathText";
import { Icon } from "./Controls";
import { useId } from "react";
import type { RecognitionSignalsData } from "../api/problemAnalysis";

type RecognitionSignalsProps = {
  signals: RecognitionSignalsData;
  slug: string;
  isRevealed: boolean;
  onToggle: () => void;
};

export function RecognitionSignals({ signals, slug, isRevealed, onToggle }: RecognitionSignalsProps) {
  const id = useId();

  return (
    <section className="recognition-section" aria-labelledby={`${id}-title`}>
      <button className="disclosure" type="button" aria-expanded={isRevealed}
        aria-controls={id + "-content"} onClick={onToggle}
        aria-label={isRevealed ? "Hide recognition signals" : "Reveal recognition signals"}>
        <span id={id + "-title"}><Icon name="bulb"/>Recognition Signals</span><Icon name="down"/>
      </button>
      <div id={`${id}-content`} hidden={!isRevealed}>
        {isRevealed && (
          <div className="recognition-content reveal-motion">
            {signals.quote && (
              <blockquote className="recognition-quote" cite={`https://leetcode.com/problems/${encodeURIComponent(slug)}/`}>
                <p>“{signals.quote}”</p>
              </blockquote>
            )}
            <ul className="recognition-list">
              {signals.bullets.map((bullet, index) => <li key={index}>{mathText(bullet)}</li>)}
            </ul>
          </div>
        )}
      </div>
    </section>
  );
}
