"""Governed, provider-agnostic Android privileged execution contract.

This module defines interfaces only. It does not invoke a shell, grant root,
or implement a KernelSU/Magisk/Shizuku transport.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Protocol
import re
import time

_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:._/-]{0,127}$")


class RootExecutionRejected(PermissionError):
    """Operation rejected before or after provider dispatch."""


@dataclass(frozen=True)
class RootOperation:
    operation_id: str
    principal_id: str
    device_id: str
    provider_id: str
    capability: str
    operation: str
    resource: str
    scope: str
    idempotency_key: str
    timeout_seconds: float = 15.0

    def validate(self) -> None:
        for name in ("operation_id", "principal_id", "device_id", "provider_id", "capability",
                     "operation", "resource", "scope", "idempotency_key"):
            value = getattr(self, name)
            if not isinstance(value, str) or not _ID.fullmatch(value):
                raise RootExecutionRejected("invalid operation field: " + name)
        if isinstance(self.timeout_seconds, bool) or not isinstance(self.timeout_seconds, (int, float)):
            raise RootExecutionRejected("invalid timeout")
        if not 0 < float(self.timeout_seconds) <= 120:
            raise RootExecutionRejected("timeout must be within (0, 120] seconds")


@dataclass(frozen=True)
class AuthorizationGrant:
    authorization_id: str
    principal_id: str
    device_id: str
    provider_id: str
    operation_id: str
    capability: str
    scope: str
    issued_at: float
    expires_at: float
    decision: str = "ALLOW"


class RootExecutionProvider(Protocol):
    """A broker adapter; implementations must not expose implicit shell access."""

    def discover(self) -> Mapping[str, Any]: ...
    def capabilities(self) -> Mapping[str, Any]: ...
    def execute(self, operation: RootOperation, *, authorization_id: str,
                timeout_seconds: float) -> Mapping[str, Any]: ...
    def verify(self, operation: RootOperation,
               receipt: Mapping[str, Any]) -> Mapping[str, Any]: ...
    def revoke(self, authorization_id: str) -> None: ...


class RootExecutionAuthorizer(Protocol):
    def authorize(self, operation: RootOperation) -> AuthorizationGrant: ...


class GovernedRootExecutor:
    """Dispatch only after a fresh identity-bound grant and verify afterwards."""

    def __init__(self, provider: RootExecutionProvider,
                 authorizer: RootExecutionAuthorizer, *, clock=time.time) -> None:
        if provider is None or authorizer is None:
            raise ValueError("provider and trusted authorizer are required")
        self._provider = provider
        self._authorizer = authorizer
        self._clock = clock

    def execute(self, operation: RootOperation) -> Mapping[str, Any]:
        operation.validate()
        identity = self._provider.discover()
        if (not isinstance(identity, Mapping)
                or identity.get("available") is not True
                or identity.get("provider_id") != operation.provider_id
                or identity.get("device_id") != operation.device_id):
            raise RootExecutionRejected("provider identity unavailable or mismatched")
        capabilities = self._provider.capabilities()
        if not isinstance(capabilities, Mapping) or capabilities.get(operation.capability) is not True:
            raise RootExecutionRejected("requested provider capability is unavailable")
        grant = self._authorizer.authorize(operation)
        self._validate_grant(operation, grant)
        receipt = self._provider.execute(
            operation,
            authorization_id=grant.authorization_id,
            timeout_seconds=float(operation.timeout_seconds),
        )
        if not isinstance(receipt, Mapping):
            raise RootExecutionRejected("provider returned an invalid receipt")
        verification = self._provider.verify(operation, receipt)
        if not isinstance(verification, Mapping) or verification.get("verified") is not True:
            return {
                "ok": False,
                "status": "NOT_PROVEN",
                "operation_id": operation.operation_id,
                "provider_id": operation.provider_id,
                "verification": "failed_or_unavailable",
            }
        return {
            "ok": True,
            "status": "VERIFIED_BY_EXECUTION",
            "operation_id": operation.operation_id,
            "provider_id": operation.provider_id,
            "authorization_id": grant.authorization_id,
            "verification": "passed",
        }

    def revoke(self, authorization_id: str) -> None:
        if not isinstance(authorization_id, str) or not _ID.fullmatch(authorization_id):
            raise RootExecutionRejected("invalid authorization ID")
        self._provider.revoke(authorization_id)

    def _validate_grant(self, operation: RootOperation, grant: Any) -> None:
        if not isinstance(grant, AuthorizationGrant):
            raise RootExecutionRejected("trusted authorizer did not return a grant")
        expected = {
            "decision": "ALLOW",
            "principal_id": operation.principal_id,
            "device_id": operation.device_id,
            "provider_id": operation.provider_id,
            "operation_id": operation.operation_id,
            "capability": operation.capability,
            "scope": operation.scope,
        }
        for field, value in expected.items():
            if getattr(grant, field, None) != value:
                raise RootExecutionRejected("authorization binding mismatch: " + field)
        if not isinstance(grant.authorization_id, str) or not _ID.fullmatch(grant.authorization_id):
            raise RootExecutionRejected("invalid authorization ID")
        if not isinstance(grant.principal_id, str) or not _ID.fullmatch(grant.principal_id):
            raise RootExecutionRejected("invalid principal ID")
        if (isinstance(grant.issued_at, bool) or not isinstance(grant.issued_at, (int, float))
                or isinstance(grant.expires_at, bool) or not isinstance(grant.expires_at, (int, float))):
            raise RootExecutionRejected("invalid grant timestamps")
        now = float(self._clock())
        issued = float(grant.issued_at)
        expires = float(grant.expires_at)
        if issued > now + 30 or not issued < expires or expires - issued > 300 or expires <= now:
            raise RootExecutionRejected("grant expired, not yet valid, or exceeds five-minute maximum")
