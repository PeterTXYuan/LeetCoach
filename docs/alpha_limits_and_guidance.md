# Alpha rate limits and Level 1 guidance

**Local candidate for PM review.** The second controlled trial ended paused. This work used offline data and disposable databases. No production settings, accounting records, saved bundles or deployed builds changed.

## Hosted limits

The Alpha example sets `LEETCOACH_AI_RPM=3` and `LEETCOACH_AI_CLIENT_RPM=2`. These are rolling 60-second limits across the service and per anonymous installation handle. At a future authorized rollout, change only those RPM settings in Render. Do not replace the trial's environment with the example or lift its daily cap. The reservation changes ship in backend code.

One request can run at a time. Once it settles, the next request uses the actual charged tokens when available. Missing usage keeps the full reservation. Daily quotas, spending ceilings, replay protection, the input size guard and the 8,000 TPM limit remain in force.

Each hosted request reserves 1,600 input tokens. Hints need another 1,500. A linked request gets up to 6,000 completion tokens and waits if fewer than 4,096 remain. Availability and dispatch share the same calculation. The explicit ceiling prevents the smaller reservation from raising the maximum output.

| First settled request in an empty window | Charged | Same client's next request |
| --- | ---: | --- |
| Two Sum hints | 1,416 | Linked generation gets 4,984 completion tokens |
| Two Sum linked | 2,532 | Hints fit with 2,368 tokens to spare |
| Number of Islands linked | 4,826 | Hints fit with 74 tokens to spare |

These are offline simulations using observed totals. Other traffic can consume the headroom. A third request from the same client waits. Another client can take the third global slot if its reservation fits. A linked generation and its saved full answer share one request.

## Guidance review

Both Python Level 1 screenshots match their submission contracts. Each describes the task and raises `NotImplementedError`. Neither supplies algorithm logic. The old checker stopped at the absent TODO label and incorrectly suggested too much of the answer was present. Linked Level 1 now checks the actual scaffold without requiring that label. Minimal setup gets a quiet note. Later levels retain a clearer comment warning. Saved bundles keep their code and no longer show the stale Level 1 label warning. Safety and answer-leak warnings remain available. Python task docstrings no longer count as executable logic lost between levels.

The screenshots show limited setup value. The recent trial's encrypted Level 2, Level 3 and full answers were unavailable for independent review. No correctness claim follows from acceptance or token counts.

Separate historical Python examples from the 40-problem archive were available for offline review.

- **Two Sum** progresses from dictionary and complement setup to lookup and insertion, leaving the index return unfinished. Level 2's placeholder gives little direction. The full answer looks up the complement before insertion, avoiding reuse of the current index. It passed 4/4 isolated cases with expected linear time and space.
- **Number of Islands** progresses from scanning the grid to bounds and visited checks. The full answer traverses the correct four neighbors but passed only 2/3 isolated cases. A solid 50×50 island exhausted Python recursion depth. Prefer an explicit stack. This historical failure does not identify the implementation used in the recent trial.

## Offline evidence

- All 7,000 catalog prompt pairs measured at most 1,241 content tokens, leaving 359 for framing. Provider framing can change. A reported 1,601-token input was charged and paused the disposable ledger. Remeasure after prompt, catalog or model changes.
- Disposable PostgreSQL covered both request orders, the shared in-flight slot, client and global limits, missing usage and the 2,304/2,305 prior-token boundary for linked requests. Mock SDK dispatch used the exact 4,984 cap after a hint.
- 2,916 simulated three-request sequences agreed with the expected rolling limits. Each of 47 historical linked usage samples fit alongside a 1,416-token hint in either order, starting empty. Future completion lengths and provider acceptance remain uncertain.
- Offline replay of 40 archived responses preserved acceptance at 40/40 with historical declarations and 35/40 with release declarations. Five old Python interfaces remain incompatible. Warning changes did not relax submission checks.
- Backend suite passed 212 tests under Linux. The five platform-specific skips passed separately from Windows through WSL. All 171 frontend tests passed, including cached disclosure and warning behavior. Both production builds passed. The disposable release database hash remained unchanged.
