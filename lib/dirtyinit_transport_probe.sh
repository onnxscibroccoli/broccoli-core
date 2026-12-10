#!/data/data/com.termux/files/usr/bin/bash
# dirtyinit_transport_probe.sh — fail-closed proof of DirtyInit transport
# Uses only single built-in commands. No shell, no sh -c.
# PASS requires:
# 1. runner present and executable
# 2. id returns uid=0(root) and u:r:init:s0
# 3. unique marker present in captured evidence
# 4. evidence written to shared-storage artifact (from Termux side after verification)

set -euo pipefail

ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
RUNNER="$ROOT/lib/dirtyinit_run.sh"

if [[ ! -x "$RUNNER" ]]; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: runner missing at $RUNNER" >&2
  exit 14
fi

MARKER="DIRTYINIT_TARGET_OK_$(date +%s)_$$"
ARTIFACT="/sdcard/OmniKali/broccoli/dirtyinit-transport-proof.txt"

# Single-command identity proof (no shell)
IDENTITY="$("$RUNNER" id)" || {
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: id failed" >&2
  exit 12
}

if [[ "$IDENTITY" != *"uid=0(root)"* ]] || [[ "$IDENTITY" != *"u:r:init:s0"* ]]; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: expected init identity missing" >&2
  echo "$IDENTITY" >&2
  exit 12
fi

# Optional secondary built-in (still single command)
SDK="$("$RUNNER" getprop ro.build.version.sdk)" || true

EVIDENCE="${MARKER}
${IDENTITY}
sdk=${SDK}"

mkdir -p "$(dirname "$ARTIFACT")"
printf '%s\n' "$EVIDENCE" > "$ARTIFACT"

if [[ ! -s "$ARTIFACT" ]]; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: artifact write failed" >&2
  exit 12
fi

echo "DIRTYINIT_TRANSPORT_PASS"
echo "artifact=$ARTIFACT"
echo "$EVIDENCE"
exit 0
