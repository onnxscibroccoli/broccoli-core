"""
DirtyInitTransport — parallel to RishTransport for Broccoli Core.

Drop into tools/android_transport.py or a sibling module.
Assumes the shell wrapper lib/dirtyinit_run.sh is on PATH or resolved relative to ROOT.

Usage:
    from tools.android_transport import DirtyInitTransport
    t = DirtyInitTransport(timeout=30)
    r = t.run("id; ls /data")
    if r.ok:
        print(r.stdout)
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import shlex
import subprocess
import sys
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
WRAPPER = ROOT / "lib" / "dirtyinit_run.sh"


@dataclass
class TransportResult:
    returncode: int
    stdout: str
    stderr: str

    @property
    def ok(self) -> bool:
        return self.returncode == 0

    @property
    def combined_output(self) -> str:
        return (self.stdout or "") + (self.stderr or "")


class DirtyInitTransport:
    def __init__(self, wrapper: Optional[str] = None, timeout: float = 30.0):
        self.wrapper = wrapper or str(WRAPPER)
        self.timeout = timeout

    def run(self, command: str, *, timeout: Optional[float] = None) -> TransportResult:
        """
        Run a command via dirtyinit.
        command is passed as a single shell-like string; it is executed as
        dirtyinit <command> (single-command mode).
        For complex shell constructs, prefer built-in commands or carefully
        use dexec (see DirtyInit limitations on execute_no_trans).
        """
        if not Path(self.wrapper).is_file():
            raise FileNotFoundError(f"dirtyinit wrapper not found: {self.wrapper}")

        # Split for exec; dirtyinit accepts command + args
        # For safety we quote and let the wrapper handle it via exec
        cmd = [self.wrapper] + shlex.split(command)
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout or self.timeout,
                check=False,
            )
            return TransportResult(proc.returncode, proc.stdout, proc.stderr)
        except subprocess.TimeoutExpired as e:
            return TransportResult(
                returncode=124,
                stdout=e.stdout or "",
                stderr=(e.stderr or "") + "\nTIMEOUT",
            )
        except Exception as e:
            return TransportResult(returncode=1, stdout="", stderr=str(e))


# Minimal probe helper (can be expanded to match rish_transport_probe.py)
def run_dirtyinit_probe(output_path: str = "/sdcard/OmniKali/broccoli/dirtyinit-transport-proof.txt") -> TransportResult:
    import secrets
    marker = f"DIRTYINIT_TARGET_OK_{secrets.token_hex(8)}"
    # Write marker + id via the transport
    cmd = f"echo {shlex.quote(marker)}; id; getprop ro.build.version.sdk"
    t = DirtyInitTransport()
    return t.run(cmd)
