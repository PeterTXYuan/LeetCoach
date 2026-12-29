#!/bin/sh
# From backend/, in a clean environment installed from requirements-linux.lock.
set -eu
umask 077
dest=${1:?provide a new absolute output directory}
case "$dest" in /*) ;; *) echo "Absolute path required" >&2; exit 1 ;; esac
python -c 'import sys, platform; sys.exit(0 if sys.version_info[:2] == (3, 14) and platform.system() == "Linux" and platform.machine() == "x86_64" else "Expected CPython 3.14 on Linux x86_64")'
python -m pip check
python -B - <<'PY'
from importlib.metadata import version
from pathlib import Path

for line in Path("requirements-linux.lock").read_text().splitlines():
    if line and not line.startswith("#"):
        name, expected = line.split()[0].split("==")
        if version(name) != expected:
            raise SystemExit(f"Wrong version of {name}")
PY
mkdir "$dest"
mkdir -p "$dest/app/llm" "$dest/app/services"
cp requirements-linux.lock "$dest/"
for name in __init__ main database models runtime beta cost_control postgres_ledger; do
    cp "app/$name.py" "$dest/app/"
done
for name in __init__ base groq_provider linked_guidance provider_factory solution_validation \
            starter_batch starter_contract starter_diagnostics starter_syntax submission_interface; do
    cp "app/llm/$name.py" "$dest/app/llm/"
done
cp app/services/__init__.py app/services/problem_repository.py "$dest/app/services/"
python -B -m app.release_catalog --output "$dest/catalog.db"
cd "$dest"
chmod 0400 catalog.db
# Scan the complete payload, including the serialized catalog. Never print matches.
if LC_ALL=C grep -arEq 'gsk_[[:alnum:]_-]{16,}|(^|[^[:alnum:]_])sk-(proj-)?[[:alnum:]_-]{24,}|-----BEGIN ([A-Z]+ )?PRIVATE KEY-----' .; then
    echo "Possible credential in payload" >&2
    exit 1
else
    [ "$?" -eq 1 ] || exit 1
fi
sha256sum catalog.db requirements-linux.lock app/*.py app/llm/*.py app/services/*.py > SHA256SUMS
sha256sum -c --quiet SHA256SUMS
head -1 SHA256SUMS
sha256sum SHA256SUMS
