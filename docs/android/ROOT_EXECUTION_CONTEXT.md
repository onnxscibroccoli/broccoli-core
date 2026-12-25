# Android Root Execution Context

**Status:** `PROPOSED` architecture contract; not a claim that a privileged provider is currently connected or accepted.

## Purpose

Add an optional privileged execution context to Broccoli Core without making root a prerequisite. The provider supports explicitly authorized Android maintenance on devices where KernelSU, Magisk, or another documented privilege broker is installed. The baseline remains documented Android APIs, AccessibilityService, Termux and Shizuku/rish. Root is a capability extension, not a replacement for accessibility-first execution.

## Execution model

`User intent -> Governor policy/consent -> capability discovery -> RootExecutionProvider -> broker/transport -> bounded typed operation -> independent verification -> event receipt/audit`.

The model/provider layer must never receive implicit unrestricted shell access. Convert requests to typed operations, check capability and scope, authorize, execute with a deadline, then independently verify.

## Provider contract

Suggested Python protocol:

```python
from typing import Protocol, Mapping, Any

class RootExecutionProvider(Protocol):
    def discover(self) -> Mapping[str, Any]: ...
    def capabilities(self) -> Mapping[str, Any]: ...
    def execute(self, operation: Mapping[str, Any], *, authorization_id: str,
                timeout_seconds: float) -> Mapping[str, Any]: ...
    def verify(self, receipt: Mapping[str, Any]) -> Mapping[str, Any]: ...
    def revoke(self, authorization_id: str) -> None: ...
```

Operation envelope: `schema_version`, `operation_id`, `device_id`, `provider_id`, typed operation and target, requested capability, least-privilege scope, authorization ID/expiry, timeout, idempotency key, pre/postconditions, redacted output digest, exit status and timestamps.

Shell is a low-level escape hatch, not the primary API. If enabled, it requires separate authorization, bounded execution, logging and command policy. Never interpolate untrusted values into shell strings.

## Safety and capability rules

1. Fail closed: unavailable broker, stale grant, unknown operation, timeout or failed verification returns failure/`NOT_PROVEN`; process launch is not success.
2. Least privilege: request only needed UID/context and operation. Root does not imply SELinux bypass.
3. Consent: destructive/security-sensitive classes require explicit scoped grants with bounded TTL and revocation.
4. Protected resources: no credential extraction, hidden surveillance, bypass of Android consent or silent security weakening.
5. No implicit SELinux changes: never call `setenforce 0` as generic bootstrap. Keep enforcing unless a narrowly scoped, separately approved diagnostic requires otherwise; restore original state.
6. No boot mutation by default: boot images, init scripts, modules, hosts, DNS, overlays and partitions require typed reversible workflows, backup and rollback.
7. Peer identity: authenticate broker callers (SO_PEERCRED where supported), validate UID/PID and reject unknown peers. World-writable sockets are not authorization.
8. Evidence labels remain distinct: `SOURCE_DOCUMENTED`, `VERIFIED_BY_EXECUTION`, `MODELED`, `PROPOSED`, `NOT_PROVEN`, `UNAVAILABLE`.
9. Audit operation metadata and hashes; redact tokens, personal data and secrets in output.
10. Graceful degradation: if root is unavailable, continue via supported accessibility/Shizuku paths.

## Initial adapters

| Adapter | Trust boundary | Initial status |
|---|---|---|
| Termux + Shizuku/rish | Shizuku Binder and rish | Existing Broccoli integration; revalidate live |
| KernelSU ksud | KernelSU broker and grants | Device-specific work in kit4initA145g; current live connection unavailable |
| Magisk su | Magisk daemon and per-app grant | Candidate; not validated on this device |
| DISU broker | app_process broker, peer credentials, grant queue | Separate kit4initA145g workstream; not equivalent to KernelSU su |

Discovery reports active broker, UID, SELinux context, kernel state, module manager and capabilities independently.

## Acceptance gates

- Unit tests: schema, scope, expiry, replay/idempotency and denial.
- Simulated tests: unavailable provider, permission denial, timeout, process death, malformed receipt and rollback.
- Device proof: identity (`id`, UID/GID, SELinux context), broker state, operation, postcondition and revocation.
- Persistence: reboot acceptance without assuming processes survive.
- Regression: non-root accessibility remains usable without root.
- Security review: no fail-open, unbounded shell, leaked secrets or unapproved boot persistence.

## Current device evidence

The latest recorded SM-A146U state includes a loaded KernelSU LKM and successful KernelSU late-load promotion of NeoZygisk v2.4-301. A subsequent NeoZygisk service-stage action requested Android userspace stop/start to refresh Zygote. RDC is now **OFFLINE**, so post-restart Zygote, SystemServer, Sui Binder/rish and current device root execution are **NOT_PROVEN**. Do not treat prior successful `ksud` commands as proof that the present RDC session is alive.

Device-specific implementation and hardware acceptance remain canonical in [kit4initA145g](https://github.com/onnxscibroccoli/kit4initA145g).
