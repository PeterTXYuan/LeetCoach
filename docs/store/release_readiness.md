# LeetCoach v0.1.1 · Limited Alpha

**Existing Store draft · Free · Unlisted · English · Education · Chrome 116+**

Publisher **PeterTXYuan** · [leetcoach.support@gmail.com](mailto:leetcoach.support@gmail.com) · [Public policy](https://petertxyuan.github.io/LeetCoach/privacy/)

The official-ID extension has passed owner testing with live AI. The Store draft is awaiting submission. Google has not approved or published the item. Keep distribution links out of public documentation.

## Review package

| Item | Current state |
| --- | --- |
| Archive | `artifacts/store/LeetCoach-0.1.1.zip` is the local reference for the existing draft. No new upload. The [builder](../../scripts/package_store.py) is for future releases. |
| Identity | The production API accepts the official origin. The owner tested the unpacked official-ID build. An actual Store-signed install and update remain untested. |
| AI | Neon admission was resumed. Production reported hints and linked guidance available. The owner confirmed working generation in Chrome. Capacity varies by time and client. |
| Store fields | [English listing](listing.md) · [Privacy and test instructions](disclosures_and_review.md) · [Distribution and workflow](submission_guide.md) · Local worksheet at `artifacts/store/LeetCoach-0.1.1-Store-fields.txt`. |
| Presentation | [Five recommended scenes](assets.md#upload-order) include a new offline example of Starter code and Full answer from the release ZIP. The original welcome scene remains available. |

## Documentation verification

- An anonymous HTTPS GET returned 200. The [policy source](../privacy/index.html), public HTML and packaged offline HTML matched byte for byte. The [disclosure review](disclosures_and_review.md#disclosure-cross-check) records the publisher wording planned for the next version.
- The read-only local release catalog contained 1,005 problems, 1,400 approaches and 4,020 submission templates, with 1,005 per language. The Alpha supports Python, Java, JavaScript and C++.
- An isolated Chrome session opened Two Sum, chose Approach 2, selected Python Level 3 and explicitly revealed the matching saved answer. The two views used one intercepted guidance request. Production AI was not called for the screenshots. No claims of algorithmic correctness follow from these checks.

## Build and security review

The final ZIP is **102,440 bytes**. Its SHA-256 is `6372a7964d2d4fafa6803e9fe5b4ae6ef6ac647e8fd93c6a9e62714f19cbf3ea`. Retain this exact local package and digest as the draft reference. A new build with different source or tools requires another check.

- The manifest uses a local module worker, a toolbar action and a local side panel. It requests only `sidePanel`, `storage`, `https://leetcode.com/*` and `https://leetcoach-alpha.onrender.com/*`. There is no broad tabs permission, page injection, credential, cookie or history permission. The [side panel API](https://developer.chrome.com/docs/extensions/reference/api/sidePanel) supports the open action from Chrome 116. The minimum was declared, not physically tested on 116.
- The extension CSP permits scripts only from the package, denies objects and limits connections to the Render origin. Executable code is local. Responses and example code are displayed as text. The service fetch path checks consent, omits credentials, disables caching, forbids redirects and suppresses referrers. Review found no embedded credentials, loopback endpoints, legacy solution endpoints, source maps, external script loads or dynamic evaluation in the built code. Pattern scans cannot prove absence of every defect.
- The 11 entries are the root manifest, worker, panel HTML and JS, one hashed stylesheet, offline policy, four PNGs and `THIRD_PARTY_NOTICES.txt`. No environment file, private key, database, catalog dumps, raw AI drafts, tests, documentation tree, development server or dependency folder is packaged. No Store key or update URL is embedded.
- The notice includes the complete matching MIT text for React and React DOM 19.2.7 and Scheduler 0.27.0, plus the Vite 6.4.6 module preload helper notice. The lockfile dependency set did not change. The clean install audit reported zero known npm vulnerabilities at test time. Recheck for advisories before release.
- The packaged local policy is available before consent and from Privacy without opening an external site. The HTML has no JavaScript, forms, fonts fetched from the network, analytics or remote media. Only deliberate external links leave the page. The public page was also checked separately.

## Release verification

| Check | Result |
| --- | --- |
| Backend regression suite | 217 distinct tests passed across runs. The isolated Linux run passed 209, including PostgreSQL ledger tests. Three evaluation tests required a populated SQLite catalog and passed on rerun with a disposable release copy. Five skipped sandbox cases passed separately through Windows/WSL. These tests do not establish the correctness of arbitrary AI answers. |
| Catalog | The backend tests verified the reference release with 1,005 real problems, 1,400 approaches and 4,020 language contexts. No production database was opened for this milestone. |
| Frontend | Reconfirmed 171 passing tests across 11 files in a clean install. Local and hosted production builds passed. |
| ZIP reproducibility | An isolated clean-install rebuild matched the existing v0.1.1 archive byte for byte, including the bundled policy. CRC, path, reference, pin, icon, metadata, disclosure and exclusion checks passed. |
| Icon and layout checks | Four transparent PNGs match the master exports and have clear outer margins. Area sampling avoids a halo. A single nearly invisible pixel at x=15, y=25 in the initial 128 px export was excluded to keep 16 px of padding. Both themes were inspected. The header remained 36 CSS px tall at 320, 340, 360, 361, 400 and 484 px without horizontal overflow. |
| Store images | The original five PNGs were inspected at half size. All have opaque RGB pixels and square corners. Static catalog scenes used isolated fixtures. The captures issued no AI requests. [Capture details](assets.md) |
| Browser rehearsal | Headless Chrome for Testing 159 loaded the unpacked worker and panel document from the package in two isolated profiles. External traffic was intercepted with test fixtures. Decline and local policy access generated no coaching requests. Consent, independent handles, encrypted records, Practice, revocation and deletion passed. The policy fit at 320 and 810 px in both themes. |
| Upgrade and errors | A same-path unpacked 0.1.0 → 0.1.1 rehearsal retained saved guidance and consent. The stale Level 1 alert stayed hidden, levels and answer reused one bundle, full disclosure stayed deliberate, and a mocked 429 preserved usable content. A second profile remained independent. The browser rehearsal used the extracted release ZIP and simulated service responses. |
| Six-client quota rehearsal | A disposable PostgreSQL ledger with simulated time and token usage admitted 60 hints and 40 linked requests, enforced per-handle limits, denied request 101 globally and admitted a request on the next UTC day. All 100 earlier attempts settled. The broader tests cover concurrency, provider cooldown, restarts and budget exhaustion. No Groq or production Neon call was used. |

## Capacity and release decisions

The approved limits are 100 generation requests per UTC day across the service, ten hint sets and ten linked generations per daily client handle, three global and two client requests per rolling minute, one pending request and 8,000 tokens per minute. Token, spending and provider limits can bind earlier. These are operating settings, not guaranteed individual allowances or a fresh Render environment readback.

1. **Identity and disclosures** · Confirm the display name, monitored inbox, territories, processor settings, log and backup retention and the Limited Use declarations. Keep the v0.1.1 policy copies identical and synchronize the publisher wording in the next version.
2. **Content** · The [rights review](../prelaunch_content_rights_audit.md) records outstanding distribution evidence for some content and possible name confusion. Confirm the basis for the [Store rights declaration](https://developer.chrome.com/docs/webstore/program-policies/terms), including server content and artwork. Keep the independent status visible.
3. **Owner review** · Review the proposed images, exact fields and final dashboard preview. A forwardable Unlisted link does not restrict access to a fixed tester count. Leave the draft unsubmitted until separately approved.
4. **Later verification** · Use deferred publishing if approved for submission. After separate release authorization, test a Store-signed install in a clean profile and a subsequent same-item update. Keep normal access and cost controls in effect throughout.

Use the [submission guide](submission_guide.md) for the remaining dashboard steps.
