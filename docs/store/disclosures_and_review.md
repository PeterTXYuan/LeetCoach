# Chrome Web Store · Privacy Practices and reviewer instructions

Use with [the English listing](listing.md) and the [policy source](../privacy/index.html). Publisher **LeetCoach**. Support and privacy requests go to [leetcoach.support@gmail.com](mailto:leetcoach.support@gmail.com). Policy **https://petertxyuan.github.io/LeetCoach/privacy/**. These answers cover version 0.1.1 including conditional AI features. The owner must check the actual dashboard labels and certify the final product.

## Single purpose

Give learners step-by-step guidance and related practice for the LeetCode problem open in their browser.

## Permission justifications

| Requested access | Dashboard text |
| --- | --- |
| `sidePanel` | Show coaching beside the active problem when the user opens the toolbar action. The panel lets the user reveal guidance and choose related practice without leaving the problem. |
| `storage` | Save encrypted per-problem choices and guidance, including hidden answers, and an encrypted daily usage identifier in this Chrome profile. The user can clear this data. The extension does not use Chrome Sync. |
| `https://leetcode.com/*` | After consent, identify the active problem from the tab URL and use its title locally. Follow tab and problem changes while the panel is open. No content script, editor, DOM or cookie access. The extension opens a new LeetCode tab when the user chooses a practice link. |
| `https://leetcoach-alpha.onrender.com/*` | After consent, retrieve coaching for the active problem, related practice and service availability over HTTPS. Send explicit requests for hints and linked code when available. The API applies abuse controls and usage limits. |

**Host permission justification if the form has one field.** The LeetCode host lets the open panel identify a problem from tab metadata as the user navigates after consent. The Render host lets it retrieve matching guidance and practice, check availability and request AI help on explicit action. No general browsing history, editor code or page content is read.

**Remote code — No.** All executable logic is bundled. The extension renders API responses, including JavaScript examples, as text. It neither evaluates them nor injects them into websites. The hosted service does not run generated programs. There is no remote script loader or remote interpreter. [MV3 policy](https://developer.chrome.com/docs/webstore/program-policies/mv3-requirements)

## Data-use answers

Use the conservative selections below for the current design. Describe local-only uses accurately if the dashboard separates handling from transmission. Do not declare “no data collected.” [Chrome privacy fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy) · [User data FAQ](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq)

| Dashboard category | Select | Scope |
| --- | --- | --- |
| Web history | Yes | The panel detects a visited problem URL and matching tab title locally. A problem identifier can reveal the page visited. It is sent to Render, even for an unsupported slug. The full URL, query, fragment, title and tab ID are excluded from coaching requests. |
| User activity | Yes | Problem changes, selected coaching actions, approach, language, guidance state and usage timing. No general clickstream, keystrokes or analytics. |
| Location | Yes | Render and network intermediaries receive IP addresses. No GPS, location permission or deliberate geolocation. |
| Personally identifiable information | Yes | Disclose potentially identifying network and pseudonymous request information, including IP, daily installation handle, action IDs and derived quota records. No required name, account or email in the extension. |
| Website content | Yes | Conservatively include local handling of tab title text and page-identifying metadata. No collection of editor code, submissions, page body, screenshots or clipboard contents. The task facts used for AI come from the server catalog. |
| Health information | No | No health data requested. |
| Financial and payment information | No | Operator token and cost counters do not describe customer finances. No purchases. |
| Authentication information | No | No passwords, account tokens or LeetCode cookies collected. The daily ID limits usage and does not sign a user in. |
| Personal communications | No | The extension does not access mail, messages or chat. Voluntary support email goes to the Gmail inbox outside the extension. The policy discloses this separately. |

### Data flow and certifications

- Before consent there are no tab lookups or coaching API requests. The bundled policy opens locally. Visiting the public policy separately involves GitHub Pages and its security logs.
- After consent, Render hosts automatic lookups and may see request paths, identifiers, technical headers and IP addresses. A random handle rotates on the first AI request of a new UTC day. Each generation attempt also has its own action ID. Quota checks can reuse the handle without generating content.
- While AI is paused the server can still query Neon. Admitted generation attempts store a keyed daily-ID hash, an action-ID hash and usage accounting. The ledger excludes raw IPs, raw handles, slugs, prompts and answers. Temporary duplicate-request fingerprints clear at settlement or recovery. Completed rows older than the preceding UTC day are removed on the next successful admission. Idle periods can extend retention.
- When explicitly requested and admitted, Groq processes catalog material for the selected approach, with the chosen submission template for code. No editor code, daily identifier or client IP goes in the prompt. Groq can retain service metadata and may retain request content for reliability or abuse monitoring. Do not claim zero retention. [Provider data controls](https://console.groq.com/docs/your-data)
- Chrome receives all three starter levels and the matching full answer together. The answer is hidden until the user chooses to reveal it. Workspaces and the daily handle are encrypted locally. The key, theme and consent are stored separately in the profile. Workspace limits are 50 problems, 4 MiB and 30 days from first save. Cleanup runs during coaching. Local deletion cannot erase service records.
- Verify that the support inbox receives mail. Confirm processor settings, logging and backup retention, access controls and approved operating regions before attesting. Ensure the owner can certify no sale or transfer outside permitted uses, no use outside the single purpose and no creditworthiness or lending use. The policy includes the affirmative Google API Limited Use statement. [Limited Use](https://developer.chrome.com/docs/webstore/program-policies/limited-use) · [Disclosure and consent](https://developer.chrome.com/docs/webstore/program-policies/disclosure-requirements)

## Reviewer instructions

Copy the block below into the dashboard if supported. No credentials or private endpoints are needed. Recheck the AI state and Store ID before submitting.

```text
LeetCoach is a free, independent practice extension. No LeetCoach account, test credentials or payment are required.

1. In Chrome 116 or later, open https://leetcode.com/problems/two-sum/ and click the LeetCoach toolbar action. Allow site access for the two requested hosts if Chrome asks.
2. The panel explains automatic problem lookup. Read privacy policy opens a bundled copy. Choose Decline to verify that coaching stays disconnected. Choose Review sharing, then Allow sharing.
3. Wait for Two Sum in Coach. The first request can take about a minute while the free host wakes. If necessary, use Retry after the error appears.
4. In Strategies, choose Approach 2 (One-pass Hash Map). Read the summary, expand Recognition Signals, then open Thinking process. Reveal the next step. Switch to Practice and inspect Related problems. Return to Coach.
5. Open Privacy. Forget this problem clears just that workspace. Stop sharing disconnects coaching and removes the daily ID. Manage local data → Delete all local data → Confirm deletion resets local settings and saved work.

Live AI generation is paused for this Alpha. AI controls may still appear and report unavailability. No AI request is needed to test the steps above. The static coaching and Practice features remain available. The extension never reads or runs your editor code.
```

**Owner check.** If visible generation controls would give reviewers a misleading experience, hold submission until the owner chooses a reviewable availability state. Switching the provider fully off is a separate configuration decision. It does not require removing the AI architecture. Do not give reviewers a bypass or enable billable generation for review without approval. [Test instructions](https://developer.chrome.com/docs/webstore/cws-dashboard-test-instructions)
