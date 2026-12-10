"""
DirtyInitTransport — parallel to RishTransport for Broccoli Core.

Single-command only. Does not interpret shell metacharacters.
Identity must be verified by the caller (or by the shell wrapper).

Usage:
    from tools.dirtyinit_transport import DirtyInitTransport
    t = DirtyInitTransport(timeout=30)
    r = t.run("id")
    if r.ok and "uid=0(root)" in r.combined_output and "u:r:init:s0" in r.combined_output:
        print(r.stdout)
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import subprocess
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
        Run a single DirtyInit built-in command.
        command is the first argument to dirtyinit (e.g. "id", "ls").
        Additional arguments are not supported in this minimal transport;
        pass only a single token. Compound shell expressions are rejected.
        """
        if not Path(self.wrapper).is_file():
            raise FileNotFoundError(f"dirtyinit wrapper not found: {self.wrapper}")

        if any(c in command for c in ";|&`$()<>"):
            return TransportResult(
                returncode=2,
                stdout="",
                stderr="compound or shell metacharacters rejected (single built-in only)",
            )

        cmd = [self.wrapper, command]
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout or self.timeout,
                check=False,
            )
            return TransportResult(proc.returncode, proc.stdout or "", proc.stderr or "")
        except subprocess.TimeoutExpired as e:
            stdout = e.stdout if isinstance(e.stdout, str) else (e.stdout.decode("utf-8", "replace") if e.stdout else "")
            stderr = e.stderr if isinstance(e.stderr, str) else (e.stderr.decode("utf-8", "replace") if e.stderr else "")
            return TransportResult(returncode=124, stdout=stdout, stderr=stderr + "\nTIMEOUT")
        except Exception as exc:
            return TransportResult(returncode=1, stdout="", stderr=str(exc))


def run_dirtyinit_probe(output_path: str = "/sdcard/OmniKali/broccoli/dirtyinit-transport-proof.txt") -> TransportResult:
    import secrets
    marker = f"DIRTYINIT_TARGET_OK_{secrets.token_hex(8)}"
    t = DirtyInitTransport()
    r = t.run("id")
    if not r.ok:
        return r
    evidence = f"{marker}\n{r.combined_output}"
    try:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(evidence)
    except OSError as exc:
        return TransportResult(
            returncode=1,
            stdout=r.stdout,
            stderr=(r.stderr or "") + f"\nartifact write failed: {exc}",
        )
    return TransportResult(r.returncode, evidence, r.stderr)
