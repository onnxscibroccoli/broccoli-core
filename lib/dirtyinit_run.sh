#!/data/data/com.termux/files/usr/bin/bash
# dirtyinit_run.sh — canonical DirtyInit invocation wrapper for Broccoli Core
# Locates the dirtyinit binary, validates identity (hard-fail by default), and execs.
# Analogous to lib/rish_run.sh. Does not provide a shell; single-command mode only.
#
# Assumptions:
# - dirtyinit binary typically at $HOME/dirtyinit
# - Provides uid=0 / u:r:init:s0 via abstract socket @dfi_init when relay is live
# - External binary execution under init is unsafe (no execute_no_trans)
#
# Usage:
#   dirtyinit_run.sh id
#   dirtyinit_run.sh ls /data
#   DIRTYINIT_SKIP_IDENTITY=1 dirtyinit_run.sh id   # override only

set -euo pipefail

DIRTYINIT_BIN="${DIRTYINIT_BIN:-}"
if [[ -z "$DIRTYINIT_BIN" ]]; then
  for candidate in \
    "$HOME/dirtyinit" \
    "$HOME/.local/bin/dirtyinit" \
    "/data/local/tmp/dirtyinit" \
    "$PREFIX/bin/dirtyinit"
  do
    if [[ -x "$candidate" ]]; then
      DIRTYINIT_BIN="$candidate"
      break
    fi
  done
fi

if [[ -z "$DIRTYINIT_BIN" || ! -x "$DIRTYINIT_BIN" ]]; then
  echo "DIRTYINIT_NOT_FOUND: no executable dirtyinit binary (set DIRTYINIT_BIN or place at \$HOME/dirtyinit)" >&2
  exit 127
fi

# Hard identity check by default (both output text AND exit status)
if [[ "${DIRTYINIT_SKIP_IDENTITY:-0}" != "1" ]]; then
  IDENTITY="$("$DIRTYINIT_BIN" id 2>/dev/null)" && IDENTITY_RC=0 || IDENTITY_RC=$?
  if [[ $IDENTITY_RC -ne 0 ]]; then
    echo "DIRTYINIT_IDENTITY_FAILED: identity probe exited $IDENTITY_RC" >&2
    printf '%s\n' "$IDENTITY" >&2
    exit 1
  fi
  if ! printf '%s' "$IDENTITY" | grep -q 'uid=0(root).*u:r:init:s0'; then
    echo "DIRTYINIT_IDENTITY_FAILED: expected uid=0(root) and u:r:init:s0" >&2
    printf '%s\n' "$IDENTITY" >&2
    exit 1
  fi
fi

export PATH="${PATH:-/system/bin:/system/xbin:$HOME/bin:$PREFIX/bin}"

# Audit log: command name only (no raw arguments)
LOG_DIR="${HOME}/.broccoli/dirtyinit-logs"
mkdir -p "$LOG_DIR" 2>/dev/null || true
CMD_NAME="${1:-}"
echo "$(date -Iseconds) ${CMD_NAME}" >> "$LOG_DIR/invocations.log" 2>/dev/null || true

exec "$DIRTYINIT_BIN" "$@"
