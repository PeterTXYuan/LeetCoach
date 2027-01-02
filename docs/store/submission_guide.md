# LeetCoach · Unlisted submission runbook

**Future actions only.** Nothing here grants permission to purchase, publish a site, upload, deploy, submit, release or activate AI. The [readiness report](release_readiness.md) lists current evidence and blockers. Keep the daily ledger paused.

## 1. Complete the owner inputs

- Check the [approved Lift icon and five screenshots](assets.md) at full and reduced size. Keep the masters outside the package.
- Verify that [leetcoach.support@gmail.com](mailto:leetcoach.support@gmail.com) receives mail and that someone monitors it. Check the contact link in [the policy](../privacy/index.html) against [the listing](listing.md). Update the policy date if needed. Check the operator's processor settings, access, logs and backup retention before making the declaration.
- Confirm that you can make the Store rights declaration for the name, content, assets and linked service. Keep all 1,005 problems and the current operating limits. A forwardable link cannot enforce a six-person limit. Decide which countries to serve and confirm the availability wording for review.
- Use a secured publisher account named **LeetCoach** with two-step verification and verified contact email. Confirm ownership and recovery access. Stop if a registration payment is needed until explicitly approved. [Register](https://developer.chrome.com/docs/webstore/register) · [Account setup](https://developer.chrome.com/docs/webstore/set-up-account) · [Security](https://developer.chrome.com/docs/webstore/program-policies/two-step-verification)

## 2. Stage the policy and build

Use PowerShell in a clean checkout **containing the reviewed local changes**. No application secrets or service credentials are needed. The reference environment used Node 22.13.1, npm 11.7.0, Python 3.13.7 and Pillow 11.2.1. Install only in a clean build environment. If the approved Pillow dependency is absent, use a compatible patched version in an isolated Python environment and recheck image output.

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

Verify the manifest at the ZIP root, only the expected 11 entries, approved icons, complete license notice, local policy link and absence of placeholders. Check the build twice for the same hash. Record the source revision and final checksum privately. Only the logo-bearing ZIP goes into the package upload. No hash sidecar, repository folders or loose `dist` directories. [Chrome package rules](https://developer.chrome.com/docs/webstore/prepare)

### Privacy-only GitHub Pages publishing

Target **https://petertxyuan.github.io/LeetCoach/privacy/**. Publish a minimal project site. Do not serve the repository root or all of `docs/`. That would expose internal reports and screenshots alongside the policy. The verified local site is in `artifacts/store/pages/`. To restage it in an empty directory, use these commands.

```powershell
$site = Join-Path $env:TEMP ("leetcoach-pages-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path "$site/privacy" | Out-Null
Copy-Item -LiteralPath docs/privacy/index.html -Destination "$site/privacy/index.html"
if (-not (Select-String -LiteralPath "$site/privacy/index.html" -SimpleMatch -Pattern "mailto:leetcoach.support@gmail.com" -Quiet)) { throw "Check the public contact link" }
Get-ChildItem -Path $site -Recurse -File
```

Use the root of the isolated `gh-pages` branch for **PeterTXYuan/LeetCoach**. Its entire tree must consist of `privacy/index.html` and an empty `.nojekyll` marker. No site generator or separate assets are needed. Updates require a separately authorized push to that branch. Never merge the application tree into it. Verify the HTTPS URL and `#contact` in a signed-out browser, without downloads or login. Check the public and bundled text against the source. If project visibility or Pages eligibility changes, confirm the URL remains available before submission. [Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [GitHub Pages IP logging](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

## 3. Establish the official identity

1. **Only with upload approval**, open the [Developer Dashboard](https://chrome.google.com/webstore/devconsole), select the LeetCoach publisher, choose New item and upload the checked ZIP. Save it as a draft. Do not submit. If a draft already exists, update that same item. Bump the version before every subsequent upload.
2. Record the dashboard item ID, exactly 32 lowercase letters a–p. In Package → View public key, copy the public key body without headers, footers or whitespace. Never request or distribute a private signing key. [Chrome ID instructions](https://developer.chrome.com/docs/extensions/reference/manifest/key)
3. In a disposable profile, extract the final ZIP to a new test folder. Add the public key only to that folder's manifest as `"key"`. Load unpacked and compare the displayed ID with the dashboard. Never edit the approved ZIP or add the QA key to the release. Try the same procedure in a second clean profile. Disable the older copy in those profiles.
4. Record the current unpacked ID locally before cutover. Existing consent, encryption keys and saved guidance are local to that ID and profile. New Store installs must consent again and will start empty. Do not transfer browser keys or claim seamless data migration. For same-item upgrades, preserve the Store ID and test saved state.
5. **Only with separate Render approval**, change the single `LEETCOACH_EXTENSION_ID` value to the new ID without the scheme. Keep exact-origin CORS, origin validation, host permissions, CSP, all quotas, provider settings and the paused ledger. Deploy once. Do not set a wildcard or treat extension origin as authentication. The old unpacked ID will lose backend access. Restore the previous ID and redeploy only under an approved rollback.
6. After cutover check the new ID with the non-generating requests below. Test two clean profiles, light and dark themes, site permissions, the toolbar action, consent, navigation, static coaching, Practice, policy access, deletion and restart. Verify old and unrelated origins are rejected. Use mocks for generated content. The official Store-signed update remains a later test.

```powershell
$id = Read-Host "Official Chrome Web Store ID"
if ($id -cnotmatch '^[a-p]{32}$') { throw "Invalid ID" }
$api = "https://leetcoach-alpha.onrender.com/api"
$origin = "chrome-extension://$id"
$headers = @{Origin=$origin}
$analysis = Invoke-WebRequest -UseBasicParsing -Uri "$api/problems/two-sum" -Headers $headers -TimeoutSec 110
if ($analysis.StatusCode -ne 200 -or $analysis.Headers['Access-Control-Allow-Origin'] -ne $origin) { throw "Origin mismatch" }
Invoke-RestMethod -Uri "$api/problems/two-sum/related" -Headers $headers
$preflight = Invoke-WebRequest -UseBasicParsing -Uri "$api/ai/availability?quota=true" -Method Options -Headers @{
    Origin=$origin
    "Access-Control-Request-Method"="GET"
    "Access-Control-Request-Headers"="X-LeetCoach-Install"
}
if ($preflight.Headers['Access-Control-Allow-Origin'] -ne $origin) { throw "Preflight mismatch" }
$state = Invoke-RestMethod -Uri "$api/ai/availability?quota=true" -Headers @{
    Origin=$origin
    "X-LeetCoach-Install"=[guid]::NewGuid().ToString("N")
}
if ($state.ai -ne 'off' -and ($state.quota.hint -ne $false -or $state.quota.linked -ne $false)) { throw "Expected blocked AI" }
$old = Read-Host "Previous unpacked ID"
if ($old -cnotmatch '^[a-p]{32}$') { throw "Invalid previous ID" }
foreach ($other in @($old,'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa')) {
    if ($other -eq $id) { continue }
    $status = curl.exe --silent --show-error --output NUL --write-out "%{http_code}" -H "Origin: chrome-extension://$other" "$api/problems/two-sum"
    if ($status -ne "403") { throw "Unexpected origin accepted or check failed" }
}
```

The read-only availability response shows effective availability. It does not independently prove the database pause bit. Never use a hint or guidance POST as a health test.

## 4. Complete the dashboard

1. Fill Store listing with [the English copy](listing.md), Education, `leetcoach.support@gmail.com`, verified support URL, final 128 px icon and the five [approved-format screenshots](assets.md#upload-order) in order. Check content rating and audience. Avoid claims of active AI while paused.
2. Complete Privacy practices using [the disclosures](disclosures_and_review.md). Enter the live policy URL, permissions, single purpose, remote-code answer and data categories. The publisher reviews and certifies the final answers.
3. Choose **Free → Unlisted** and the approved regions. Verify the displayed visibility explicitly. Anyone with the URL can install and forward it. There is no six-user access restriction. [Distribution options](https://developer.chrome.com/docs/webstore/cws-dashboard-distribution)
4. Add the walkthrough from [reviewer instructions](disclosures_and_review.md#reviewer-instructions). Provide no credentials, tokens or special reviewer bypass. Recheck normal-user access from the new ID and confirm the visible state matches the copy.
5. Save the draft and review the exact package hash, ID, policy address, screenshots, country list, consent and availability. **Stop for submission approval.**
6. Only after approval, disable automatic publication after review and submit for review. Verify deferred publishing. After approval Google currently allows up to 30 days to publish before the item returns to draft. [Publication controls](https://developer.chrome.com/docs/webstore/publish)
7. **Wait for separate publication approval.** Verify the installed Store build on two devices before sharing the link. Confirm the ID, clean-profile consent, real toolbar, static API and restart. Test the next signed update on the same item. Do not resume generation as part of publishing.
