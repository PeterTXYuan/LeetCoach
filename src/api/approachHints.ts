import { backendBaseUrl, betaBuild } from "./origin";
import { requestAiJson } from "./aiRequest";

export type ApproachHintsResponse = {
  isAiGenerated?: boolean;
  slug: string;
  approachId: string;
  hints: string[];
};

export async function fetchPrimaryApproachHints(
  slug: string,
  signal?: AbortSignal
) {
  return fetchApproachHintsResponse(
    `${backendBaseUrl}/api/problems/${encodeURIComponent(slug)}/hints`,
    signal
  );
}

export async function fetchSpecificApproachHints(
  slug: string,
  approachId: string,
  signal?: AbortSignal
) {
  return fetchApproachHintsResponse(
    `${backendBaseUrl}/api/problems/${encodeURIComponent(
      slug
    )}/approaches/${encodeURIComponent(approachId)}/hints`,
    signal
  );
}

async function fetchApproachHintsResponse(
  url: string,
  signal?: AbortSignal
): Promise<ApproachHintsResponse | null> {
  const response = await requestAiJson(url, { signal }, 25000);
  return response === null ? null : normalizeApproachHintsResponse(response);
}

function normalizeApproachHintsResponse(rawResponse: unknown) {
  if (
    !isRecord(rawResponse) ||
    typeof rawResponse.slug !== "string" ||
    typeof rawResponse.approachId !== "string" ||
    typeof rawResponse.isAiGenerated !== "boolean" || (betaBuild && !rawResponse.isAiGenerated) ||
    !Array.isArray(rawResponse.hints) || rawResponse.hints.length !== 3 ||
    !rawResponse.hints.every((hint) => typeof hint === "string" && hint.trim() && hint.length <= 120)
  ) {
    throw new Error("Invalid approach hints response.");
  }

  return {
    slug: rawResponse.slug,
    approachId: rawResponse.approachId,
    hints: rawResponse.hints as string[],
    isAiGenerated: rawResponse.isAiGenerated
  };
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}
