"""Fail-closed, read-only Termux su adapter for governed Android operations.

Discovery is side-effect-free: it only checks whether a su executable path is
available. The first privileged command is an explicit, authorized typed
operation. Only fixed commands are exposed; arbitrary shell input is rejected.
"""
from __future__ import annotations

import shutil
import subprocess
import time
from typing import Any, Callable, Mapping

from runtime.android.root_execution import RootExecutionRejected, RootOperation


class TermuxSuProvider:
    provider_id = "termux-su"

    _OPERATIONS = {
        "identity.inspect": (
            "android.identity.inspect",
            "id -u; id; id -Z; getprop ro.product.model; getprop ro.build.version.release",
        ),
        "selinux.get": ("android.selinux.get", "id -u; getenforce"),
        "ksu.feature.kernel_umount.get": (
            "kernelsu.feature.inspect",
            "id -u; ksud feature get kernel_umount",
        ),
        "ksu.modules.list": ("kernelsu.module.inspect", "id -u; ksud module list"),
    }

    def __init__(
        self,
        device_id: str,
        *,
        su_path: str | None = None,
        runner: Callable[..., Any] = subprocess.run,
        clock: Callable[[], float] = time.time,
    ) -> None:
        if not device_id or not isinstance(device_id, str):
            raise ValueError("device_id is required")
        self.device_id = device_id
        self.su_path = su_path if su_path is not None else shutil.which("su")
        self._runner = runner
        self._clock = clock
        self._revoked: set[str] = set()

    def discover(self) -> Mapping[str, Any]:
        # Do not run su here: KernelSU/Magisk may display a permission prompt.
        # The explicit identity.inspect operation is the authorized root probe.
        present = bool(self.su_path)
        return {
            "provider_id": self.provider_id,
            "device_id": self.device_id,
            "available": present,
            "transport_present": present,
            "root_backend_verified": False,
            "transport_path": self.su_path,
            "reason": None if present else "su executable not found",
        }

    def capabilities(self) -> Mapping[str, Any]:
        present = bool(self.su_path)
        return {
            "android.identity.inspect": present,
            "android.selinux.get": present,
            "kernelsu.feature.inspect": present,
            "kernelsu.module.inspect": present,
        }

    def _run(self, command: str, timeout: float) -> Any:
        if not self.su_path:
            raise RootExecutionRejected("Termux su executable is unavailable")
        return self._runner(
            [self.su_path, "-c", command],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )

    def execute(
        self,
        operation: RootOperation,
        *,
        authorization_id: str,
        timeout_seconds: float,
    ) -> Mapping[str, Any]:
        if authorization_id in self._revoked:
            raise RootExecutionRejected("authorization has been revoked")
        spec = self._OPERATIONS.get(operation.operation)
        if spec is None:
            raise RootExecutionRejected("operation is not in the read-only allowlist")
        expected_capability, command = spec
        if operation.provider_id != self.provider_id:
            raise RootExecutionRejected("provider ID mismatch")
        if operation.device_id != self.device_id:
            raise RootExecutionRejected("device ID mismatch")
        if operation.capability != expected_capability:
            raise RootExecutionRejected("capability does not match typed operation")
        started = self._clock()
        try:
            result = self._run(command, timeout=float(timeout_seconds))
        except RootExecutionRejected:
            raise
        except subprocess.TimeoutExpired:
            return {
                "provider_id": self.provider_id,
                "device_id": self.device_id,
                "operation_id": operation.operation_id,
                "operation": operation.operation,
                "authorization_id": authorization_id,
                "returncode": None,
                "stdout": "",
                "stderr": "operation timed out",
                "timed_out": True,
                "duration_seconds": max(0.0, self._clock() - started),
            }
        except OSError as exc:
            return {
                "provider_id": self.provider_id,
                "device_id": self.device_id,
                "operation_id": operation.operation_id,
                "operation": operation.operation,
                "authorization_id": authorization_id,
                "returncode": None,
                "stdout": "",
                "stderr": type(exc).__name__,
                "timed_out": False,
                "duration_seconds": max(0.0, self._clock() - started),
            }
        return {
            "provider_id": self.provider_id,
            "device_id": self.device_id,
            "operation_id": operation.operation_id,
            "operation": operation.operation,
            "authorization_id": authorization_id,
            "returncode": result.returncode,
            "stdout": result.stdout or "",
            "stderr": result.stderr or "",
            "timed_out": False,
            "duration_seconds": max(0.0, self._clock() - started),
        }

    def verify(
        self,
        operation: RootOperation,
        receipt: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        if (
            receipt.get("provider_id") != self.provider_id
            or receipt.get("device_id") != self.device_id
            or receipt.get("operation_id") != operation.operation_id
            or receipt.get("returncode") != 0
            or receipt.get("timed_out") is True
        ):
            return {"verified": False, "reason": "receipt identity or exit status invalid"}
        lines = str(receipt.get("stdout", "")).splitlines()
        if not lines or lines[0].strip() != "0":
            return {"verified": False, "reason": "operation did not execute as UID 0"}
        output = "\n".join(lines[1:])
        if operation.operation == "identity.inspect":
            verified = "uid=0" in output
        elif operation.operation == "selinux.get":
            verified = any(line.strip() in {"Enforcing", "Permissive"} for line in lines[1:])
        elif operation.operation == "ksu.feature.kernel_umount.get":
            verified = "kernel_umount" in output or output.strip() in {"0", "1"}
        elif operation.operation == "ksu.modules.list":
            verified = bool(output.strip())
        else:
            verified = False
        return {
            "verified": verified,
            "reason": "typed postcondition passed" if verified else "typed postcondition failed",
        }

    def revoke(self, authorization_id: str) -> None:
        if not authorization_id:
            raise RootExecutionRejected("authorization ID is required")
        self._revoked.add(authorization_id)
