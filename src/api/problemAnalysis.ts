import { serviceFetch } from "../privacy";
import { ensureWarm } from "./serviceWake";
import { backendBaseUrl, betaBuild } from "./origin";
export type ProblemAnalysis = {
  slug: string;
  approaches: ProblemApproach[];
};

export type RecognitionSignalsData = {
  quote?: string;
  bullets: string[];
};

export type ProblemApproach = {
  id: string;
  name: string;
  pattern: string;
  summary: string;
  isPrimary: boolean;
  displayOrder: number;
  thinkingSteps: string[];
  recognitionSignals?: RecognitionSignalsData;
};

export const unavailableProblemMessage =
  "This problem is not available in the LeetCoach dataset yet.";

export function coachingStatus(headers?: Headers) {
  const id = headers?.get("X-LeetCoach-Revision");
  const contract = headers?.get("X-LeetCoach-Contract");
  const mode = headers?.get("X-LeetCoach-AI");
  const revision = id && /^[a-f0-9]{64}$/.test(id)
    ? backendBaseUrl + "|" + id + (contract && /^[a-f0-9]{64}$/.test(contract) ? "|" + contract : "") : null;
  return { revision, ai: mode === "off" || mode === "groq" ? mode : null };
}

export async function fetchProblemAnalysis(
  slug: string,
  signal?: AbortSignal
): Promise<(ProblemAnalysis & ReturnType<typeof coachingStatus>) | null> {
  if (betaBuild) {
    await ensureWarm(signal);
    const deadline = AbortSignal.timeout(15000);
    signal = signal ? AbortSignal.any([signal, deadline]) : deadline;
  }
  const response = await serviceFetch(
    `${backendBaseUrl}/api/problems/${encodeURIComponent(slug)}`,
    { signal }
  );

  if (response.status === 404) {
    return null;
  }

  if (!response.ok) {
    throw new Error(`Problem analysis request failed: ${response.status}`);
  }

  const analysis = normalizeProblemAnalysis(await response.json());
  if (analysis.slug !== slug) throw new Error("Wrong problem");
  return { ...analysis, ...coachingStatus(response.headers) };
}

export function normalizeProblemAnalysis(rawAnalysis: unknown): ProblemAnalysis {
  if (!isRecord(rawAnalysis) || typeof rawAnalysis.slug !== "string") {
    throw new Error("Invalid problem analysis response.");
  }

  if (Array.isArray(rawAnalysis.approaches)) {
    return {
      slug: rawAnalysis.slug,
      approaches: rawAnalysis.approaches.map(normalizeApproach)
    };
  }

  if (
    isRecord(rawAnalysis.pattern) &&
    typeof rawAnalysis.pattern.name === "string" &&
    typeof rawAnalysis.pattern.summary === "string" &&
    Array.isArray(rawAnalysis.thinkingSteps)
  ) {
    return {
      slug: rawAnalysis.slug,
      approaches: [
        {
          id: "legacy-primary",
          name: rawAnalysis.pattern.name,
          pattern: rawAnalysis.pattern.name,
          summary: rawAnalysis.pattern.summary,
          isPrimary: true,
          displayOrder: 1,
          thinkingSteps: rawAnalysis.thinkingSteps.map(String)
        }
      ]
    };
  }

  throw new Error("Invalid problem analysis response.");
}

function normalizeApproach(rawApproach: unknown): ProblemApproach {
  if (
    !isRecord(rawApproach) ||
    typeof rawApproach.id !== "string" ||
    typeof rawApproach.name !== "string" ||
    typeof rawApproach.pattern !== "string" ||
    typeof rawApproach.summary !== "string" ||
    typeof rawApproach.isPrimary !== "boolean" ||
    typeof rawApproach.displayOrder !== "number" ||
    !Array.isArray(rawApproach.thinkingSteps)
  ) {
    throw new Error("Invalid problem approach response.");
  }

  return {
    id: rawApproach.id,
    name: rawApproach.name,
    pattern: rawApproach.pattern,
    summary: rawApproach.summary,
    isPrimary: rawApproach.isPrimary,
    displayOrder: rawApproach.displayOrder,
    thinkingSteps: rawApproach.thinkingSteps.map(String),
    recognitionSignals: normalizeRecognitionSignals(rawApproach.recognitionSignals)
  };
}

function normalizeRecognitionSignals(value: unknown): RecognitionSignalsData | undefined {
  // Older backends may omit this optional metadata. Invalid signals should not
  // prevent the rest of Coach from working.
  if (!isRecord(value) || !Array.isArray(value.bullets) || value.bullets.length === 0 ||
    !value.bullets.every((bullet) => typeof bullet === "string" && bullet.trim())) {
    return undefined;
  }
  return {
    bullets: value.bullets.map((bullet: string) => bullet.trim()),
    ...(typeof value.quote === "string" && value.quote.trim() ? { quote: value.quote.trim() } : {})
  };
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}
