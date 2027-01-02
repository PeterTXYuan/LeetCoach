# LeetCoach v0.1.1 · Unlisted submission guide

**Save draft only.** Use the existing item in the [Developer Dashboard](https://chrome.google.com/webstore/devconsole) under **PeterTXYuan**. The ZIP is already uploaded, the production origin is configured, the privacy policy is live and the owner has tested AI generation. Do not create another item or change the package, API settings or ledger.

Keep the local worksheet `artifacts/store/LeetCoach-0.1.1-Store-fields.txt` open beside the dashboard. It contains Windows paths and is intentionally excluded from Git. The [readiness report](release_readiness.md) distinguishes previous tests from the remaining owner checks.

## 1. Store listing

1. Confirm the existing item, version **0.1.1** and publisher display name **PeterTXYuan**. Keep the verified publisher account secured with two-step verification. Check that the support mailbox receives mail.
2. Use the [English copy](listing.md). Check the manifest name and summary. Paste the detailed description, select **Education**, set English and leave mature content unchecked.
3. Use the [128 px bird icon](../../public/icons/128.png) and [five screenshots in order](assets.md#upload-order). The AI example replaces the generic welcome scene. Skip the optional tiles, video, homepage and official site.
4. Use **leetcoach.support@gmail.com** and **https://petertxyuan.github.io/LeetCoach/privacy/#contact**. Save the draft. Check that the support link opens the contact section.

## 2. Privacy practices

1. Paste the [single purpose, permission reasons and remote code answer](disclosures_and_review.md#privacy). Use the combined host explanation if there is only one field.
2. Check the [data categories](disclosures_and_review.md#data-usage) against the actual form. Remote code is **No**. The panel displays generated examples as text.
3. Enter **https://petertxyuan.github.io/LeetCoach/privacy/**. See the [policy comparison](disclosures_and_review.md#disclosure-cross-check) for the publisher wording scheduled for the next version. Verify processor settings and retention before making any certifications. Leave unresolved attestations for the owner.

## 3. Distribution

| Field | Choice |
| --- | --- |
| Price | Free |
| Visibility | Unlisted |
| Territories | Select only regions the owner has cleared for operation and support. |
| Installation | No login, invitation code or reviewer bypass. Anyone with the link can install and forward it once published. |

Check the selected visibility before saving. Keep the installation link out of the public repository and listing. [Chrome distribution guidance](https://developer.chrome.com/docs/webstore/cws-dashboard-distribution)

## 4. Test instructions

Leave credentials blank. Use the [reviewer walkthrough](disclosures_and_review.md#reviewer-instructions) where the dashboard allows notes. The normal path uses one hint set and one linked generation. The answer-first check also covers starter reuse. Allow for host startup and shared capacity. Never bypass a limit or disclose credentials.

## 5. Owner decision

- Verify the dashboard preview, contact links, asset order, actual permissions, AI availability wording and territories. Confirm content and distribution rights before signing any declaration. **Stop at the saved draft.**
- Only after separate submission approval, turn off automatic publishing when submitting for review. Confirm deferred publication in the dashboard. Google documents a 30-day publication window following approval. [Publishing controls](https://developer.chrome.com/docs/webstore/publish)
- Obtain separate publication approval. Once released, verify the signed extension in a fresh profile before sharing its link. Check consent, toolbar opening, panel layout, coaching, Practice and deletion. Verify an update on the same item when one exists.

## Maintenance reference

<details>
<summary>Future package checks and privacy-only Pages staging</summary>

Run only for an authorized future release in an isolated checkout. Preserve the current ZIP reference. The reference environment used Node 22.13.1, npm 11.7.0, Python 3.13.7 and Pillow 11.2.1. Install only in a clean build environment. If the approved Pillow dependency is absent, use a compatible patched version in an isolated Python environment and recheck image output.

```powershell
npm.cmd ci --ignore-scripts --no-audit --no-fund
if ($LASTEXITCODE) { throw "Dependency install failed" }
npm.cmd test
if ($LASTEXITCODE) { throw "Regression failure" }
npm.cmd audit --audit-level=low
if ($LASTEXITCODE) { throw "Review dependency advisories" }

# The build checks public/icons against the approved master in design/logo-concepts.
# It leaves the installed dist-beta directory untouched.
py -B scripts/package_store.py
if ($LASTEXITCODE) { throw "Release build failed. Do not use an older ZIP." }
$version = (Get-Content -Raw public/manifest.json | ConvertFrom-Json).version
$zip = "artifacts/store/LeetCoach-$version.zip"
py -B -m zipfile -t $zip
if ($LASTEXITCODE) { throw "Archive check failed" }
py -B -m zipfile -l $zip
$actual = (Get-FileHash -Algorithm SHA256 $zip).Hash
if ($actual -ne ((Get-Content -Raw "$zip.sha256") -split '\s+')[0]) { throw "Digest mismatch" }
```

Verify the manifest at the ZIP root, only the expected 11 entries, approved icons, complete license notice, local policy link and absence of placeholders. Check the build twice for the same hash. Record the source revision and final checksum privately. Keep the digest sidecar and local files outside any future upload. [Chrome package rules](https://developer.chrome.com/docs/webstore/prepare)

### Privacy-only GitHub Pages publishing

The public site serves **https://petertxyuan.github.io/LeetCoach/privacy/**. Do not serve the repository root or all of `docs/`. That would expose internal reports and screenshots alongside the policy. The verified local site is in `artifacts/store/pages/`. To restage it in an empty directory, use these commands.

```powershell
$site = Join-Path $env:TEMP ("leetcoach-pages-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path "$site/privacy" | Out-Null
Copy-Item -LiteralPath docs/privacy/index.html -Destination "$site/privacy/index.html"
if (-not (Select-String -LiteralPath "$site/privacy/index.html" -SimpleMatch -Pattern "mailto:leetcoach.support@gmail.com" -Quiet)) { throw "Check the public contact link" }
Get-ChildItem -Path $site -Recurse -File
```

Use the root of the isolated `gh-pages` branch for **PeterTXYuan/LeetCoach**. Its entire tree must consist of `privacy/index.html` and an empty `.nojekyll` marker. No site generator or separate assets are needed. Updates require a separately authorized push to that branch. Never merge the application tree into it. Verify the HTTPS URL and `#contact` in a signed-out browser, without downloads or login. Check the public and bundled text against the source. If project visibility or Pages eligibility changes, confirm the URL remains available before submission. [Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [GitHub Pages IP logging](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

**Identity continuity** · Keep the same item for updates. Increase the version for a replacement package. For local identity checks, place only the public key in a disposable unpacked manifest and compare the resulting ID with the dashboard. Keep keys out of uploads. Preserve the backend’s exact single allowed origin. Switching IDs yields separate consent and storage. [Chrome extension identity](https://developer.chrome.com/docs/extensions/reference/manifest/key)

</details>
