# Alpha typography audit

**Cause.** In an unpacked Chrome extension, the browser’s default body size was 75% of the root font. LeetCoach set 15 px on the root, so text without its own size rendered at 11.25 px. The earlier web-page previews did not reproduce this. The panel now sets its reading font directly on the body.

## Full answer in the same 655 px panel

**Before**

![Small answer details and unrendered fraction](alpha_typography/before-details.png)

**After**

![Readable answer details, superscript and fraction](alpha_typography/details.png)

## Measured changes

| Text | Before | Now |
| --- | ---: | ---: |
| Explanation, time and space complexity, strategy summaries, recognition bullets and thinking steps | 11.25 px | 14 px |
| Practice reasons, About, inherited warnings, error and empty-state prose | 11.25 px | 14 px |
| Primary and secondary buttons, approach buttons, language controls and level headings | 11.25 px | 13 px |
| Code, secondary notes, navigation, badges, hint text and headings | 13–21 px | Unchanged |

Reading text now matches the existing 14 px notes. This is a 2.75 px correction where the browser had made the main content smaller than those notes. Controls gained 1.75 px. Padding, spacing, colors and disclosure behavior are unchanged. Longer passages naturally wrap to more lines.

**Math.** The panel previously printed provider strings verbatim. A small text formatter now displays common fractions, numeric exponents, roots and operators in coaching prose. It uses no HTML injection, external services or new dependencies. Unsupported TeX can still appear literally. Source quotations, stored responses and program text stay intact.

## Visual review

| View | Captures |
| --- | --- |
| Coach | [Before](alpha_typography/before-coach.png) · [After](alpha_typography/coach.png) |
| Expanded answer | [380 px dark](alpha_typography/answer.png) · [320 px light](alpha_typography/narrow.png) |
| Guidance | [Hint and starter code](alpha_typography/starter.png) · [Strategy, signals and thinking](alpha_typography/strategy.png) |
| Other views | [Practice](alpha_typography/practice.png) · [Privacy and deletion confirmation](alpha_typography/privacy.png) |
| AI states | [Off](alpha_typography/off.png) · [Quota reached](alpha_typography/quota.png) · [Retry available](alpha_typography/recovered.png) |

## Verification

- Loaded the unpacked beta build in an isolated headless Chrome 159 profile under `chrome-extension://`. Tab selection and service responses were simulated, including the example from the owner’s screenshot. No live generation took place.
- 21 captures × 4 viewport widths (320, 380, 440 and 655 px) × both themes × 100% and 200% CSS zoom gave **336 checks** with no page or control overflow. Long source lines scroll inside code blocks. The minimum measured visible text size was 13 px. Coverage also included consent, decline, Home, About, replacement confirmations, unsupported problems, service failure and AI restoration.
- **166 frontend tests passed** across 10 files, including the screenshot regression, notation fallbacks and source-code preservation. Standard and beta builds and `git diff --check` passed. No backend changes or backend test run in this pass.
- Screenshots show the extension document at controlled widths. Docked Chrome window behavior, OS scaling and other platforms remain manual checks.
