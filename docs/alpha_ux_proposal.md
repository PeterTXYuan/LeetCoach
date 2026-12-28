# LeetCoach · Alpha experience review

**Owner decision requested** · Design proposal only · Build `73b1336` · All 1,005 problems and the existing name retained

[Open the visual review](alpha_ux/index.html) · [First launch](alpha_ux/01-sharing.png) · [Narrow panel](alpha_ux/02-narrow.png) · [AI off](alpha_ux/03-coaching.png) · [Hints and starter](alpha_ux/04-hints.png) · [Answer reveal](alpha_ux/05-disclosure.png) · [Practice](alpha_ux/06-practice.png)

## The experience worth protecting

**A good visit ends when the learner has an idea to try in the editor.** They might need one question, a little code or a complete walkthrough. Give them a clear next action at each point, let them skip ahead deliberately, and make it easy to leave with the rest still hidden.

The current panel already gets several hard things right. It stays beside the problem, keeps strategy names hidden, gives the user control over each hint and remembers their work. Keep the familiar cards, theme switch, shared problem header, compact navigation, numbered choices where there are alternatives, and the link between starter code and the full answer.

The largest opportunity is **which action gets attention**. On a fresh Two Sum session a learner can ask for two kinds of AI help before seeing either approach. If AI is off, the first request ends in a Retry loop. Once an approach is selected, the conspicuous orange button reveals the answer. The quieter button below it contains the reasoning the learner came for.

### Recommended scope

| Priority | Proposed decision | Benefit and cost |
| --- | --- | --- |
| **Before the first sessions** | Make the AI-off path useful, put reasoning before the answer, and keep valid saved help available. | Everyone has a way forward. Knowing service availability in advance requires a reliable signal. |
| **Before the first sessions** | Group the sharing notice, replace the empty Progress landing page, preserve navigation on return and address light-theme contrast. | A clearer first minute and fewer lost sessions. Consent copy needs a privacy check. |
| **Before the first sessions** | Simplify one-approach and sparse Practice screens. Clarify hidden, saved and regenerated guidance. | High reach with existing content. A few more display states to test. |
| **Test during Alpha** | Reveal one thinking step at a time, offer explicit copy controls, and try a short reflection prompt. | Potentially more independent practice. Experienced learners may prefer fewer clicks. |
| **Defer** | Progress dashboard, streaks, guided tour, chat, catalog search, algorithm filters, personalization and new tracking. | Each competes for space or needs a stronger product and data justification. |

The boards combine these priorities so the owner can judge the direction together. They are static illustrations. Each left column is the current build. Detail views isolate the active card for comparison and do not imply a new route or automatic collapse of everything else.

## 1 · First launch and return visits

![The current sharing screen, a grouped consent proposal and the proposed home screen after consent](alpha_ux/01-sharing.png)

**First impression.** Before I can tell what this extension will do for me, I am asked to connect it to my browser. At a 760 px viewport height, the Allow and Decline controls start at y=678 at 380 px wide. At 320 px they start at y=789 and y=838 respectively. [Narrow capture](alpha_ux/current-consent320.png)

- Start with the benefit and a direct question. “Get a nudge when you’re stuck.” Then “Allow problem sharing?” Show what is automatic, what stays private, where information goes, which actions use AI, and how to stop. Keep explicit **Decline** and **Allow sharing** together with comparable size. No preselection, tab access or lookup before consent.
- Preserve the actual host, problem ID example, IP visibility, daily identifier, usage accounting, Groq processing and possible retention, hidden answer, local expiration and revocation. The board uses a test host and condensed draft copy. Review the full language against the [privacy milestone](prelaunch_privacy_storage_report.md) before implementation. Keep secondary detail and deletion controls accessible before and after consent. Let a short screen scroll instead of shrinking disclosure text.
- After decline, lead with “Sharing is off. You can change this anytime.” Offer **Review sharing** and **Manage local data**. Avoid repeating the full pitch on every visit. In Privacy, separate stopping new lookups, forgetting one problem and deleting all data. Keep confirmation, explain what remains on the service, and show the affected problem title.
- After consent with no problem open, replace [the placeholder landing page](alpha_ux/current-home.png) with **Try Two Sum** and **Browse LeetCode**. Explain the new tab and automatic recognition. If a supported problem is already open, go straight to its workspace. No tour or second onboarding step.

**Navigation.** For supported problems use **Coach · Practice · About**. Keep Privacy and theme controls available globally. Hide Progress during Alpha. The current placeholder suggests tracking without giving learners any useful feedback. Route old saved Progress selections to Coach or the no-problem home without clearing workspaces. In About include coverage, how reveals work, independent practice use, AI limitations and an owner-approved way to report an issue.

**A reproducible return-path problem.** I opened Practice on Two Sum, switched to an unrelated tab, chose About there and returned to Two Sum. I landed on About. [App.tsx](../src/App.tsx) writes the off-problem section to the last problem workspace. Give the away screen its own navigation state. Preserve expanded work across Chrome tabs and extension sections. Keep existing collapse rules for changing an approach, navigating in the same browser tab and reopening the panel. Restore choices and compatible cached content with optional guidance closed after a fresh start.

## 2 · Make the common problem feel intentional

![Current and proposed screens at 320 pixels wide, including the unsupported problem fallback](alpha_ux/02-narrow.png)

The release contains **611 problems with one approach, 393 with two, and one with three**. On Brick Wall, the only option is called Approach 1 in three places. Replace the single selector with **Reveal strategy** and remove redundant badges in this case. Keep the name, pattern and summary hidden until the click.

For two or three choices, retain anonymous numbered options and the green branch badge. Clarify the default with “Hints currently use Approach 2.” Twenty problems have a primary approach after the first option, including Two Sum. Continue resolving by canonical ID. An active hint path and an explicitly opened strategy are different states. Show a check only on the opened choice. Explain that switching hides open guidance and keeps compatible saved work. If two compact buttons cease to fit, stack them.

A [long title at 320 px](alpha_ux/current-long.png) pushed the first approach to y=827. Use a 19–20 px wrapping heading, tighter card padding and no redundant kicker. Retain the complete title. A green dot currently indicates URL recognition even on a [missing guide](alpha_ux/current-unsupported.png). Reserve green for a loaded guide. Distinguish an unsupported problem from a connection failure. Offer a clearly generic exercise and known supported link for the former, Retry for the latter.

## 3 · A complete experience with AI off

![The current AI-disabled response, a proposed working strategy path and a revealed thinking step](alpha_ux/03-coaching.png)

**Treat AI off as a normal operating mode.** In the offline walkthrough a simulated `503 AI_DISABLED` produced a beta message and Retry. Clicking Retry issued the same hint request again. The message points to Recognition Signals and Thinking Process, neither directly visible at that point.

1. If AI is known to be off, lead with a short self-check and strategy selection. “Try a tiny example by hand. What changes after the first step?” Keep this prompt generic and visibly separate from problem-specific hints. Do not spend a request to discover availability before consent.
2. Once the learner chooses, show the main idea. Follow it with **Recognition signals** and **Thinking process**. Give each a plain-language cue such as “What clues point here?” and “Walk through the idea.” Keep both closed until requested.
3. Test revealing one existing step per click, keeping earlier steps readable. Show the true count and offer **Show remaining steps** for experienced learners. Never infer step count from the three-hint limit. A generic “Try this on your example” works across trees, strings and design problems.
4. Keep valid saved hints and code usable under their normal disclosure rules. Label them **Saved** only when persistence is confirmed. Preserve the existing limited-storage warning. Hide unavailable new generation and regeneration actions with one short explanation.

The existing client learns about disabled AI from a failed request. A low-cost first change would handle the first explicit disabled response once for the session, with a manual status recheck. A better first visit would use an availability flag on an existing consented response or a known Alpha configuration. Avoid polling or guessing from timeouts. Only a known disabled state should suppress creation across the panel.

| State | What the learner needs |
| --- | --- |
| AI limit or cooldown | Give the actual local retry time and a direct route to strategies. Keep available saved content. Never retry automatically. |
| Generation pending | Say what is being prepared. Keep unrelated coaching usable. Hide or cancel must prevent a late reveal. |
| Failed regeneration | “Couldn’t replace this version. Your previous one is still here.” Preserve it and its warnings. |
| Service unreachable | Explain that the guide could not load. Offer Retry. Avoid promising offline content unless it is actually available. |
| No saved workspace | Explain “Only available in this panel” before the learner closes it. Do not present an in-memory result as durable. |

## 4 · AI available, one useful reveal at a time

![Current hint controls, proposed hint hierarchy and a Level 2 starter example](alpha_ux/04-hints.png)

Keep the three independent entry points. **Hints** gets the first emphasis. **Starter code** opens options, and **Strategies** reveals the selected path. Keep each optional. A learner who already knows the algorithm should be able to jump to a scaffold.

| Current friction | Proposed interaction |
| --- | --- |
| Show next hint and Regenerate hints have almost equal weight. Reset implies deletion. | Use **Show hint 2** followed by **Show hint 3**. Make **New hint set** a secondary action with a replacement explanation. Rename Reset to **Hide hints**. Use **Show saved hint** when appropriate. |
| At the last hint, “All hints revealed” offers little teaching direction. | Ask “What will you try next?” Offer **Try starter code** and **Explore strategy** without automatically opening either. |
| Get starter code opens configuration. The generation button can also reveal a cached result. | Use a disclosure row. Explain L1 as a starting point, L2 as guided setup and L3 as a strong scaffold with decisions left. Keep the current levels and independent language choices. Differentiate **Generate starter code** and **Show saved code**. |
| The user cannot easily tell which actions affect the linked answer. | Before generation, say “Creates all three levels and a hidden answer for Python.” A saved level change stays local. For a new language wait for an explicit request. Regeneration replaces the matching levels and answer together. |
| After generation the existing Generate control can still compete with Hide and Regenerate. | Use one action per state. Once visible, offer Hide and one secondary Regenerate action. Confirm replacement inline if there is usable work, with the language and effect stated before the click. |

The [320 px starter capture](alpha_ux/current-starter320.png) spans 1,868 CSS px with one short simulated hint and a four-line fixture. Keep level selection close to the code. Use a single code toolbar with language, level and an optional **Copy** button. Copy only the currently visible code after an explicit click. Never read a clipboard or inject into the editor. Keep indentation, contain horizontal scrolling within the code area and show warnings before the code. Long snippets need an easy return to the current section heading.

## 5 · Make the answer a deliberate last step

![The current answer-first emphasis, a hidden saved answer and a deliberately revealed untested example](alpha_ux/05-disclosure.png)

In the [full Two Sum capture](alpha_ux/current-strategy.png), Recognition Signals starts its reveal action at y=1,140. Generate answer is at y=1,409. Show thinking process is at y=1,494. Switching their order is the smallest change with the clearest educational payoff.

Use **Strategy → Recognition signals → Thinking process → Full answer**. Give the final action neutral styling and unambiguous wording, **Generate and reveal answer** or **Reveal saved answer**. Keep the current guard against failed answers, and show AI provenance, test status and any specific warnings prominently. “Not tested” must stay visible when execution is unavailable. A saved answer is not evidence of correctness.

Keep the answer language independently selectable. Offer **Use starter language** when they differ. Only say the answer matches when the language, approach and linked generation agree. Switching languages should never generate content. Test keeping each newly selected answer hidden until explicitly revealed, even if that language was previously visible. This adds one click for language comparison and reduces accidental spoilers. No mandatory hint sequence, artificial timer or guilt message.

## 6 · Practice that fits the catalog

![The three current empty sections, a repeat exercise and a one-match practice card](alpha_ux/06-practice.png)

Only **17** problems populate all three groups like [Two Sum](alpha_ux/current-practice.png). There are **93** with no recommendation, **857** with one, and **55** with two or more. These are catalog counts, not observed usage rates.

- **None** — Show one honest empty state with a “second pass” exercise, **Return to Coach** and an optional problem-list link. Do not invent recommendations or suggest the service is broken.
- **One** — Lead with the title, relationship, difficulty and reason. Use **Open on LeetCode** with a new-tab indicator. For an external target without confirmed coaching coverage, avoid promising Coach will be available.
- **Several** — Preserve Easier, Similar and Harder ordering, omitting empty groups. Keep the problem header. The existing lazy fetch should remain tied to Practice.
- **Transfer exercise** — Try one optional question before the jump. “What can you reuse? What needs to change?” No text field, editor monitoring, stored response or completion claim.

## 7 · Visual direction and accessibility

Keep **LeetCoach**. Reuse the existing green branch as a small visual signature when space permits. Keep charcoal surfaces and light neutral cards. Reserve orange for the most useful learning action. Use a quiet treatment for answers and a clearly destructive treatment for deletion. The boards explore a quieter Close action for reversible collapse. Retaining the existing red Close is also reasonable if testers recognize it faster.

| Detail | Proposed design rule |
| --- | --- |
| Density | Use 12–16 px outer spacing, 12 px between cards and 16 px within cards. Collapse repeated subtitles such as “Solution strategies / Solutions.” Avoid sticky chrome until measured scrolling warrants it. |
| Type and targets | System font, 14–15 px reading text, 13 px secondary copy, 16 px section headings, at least 13 px monospace code. Aim for 36–44 px actions and larger hit areas around text controls. |
| Light theme | Current orange `#ffa116` measures 2.03:1 on white and 1.86:1 on `#f5f5f5`. Use a darker text token such as `#874600` on light surfaces. Retain orange fills with dark text, currently 8.59:1. Darken Easy text on gray, currently 4.35:1. |
| State | Show a check or text alongside selected color. Expose the theme selection to assistive technology. Retain arrow, Home and End navigation, reduced motion and keyboard-visible focus. |
| Focus | When a hint button disappears, preserve focus on the next meaningful control and announce the newly revealed hint once. Return focus to the trigger on close. Keep the thinking disclosure label and controls target present while collapsed. |
| Width | Check 320, 380 and 440 px, long titles, zoom, long hosts, 200% text, multiline errors and both themes. Never truncate a warning or shrink a target to fit three columns. |

The light-theme text examples fall below the 4.5:1 normal-text reference. Reset hints and Hide starter code measured 19 px tall. Check the surrounding spacing before drawing a compliance conclusion. Use the W3C guidance on [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [target size and spacing](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) and [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).

## 8 · How to evaluate the proposal

Invite five Alpha testers with a mix of new and experienced problem solvers. Start each at a different point to limit learning effects. Run the first round with static guidance. Use the illustrated AI states to ask what a click would do. Keep observations voluntary and anonymous. No analytics, code capture or real AI is needed for this comparison.

| Task | Proposed signal for a small qualitative round |
| --- | --- |
| Explain sharing and decline, then opt in from a fresh start. | Everyone understands the automatic lookup and that editor text stays private. Everyone can find Stop sharing. |
| Find help on Brick Wall with AI off. | At least four of five find a useful clue within 30 seconds without moderator help or retrying. |
| Work through Two Sum without seeing the answer. | Everyone can find reasoning first. No unintended full-answer reveals. |
| Compare two starter levels, hide code and predict what Regenerate replaces. | At least four of five distinguish local reveal, new generation and linked replacement. |
| Switch to Practice, leave the problem, open About and return. | The original section and reveals survive. A fresh panel restores saved choices with guidance closed. |
| Finish on a problem without a related card. | At least four of five can identify a useful next action. Ask what they would try in the editor. |

These are proposed decision thresholds, not measured results. One accidental disclosure, consent misunderstanding or data-loss incident deserves investigation regardless of the average. If the smaller changes work, defer the more elaborate interactions.

### Evidence and limits

I walked the existing `dist-beta` panel in isolated headless Chrome 159 on Windows at 320, 380 and 440 CSS px wide and 760 px high. The build used `api.example.test`. Tab events, extension storage and requests were simulated locally. Static problem and Practice data came from the read-only release catalog. AI hint, code and disabled responses were fixtures. The right-hand previews use illustrative content, including an unexecuted code example. No user study, installed-extension session, live backend, live AI, generated-code execution or assistive-technology certification is claimed.

The [application shell](../src/App.tsx), [privacy notice](../src/components/PrivacyPanel.tsx), [navigation](../src/components/SectionNav.tsx), [hints](../src/components/HintPanel.tsx), [starter](../src/components/StarterCode.tsx), [answer](../src/components/GenerateAnswer.tsx), [thinking](../src/components/ThinkingProcess.tsx), [Practice](../src/components/PracticePanel.tsx), [request states](../src/api/aiRequest.ts) and [styles](../src/styles.css) informed the walkthrough. Counts use all release problems, including those without related rows. Test the installed panel, real Chrome permission boundaries, focus, zoom and actual Alpha availability before relying on these concepts.

**Approval boundary.** Keep the name and all 1,005 problems. The [rights audit](prelaunch_content_rights_audit.md) remains intact. Content remediation and rebranding are deferred. This review makes no distribution decision. No proposed interactions have been implemented.
