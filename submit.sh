#!/usr/bin/env bash
# Bundle the news-image entry from the live Hermes store, run the local gate, and
# submit only when check is clean. Safe to re-run: entries are immutable, so the
# quota is spent only once.
#
#   bash /root/news-bounty-repo/submit.sh            # check + submit
#   bash /root/news-bounty-repo/submit.sh --check    # stop after the gate
set -uo pipefail

KIT=/root/news-kit/news-image-20261128-kit
REPO=/root/news-bounty-repo
STORE=/root/.hermes/state.db
OUT=/root/nb-bundle.tar.gz
LOG=/root/news-bounty-repo/submit.log

cd "$KIT" || exit 1
COMMIT=$(cd "$REPO" && git rev-parse HEAD)

# The sessions that wrote the deliverable. Add every id here whose tool calls
# name the repo's files; one id per flag.
SESSION_IDS=(
  20261129_072703_4433b8   # this build session (compaction chains split it; add parents)
)

ID_FLAGS=()
for id in "${SESSION_IDS[@]}"; do ID_FLAGS+=(--session-id "$id"); done

{
echo "=== $(date -u +%FT%TZ) commit $COMMIT"
echo "=== sessions: ${SESSION_IDS[*]}"

node cli/makefun.mjs bundle \
  --repo "$REPO" --out "$OUT" \
  --session "$STORE" "${ID_FLAGS[@]}" \
  --no-discover --no-family \
  --harness hermes --harness-version "$(hermes --version | head -1 | awk '{print $3}')" \
  --provider deepseek --model deepseek-v4.1-flash-1017 --effort default \
  --mcp none 2>&1 | tail -20

echo "=== check"
node cli/makefun.mjs check --kit . --repo "$REPO" --commit "$COMMIT" \
  --transcripts "$OUT" 2>&1 | tail -30
CHECK_STATUS=$?
echo "=== check exit: $CHECK_STATUS"
} | tee -a "$LOG"

if [ "${1:-}" = "--check" ]; then
  echo "stopped after check (--check)"; exit 0
fi

# Submit regardless only if the gate line says everything passed.
if grep -qE '^[0-9]+ passed, 0 failed' "$LOG"; then
  echo "=== submitting"
  node cli/makefun.mjs submit \
    --competition news-image-20261128 \
    --repo-url "https://github.com/skyleradi/news-image-20261128.git" \
    --commit "$COMMIT" --bundle "$OUT" \
    --keypair /root/.makefun/keypairs/https_make.fun.json \
    --title "Saturday 28 November 2026: 12 drawn scenes, 25 dated briefs, keyed world map" 2>&1 | tail -25
else
  echo "=== gate not clean; not submitting"
  exit 1
fi
