import { useState } from "react";
import { backendBaseUrl, betaBuild } from "../api/origin";
import { Icon } from "./Controls";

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
  const [review, setReview] = useState(false);
  const [manage, setManage] = useState(false);
  const off = declined && !review;
  return <section className="stack" aria-labelledby="privacy-title">
    <div className="card privacy-card">
      {off ? <>
        <h2 id="privacy-title">Problem sharing is off</h2>
        <p>You can change this anytime. Saved workspaces stay on this device.</p>
        <button className="secondary-action" onClick={() => setReview(true)}>Review sharing</button>
      </> : <>
        {!active && <>
          <h2>Get a nudge when you’re stuck</h2>
          <p>Explore a problem one step at a time. You choose how much to reveal.</p><hr/>
        </>}
        <h2 id="privacy-title">{active ? "Privacy & storage" : "Allow problem sharing?"}</h2>
        <div className="fact"><Icon name="external"/><div><strong>Automatic lookup</strong>
          <p>While this panel is open, we check the active tab and automatically send the LeetCode problem ID,
            such as <b>two-sum</b>, to <b>{new URL(backendBaseUrl).host}</b> for coaching and practice.
            {betaBuild ? " Render hosts the service and can see your IP address and which problem you’re viewing."
              : " The service sees your IP address."}</p></div></div>
        <div className="fact"><Icon name="shield"/><div><strong>Your editor stays private</strong>
          <p>We never read your editor code or send the full URL or tab title. No ads or third-party analytics.</p></div></div>
        <div className="fact"><Icon name="bulb"/><div><strong>AI only when you ask</strong>
          <p>Groq processes catalog details only when AI is enabled and you ask for AI help.
            These include your chosen approach and, for code, your language. Groq may retain them for safety. Starter code includes a
            full answer that stays hidden until you reveal it.</p>
          {betaBuild && <p>When AI is enabled, AI requests and quota checks use a random daily ID.
            Each generation request also has its own ID. Neon stores protected versions of these IDs and
            usage counts for accepted requests to limit abuse and cost. With AI off, we use neither Groq nor Neon.</p>}
        </div></div>
        <div className="fact"><Icon name="lock"/><div><strong>You’re in control</strong>
          <p>Encrypted local workspaces, including hidden answers, expire 30 days after first save.
            Stop sharing or delete data in Privacy.</p></div></div>
        {betaBuild && backendBaseUrl === "https://leetcoach-alpha.onrender.com" &&
          <a className="text-action" href="privacy.html" target="_blank" rel="noopener noreferrer">Read privacy policy</a>}
        {active ? <>
          <hr/><strong>Stop new lookups</strong>
          <p>Cancels pending panel requests and removes the daily ID. Saved workspaces stay on this device.</p>
          <button className="secondary-action" disabled={disabled} onClick={() => onAction("decline")}>Stop sharing</button>
        </> : <div className="privacy-actions">
          <button className="secondary-action" disabled={disabled} onClick={() => onAction("decline")}>Decline</button>
          <button className="primary-action" disabled={disabled} onClick={() => onAction("allow")}>Allow sharing</button>
        </div>}
      </>}
    </div>
    <div className="card privacy-card">
      {!active && <button className="disclosure" aria-expanded={manage} onClick={() => setManage(!manage)}>
        {off ? "Manage local data" : "Privacy & local data"}<Icon name="down"/></button>}
      {(active || manage) && <>
        {active && <h2>Local data</h2>}
        <p>Up to 50 problems and 4 MiB. Expired entries are removed when coaching runs.
          Deleting local data cannot recall requests or erase service records.</p>
        {confirm ? <div className="confirm" role="group" aria-label="Confirm deletion">
          <p>{confirm === "forget" ? "Delete saved choices and guidance for " + problem + "?"
            : "Delete all workspaces, the daily ID, their encryption key, theme and sharing choice? Problem sharing will stop."}</p>
          <div className="actions">
            <button className="secondary-action danger" disabled={disabled} onClick={() => onAction(confirm)}>Confirm deletion</button>
            <button className="secondary-action" onClick={() => setConfirm(null)}>Cancel</button>
          </div>
        </div> : <>
          {active && problem && <><hr/><strong>{problem}</strong><p>Remove just this problem’s saved choices and guidance.</p>
            <button className="secondary-action" disabled={disabled} onClick={() => setConfirm("forget")}>Forget this problem</button></>}
          <hr/><strong>Reset LeetCoach</strong>
          <p>Clear every workspace, settings and sharing choice on this device.</p>
          <button className="secondary-action danger" disabled={disabled} onClick={() => setConfirm("erase")}>Delete all local data</button>
        </>}
      </>}
    </div>
  </section>;
}
