# LeetCoach Chrome Web Store disclosures · draft

**Internal review only.** No listing, certification, public policy or submission has been made. The owner must check the final dashboard wording and package, confirm the highlighted decisions below and complete the [privacy policy](privacy_policy_draft.md). [Chrome dashboard privacy fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy)

## Proposed listing introduction

Practice LeetCode in a side panel with problem-specific coaching. **After you allow problem sharing, the open panel automatically sends the active LeetCode problem identifier from its web address to [LeetCoach API host]** to load coaching and practice recommendations. This reveals which problems you visit while using the panel. You can decline, stop sharing or delete saved data in Privacy. LeetCoach never reads your editor code.

Explore approaches, recognition signals and thinking steps. Groq processes relevant catalog material for your selected approach only when AI is enabled and you request AI help. Starter code comes with a hidden full answer that you choose when to reveal. AI can make mistakes. Render hosts the API. We use shared limits, a random daily ID and a unique action ID to control abuse and cost. When AI is enabled, Neon stores protected versions of those IDs and usage data for accepted AI requests. The AI-off release uses neither Groq nor Neon. Workspaces stay in your Chrome profile. No account, ads or third-party analytics. Read [public policy URL] before installing. [State actual AI availability and distribution channel.]

Keep this explanation visible before installation and before first transmission. The panel separately asks for affirmative consent. [Chrome disclosure requirements](https://developer.chrome.com/docs/webstore/program-policies/disclosure-requirements) and [Limited Use](https://developer.chrome.com/docs/webstore/program-policies/limited-use)

## Single purpose and permissions

**Single purpose** — Provide step-by-step educational guidance and related practice for the active LeetCode problem.

| Requested access | Justification |
| --- | --- |
| `sidePanel` | Show coaching beside the problem, opened from the extension action. |
| `storage` | Persist encrypted per-problem preferences, generated guidance and the daily abuse-control ID locally. Separate extension-origin storage holds theme, consent and a non-exportable key. |
| `https://leetcode.com/*` | Recognize the active problem from tab metadata after opt-in and display a matching title. No content scripts, editor access or page injection. |
| `https://[approved API host]/*` | Retrieve the catalog and related problems, and request hints or linked code when the user asks. Replace with the exact host in the packaged manifest. |

No broad `tabs`, browsing history, scripting, cookies or unlimited-storage permission. **Remote code** — No. The package contains its executable logic. Remote catalog data, hints and generated programs are rendered as text and never executed by the extension. The beta API also disables generated program execution.

## Proposed privacy answers

Treat identifiers as potentially personal. Confirm the exact categories in the current publisher dashboard, including local-only processing. [Chrome user data FAQ](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq)

| Category | Proposed answer and rationale |
| --- | --- |
| Web history | Yes. Active problem slug, detection of a matching title locally, saved problem keys and related requests. Slugs can identify visited pages. |
| User activity | Yes. Problem changes, coaching selections, request times and AI usage for the feature and cost protection. No clickstream analytics, keylogging or mouse tracking. |
| Location | Disclose IP processing under the applicable IP/location category. No geolocation permission or coordinates. |
| Personally identifiable information / identifiers | Disclose IP, daily pseudonymous ID, keyed accounting values and request metadata under the applicable identifiers category. No user profile or sign-in. Confirm where Chrome classifies each. |
| Website content | Flag local use of tab titles and URL-derived problem identifiers for the reviewer. Select this category if the form covers this metadata. The extension has no page-body, editor, submission, clipboard or DOM collection. |
| Health, financial/payment, authentication, personal communications | No collection by the extension. Budget counters describe the operator's usage. Confirm support channels separately. |

**Purpose and sharing.** Deliver the single coaching feature and protect it against abuse. Disclose the actual host and network processors and Groq if AI is offered. The AI service receives server catalog content and selected approach/language, which can identify the requested problem. No sale, advertising, unrelated profiling or use to assess creditworthiness.

**Owner prerequisites.** Confirm publisher identity, support address, operating regions, private reviewer access and public policy URL. Verify processor restrictions on reuse and human access, retention, encryption of service storage/backups and the absence of raw path/header logs. Publish the affirmative Google API Limited Use commitment on the extension website and link the policy in the listing and product. Reconcile every checkbox with a real clean-profile network trace, including decline, revocation, generation, opening Practice and deletion. Certify only after these checks. [Chrome Limited Use](https://developer.chrome.com/docs/webstore/program-policies/limited-use)
