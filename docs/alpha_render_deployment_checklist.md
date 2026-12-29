# Render Free Alpha checklist

**PM-approved Docker milestone · Manual setup only · AI off**

## First release with AI off

1. **Use the approved source.** Select `PeterTXYuan/LeetCoach` on `master`. Check the [Docker results and consent](alpha_render_implementation_report.md#docker-desktop-verification). Confirm the public API, [content rights](prelaunch_content_rights_audit.md), privacy policy and processor settings before sharing. Use a Git checkout so the root `.gitattributes` keeps `backend/deploy/build.sh` in Linux LF format. Never upload the developer database or local .env.
2. **Get the actual Chrome ID before creating the service.** For a local rehearsal, run the following in PowerShell at the repository root. This temporary origin uses a reserved domain. Do not grant sharing or try to connect until step 6.

```powershell
npm.cmd ci
$env:LEETCOACH_API_ORIGIN = "https://alpha-setup.invalid"
npm.cmd run build:beta
(Resolve-Path .\dist-beta).Path
```

   Open `chrome://extensions`, enable **Developer mode**, click **Load unpacked**, and select that `dist-beta` directory. Copy the ID beneath LeetCoach. It must be 32 lowercase letters from a through p, without `chrome-extension://` or a trailing slash. Rebuild in the same directory. A separately loaded unpacked copy can have a different ID. For a future shared release, verify the single stable distribution ID before testing with friends. Do not broaden CORS. No upload or publication is needed for the local rehearsal. [Load unpacked](https://developer.chrome.com/docs/extensions/get-started/tutorial/hello-world) · [Stable extension ID](https://developer.chrome.com/docs/extensions/reference/manifest/key)
3. **Create one Web Service when authorized.** In a dedicated Hobby workspace select **New → Web Service → Git Provider**, then the repository and branch in step 1. Use the settings below. Verify the cost estimate is $0, including add-ons. Prefer no payment method where allowed. Stop if the account would permit unwanted overages. Render bills some excess usage when a payment method is present. [Free limits](https://render.com/docs/free) · [Docker settings](https://render.com/docs/docker) · [Root directory](https://render.com/docs/monorepo-support)

| Render setting | Value |
| --- | --- |
| Name and region | Choose an available name and a region close to testers and the planned Neon region |
| Runtime and instance | Docker · Free · one instance |
| Root Directory | `backend` |
| Dockerfile Path and Docker Build Context | `./Dockerfile` and `.` relative to that root |
| Docker Command and pre-deploy command | Leave blank. Use the image startup command. |
| Health Check Path | Leave blank for [TCP checks](https://render.com/docs/health-checks). The hosted profile blocks HTTP probes at `/health` and `/ready`. |
| Port | Leave the [Render default](https://render.com/docs/web-services). The image binds `0.0.0.0:$PORT`. |
| [Auto-Deploy](https://render.com/docs/deploys) | Off |
| Extras | No disk, Render database, paid service or keep-alive job |

4. **Set exactly these three variables.** Replace the ID placeholder. The Dockerfile already supplies `LEETCOACH_ENV=beta`, `LEETCOACH_HOSTING=render` and `LEETCOACH_RELEASE_DB=/release/catalog.db`. Leave all Groq, Neon, budget, proxy, development database and legacy route variables unset. Do not import the complete example file. Confirm Free once more before clicking **Deploy Web Service**. Disabling auto-deploy controls subsequent releases.

```dotenv
LEETCOACH_EXTENSION_ID=<actual Chrome extension ID>
LEETCOACH_RELEASE_SHA256=e5a2190b88ec6543420b4c8adc97dae1bece31e0a1f730ae29a38be19a3d4e06
LEETCOACH_LLM_PROVIDER=off
```

The value above is the **catalog file SHA-256** for this exact Docker build. Recheck after changes from a trusted checkout with `docker build --platform linux/amd64 -t leetcoach:render-alpha-local ./backend` and `docker run --rm --network none leetcoach:render-alpha-local sha256sum catalog.db`. On mismatch, stop and compare artifacts. Never bypass the startup check or accept the remote hash without independent verification.

5. **Verify the initial deployment.** Compare the logged catalog hash. Expect 1,005 problems, 1,400 approaches and 4,020 contexts. Copy the exact HTTPS service URL from Render, with no trailing slash. Test the three reads below. The first can take about a minute after idle sleep. Expect `ai = off` and `two-sum` twice. Confirm `/docs`, `/ready` and `/health` return 404. Inspect logs for raw slugs, headers or credentials. [Free service wake behavior](https://render.com/docs/free)

```powershell
$origin = "https://<actual-service-name>.onrender.com"
(Invoke-RestMethod "$origin/api/ai/availability" -TimeoutSec 100).ai
(Invoke-RestMethod "$origin/api/problems/two-sum").slug
(Invoke-RestMethod "$origin/api/problems/two-sum/related").slug
```
6. **Rebuild against the real host.** Run the following from the same shell and directory. Click **Reload** on LeetCoach at `chrome://extensions`, verify the ID still matches, then reopen the panel. Confirm that the consent card displays the real host. Test decline, opt-in, static Coach and Practice, local deletion and an idle wake after 15+ minutes without traffic. Neither Neon nor Groq is required for this rehearsal.

```powershell
$env:LEETCOACH_API_ORIGIN = $origin
npm.cmd run build:beta
```

## Later, only after separate AI approval

7. **Prepare the meter first.** Choose a dedicated Neon Free database. Use its direct TLS URL and a separate schema owner to initialize the ledger once. Follow [operator steps 3–5 and grants](alpha_render_implementation_report.md#setup-after-separate-authorization). Keep the owner URL off Render. Retain the resulting identity pin. [Neon connection requirements](https://neon.com/docs/connect/connect-securely)
8. **Enable AI last.** Enter the restricted role URL as `LEETCOACH_AI_POSTGRES_URL`, the initialization fingerprint as `LEETCOACH_AI_LEDGER_SHA256` and a dedicated Free organization's `GROQ_API_KEY` in service settings. Copy the model and **all** numeric values from [render.env.example](../backend/deploy/render.env.example) after approving them. Preserve the catalog digest and Chrome ID. Verify the actual [Groq limits](https://console.groq.com/docs/rate-limits) and billing tier. Change `LEETCOACH_LLM_PROVIDER` to `groq` only with explicit authorization to run live tests.

**Fallback.** If accounting, privacy or cost checks fail, switch the provider to `off` and redeploy. For a broken catalog, restore the last trusted image and its matching catalog digest. Keep the ledger intact. [Recovery procedure](alpha_render_implementation_report.md#failure-and-recovery)
