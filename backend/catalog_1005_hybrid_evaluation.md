# Five-batch Luna generation and Sol review evaluation

The 680→1,005 expansion finalized 325 Luna/High drafted problems in five consecutive 65-problem batches. Sol independently reviewed each batch before production promotion. These are operational observations across different randomized draws, not a controlled comparison of model quality, elapsed time, or billed cost.

| Final catalog | Finalized problems | Recorded successful calls | Input tokens | Cached input included | Output tokens | Reasoning output included | First-pass approvals | Substantive corrections | Minor-only corrections |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 745 | 65 | 65 | 913,811 | 470,656 | 35,442 | 15,810 | 54 | 2 | 9 |
| 810 | 65 | 65 | 915,063 | 559,744 | 46,657 | 24,698 | 52 | 10 | 3 |
| 875 | 65 | 65 | 915,242 | 445,056 | 53,527 | 30,107 | 48 | 13 | 4 |
| 940 | 65 | 65 | 913,167 | 486,912 | 43,833 | 21,925 | 45 | 14 | 6 |
| 1,005 | 65 | 66 | 913,377 | 446,464 | 47,880 | 24,326 | 46 | 14 | 5 |
| **Total** | **325** | **326** | **4,570,660** | **2,408,832** | **227,339** | **116,866** | **245** | **53** | **27** |

The 1,005 batch has one extra successful call for an inaccessible selected official page (#2245); the replacement #1685 is among the final 65. The archived call used 13,904 input tokens (12,544 cached) and 912 output tokens (483 reasoning). All 325 finalized drafts succeeded on their first recorded call; there were no checkpointed retries or failed calls. In the 875 batch, one in-flight cancellation before a checkpoint may have unknown usage and is **excluded** from the recorded totals. Thus the known 326 calls plus that possible canceled attempt are the complete attempt history available from the reports. Review-session and correction token usage is unavailable. The existing generator did not record per-call latency or actual billed cost.

Recorded input plus output was **4,797,999 tokens**, or **14,763 per finalized problem including the archived replacement call**. Excluding that extra call gives 14,717 per finalized problem. Cached input is a subset of input, and reasoning output is a subset of output; neither is added again. These totals describe CLI-reported usage, not prices or billing.

## Editorial outcomes by difficulty

| Difficulty | Problems | First-pass approvals | Rate | Substantive corrections | Rate | Minor-only corrections | Rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Easy | 117 | 97 | 82.9% | 6 | 5.1% | 14 | 12.0% |
| Medium | 126 | 97 | 77.0% | 20 | 15.9% | 9 | 7.1% |
| Hard | 82 | 51 | 62.2% | 27 | 32.9% | 4 | 4.9% |
| **Total** | **325** | **245** | **75.4%** | **53** | **16.3%** | **27** | **8.3%** |

Recurring substantive defects were incomplete dynamic-programming transitions, invalid monotonicity or greedy claims, numerical width and JavaScript precision, recursion that exceeds language limits, missing task rules, weak worst-case performance, and fragile data-structure choices. Three proposed alternatives were removed altogether in the 875, 940, and 1,005 batches; other approaches were corrected in the per-batch ledgers. Minor changes were chiefly related-card relevance and teaching clarity.

## Comparison and model allocation

The historical 615→680 Sol/Medium generation report records 65 successful calls, 1,111,280 input tokens (894,720 cached) and 31,633 output tokens (4,507 reasoning). That is 17,583 recorded input-plus-output tokens per problem, but the problem draw, prompt configuration, and model effort differ. The Sol batch has no comparable independent first-pass editorial approval measure, so the numbers do **not** demonstrate that either model is cheaper or more accurate.

| Future strategy | Evidence and decision |
| --- | --- |
| Luna High for every difficulty, mandatory Sol review | **Continue for now.** All 325 finalized drafts were usable after review, and no new model-allocation mechanism is needed. Unattended promotion is unjustified by 53 substantive corrections. |
| Luna for Easy/Medium, Sol High for Hard | Plausible experiment: Hard first-pass approval was 51/82 and 27 Hard records needed substantive fixes. There is no matched Sol High Hard batch to establish the benefit or its token cost. |
| Sol generation for selected high-risk topics | A small future comparison could target state-heavy DP, combinatorics, interactive interfaces, and numerical precision. Current evidence identifies risk categories but not a proven model advantage. |
| Keep current workflow with no allocation change | This is the immediate recommendation: retain the checkpointed Luna draft and independent Sol review gates, with explicit source and signature checks. Reassess only after a matched quality and usage comparison. |

Catalog editorial approval does not validate runtime Policy 9 Full Solutions. Live generated correctness, exact current editor-stub equivalence for all languages, actual billing, and review-session token use remain unverified. Source figures: [745](catalog_745_finalization_report.md), [810](catalog_810_finalization_report.md), [875](catalog_875_finalization_report.md), [940](catalog_940_finalization_report.md), [1,005 pilot](catalog_1005_pilot_report.md), and the [1,005 review ledger](catalog_1005_review_ledger.md).
