# LeetCoach Alpha · UI implementation review

**Owner approved.** The owner completed manual review of the Alpha UI, [refinements](alpha_ux_refinement_report.md) and [typography fixes](alpha_typography_report.md). Final offline verification of `8ddba0e1a8ac0be92c6358539bdec9f087e083dc` on 2026-12-28 UTC passed all 194 backend and 166 frontend tests, plus both extension builds. The beta build used `https://api.example.test`. This approval covers the UI only. Hosted access and distribution remain separate decisions.

**Original Alpha implementation.** See the [follow-up refinements](alpha_ux_refinement_report.md) for updated typography, answer identification, quota recovery and private deployment behavior. Implemented the 21 accepted decisions and the modified theme decision. The standalone “Before you switch” Practice card remains deferred. The owner’s decision file takes precedence over the [proposal](alpha_ux_proposal.md). LeetCoach retains its name, 1,005 problems, linked Policy 9 generation and existing permissions.

[Open the nine-part screenshot walkthrough](alpha_ux_implementation/index.html) · [First visit](alpha_ux_implementation/consent.png) · [320 px coaching](alpha_ux_implementation/long.png) · [AI off with saved work](alpha_ux_implementation/saved-off.png) · [Replacement confirmation](alpha_ux_implementation/confirmation.png)

![Two Sum before and after in dark and light themes](alpha_ux_implementation/coach-comparison.png)

## What changed

| Owner decisions | Result | Screens |
| --- | --- | --- |
| 01 · First visit and return, 4 accepted | Grouped disclosures keep the automatic lookup, destination, example slug, IP, daily ID, usage accounting, processor, possible retention, hidden answer, local expiry and controls visible. Decline and Allow sharing sit side by side. An empty tab offers Try Two Sum and Browse LeetCode. A problem opens its workspace. Progress is hidden, and legacy selections fall back to Coach. Away-tab About no longer overwrites Practice. | [Home](alpha_ux_implementation/home.png) · [Decline](alpha_ux_implementation/declined.png) · [Privacy](alpha_ux_implementation/privacy.png) |
| 02 · Narrow panels, 3 accepted and 1 modified | A single approach uses Reveal strategy. Multiple choices retain blind numbering, with canonical IDs driving requests. The compact title wraps in full. Only a loaded guide gets the green dot. Missing guides preserve the title with a generic exercise and a secondary Two Sum link. Both themes retain keyboard focus and reduced-motion support. | [Single](alpha_ux_implementation/single.png) · [Unsupported](alpha_ux_implementation/unsupported.png) · [Focus](alpha_ux_implementation/focus.png) |
| 03 · AI availability, 4 accepted | One status message introduces guided practice. A self-check and strategy precede available saved material, in keyboard and visual order. Each thinking step adds a question or reflection. Show remaining steps uses the real step count. | [Notice](alpha_ux_implementation/notice.png) · [Off](alpha_ux_implementation/off.png) · [Restored](alpha_ux_implementation/restored.png) |
| 04 · Hints and starter code, 4 accepted | The next hint leads. Hide hints keeps the set. New hint set and code regeneration explain replacement and require confirmation. Language, level, storage state and visible code stay together. Copy writes only that open snippet and reports failures. Saved labels wait for the local write. | [Hint](alpha_ux_implementation/hint.png) · [Starter](alpha_ux_implementation/starter320.png) |
| 05 · Deliberate disclosure, 4 accepted | Strategy, Recognition Signals and Thinking process precede the neutral Full answer action. Each is optional. Duplicate pattern names are omitted. Generate and reveal differs from revealing an existing answer. Changing answer language hides it again. Origin, execution status and applicable warnings precede code. | [Steps](alpha_ux_implementation/steps.png) · [Hidden](alpha_ux_implementation/strategy.png) · [Revealed](alpha_ux_implementation/answer.png) |
| 06 · Practice, 2 accepted and 1 deferred | Zero matches gives one second-pass suggestion and Return to Coach. One match gets one card. Multiple matches show only populated categories. Cards explain the new tab and coaching coverage. The additive `hasGuide` field uses one membership query for the returned slugs. Older responses show unknown coverage. | [None](alpha_ux_implementation/empty.png) · [One](alpha_ux_implementation/one.png) · [Several](alpha_ux_implementation/practice.png) |

## Before and after

These are measurements of rendered fixtures in CSS pixels. They describe layout, not learning outcomes. The 760 px viewport captures use the original review baseline and the current local beta bundle.

| Interaction | Before | Alpha |
| --- | --- | --- |
| [Narrow consent](alpha_ux/current-consent320.png) | At 320 px wide, actions started at y=789 and y=838. | [Both start at y=800](alpha_ux_implementation/consent320.png). A short scroll remains necessary to retain full disclosures. Both fit at 380 px wide. |
| [Long title](alpha_ux/current-long.png) | The first choice started at y=827. | [Reveal strategy at y=628](alpha_ux_implementation/long.png), 199 px higher, with the entire title visible. |
| [Starter with a hint](alpha_ux/current-starter320.png) | 1,868 px document height at 320 px. | [1,360 px](alpha_ux_implementation/starter320.png) in the new fixture. Long lines scroll inside the code frame. Content and example lengths can vary. |
| [Selected strategy](alpha_ux/current-strategy.png) | Answer at y=1,409 before thinking at y=1,494. | [Thinking at y=843](alpha_ux_implementation/strategy.png). With one step open, the saved answer action starts at y=1,214. |

The light palette uses white cards on neutral gray, near-black text, gray controls, green accents and LeetCode orange `#ffa116` with dark text (8.59∶1). Light-theme text actions use `#874600` (7.23∶1 on white). Green badge text measures 5.29∶1 on mint. The dark theme retains charcoal surfaces with lighter green and amber text. Blue focus outlines measure 6.48∶1 on white and 7.84∶1 on charcoal. These are selected color calculations, not an accessibility certification.

## Availability and privacy

- Consented beta analysis carries provider state and opaque cache identifiers. Starting with AI already off goes directly to guided practice with an explanation. A change from available to off, or an explicit `AI_DISABLED` response, blocks new generation immediately and shows a prominent alert for 2.8 visible seconds before rearranging Coach.
- The [follow-up availability checks](alpha_ux_refinement_report.md) now use the private application API. Health probes remain internal. No slug, language, cookies or model request is attached. The service sees the network address. A daily quota check can reuse the existing daily ID. Revocation unmounts the session and cancels requests.
- Readiness reports configured availability. It cannot guarantee the next provider request will succeed. Rate limits, daily denials, timeouts and connectivity failures stay distinct. Retry controls unlock at the server retry time with no automatic generation. A positive quota check can now unlock the affected daily limit earlier. The server remains authoritative for costs.
- A separate release and teaching-contract digest allows an off deployment to omit model settings without losing compatible saved generations. Returning to a different model or incompatible release invalidates stale generated data. Choices remain. Older entries without the additional digest require a matching original revision. Valid entries retain their normal disclosure and expiration rules.
- Hints and linked regeneration still require deliberate action. A failed replacement leaves usable guidance intact. Stored guidance retains the existing encrypted, bounded format. No new browser permissions, editor access, telemetry or code execution were added.

## Verification

| Check | Result |
| --- | --- |
| Backend · `python -B -u -m unittest discover -s backend/tests -v` | **193 passed** in the pinned environment with the mock provider. Includes catalog reconstruction, release checks, beta headers, quota controls and related metadata. The initial system Python test client was incompatible. A subsequent run caught the historical exact related-response expectation. It now checks every original field plus the expected coverage boolean for each card. |
| Frontend · `npm test` | **158 passed across 9 files**, twice consecutively. Includes the pre-switch alert, cached use and recovery, off-mode reload, model invalidation, retry deadlines, revocation, delayed storage, keyboard navigation, away-tab return, single strategy, progressive steps, hide and copy, replacement cancellation, failed regeneration and answer-language isolation. |
| Builds | **Passed** `npm run build` and `npm run build:beta`. The latter used `LEETCOACH_API_ORIGIN=https://api.example.test`, an intercepted test origin. |
| Responsive walkthrough | **Passed** 15 states × 3 widths (320, 380, 440 px) × both themes × 100% and 200% CSS zoom. No document overflow or clipped button, selector, heading, warning or code frame in the checked states. Code itself may scroll horizontally. The capture pass also caught and fixed wrapping in the Light toggle and restored the active navigation pill. |
| Offline request trace | The scripted journey issued one simulated hint request, one simulated linked request and one explicitly confirmed replacement that returned disabled. Availability checks and local reveals issued zero extra generation requests. All API responses were intercepted. |
| Local artifacts | `git diff --check` passed. Both development and release SQLite SHA-256 hashes matched their pre-work values. No changed catalog files. The gallery loaded all 27 image placements locally. |

The [walkthrough](alpha_ux_implementation/index.html) uses headless Chrome 159 with simulated extension APIs and fixture responses, including the visible AI labels and code. The before views are existing review captures. The after views render the built panel. No live Groq call, public deployment, extension publication or catalog change took place.

**Before tester distribution.** Check real Chrome permissions, the intended private service origin, delayed or blocked clipboard access, screen readers and OS-level text scaling on the release package. The captures do not establish real provider uptime, generated solution correctness or distribution clearance. Content rights and branding decisions remain deferred as recorded in the [audit](prelaunch_content_rights_audit.md).
