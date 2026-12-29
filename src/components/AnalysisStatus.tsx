import { openProblem } from "./Controls";
import { useEffect, useState, type ReactNode } from "react";
import { betaBuild } from "../api/origin";
import { unavailableProblemMessage } from "../api/problemAnalysis";
import type { ProblemAnalysisState } from "../useProblemAnalysis";

type AnalysisStatusProps = {
  analysisState: ProblemAnalysisState;
  children: ReactNode;
  onRetry: () => void;
};

export function LoadingMessage({ children }: { children: ReactNode }) {
  const [slow, setSlow] = useState(false);
  useEffect(() => {
    if (!betaBuild) return;
    const timer = setTimeout(() => setSlow(true), 4000);
    return () => clearTimeout(timer);
  }, []);
  return <p className="analysis-message" role="status">
    {slow ? "Starting LeetCoach. The first visit can take about a minute." : children}
  </p>;
}

export function AnalysisStatus({
  analysisState,
  children,
  onRetry
}: AnalysisStatusProps) {
  if (analysisState.status === "loading") {
    return <LoadingMessage>Loading pattern analysis...</LoadingMessage>;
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
