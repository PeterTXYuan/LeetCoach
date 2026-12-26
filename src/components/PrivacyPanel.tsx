import { useState } from "react";
import { backendBaseUrl, betaBuild } from "../api/origin";

export type PrivacyAction = "allow" | "decline" | "forget" | "erase";

type Props = {
  active: boolean;
  declined: boolean;
  problem?: string;
  disabled: boolean;
  onAction: (action: PrivacyAction) => void;
};

export function PrivacyPanel({ active, declined, problem, disabled, onAction }: Props) {
  const [confirm, setConfirm] = useState<"erase" | "forget" | null>(null);
  return (
    <section className="guide-card privacy-card" aria-labelledby="privacy-title">
      <h2 id="privacy-title">{active ? "Privacy & storage" : declined
        ? "Problem sharing is off" : "Connect LeetCoach to this browser?"}</h2>
      <p>With your permission, while this panel is open LeetCoach checks the active tab for a LeetCode
        problem. It automatically sends the problem ID from the URL (like <strong>two-sum</strong>) to
        <strong> {new URL(backendBaseUrl).host}</strong> to load coaching and related practice.</p>
      <p>Your full URL, tab title and editor code stay out of requests. LeetCoach never reads your code.</p>
      <p>When you ask for AI help, the service receives your approach and, for code, language.
        If AI is enabled, Groq processes catalog details to generate guidance and may retain them for safety checks.
        Starter code includes a hidden full answer.</p>
      <p>The service sees your IP address.{betaBuild &&
        " AI requests include a random daily ID. The service uses protected identifiers and usage counts to limit abuse."}</p>
      <p>This device saves encrypted workspaces, including hidden answers. They expire 30 days after first save.
        You can stop sharing or delete data in Privacy. There are no ads or third-party analytics.</p>
      {!active && <div className="privacy-actions">
        <button className="primary-action" disabled={disabled} onClick={() => onAction("allow")}>
          Allow problem sharing
        </button>
        {!declined && <button className="secondary-action" disabled={disabled}
          onClick={() => onAction("decline")}>Decline</button>}
      </div>}
      {active && <>
        <button className="secondary-action" disabled={disabled} onClick={() => onAction("decline")}>
          Stop sharing
        </button>
        <p>Stops new lookups, cancels pending panel requests and removes the daily ID. Saved workspaces stay on this device.</p>
      </>}
      <hr />
      <h2>Local data</h2>
      <p>Up to 50 problems and 4 MiB of workspaces. Expired entries are removed when coaching runs.
        Deleting local data cannot recall requests or erase service records.</p>
      {confirm ? <div role="group" aria-label="Confirm deletion">
        <p>{confirm === "forget" ? "Delete saved choices and guidance for " + problem + "?"
          : "Delete all workspaces, the daily ID, their encryption key, theme and sharing choice? Problem sharing will stop."}</p>
        <div className="privacy-actions">
          <button className="secondary-action danger" disabled={disabled} onClick={() => {
            onAction(confirm);
            setConfirm(null);
          }}>Confirm deletion</button>
          <button className="secondary-action" onClick={() => setConfirm(null)}>Cancel</button>
        </div>
      </div> : <div className="privacy-actions">
        {active && problem && <button className="secondary-action" disabled={disabled}
          onClick={() => setConfirm("forget")}>Forget this problem</button>}
        <button className="secondary-action danger" disabled={disabled}
          onClick={() => setConfirm("erase")}>Delete all local data</button>
      </div>}
    </section>
  );
}
