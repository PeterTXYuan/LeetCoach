# LeetCoach privacy policy · anonymous Alpha draft

> Historical working notes. The [current policy webpage](privacy/index.html) is the source for the bundled copy and the GitHub Pages site.

**Unpublished.** Before use, the owner must replace every bracketed item and verify the statements against the hosted service and processor settings. See the [release checklist](prelaunch_privacy_storage_report.md).

Operator [legal name and jurisdiction] · Contact [leetcoach.support@gmail.com](mailto:leetcoach.support@gmail.com) · Effective [date] · Service https://leetcoach-alpha.onrender.com · Policy https://petertxyuan.github.io/LeetCoach/privacy/

## You control when coaching connects

LeetCoach helps you practice solving LeetCode problems in a Chrome side panel. It needs no account. We do not sell your data, use advertising or use third-party analytics.

On first use, choose **Allow sharing** or **Decline**. Before permission, the panel makes no tab queries or coaching requests. If you decline, coaching stays disconnected. You can allow sharing later. Your decision applies to this browser profile, this service address and this version of the notice. It stays in effect across panel openings.

After you allow sharing, opening the panel or switching problems can automatically send a problem identifier to LeetCoach. In **Privacy**, choose **Stop sharing** to disconnect and remove the local daily ID. This cancels outstanding requests in the panel and leaves your saved workspaces available for later use. A request that already reached a service may still finish. Closing the panel also stops detection while closed.

## What goes where

| When | What happens and why |
| --- | --- |
| Finding a problem | The panel uses Chrome tab information to recognize an active LeetCode problem and display its title. For example, from a Two Sum problem address it sends only the problem part `two-sum` to the coaching API. That can reveal what you are practicing, including an unsupported problem. The full page address, query, fragment, tab ID and title are excluded from requests. We never read the editor, your code, submissions or page contents. |
| Coaching and practice | The API looks up the problem in our catalog. Practice requests related problems when active, including when a saved Practice tab reopens. Opening a problem link takes you to LeetCode, which handles that visit under its own policies. |
| Requesting hints or code | A request can include the selected approach and, for code, programming language. Only when AI is enabled and you explicitly request new AI help may our server send Groq the relevant catalog description, examples, constraints, approach and teaching instructions. Code requests also include the selected language's catalog submission template. Our prompts exclude the browser URL, client address and daily ID. Generating starter code also generates a full answer. The panel keeps that answer hidden until you ask for it. Regenerating either refreshes both. Switching starter levels uses the same result. |
| Starting the service and checking availability | After consent, a brief request can wake the service before a lookup. The visible panel periodically checks whether AI is enabled and pauses routine checks after inactivity. After a daily limit, it can also ask whether requests can resume, reusing the existing daily ID when available. These checks do not include a problem, approach, language or editor data. They do not contact Groq. |
| Protecting the service | Render and its network providers can see the client IP address, request path (which may include the problem and approach), time, extension origin and technical headers. Hosted AI requests carry a random identifier that rotates on the first AI request each UTC day and a separate random value for each generation action. We use these signals to limit abuse, prevent duplicate charges and enforce budgets. |

## What stays on this device

- LeetCoach stores your theme and permission choice in local browser storage until you change or delete them. The random value inside an allowance stays local.
- Encrypted workspaces can contain problem identifiers, selected section and approach, language and level choices, save and expiry times, hints, starter code and complete answers. Reopening the panel hides optional guidance. Hiding a result keeps the saved copy. The workspace cache holds up to 50 problems and 4 MiB. Older guidance may be removed first. Each workspace expires 30 days after its first save. Cleanup runs during coaching, so expired bytes can remain while the panel is closed or sharing is off.
- Workspaces and the daily ID are encrypted using a key stored separately in this Chrome profile. The ID can remain until the next AI request, revocation or deletion. We provide no cloud workspace sync. Someone with access to your unlocked profile could still use the panel to see saved material.
- In **Privacy**, choose **Forget this problem** and confirm to remove that workspace. Sharing stays on and the current problem loads again. Choose **Delete all local data** and confirm to clear all workspaces, the daily ID, their encryption key, theme and consent. This also stops sharing. You can delete all even if you declined. If deletion cannot be confirmed, retry or remove the extension. Chrome documents removal of extension local storage on uninstall. [Chrome storage](https://developer.chrome.com/docs/extensions/reference/api/storage)

## Service records and retention

Render hosts the HTTPS service and problem catalog. With the AI provider switched off, the service uses neither Groq nor Neon. When the provider is configured, our server may consult Neon to check availability even while generation is paused. These checks do not send prompts to Groq. Neon stores quota records for admitted requests, including attempts that later fail. [Confirm countries, network intermediaries and actual access-log controls.] We use operational records to protect and troubleshoot the service. The application logs operation names, status, latency, and when available usage, warning counts and failure categories. [Confirm who has access, encryption at rest and retention for logs, snapshots and backups.]

The server keeps short-lived aggregate and daily-ID counters for traffic control. They clear on the first request in a new minute bucket or on restart. For accepted AI work, Neon stores a shared network bucket, a keyed digest of the daily ID, a digest of the action identifier, time, operation type, pending status, token and cost accounting. These pseudonymous records can link requests. A keyed fingerprint of the generation request prevents simultaneous duplicates and is cleared at settlement or operator recovery. The action digest remains until the row expires to prevent replay. The usage database excludes raw addresses, daily IDs, problem names, prompts and answers.

The next successful AI admission removes completed rows older than the previous UTC day. When idle, the service can keep records longer. Interrupted pending reservations remain until resolved. [Confirm maximum idle retention, recovery procedure and backup expiry.] Deleting local data does not delete service records.

Groq may temporarily retain inference inputs and outputs for reliability or abuse monitoring for up to 30 days, or longer if required by law. [Confirm the organization's actual settings, terms, processing locations and any differences.] [Groq data controls](https://console.groq.com/docs/your-data)

## Your requests and our commitments

Contact [leetcoach.support@gmail.com](mailto:leetcoach.support@gmail.com) about access, correction, deletion or other privacy questions. We may be unable to identify an activity record without further context. Please avoid sending code, secrets or unnecessary browsing history. We use Gmail for support. [Confirm correspondence retention, rights, applicable regions, age limits and any transfer safeguards.]

LeetCoach uses information from Google APIs in accordance with the Chrome Web Store User Data Policy and its Limited Use requirements. We limit use and sharing to providing and protecting coaching and complying with applicable law. We do not use this data for advertising, credit decisions or unrelated profiling. [Owner to confirm and publish this commitment on the extension website after verifying processor and human-access controls.] [Chrome Limited Use](https://developer.chrome.com/docs/webstore/program-policies/limited-use)
