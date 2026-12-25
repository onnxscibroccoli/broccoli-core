# Android Root Execution Context

**Status:** governed root-execution contract implemented and CI-tested; a live privileged provider is NOT_PROVEN on the current SM-A146U session.

## Purpose and execution model

Root is an optional capability extension, not a replacement for accessibility-first execution. The baseline remains documented Android APIs, AccessibilityService, Termux and Shizuku/rish.

User intent -> Governor policy/consent -> capability discovery -> RootExecutionProvider -> broker/transport -> bounded typed operation -> independent verification -> event receipt/audit.

The provider contract is implemented in runtime/android/root_execution.py. The first concrete adapter, runtime/android/termux_su_provider.py, invokes only fixed read-only operations through the Termux su wrapper: root identity, SELinux state, KernelSU kernel_umount state and KernelSU module listing. It rejects arbitrary shell commands and verifies UID 0 for every operation. Discovery is side-effect-free and does not trigger a root prompt; root is proven only by an explicitly authorized identity.inspect operation. It does not yet manage KernelSU/Magisk grants or expose write operations. See TERMUX_SU_PROVIDER.md.

## Safety requirements

1. Fail closed on unavailable broker, stale grant, unknown operation, timeout or failed verification.
2. Least privilege: root does not imply SELinux bypass.
3. Destructive/security-sensitive classes require explicit scoped grants and revocation.
4. No credential extraction, hidden surveillance, bypass of Android consent or silent security weakening.
5. Never call setenforce 0 as generic bootstrap; keep SELinux enforcing.
6. Boot images, init scripts, modules, hosts, DNS, overlays and partitions require typed reversible workflows and backup.
7. Authenticate broker peers (SO_PEERCRED where supported); world-writable sockets are not authorization.
8. Preserve evidence labels: SOURCE_DOCUMENTED, VERIFIED_BY_EXECUTION, MODELED, PROPOSED, NOT_PROVEN, UNAVAILABLE.
9. Redact secrets and personal data from audit output.
10. Gracefully degrade to supported accessibility/Shizuku paths when root is unavailable.

## Adapter status

| Adapter | Current status |
|---|---|
| Termux + Shizuku/rish | VERIFIED_BY_EXECUTION as Android shell UID 2000; not root |
| KernelSU ksud | Prior session executed ksud; current post-boot root transport unavailable |
| Magisk su | Candidate; not validated |
| DISU broker | Separate kit4initA145g workstream; not equivalent to KernelSU su |

## Current live SM-A146U evidence — 2026-12-24

- Samsung SM-A146U, Android 15 / SDK 35; kernel 6.6.127-android15-8-abA146USQUKEZJ3-4k.
- sys.boot_completed=1; current boot ID 7532bdb6-d94d-4f6a-b350-fc6a887a346f.
- Zygote PID 836; Zygote64 PID 837; SystemServer PID 1492.
- SELinux Enforcing.
- Termux app UID 10347. Termux's packaged su wrapper reports "No su program found on this device" because none of its standard su paths is executable.
- Shizuku rish -c id succeeds as UID 2000(shell), context u:r:shell:s0. This is shell privilege, not root.
- /proc/modules contains no line matching kernelsu or zygisk in this snapshot. KernelSU manager packages com.rifsxd.ksunext and me.weishu.kernelsu are installed, but app installation alone does not prove an active KernelSU kernel backend.
- /data/adb is inaccessible from the Shizuku shell context. Sui's own Binder/rish path has not been validated in this session.

**Conclusion:** RDC and Shizuku shell are available; Termux root execution is currently NOT_PROVEN and unavailable through the packaged su wrapper. The previous session's loaded KernelSU LKM and successful ksud late-load are historical evidence only. Do not issue privileged changes or claim current root until a fresh KernelSU backend probe and an explicitly authorized su -c id succeed.

## Acceptance gates

- Unit tests: schema, scope, expiry, replay/idempotency and denial.
- Simulated tests: unavailable provider, permission denial, timeout, process death, malformed receipt and rollback.
- Device proof: identity (id, UID/GID, SELinux context), broker state, operation, postcondition and revocation.
- Persistence: reboot acceptance without assuming processes survive.
- Regression: non-root accessibility remains usable without root.
- Security review: no fail-open, unbounded shell, leaked secrets or unapproved boot persistence.

Device-specific implementation and hardware acceptance remain canonical in kit4initA145g.
