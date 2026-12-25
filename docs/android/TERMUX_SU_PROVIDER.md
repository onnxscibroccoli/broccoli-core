# Termux su Provider

## Scope

runtime/android/termux_su_provider.py implements the first concrete RootExecutionProvider adapter. It is deliberately read-only and fail-closed.

The provider discovers the Termux su wrapper, runs a fixed UID probe, and advertises capabilities only when the wrapper returns UID 0. A present Termux su script is not sufficient: the underlying KernelSU/Magisk su binary must actually work.

## Allowed operations

| Operation | Capability | Fixed command |
|---|---|---|
| identity.inspect | android.identity.inspect | id; id -Z; getprop ro.product.model; getprop ro.build.version.release |
| selinux.get | android.selinux.get | getenforce |
| ksu.feature.kernel_umount.get | kernelsu.feature.inspect | ksud feature get kernel_umount |
| ksu.modules.list | kernelsu.module.inspect | ksud module list |

No caller-supplied shell fragment, path, package name or command argument is interpolated into the command. Unknown operations and capability mismatches are rejected before process launch.

## Execution contract

- Provider identity includes a configured device ID and provider ID termux-su.
- The Governor/authorizer must issue a short-lived operation-bound grant before dispatch.
- The provider applies a process timeout and returns a structured receipt.
- The executor independently verifies typed postconditions.
- Provider-local revocation prevents reuse of the authorization ID in that provider instance. It does not revoke an OS-level KernelSU/Magisk app grant; that remains managed through the corresponding manager UI.
- Timeouts, missing su, nonzero exit, non-root UID and failed verification are never reported as success.

## Device status

On the SM-A146U live probe dated 2026-12-24, Termux's packaged su wrapper existed but found no executable backend in its standard paths. Shizuku rish worked as UID 2000 (shell), which is not root. The provider must therefore report unavailable on that snapshot. KernelSU manager APK presence is not evidence that the kernel backend is loaded.

## Tests

tests/test_termux_su_provider.py uses injected fake subprocess results to cover no-backend discovery, root identity verification, unknown-operation denial, revocation and timeout. It does not grant root or mutate device state.
