import { useCallback, useEffect, useRef, useState } from "react";
import {
  emptyWorkspace, loadWorkspaces, saveWorkspaces, preferencesOnly, workspaceLifetime, workspaceLimit,
  type CoachWorkspace, type CoachWorkspaces, type SavedHints, type Persistence
} from "../coachWorkspaceStorage";

export function useCoachWorkspaces(choice: string) {
  const [workspaces, setWorkspaces] = useState<CoachWorkspaces | null>(null);
  const [persistence, setPersistence] = useState<Persistence>("saved");
  const previous = useRef<CoachWorkspaces>({});
  const revisions = useRef(new Map<string, string | null>());

  useEffect(() => {
    let mounted = true;
    void loadWorkspaces(choice).then((loaded) => {
      if (!mounted) return;
      previous.current = loaded.workspaces;
      setPersistence(loaded.persistence);
      setWorkspaces(loaded.workspaces);
    }).catch(() => {
      if (mounted) {
        setPersistence("memory");
        setWorkspaces({});
      }
    });
    return () => { mounted = false; };
  }, [choice]);

  useEffect(() => {
    if (!workspaces || previous.current === workspaces) return;
    const changes = Object.fromEntries(Object.entries(workspaces)
      .filter(([slug, w]) => previous.current[slug] !== w));
    previous.current = workspaces;
    if (persistence === "memory") return;
    void saveWorkspaces(changes, choice, persistence === "preferences")
      .then((result) => setPersistence((status) => status === "memory" || result === "saved" ? status : result))
      .catch(() => setPersistence("memory"));
  }, [workspaces, persistence, choice]);

  useEffect(() => {
    if (!workspaces || !Object.keys(workspaces).length) return;
    const next = Math.min(...Object.values(workspaces).map((w) => w.expiresAt!));
    const timer = setTimeout(() => {
      setWorkspaces((current) => Object.fromEntries(Object.entries(current ?? {})
        .filter(([, w]) => w.expiresAt! > Date.now())));
    }, Math.max(0, Math.min(2147483647, next - Date.now())));
    return () => clearTimeout(timer);
  }, [workspaces]);

  const reconcile = useCallback((slug: string, revision: string | null) => {
    // Only the latest analyzed slugs need a revision in memory.
    revisions.current.delete(slug);
    revisions.current.set(slug, revision);
    if (revisions.current.size > workspaceLimit)
      revisions.current.delete(revisions.current.keys().next().value!);
    setWorkspaces((current) => {
      const saved = current?.[slug];
      if (!saved || saved.revision === revision) return current;
      return { ...current, [slug]: { ...preferencesOnly(saved), revision } };
    });
  }, []);

  const updateWorkspace = useCallback((slug: string, update: (current: CoachWorkspace) => CoachWorkspace) => {
    const now = Date.now();
    const revision = revisions.current.get(slug);
    setWorkspaces((current) => {
      if (!current) return current;
      const before = current[slug] ?? { ...emptyWorkspace(), revision };
      const after = update(before);
      if (after === before) return current;
      const next = { ...current, [slug]: { ...after, updatedAt: now,
        expiresAt: before.expiresAt ?? now + workspaceLifetime,
        revision: revision === undefined ? before.revision : revision } };
      if (Object.keys(next).length > workspaceLimit) {
        const oldest = Object.keys(next).filter((key) => key !== slug)
          .sort((a, b) => next[a].updatedAt! - next[b].updatedAt!)[0];
        delete next[oldest];
      }
      return next;
    });
  }, []);

  const updateHints = useCallback((
    slug: string,
    approachId: string,
    update: (current: SavedHints | undefined) => SavedHints | undefined
  ) => {
    updateWorkspace(slug, (workspace) => {
      const before = workspace.hintsByApproach[approachId];
      const after = update(before);
      if (!after || after === before) return workspace;
      return { ...workspace, hintsByApproach: { ...workspace.hintsByApproach, [approachId]: after } };
    });
  }, [updateWorkspace]);

  const workspaceFor = (slug?: string): CoachWorkspace | null =>
    workspaces && slug ? workspaces[slug] ?? { ...emptyWorkspace(), revision: revisions.current.get(slug) } : null;

  return { ready: workspaces !== null, persistence, workspaceFor, updateWorkspace, updateHints, reconcile };
}
