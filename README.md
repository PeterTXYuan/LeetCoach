<p align="center">
  <img src="public/icons/128.png" alt="LeetCoach orange and gray bird" width="88" height="88">
</p>

<h1 align="center">LeetCoach</h1>

<p align="center"><strong>An AI-powered coding coach that helps you learn how to solve problems, one hint at a time.</strong><br>
Compare strategies, uncover algorithmic patterns, and build your own solution directly alongside LeetCode.</p>

<p align="center"><strong>Limited Alpha</strong> · Currently available to invited testers. Chrome Web Store release coming soon.</p>

<p align="center">v0.1.1 · Free · Chrome 116+<br>
React · TypeScript · FastAPI · SQLite · PostgreSQL · Groq</p>

<div align="center">

| Problems | Algorithmic approaches | Languages | Submission templates |
| :---: | :---: | :---: | :---: |
| **1,005** | **1,400** | **4** | **4,020** |

</div>

![Two views of the packaged panel showing a Python scaffold and its matching full answer, explanation and complexity analysis](docs/store/screenshots/ai-guidance.png)

*Two Sum with illustrative data in the packaged extension. A single generation supplies both views. The answer stays hidden until you request it.*

<p align="center">
  <img src="docs/store/screenshots/02-strategies.png" alt="Two Sum in the side panel with the one-pass hash map approach selected" width="49%">
  <img src="docs/store/screenshots/03-thinking.png" alt="Recognition Signals and the first thinking step, with more steps hidden" width="49%">
</p>

[How it works](#how-it-works) · [Architecture](#architecture) · [Engineering highlights](#engineering-highlights) · [Run locally](#run-locally) · [Privacy policy](https://petertxyuan.github.io/LeetCoach/privacy/)

## How it works

Reading a solution can make a problem feel obvious. Recognizing the same idea in a new problem is harder. LeetCoach separates those skills so you can practice choosing a strategy before seeing how to implement it.

1. **Find a starting point.** Reveal three AI hints one at a time. Compare approaches where available. Recognition Signals connect clues in the question to a strategy, and Thinking Process walks through the reasoning.
2. **Build on starter code.** Choose Python, Java, JavaScript or C++. Start with a basic structure (L1), guided setup (L2) or a scaffold with key decisions left to you (L3).
3. **Check your reasoning.** Select a strategy and open **Full answer** directly, even if you skipped Starter Code. Compare your work with the solution, explanation, time complexity and space complexity.
4. **Practice the pattern.** Try an easier, similar or harder problem in [Practice](docs/store/screenshots/04-practice.png). Return to an encrypted local workspace with your choices and saved guidance intact. Reopening the panel hides previously revealed answers.

## Architecture

```mermaid
flowchart TB
  Panel["Chrome Manifest V3<br/>React · TypeScript · Vite"]
  Local[("chrome.storage.local<br/>Encrypted workspaces")]
  API["FastAPI<br/>Docker on Render"]
  Catalog[("Immutable SQLite<br/>Problem catalog")]
  Ledger[("Neon PostgreSQL<br/>Usage ledger")]
  Groq["Groq inference"]
  Panel <-->|HTTPS after consent| API
  Panel <-->|Save and restore| Local
  API -->|Read| Catalog
  API <-->|Reserve and settle| Ledger
  API <-->|Explicit AI requests| Groq
  classDef app fill:#fff4dd,stroke:#d58b15,color:#352407
  classDef store fill:#edf2f7,stroke:#788492,color:#182330
  class Panel,API app
  class Local,Catalog,Ledger store
```

The [release builder](backend/app/release_catalog.py) checks the catalog against reviewed sources and verifies all four language templates per problem. The API serves strategies and related practice from that snapshot even when AI capacity runs out. Only usage accounting needs a durable, writable database.

## Engineering highlights

| Challenge | Design choice |
| --- | --- |
| An answer can drift from its starter code | [One shared request](src/hooks/useGuidanceBundle.ts) per problem, approach and language returns three levels and the full answer. Concurrent clicks share that request. Successful regeneration replaces all four outputs together. |
| Model output can be malformed | The [provider adapter](backend/app/llm/groq_provider.py) rejects truncated JSON. [Validation](backend/app/llm/linked_guidance.py) catches explicit placeholders and malformed responses. Teaching concerns can surface as warnings. A failed refresh keeps the previous usable set. |
| Four languages have different submission contracts | [Python AST and Tree-sitter parsers](backend/app/llm/submission_interface.py) check syntax and entry points, including class methods. The hosted API neither compiles nor runs generated programs. Review and test answers before use. |
| Concurrent requests can overspend a shared allowance | [Rolling 60-second limits](backend/app/cost_control.py) check capacity before inference. A [PostgreSQL row lock](backend/app/postgres_ledger.py) serializes reservations. The ledger settles against measured tokens or retains the reserved charge if usage is missing. Unsettled requests survive restarts for reconciliation. |
| Personalization without an account | [Consent gates requests](src/privacy.ts). [AES-GCM encryption](src/localData.ts) protects local workspaces with a separate key in the same profile. The browser reuses saved guidance without sending it back for generation. |

<details>
<summary><strong>Privacy and data controls</strong></summary>

After you allow sharing, the open panel automatically sends the active LeetCode problem identifier to the Render-hosted API, even for unsupported problems. It never reads your editor code. Only explicit AI requests can send catalog context to Groq. Neon records pseudonymous usage for abuse prevention.

In **Privacy**, stop sharing, forget a problem or delete all local data. Workspaces are limited to 50 problems and 4 MiB, expire 30 days after first save and are cleaned up during coaching. Anyone using the same unlocked profile can access saved guidance. See the [privacy and storage design](docs/prelaunch_privacy_storage_report.md).

[Published privacy policy](https://petertxyuan.github.io/LeetCoach/privacy/) · [Privacy controls in the panel](docs/store/screenshots/05-privacy.png)

</details>

## Testing & Reliability

- **Automated tests** · 171 [frontend](tests) and 217 [backend](backend/tests) tests passed across the v0.1.1 verification environments. They cover consent, caching, validation and quota accounting. Generated answers still need independent testing.
- **Catalog integrity** · SQLite integrity and foreign-key checks passed. Each of the 1,005 problems has one primary approach and a submission template for Python, Java, JavaScript and C++.
- **Reproducible build** · A clean [release build](scripts/package_store.py) produced a ZIP byte-for-byte identical to the v0.1.1 draft package. [Verification details](docs/store/release_readiness.md)

## Run locally

<details>
<summary><strong>Build the extension and run the API with offline AI fixtures</strong></summary>

Use Chrome 116+, Node.js 22.13+ with npm, and Python 3.11+ in a virtual environment. Start from the repository root. On Windows, you can use `py` in place of `python`.

**Backend** · In a fresh checkout, copy `backend/.env.example` to `backend/.env`. Keep `LEETCOACH_LLM_PROVIDER=mock` for development without an API key. Check for overriding shell variables. Leave an existing private configuration intact.

```bash
cd backend
python -m pip install -r requirements.txt
python -m alembic upgrade head
python -m app.seed
python -m app.catalog_import apply --input-dir catalog/problems
python -m uvicorn app.main:app --reload
```

The seed loads the original 40 problems and the importer adds 965 reviewed records to `backend/leetcoach.db`. Check [local API health](http://localhost:8000/health). Mock fixtures have limited coverage and do not reproduce every hosted AI response. See the [backend guide](backend/README.md) for configuration.

**Extension** · In a second terminal at the repository root, run

```bash
npm ci
npm run build
```

Open `chrome://extensions`, enable **Developer mode**, choose **Load unpacked** and select `dist/`. Open [Two Sum](https://leetcode.com/problems/two-sum/), click the toolbar icon and choose **Allow sharing** to use the local service. Rebuild and reload the extension after frontend changes.

**Offline regression tests** · Initialize the local catalog as shown above first. Some evaluation tests read it directly. From the repository root, run

```bash
npm test
python -m pip install -r backend/requirements-dev.txt
python -B -m unittest discover -s backend/tests
```

</details>

LeetCoach is an independent practice tool. LeetCode does not sponsor or endorse it. [Support and privacy questions](mailto:leetcoach.support@gmail.com)
