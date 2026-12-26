import { backendBaseUrl, betaBuild } from "./origin";
import { AiRequestError, failedAnswerMessage, requestAiJson } from "./aiRequest";
import type { SolutionLanguage } from "./approachSolution";

export const linkedGuidancePolicyVersion = 9;
export type GuidanceWarning = {
  scope: "level1" | "level2" | "level3" | "solution" | "bundle";
  code: string;
  message: string;
};
export type GuidanceBundle = {
  slug: string; approachId: string; language: SolutionLanguage;
  policyVersion: 9; generationId: string; kind: "linked" | "starterOnlyMock";
  isAiGenerated: boolean; notice: string;
  level1: string; level2: string; level3: string;
  solution: null | { code: string; explanation: string; timeComplexity: string; spaceComplexity: string };
  verification: { status: "PASS" | "NOT_RUN"; summary: string };
  warnings?: GuidanceWarning[];
  usage?: null | { promptTokens: number | null; completionTokens: number | null;
    totalTokens: number | null; latencyMs: number; outputChars: number; finishReason: string | null };
};

const isRecord = (value: unknown): value is Record<string, unknown> =>
  typeof value === "object" && value !== null && !Array.isArray(value);

export function normalizeGuidanceBundle(value: unknown): GuidanceBundle {
  if (isRecord(value) && ((isRecord(value.verification) && value.verification.status === "FAIL") ||
      (Array.isArray(value.warnings) && value.warnings.some((warning) =>
        isRecord(warning) && warning.code === "CORRECTNESS_FIXTURE_FAILED"))))
    throw new AiRequestError(failedAnswerMessage);
  if (!isRecord(value) || value.policyVersion !== linkedGuidancePolicyVersion ||
      typeof value.generationId !== "string" || !value.generationId.trim() || value.generationId.length > 128 ||
      typeof value.slug !== "string" || typeof value.approachId !== "string" ||
      !["python", "java", "javascript", "cpp"].includes(value.language as string) ||
      !["linked", "starterOnlyMock"].includes(value.kind as string) || (betaBuild && value.kind !== "linked") ||
      typeof value.isAiGenerated !== "boolean" || typeof value.notice !== "string" || value.notice.length > 1000 ||
      ![value.level1, value.level2, value.level3].every(
        (code) => typeof code === "string" && Boolean(code.trim()) && code.length <= 20000 && !code.includes("```")) ||
      !isRecord(value.verification) ||
      !["PASS", "NOT_RUN"].includes(value.verification.status as string) ||
      typeof value.verification.summary !== "string" || !value.verification.summary.trim() || value.verification.summary.length > 1000) throw new Error("Invalid linked guidance bundle.");
  if (value.kind === "starterOnlyMock" && (value.isAiGenerated || value.verification.status !== "NOT_RUN"))
    throw new Error("Invalid offline provenance.");
  if (value.kind === "linked" && (!isRecord(value.solution) || !value.isAiGenerated))
    throw new Error("Linked answer is missing.");
  if (value.solution !== null && (!isRecord(value.solution) ||
      !["code", "explanation", "timeComplexity", "spaceComplexity"].every(
        (key) => typeof (value.solution as Record<string, unknown>)[key] === "string" &&
          Boolean(((value.solution as Record<string, unknown>)[key] as string).trim()))))
    throw new Error("Invalid linked answer.");
  let solution: GuidanceBundle["solution"] = null;
  if (isRecord(value.solution)) {
    const { code, explanation, timeComplexity, spaceComplexity } = value.solution as NonNullable<GuidanceBundle["solution"]>;
    if (code.length > 30000 || code.includes("```") || explanation.length > 5000 ||
        timeComplexity.length > 500 || spaceComplexity.length > 500)
      throw new Error("Invalid linked answer.");
    // Extra fields must never override the panel's context or uncertainty notice.
    solution = { code, explanation, timeComplexity, spaceComplexity };
  }
  if (value.warnings !== undefined && (!Array.isArray(value.warnings) ||
      value.warnings.length > 32 || value.warnings.some((warning) =>
        !isRecord(warning) ||
        !["level1", "level2", "level3", "solution", "bundle"].includes(warning.scope as string) ||
        typeof warning.code !== "string" || !warning.code || warning.code.length > 128 ||
        typeof warning.message !== "string" || !warning.message || warning.message.length > 300)))
    throw new Error("Invalid guidance warnings.");
  // Persist only the fields used by Coach, excluding usage and arbitrary provider metadata.
  const { slug, approachId, language, policyVersion, generationId, kind, isAiGenerated, notice,
    level1, level2, level3, verification, warnings } = value;
  return { slug, approachId, language, policyVersion, generationId, kind, isAiGenerated, notice,
    level1, level2, level3, solution, verification: { status: verification.status, summary: verification.summary },
    warnings: (warnings as GuidanceWarning[] | undefined)?.map(({ scope, code, message }) =>
      ({ scope, code, message })) } as GuidanceBundle;
}

export async function fetchGuidanceBundle(slug: string, approachId: string,
  language: SolutionLanguage, signal?: AbortSignal): Promise<GuidanceBundle | null> {
  const response = await requestAiJson(
    `${backendBaseUrl}/api/problems/${encodeURIComponent(slug)}/approaches/${encodeURIComponent(approachId)}/guidance`,
    { method: "POST", cache: "no-store", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ language }), signal }, 35000
  );
  if (response === null) return null;
  const result = normalizeGuidanceBundle(response);
  if (result.slug !== slug || result.approachId !== approachId || result.language !== language)
    throw new Error("Guidance response did not match the requested context.");
  return result;
}
