#!/data/data/com.termux/files/usr/bin/bash
# dirtyinit_transport_probe.sh — fail-closed proof of DirtyInit transport
# Mirrors the Rish transport probe pattern.
# PASS only if:
# 1. dirtyinit binary is found and executable
# 2. id returns uid=0(root) and context=u:r:init:s0
# 3. A unique marker is written and readable via the transport
# 4. Artifact is created on shared storage

set -euo pipefail

ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
RUNNER="$ROOT/lib/dirtyinit_run.sh"

if [[ ! -x "$RUNNER" ]]; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: runner missing at $RUNNER" >&2
  exit 14
fi

MARKER="DIRTYINIT_TARGET_OK_$(date +%s)_$$"
ARTIFACT="/sdcard/OmniKali/broccoli/dirtyinit-transport-proof.txt"

# Use the wrapper to run a compound command that writes marker + identity
CMD="echo $MARKER; id; getprop ro.build.version.sdk; test -s /proc/1/status && echo PID1_OK"

# Capture via temporary file on shared storage (writable by init)
if ! "$RUNNER" sh -c "mkdir -p $(dirname $ARTIFACT) && printf '%s\n' '$MARKER' > '$ARTIFACT' && id >> '$ARTIFACT' && getprop ro.build.version.sdk >> '$ARTIFACT'" ; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: command failed" >&2
  exit 12
fi

if [[ ! -s "$ARTIFACT" ]]; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: artifact empty or missing" >&2
  exit 12
fi

EVIDENCE="$(cat "$ARTIFACT")"
if [[ "$EVIDENCE" != *"$MARKER"* ]]; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: marker missing" >&2
  exit 12
fi
if [[ "$EVIDENCE" != *"uid=0(root)"* ]] || [[ "$EVIDENCE" != *"u:r:init:s0"* ]]; then
  echo "DIRTYINIT_TRANSPORT_NOT_PROVEN: expected init identity missing" >&2
  echo "$EVIDENCE" >&2
  exit 12
fi

echo "DIRTYINIT_TRANSPORT_PASS"
echo "artifact=$ARTIFACT"
echo "$EVIDENCE"
exit 0
