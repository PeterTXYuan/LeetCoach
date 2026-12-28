import { useCallback, useLayoutEffect, useRef, useState } from "react";
import {
  type ApproachHintsResponse,
  fetchPrimaryApproachHints,
  fetchSpecificApproachHints
} from "../api/approachHints";
import { useRetryCooldown } from "./useRetryCooldown";
import { aiFailure, AiRequestError } from "../api/aiRequest";
import type { Quota } from "./useAiAvailability";
import type { SavedHints } from "../coachWorkspaceStorage";

export type ApproachHintsState =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "success"; response: ApproachHintsResponse }
  | { status: "not_found" }
  | { status: "error" };

type UseApproachHintsOptions = {
  slug?: string;
  selectedApproachId: string | null;
  primaryApproachId: string | null;
  hintsByApproach?: Record<string, SavedHints>;
  disclosureRevision: number;
  onDisabled?: () => void;
  quota: Quota;
  updateHints: (
    slug: string, approachId: string,
    update: (current: SavedHints | undefined) => SavedHints | undefined
  ) => void;
};

type RequestState = { daily?: boolean; message?: string; retryAt?: number; contextKey: string; status: "idle" | "loading" | "not_found" | "error" };

export function useApproachHints({
  slug,
  selectedApproachId,
  primaryApproachId,
  hintsByApproach,
  updateHints,
  disclosureRevision,
  quota,
  onDisabled
}: UseApproachHintsOptions) {
  const approachId = selectedApproachId ?? primaryApproachId;
  const contextKey = JSON.stringify([slug, approachId, disclosureRevision]);
  const currentContextKey = useRef(contextKey);
  currentContextKey.current = contextKey;
  const [requestState, setRequestState] = useState<RequestState>({
    contextKey, status: "idle"
  });
  const [regenerationState, setRegenerationState] = useState<RequestState>({
    contextKey, status: "idle"
  });
  const abortRef = useRef<AbortController | null>(null);
  const saved = approachId ? hintsByApproach?.[approachId] : undefined;

  // Retire the old context before its replacement can receive a click.
  // A passive reset can otherwise cancel the new problem's first hint.
  useLayoutEffect(() => {
    setRequestState({ contextKey, status: "idle" });
    setRegenerationState({ contextKey, status: "idle" });
    return () => abortRef.current?.abort();
  }, [contextKey]);

  const requestHints = useCallback(async (forceFresh: boolean) => {
    if (!slug || !approachId) return;
    if (saved && !forceFresh) {
      updateHints(slug, approachId, (current) => current
        ? { ...current, visibleHintCount: 1 }
        : current);
      return;
    }

    abortRef.current?.abort();
    const controller = new AbortController();
    abortRef.current = controller;
    const setStatus = forceFresh ? setRegenerationState : setRequestState;
    setStatus({ contextKey, status: "loading" });
    try {
      const response = selectedApproachId
        ? await fetchSpecificApproachHints(slug, selectedApproachId, controller.signal)
        : await fetchPrimaryApproachHints(slug, controller.signal);
      if (controller.signal.aborted || currentContextKey.current !== contextKey) return;
      if (!response) {
        setStatus({ contextKey, status: forceFresh ? "error" : "not_found" });
        return;
      }
      if (saved && !response.isAiGenerated && saved.response.isAiGenerated !== false)
        throw new AiRequestError("Offline examples cannot replace your hints.");
      if (response.slug !== slug || response.approachId !== approachId) {
        throw new Error("The hints do not match the requested canonical approach.");
      }
      updateHints(slug, approachId, () => ({ response, visibleHintCount: 1 }));
      setStatus({ contextKey, status: "idle" });
    } catch (error) {
      if (!controller.signal.aborted && currentContextKey.current === contextKey) {
        const failure = aiFailure(error);
        if (failure.disabled) {
          onDisabled?.();
          setStatus({ contextKey, status: "idle" });
        } else {
          if (failure.daily && failure.retryAt) quota.denied(failure.retryAt);
          setStatus({ contextKey, status: "error", message: failure.message,
            retryAt: failure.retryAt, daily: failure.daily });
        }
      }
    }
  }, [slug, approachId, saved, selectedApproachId, contextKey, updateHints, onDisabled, quota]);
  const requestFirstHint = useCallback(() => void requestHints(false), [requestHints]);
  const regenerateHints = useCallback(() => void requestHints(true), [requestHints]);

  const showNextHint = useCallback(() => {
    if (!slug || !approachId) return;
    updateHints(slug, approachId, (current) => current && current.visibleHintCount > 0
      ? { ...current, visibleHintCount: Math.min(
          current.visibleHintCount + 1, current.response.hints.length
        ) }
      : current);
  }, [slug, approachId, updateHints]);

  const resetHints = useCallback(() => {
    if (!slug || !approachId) return;
    abortRef.current?.abort();
    setRegenerationState({ contextKey, status: "idle" });
    updateHints(slug, approachId, (current) => current
      ? { ...current, visibleHintCount: 0 }
      : current);
  }, [slug, approachId, contextKey, updateHints]);

  const hintState: ApproachHintsState = saved
    ? { status: "success", response: saved.response }
    : requestState.contextKey === contextKey
      ? { status: requestState.status }
      : { status: "idle" };

  const latest = saved ? regenerationState : requestState;
  const failure = latest.contextKey === contextKey ? latest : undefined;
  const coolingDown = useRetryCooldown(failure?.daily ? quota.until : failure?.retryAt);
  return {
    hintState,
    retryReady: !!failure?.retryAt && !coolingDown,
    failureMessage: failure?.message,
    coolingDown,
    visibleHintCount: saved?.visibleHintCount ?? 0,
    requestFirstHint,
    retryHints: requestFirstHint,
    regenerateHints,
    regenerationStatus: regenerationState.contextKey === contextKey ? regenerationState.status : "idle",
    showNextHint,
    resetHints
  };
}
