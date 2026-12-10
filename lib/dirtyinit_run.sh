#!/data/data/com.termux/files/usr/bin/bash
# dirtyinit_run.sh — canonical DirtyInit invocation wrapper for Broccoli Core
# Locates the dirtyinit binary, validates it, and execs with proper environment.
# Analogous to lib/rish_run.sh for the Rish/Shizuku transport.
#
# Assumptions:
# - dirtyinit binary is typically at $HOME/dirtyinit (extracted from DirtyInit app)
# - Binary provides uid=0 / u:r:init:s0 via abstract socket @dfi_init
# - Does not execute arbitrary external binaries as init without type_transition risks
#   (use built-in commands or dexec carefully; see DirtyInit README)
#
# Usage: same as dirtyinit itself
#   dirtyinit_run.sh id
#   dirtyinit_run.sh ls /data
#   dirtyinit_run.sh -h

set -euo pipefail

# Prefer explicit override, then common locations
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

# Basic identity check on first use (optional, can be disabled)
if [[ "${DIRTYINIT_SKIP_IDENTITY:-0}" != "1" ]]; then
  # Quick probe; ignore failure for non-interactive callers that expect raw output
  if ! "$DIRTYINIT_BIN" id 2>/dev/null | grep -q 'uid=0(root).*u:r:init:s0'; then
    echo "DIRTYINIT_IDENTITY_UNCONFIRMED: binary present but did not return expected uid=0 / u:r:init:s0" >&2
    # Do not hard-fail; allow caller to proceed and handle
  fi
fi

# Ensure PATH includes common locations for any dexec side-effects
export PATH="${PATH:-/system/bin:/system/xbin:$HOME/bin:$PREFIX/bin}"

# Log invocation for audit (append-only, best-effort)
LOG_DIR="${HOME}/.broccoli/dirtyinit-logs"
mkdir -p "$LOG_DIR" 2>/dev/null || true
echo "$(date -Iseconds) $*" >> "$LOG_DIR/invocations.log" 2>/dev/null || true

# Exec the binary with all arguments
exec "$DIRTYINIT_BIN" "$@"
