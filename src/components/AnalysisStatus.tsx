import { openProblem } from "./Controls";
import type { ReactNode } from "react";
import { unavailableProblemMessage } from "../api/problemAnalysis";
import type { ProblemAnalysisState } from "../useProblemAnalysis";

type AnalysisStatusProps = {
  analysisState: ProblemAnalysisState;
  children: ReactNode;
  onRetry: () => void;
};

export function AnalysisStatus({
  analysisState,
  children,
  onRetry
}: AnalysisStatusProps) {
  if (analysisState.status === "loading") {
    return <p className="analysis-message">Loading pattern analysis...</p>;
  }

  if (analysisState.status === "not_found") {
    return <div role="status">
      <h2>No Coach guide yet</h2>
      <p>{unavailableProblemMessage}</p>
      <div className="soft"><strong>Try this on your own</strong>
        <p>Describe the smallest valid input. What would the answer be? Change one value and try again.</p>
      </div>
      <button className="text-action" onClick={() => openProblem("two-sum")}>Try Two Sum in a new tab</button>
    </div>;
  }

  if (analysisState.status === "error") {
    return (
      <>
        <p className="analysis-message">
          Unable to load this guide. Check your connection and try again.
        </p>
        <button className="secondary-action" type="button" onClick={onRetry}>
          Retry
        </button>
      </>
    );
  }

  if (analysisState.status !== "success") {
    return null;
  }

  if (analysisState.analysis.approaches.length === 0) {
    return (
      <p className="analysis-message">
        This problem does not have any approaches in the LeetCoach dataset
        yet.
      </p>
    );
  }

  return <>{children}</>;
}
