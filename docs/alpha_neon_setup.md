# Neon quota setup with AI off

This is an operator procedure for the existing **leetcoach-alpha** Free project in AWS Oregon. The immutable SQLite catalog stays in the Render image. PostgreSQL stores only the quota ledger. The API skips PostgreSQL entirely with `LEETCOACH_LLM_PROVIDER=off`. A healthy static API therefore cannot prove that PostgreSQL works.

## 1. Choose the target

- Stay on [Neon Free](https://neon.com/docs/introduction/plans). Use the existing PostgreSQL 18 primary branch, one writable compute and an empty database dedicated to LeetCoach. The default `neondb` is suitable if unused. Keep scale-to-zero and avoid scheduled probes or extra resources.
- Keep the existing Render settings, including AI off. No Groq secret or new deployment is needed. Never put credentials in chat, Git, shell commands, extension files, screenshots or a shared terminal. Keep private values in a password manager and clear clipboard history after handling them.
- Use a private interactive terminal in `backend/` with the same Linux Python 3.14 environment as the [release](../backend/requirements-linux.lock). The [operator helper](../backend/deploy/neon_setup.py) runs outside the service image. It calls the existing initializer and pinned worker transaction with certificate and hostname verification and mandatory channel binding. [Neon connections](https://neon.com/docs/connect/connect-securely)

## 2. Check first, then initialize once

In Neon **Connect**, select the dedicated database and its **owner**, usually `neondb_owner`. Switch **Connection pooling** off. Copy the direct PostgreSQL URI alone. Check the host has no `-pooler`. Run the following and paste the URL only at the hidden prompt.

```sh
python -B -m deploy.neon_setup check
```

This action uses a read-only transaction. Expect PostgreSQL 18, a writable primary, the database owner and five false flags for the schema, control table, attempts table, worker role and user tables. On **PASS**, confirm the intended empty database and use the same URL at the next hidden prompt.

After **any interrupted or failed init**, use `check` before considering another attempt. If the connection itself fails, run the following read-only query in the Neon SQL Editor as owner on the same branch and database. If any object exists, stop and investigate. Never retry initialization on an existing or partially populated ledger.

```sql
SELECT to_regnamespace('leetcoach') IS NOT NULL AS schema_found,
       to_regclass('leetcoach.control') IS NOT NULL AS control_found,
       to_regclass('leetcoach.attempts') IS NOT NULL AS attempts_found,
       EXISTS (SELECT FROM pg_roles WHERE rolname='leetcoach_app') AS role_found;
```

An accepted URL is only a format check. The actual connection starts after the prompt. The binary driver's OpenSSL can lack usable default trust paths. The connector passes Python's resolved OS CA bundle when available and otherwise requests system roots. Host verification and channel binding are mandatory. Do not downgrade TLS to troubleshoot. [PostgreSQL trust settings](https://www.postgresql.org/docs/18/libpq-connect.html#LIBPQ-CONNECT-SSLROOTCERT)

Only for a dedicated database that passed the checks, run the one-time initializer.

```sh
python -B -m deploy.neon_setup init
```

Check the endpoint and database against the console before typing the database name. This transaction creates the ledger, sets it to paused, creates a restricted `NOLOGIN` role with a disposable initial password, and removes the database-wide default `TEMPORARY` privilege from `PUBLIC` in this dedicated database. The helper refuses pre-existing user tables, an existing schema or a pre-existing worker. Never run the original bare init in addition to this command.

Save the printed `LEETCOACH_AI_LEDGER_SHA256` separately. It identifies this ledger and differs from the SQLite catalog digest. If the command is interrupted, inspect the schema and role before attempting any initialization. Never drop an existing ledger to fix a setup error. If the fingerprint was lost after commit, an owner can retrieve it from the correct branch without exposing the underlying secret.

```sql
SELECT encode(sha256(secret), 'hex') AS ledger_pin, paused
FROM leetcoach.control WHERE id = 1;
```

## 3. Issue the worker credential

1. On the same branch in Neon, go to **Postgres database → Roles** and find **leetcoach_app**. Do **not** create another role in the Console or reset the owner. The worker was created via SQL to avoid inheriting `neon_superuser`.
2. Use **Reset password** for **leetcoach_app**. Save the new password securely. Wait until Neon has applied the change. Only then open the SQL Editor as the owner on the same branch and run the following password-free statement. [Neon restricted role procedure](https://neon.com/docs/manage/roles)

```sql
ALTER ROLE leetcoach_app LOGIN;
```

3. In **Connect**, select the same database and **leetcoach_app**, with pooling off again. Save its direct URI in your password manager. This is the future `LEETCOACH_AI_POSTGRES_URL`. Never give Render the owner connection.

## 4. Verify and stop

```sh
python -B -m deploy.neon_setup verify
```

Paste the restricted URL in the hidden prompt, then enter just the 64 hexadecimal characters of the ledger fingerprint. Verification uses the application's row lock and checks the pinned identity, role permissions and paused state. Zero-row writes check grants without adding usage or changing the sequence. A second connection runs the existing read-only status command.

Expect **PASS**, paused **1**, pending **0** and zero attempts, tokens and cost. A timeout can occur during compute wake. Retry **verify** after the compute is ready. For a mismatch, unexpected role permissions or existing usage, stop and investigate. Never weaken TLS or replace a pin to bypass a failure.

Leave the ledger paused and keep the application URL and fingerprint private until the separately authorized Render configuration step. No need to wake Neon for routine availability checks. Future AI activation also requires an explicit owner decision on limits, a separate ledger resume and a controlled end-to-end test. See the [deployment checklist](alpha_render_deployment_checklist.md).
