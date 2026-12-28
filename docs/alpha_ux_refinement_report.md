# LeetCoach Alpha refinement review

The Alpha panel keeps both themes, progressive disclosure and the existing catalog. These changes are local for owner review.

![Before and after typography and Full answer, followed by the daily limit and recovery states](alpha_ux_refinement/comparison.png)

## What changed

- **Typography.** Increased text by 1 px throughout the panel. Body text is now 15 px, secondary text and code 14 px, section headings 17 px and problem titles 20 px. Tighter padding on narrow controls keeps approach numbers together.
- **Full answer.** The same green badge used by Hints and Starter Code identifies the selected approach before and after reveal. Single-approach problems omit the badge. Changing the selection does not reveal an answer.
- **Daily limits.** A visible, consented problem panel checks again every 15 seconds during a daily denial or while AI is off. It also checks on return to the panel, focus and reconnection. Normal checks run every 60 seconds. A positive result enables a manual retry for hints or linked guidance separately. Failed checks retain the deadline. Other throttles keep their own retry times. Saved content remains available.
- **Private deployment.** The panel uses `GET /api/ai/availability` through the private coaching API. Keep `/ready` and `/health` internal. Normal checks send no problem or installation identifier. After a daily denial, `?quota=true` can reuse the existing daily ID and read the ledger without reserving capacity. The response indicates availability without disclosing balances. Only an explicit generation request can reserve quota and call the provider.

## Full panel captures

| View | Screenshots |
| --- | --- |
| Coach at 380 px | [Light](alpha_ux_refinement/coach-light.png) · [Dark](alpha_ux_refinement/coach.png) |
| Two Sum at 380 px | [Before reveal](alpha_ux_refinement/strategy.png) · [After reveal](alpha_ux_refinement/answer.png) |
| Two Sum at 320 px | [Before reveal](alpha_ux_refinement/hidden320.png) · [After reveal](alpha_ux_refinement/shown320.png) |
| Narrow layouts | [Single approach](alpha_ux_refinement/steps.png) · [Long title](alpha_ux_refinement/long.png) |
| Quota at 440 px | [Denied](alpha_ux_refinement/denied.png) · [Manual retry available](alpha_ux_refinement/quota.png) |

## Verification

- **Frontend** — All 162 tests passed in two consecutive runs. Both `npm run build` and `npm run build:beta` passed. During repeated runs, workspace tests exposed timing issues. Tests now wait for queued storage work, and the hints hook retires the previous problem before a new click can arrive.
- **Backend** — 50 focused tests passed across beta access, cost controls, linked guidance, hints and related problems. Coverage includes early recovery after an outstanding reservation settles, unchanged ledger contents after checks, failed reads and enforcement when capacity changes again. The complete backend suite was not rerun for this pass.
- **Layout and interaction** — The built beta panel ran in headless Chrome 159 with simulated extension APIs and service responses. Across 17 states, three widths (320, 380 and 440 px), two themes and two CSS zoom levels (100% and 200%), all 204 combinations passed horizontal overflow checks. Long code lines scroll within their own block. The recovery check issued no generation request.
- **Repository** — `git diff --check` passed. Both local database files retained their original hashes.

## Before hosting

Follow the [private ingress instructions](prelaunch_deployment_readiness_report.md). Allow the new application endpoint and its optional query, preserve CORS and disable caching. Verify the installed extension behind the actual private ingress with both health probes blocked. No deployment or live Groq test was performed. A successful check cannot guarantee upstream availability or reserve the next request.
