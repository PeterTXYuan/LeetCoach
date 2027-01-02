# LeetCoach · Privacy and test instructions

**PeterTXYuan** publishes LeetCoach v0.1.1. Use these fields with the [listing](listing.md) and the [published policy](https://petertxyuan.github.io/LeetCoach/privacy/). No login or test account is required. AI generation is active under the same limits for reviewers and other Alpha users.

## Privacy

**Privacy policy URL** · https://petertxyuan.github.io/LeetCoach/privacy/

**Single purpose**

```text
Help learners solve the LeetCode problem open in Chrome through progressive hints, strategy explanations, code guidance and related practice.
```

### Permission justifications

| Field | Paste into the corresponding field |
| --- | --- |
| `sidePanel` | Display coaching beside the active problem when the user opens LeetCoach from the toolbar. The panel lets learners reveal hints, compare strategies and view code without leaving the problem. |
| `storage` | Keep encrypted problem workspaces, preferences, generated guidance (including hidden answers) and a daily usage identifier in the current Chrome profile. Users can delete local data. LeetCoach does not use Chrome Sync. |
| `https://leetcode.com/*` | After consent, use the active tab URL and title locally to identify the problem as the user navigates. Send the problem identifier for coaching. No content scripts, editor code, submissions, cookies or page body are read. |
| `https://leetcoach-alpha.onrender.com/*` | After consent, contact the Render-hosted API over HTTPS for problem guidance, related practice and availability checks. Request AI hints or linked starter code and answers only on explicit user action. The service applies usage and abuse limits. |

**Host permissions** · Use this instead of the two host rows if the dashboard has a combined field.

```text
After consent, the LeetCode host lets the open panel identify the active problem from tab metadata. The Render host lets it send the problem identifier, retrieve strategies and related practice, check availability and request AI hints or code on explicit action. No page body, editor code or general browsing history is read.
```

**Remote code** · No

```text
All executable logic is packaged with the extension. API responses, including JavaScript examples, are displayed as text. The extension does not execute or inject generated code, fetch remote scripts or use a remote interpreter.
```

### Data usage

These are conservative selections for the handling described below. Match the dashboard wording before certifying. Do not select “no data collected.”

| Category | Select | Basis |
| --- | --- | --- |
| Web history | Yes | The open panel recognizes problem visits and sends the problem identifier after consent, including unsupported problems. It excludes the full URL, query, fragment, title and tab ID from requests. |
| User activity | Yes | Problem changes, explicit coaching actions, approach, language and usage timing support the requested features and abuse prevention. No general clickstream or keystroke recording. |
| Location | Yes | Render and network providers receive IP addresses. No GPS, precise location request or intentional geolocation. |
| Personally identifiable information | Yes | Conservative disclosure for linkable IP, daily identifier, per-action identifiers and derived quota records. No name, email or sign-in is required in the extension. |
| Website content | Yes | Conservative disclosure for local processing of the tab title and page-identifying metadata. The panel does not inspect the page body, editor, submissions or clipboard. |
| Health information | No | No health records or medical data. |
| Financial and payment information | No | Service budget estimates describe operating costs. There are no payments or customer financial details. |
| Authentication information | No | No credentials, tokens or LeetCode cookies. The daily usage identifier cannot sign a user in. |
| Personal communications | No | The extension does not access messages. Voluntary support email reaches Gmail separately as described in the policy. |

**Optional data handling summary**

```text
After consent, the open panel sends the current LeetCode problem identifier to the Render-hosted API for coaching, including unsupported identifiers. The title stays local. No editor code or full tab URL is sent. Render sees IP addresses and request metadata. AI requests carry daily and per-action identifiers. Neon stores pseudonymous usage records for admitted attempts. Only explicit, admitted AI requests send relevant catalog context, approach and, for code, the language and template to Groq. Workspaces, including hidden answers, are encrypted locally. Users may decline, revoke sharing or delete local data. We do not sell data, advertise or use third-party analytics.
```

**Publisher certifications** · Only certify after confirming that transfers are limited to permitted uses, data use is confined to the single purpose, and no data is used for creditworthiness or lending. Confirm actual provider settings, access, log and backup retention and applicable terms. No attestations have been made here.

[Privacy fields](https://developer.chrome.com/docs/webstore/cws-dashboard-privacy) · [User data FAQ](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq) · [Limited Use](https://developer.chrome.com/docs/webstore/program-policies/limited-use) · [Manifest V3 policy](https://developer.chrome.com/docs/webstore/program-policies/mv3-requirements)

## Disclosure cross-check

The [published policy](https://petertxyuan.github.io/LeetCoach/privacy/) returned HTTP 200 without authentication. It matches the [source](../privacy/index.html) and v0.1.1 ZIP's `privacy.html` byte for byte. The contact anchor, support address and Limited Use statement are present. Its conditional wording about temporary pauses covers the current enabled service.

| User action | Data flow and implementation evidence |
| --- | --- |
| Open, decline, allow | The [consent panel](../../src/components/PrivacyPanel.tsx) offers an offline policy. [Request controls](../../src/privacy.ts) gate service access and omit credentials and referrers. Opening the public policy separately contacts GitHub Pages. |
| Visit or switch problems | After consent, active-tab metadata identifies the problem. Render receives the slug, IP, technical headers and request path. Opening Practice can request related problems. Following a link opens LeetCode. [Panel](../../src/App.tsx) · [Service controls](../../backend/app/beta.py) |
| Request AI or check capacity | [Generation requests](../../src/api/aiRequest.ts) carry a random daily handle and a separate action ID. The handle rotates on the first AI request of a new UTC day. Automatic availability checks can reuse an existing handle for quota checks without a slug or generation. |
| Reserve and settle | [Neon accounting](../../backend/app/cost_control.py) records protected IDs, a shared network bucket, operation, time, pending status, tokens and estimated cost for admitted attempts, including failures. No raw IPs, raw IDs, slugs, prompts or answers in ledger rows. Duplicate fingerprints clear on settlement or recovery. The next admission removes completed rows older than the preceding UTC day. Pending rows and inactivity can extend retention. |
| Generate hints or code | [Groq requests](../../backend/app/llm/groq_provider.py) contain catalog facts, examples, constraints, approach and instructions. Code adds the selected language and template. Prompts exclude editor code, tab URL, daily identifier and user IP. Groq may retain content for reliability or abuse monitoring. [Provider data controls](https://console.groq.com/docs/your-data) |
| Save, reveal or delete | [All three levels and the full answer](../../src/hooks/useGuidanceBundle.ts) arrive together, potentially saving an unseen answer. The [workspace](../../src/coachWorkspaceStorage.ts) and daily handle are [encrypted](../../src/localData.ts). The key is separate in IndexedDB in the same profile. The workspace budget is 50 problems and 4 MiB, with 30-day expiry from first save and cleanup during coaching. |
| Revoke consent | Stop sharing cancels panel requests and removes the daily ID while retaining saved work. Forget this problem clears one workspace. Delete all local data also clears consent, theme and key. Already received requests can finish. Local deletion cannot remove provider records. |

**Identity note for the owner.** The public and packaged policy currently says “LeetCoach publishes this free Chrome extension.” LeetCoach is the product and support identity. The publisher display name is **PeterTXYuan**. The owner plans to synchronize the public and bundled wording in the next extension version. Suggested text is “PeterTXYuan publishes LeetCoach, a free Chrome extension for problem-solving practice.” Updating the packaged policy would require a new package version. Neither copy was changed in this documentation pass.

## Reviewer instructions

Leave both credential fields empty. If the [Test instructions tab](https://developer.chrome.com/docs/webstore/cws-dashboard-test-instructions) accepts notes without credentials, paste the walkthrough below. Use the shorter alternative only when needed.

```text
No account or credentials required. Use a fresh Chrome 116+ profile.

1. Open https://leetcode.com/problems/two-sum/ and click LeetCoach. Choose Allow sharing. The first load may take a minute.
2. In Strategies select Approach 2 (One-pass Hash Map). Expand Recognition Signals and Thinking process. Click Get first hint, then Show hint 2.
3. Under Full answer, choose Python and click Generate and reveal answer in Python. No prior Starter code step is required. Check the explanation and both complexities.
4. Expand Starter code for the same approach and Python. Click Show saved code and switch levels 1–3. These reuse the answer request. No regeneration is needed.
5. Check Practice, then Privacy for sharing and deletion controls.

AI is live with shared quotas. If limited, wait until the displayed retry time. Strategies and saved guidance remain usable. Generated code is displayed, never run.
```

### Short alternative

```text
No login. Open https://leetcode.com/problems/two-sum/ and click LeetCoach. Allow sharing. Choose Approach 2 and Get first hint. Under Full answer, generate in Python and check the explanation and complexities. In Starter code, keep Python, show saved code and switch levels 1–3 without a new request. Check Practice and Privacy. Allow a minute for startup and respect any AI retry time.
```

### Additional checks for the owner

- To check the reverse order in a fresh workspace, generate Starter code first. Choose the same strategy and language in Full answer. Reveal the saved answer without another generation. The two selectors are independent.
- Each walkthrough uses normal quota. Never give reviewers a special bypass or keys. If AI is unavailable, wait for capacity before relying on a live demonstration. A cached reveal alone does not establish live provider access.
- Check **Decline → Review sharing → Allow sharing**. In Privacy test **Forget this problem**, **Stop sharing** and **Manage local data → Delete all local data** in a disposable profile.
