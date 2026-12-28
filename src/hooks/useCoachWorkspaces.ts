import { useCallback, useEffect, useRef, useState } from "react";
import {
  emptyWorkspace, loadWorkspaces, saveWorkspaces, preferencesOnly, workspaceLifetime, workspaceLimit,
  type CoachWorkspace, type CoachWorkspaces, type SavedHints, type Persistence
} from "../coachWorkspaceStorage";

// A model change still invalidates generated content when generation resumes.
// In off mode compare the origin and release/policy contract independently.
function compatible(saved: string | null | undefined, next: string | null, off: boolean) {
  if (!saved || !next) return false;
  const [host, model, contract] = saved.split("|");
  const [nextHost, nextModel, nextContract] = next.split("|");
  return host === nextHost && ((off && !!contract && contract === nextContract) ||
    (!contract && !!nextContract && model === nextModel));
}

// The bounded writer can drop a whole guidance group or save preferences only.
// Track acknowledgments by object identity without retaining another copy of the code.
function savedResponses(current: CoachWorkspaces, snapshot: CoachWorkspaces) {
  const responses = new WeakSet<object>();
  for (const [slug, workspace] of Object.entries(current)) {
    const saved = snapshot[slug];
    if (!saved || !saved.revision || workspace.revision !== saved.revision) continue;
    for (const [id, hints] of Object.entries(workspace.hintsByApproach)) {
      if (JSON.stringify(hints.response.hints) === JSON.stringify(saved.hintsByApproach[id]?.response.hints))
        responses.add(hints.response);
    }
    for (const [id, languages] of Object.entries(workspace.guidanceByApproach ?? {})) {
      for (const bundle of Object.values(languages)) {
        if (bundle && saved.guidanceByApproach?.[id]?.[bundle.language]?.generationId === bundle.generationId)
          responses.add(bundle);
      }
    }
  }
  return responses;
}

export function useCoachWorkspaces(choice: string) {
  const [confirmed, setConfirmed] = useState(() => new WeakSet<object>());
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
      setConfirmed(savedResponses(loaded.workspaces, loaded.workspaces));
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
    void saveWorkspaces(changes, choice, persistence === "preferences", snapshot =>
      setConfirmed(savedResponses(workspaces, snapshot)))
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

  const reconcile = useCallback((slug: string, revision: string | null, off = false) => {
    // Only the latest analyzed slugs need a revision in memory.
    revisions.current.delete(slug);
    revisions.current.set(slug, revision);
    if (revisions.current.size > workspaceLimit)
      revisions.current.delete(revisions.current.keys().next().value!);
    setWorkspaces((current) => {
      const saved = current?.[slug];
      if (!saved || saved.revision === revision) return current;
      if (compatible(saved.revision, revision, off)) {
        return off ? current : { ...current, [slug]: { ...saved, revision } };
      }
      return { ...current, [slug]: { ...preferencesOnly(saved), revision } };
    });
  }, []);

  const updateWorkspace = useCallback((slug: string, update: (current: CoachWorkspace) => CoachWorkspace) => {
    const now = Date.now();
    const release = revisions.current.get(slug);
    setWorkspaces((current) => {
      if (!current) return current;
      const before = current[slug] ?? { ...emptyWorkspace(), revision: release };
      const after = update(before);
      if (after === before) return current;
      const next = { ...current, [slug]: { ...after, updatedAt: now,
        expiresAt: before.expiresAt ?? now + workspaceLifetime,
        revision: before.revision } };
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

  const isSaved = (response?: object) => persistence === "saved" && !!response && confirmed.has(response);
  return { ready: workspaces !== null, persistence, isSaved, workspaceFor, updateWorkspace, updateHints, reconcile };
}
