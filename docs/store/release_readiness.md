# LeetCoach 0.1.1 · Unlisted Alpha release readiness

**Release ZIP verified locally. Hold Store upload and submission.** The package includes the owner-selected Lift bird, the offline policy and the official support address. The five Store screenshots and the GitHub Pages site are separate local deliverables.

[Branding preview](branding-preview.png) | [Screenshot gallery and icon](assets.md) | [Submission guide](submission_guide.md)

Publisher **LeetCoach** · English · Education · Free · Unlisted · Chrome 116+ · Manifest V3

Prepared against `186894e1665eb2667353bf854cc926aa457eaaef` plus local release changes. This extension release leaves the catalog, server code, production settings, access controls and ledger state unchanged. The approved name, UI, 1,005 problems and linked guidance remain in place.

## Files for the owner

| Deliverable | Location | Status |
| --- | --- | --- |
| Store package | `artifacts/store/LeetCoach-0.1.1.zip` | Use only this ZIP after separate approval. The adjacent SHA-256 file stays local. |
| Release builder | [scripts/package_store.py](../../scripts/package_store.py) | Validates icons against the approved master, checks the hosted bundle and writes a reproducible ZIP. |
| Policy | [Standalone source](../privacy/index.html) and `artifacts/store/pages/privacy/index.html` | Byte-identical to the bundled offline policy. The separate gh-pages branch serves just this page. |
| English listing | [listing.md](listing.md) | Short and detailed copy, feature summary, support text, independent status and category. |
| Dashboard answers | [disclosures_and_review.md](disclosures_and_review.md) | Permissions, data handling, certifications to confirm and reviewer walkthrough. |
| Artwork | [assets.md](assets.md) | [Store icon](../../public/icons/128.png) and five 1280 x 800 RGB screenshots, separate from the ZIP. |
| Instructions | [submission_guide.md](submission_guide.md) | Build, stage Pages, obtain the ID, test, cut over, submit and publish under separate approvals. |

**Public policy URL** — https://petertxyuan.github.io/LeetCoach/privacy/

**Public contact** — [leetcoach.support@gmail.com](mailto:leetcoach.support@gmail.com)

## Build and security review

The final ZIP is **102,440 bytes**. Its SHA-256 is `6372a7964d2d4fafa6803e9fe5b4ae6ef6ac647e8fd93c6a9e62714f19cbf3ea`. Retain this local package and digest until the upload decision. A new build with different source or tools requires another check.

- The manifest uses a local module worker, a toolbar action and a local side panel. It requests only `sidePanel`, `storage`, `https://leetcode.com/*` and `https://leetcoach-alpha.onrender.com/*`. There is no broad tabs permission, page injection, credential, cookie or history permission. The [side panel API](https://developer.chrome.com/docs/extensions/reference/api/sidePanel) supports the open action from Chrome 116. The minimum was declared, not physically tested on 116.
- The extension CSP permits scripts only from the package, denies objects and limits connections to the Render origin. Executable code is local. Responses and example code are displayed as text. The service fetch path checks consent, omits credentials, disables caching, forbids redirects and suppresses referrers. Review found no embedded credentials, loopback endpoints, legacy solution endpoints, source maps, external script loads or dynamic evaluation in the built code. Pattern scans cannot prove absence of every defect.
- The 11 entries are the root manifest, worker, panel HTML and JS, one hashed stylesheet, offline policy, four PNGs and `THIRD_PARTY_NOTICES.txt`. No environment file, private key, database, catalog dumps, raw AI drafts, tests, documentation tree, development server or dependency folder is packaged. No Store key or update URL is embedded.
- The notice includes the complete matching MIT text for React and React DOM 19.2.7 and Scheduler 0.27.0, plus the Vite 6.4.6 module preload helper notice. The lockfile dependency set did not change. The clean install audit reported zero known npm vulnerabilities at test time. Recheck for advisories before release.
- The packaged local policy is available before consent and from Privacy without opening an external site. The HTML has no JavaScript, forms, fonts fetched from the network, analytics or remote media. Only deliberate external links leave the page. Verify the published site separately.

## Completed verification

| Check | Result |
| --- | --- |
| Backend regression suite | Earlier release preparation discovered 217 tests. 212 passed under Linux and five platform-specific cases passed separately through Windows/WSL. The isolated release database digest was unchanged. No backend changes or repeat backend run during branding. |
| Catalog | The backend tests verified the reference release with 1,005 real problems, 1,400 approaches and 4,020 language contexts. No production database was opened for this milestone. |
| Frontend | 171 tests passed across 11 files in a clean install. Local and hosted production builds passed. |
| ZIP reproducibility | Workspace and clean-install builds produced identical ZIP bytes, including the final policy wording. CRC, path, reference, pin, icon, metadata, disclosure and exclusion checks passed. |
| Icon and layout checks | Four transparent PNGs match the master exports and have clear outer margins. Area sampling avoids a halo. A single nearly invisible pixel at x=15, y=25 in the initial 128 px export was excluded to keep 16 px of padding. Both themes were inspected. The header remained 36 CSS px tall at 320, 340, 360, 361, 400 and 484 px without horizontal overflow. |
| Store images | Five final PNGs were inspected at half size. All have opaque RGB pixels and square corners. Static catalog scenes used isolated fixtures. The captures issued no AI requests. [Capture details](assets.md) |
| Browser rehearsal | Headless Chrome for Testing 159 loaded the unpacked worker and panel document from the package in two isolated profiles. External traffic was intercepted with test fixtures. Decline and local policy access generated no coaching requests. Consent, independent handles, encrypted records, Practice, revocation and deletion passed. The policy fit at 320 and 810 px in both themes. |
| Upgrade and errors | A same-path unpacked 0.1.0 → 0.1.1 rehearsal retained saved guidance and consent. The stale Level 1 alert stayed hidden, levels and answer reused one bundle, full disclosure stayed deliberate, and a mocked 429 preserved usable content. A second profile remained independent. The browser rehearsal used the extracted release ZIP and simulated service responses. |
| Six-client quota rehearsal | A disposable PostgreSQL ledger with simulated time and token usage admitted 60 hints and 40 linked requests, enforced per-handle limits, denied request 101 globally and admitted a request on the next UTC day. All 100 earlier attempts settled. The broader tests cover concurrency, provider cooldown, restarts and budget exhaustion. No Groq or production Neon call was used. |

**Operating limits preserved.** The approved configuration is 100 requests per UTC day across the service, ten hints and ten linked requests per daily client handle, three global and two client requests per rolling minute, one pending request, and 8,000 tokens per minute. Token and spending ceilings still apply. Six clients can collectively request 120 actions, so the service cannot guarantee each client their maximum. The ledger remains paused under the owner's instruction. These are the approved settings, not a fresh readback from Render.

## Remaining gates and decisions

1. **Owner confirmations.** Review the screenshots, verify inbox delivery and monitoring, and confirm publisher details, territories, processor terms, log/backup retention and the Limited Use assurances. Recheck the policy date before publication. Changes to the bundled policy require rebuilding the ZIP.
2. **Public policy and publisher setup.** Recheck anonymous HTTPS access and contact links before submission. Verify the publisher account, email and two-step verification. Any required registration payment needs separate approval.
3. **Concrete rights and availability decisions.** The [existing content review](../prelaunch_content_rights_audit.md) still records unresolved distribution evidence for catalog content and possible name confusion. The name and catalog stay unchanged. Confirm a basis for the [Store rights declaration](https://developer.chrome.com/docs/webstore/program-policies/terms) covering server-delivered content and listing artwork. Keep the independent status visible. With the provider configured and ledger paused, controls may show an unavailable response. Confirm this experience and the disclosure before submitting. Do not enable generation for review without separate approval.
4. **Official identity.** The current Windows unpacked ID cannot be assumed for the Store. Obtain approval for the draft upload, then verify the official ID and request authorization for the single-origin Render cutover. The current unpacked ID will disconnect. Users switching IDs should expect new consent and empty local storage.
5. **Manual tests.** Check the real toolbar action, native panel docking and resizing, actual site-permission prompts, keyboard navigation, an ordinary user profile, live static coaching on the approved Store origin, production network trace and deletion in two profiles. Verify the first signed install and later same-item Store update when available. Headless page tests do not establish Store signing or native toolbar behavior.
6. **Release controls.** Confirm free Unlisted visibility, country selection, final screenshots, support link and deferred publishing. Require separate approval for submission, publication and any future AI activation. Unlisted links can be forwarded. This is not six-person access control.

## Quick handoff

- [x] Add the support address, integrate Lift, stage the policy, prepare screenshots and verify the final ZIP.
- [ ] Resolve the rights and availability decisions and verify contacts.
- [ ] Approve a draft upload, verify the official ID, then approve the Render cutover and manual smoke test.
- [ ] Review the dashboard, approve submission with deferred publication and separately approve distribution.

Use the [ordered runbook](submission_guide.md) for exact commands. Earlier 0.1.0 packaging instructions and trial ceilings are historical.
