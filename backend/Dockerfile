# Build from the backend/ directory. Never inject runtime credentials during build.
# SQLite's file digest depends on the build environment. Recheck the externally
# pinned catalog digest when updating this base for Python or OS security fixes.
FROM python:3.14-slim-bookworm@sha256:4d84f2ac464feeb211ba2fdc3e8766446938404b01ab71b16171404119d20b85 AS packages
WORKDIR /build
COPY requirements-linux.lock .
RUN python -m venv /opt/venv && /opt/venv/bin/python -m pip install --no-cache-dir \
    --only-binary=:all: --require-hashes -r requirements-linux.lock
ENV PATH="/opt/venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1

FROM packages AS catalog
COPY . .
RUN sh deploy/build.sh /release && chmod -R a+rX /release && chmod -R a-w /release

FROM packages AS runtime
WORKDIR /release
COPY --from=catalog /release/ ./
ENV LEETCOACH_ENV=beta LEETCOACH_HOSTING=render LEETCOACH_LLM_PROVIDER=off \
    LEETCOACH_RELEASE_DB=/release/catalog.db
USER 10001:10001
CMD ["sh", "-ec", "sha256sum -c --quiet SHA256SUMS && exec python -B -m uvicorn app.main:app --host 0.0.0.0 --port \"$PORT\" --workers 1 --no-proxy-headers --no-access-log --limit-concurrency 32 --timeout-keep-alive 5"]
