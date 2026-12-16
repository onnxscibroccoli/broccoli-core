# OnDevice baseline — 2026-12-15 (America/New_York)

Runtime source: `53808a902f845d9b1eb9acc7af46d164e68a9d09` (historical audit pass 5). This is a physical-device baseline, not release acceptance. No runtime source edits were made.

## Environment and preservation

Samsung SM-A146U, Android 15/API 35, aarch64; Termux UID 10347; Shizuku/Rish UID 2000, SELinux shell domain. Python 3.14.10 differs from CI Python 3.11/3.12. Existing `~/broccoli-core` remains at `d74726a6323af698fbc3364d531d417e2aa27fac` with pre-existing local changes. Tests used separate detached worktree `~/broccoli-ondevice-53808a9`.

## Measured results

| Check | Result | Limit |
|---|---|---|
| Direct Rish identity | PASS: UID 2000, model/API returned | Read-only transport only |
| Repository `lib/rish_run.sh` | PASS: UID 2000, exit 0 | Does not certify task outcomes |
| Python `RishTransport` | PASS: UID 2000, exit 0, 3013 ms | One sample; not a benchmark |
| Missing Rish executable | PASS: fail closed, exit 79 | Simulated missing executable, not actual permission revocation |
| Focused transport/policy unittest | 21 passed | Mocked action backends |
| Expanded focused pytest | 39 passed, 5 subtests passed | Overlaps baseline; do not add counts |
| Pytest collection, `tests/` | 232 collected | Historical mirrors and seven outside-root files excluded |
| Unittest discovery, `tests/` | 168 discovered | CI's four explicit pytest files do not cover all remaining tests |
| Baseline pytest execution | 224 passed, 4 failed, 19 subtests passed; 1 warning | Four tests in `tests/test_device.py` excluded |
| Display enumeration | Only display ID 0 | Independent display fixture unavailable |

77 test-named files contain 241 statically identified test functions/methods across tests/runtime/integration/simulation. This is a source inventory, not an executed-test count. Four of the seven outside-root files contain no test functions; their top-level scripts were not executed.

`tests/test_device.py` directly calls Bluetooth and notification functions without mocking their device boundary. It was excluded to preserve phone state. Tests in the selected run use synthetic/mocked inputs; those results do not establish accessibility, permission-revocation, independent-display, encryption-at-rest or full recovery acceptance.

## Failures retained without masking

- `test_bootstrap_registry_reports_start_failure` and `test_bootstrap_registry_reports_stop_failure`: `FakeGrokAgent() takes no arguments` when bootstrap injects provider and bus.
- `test_runtime_bootstrap_smoke`: same stale fake constructor.
- `test_bootstrap_stack_emits_lifecycle_and_transport_health`: published transport names contain `None` instead of `grok`.
- Warning: `test_cli_status_without_tokens` returns an integer instead of None.

Termux venv creation failed during ensurepip. Pip installation also failed importing `pip._internal.operations.install.wheel`. Pytest 9.2.0 and its pure-Python dependencies were downloaded as wheels and loaded through isolated PYTHONPATH; system packages were not replaced. Wheel hashes and logs remain in local reports.

## Independent display gate

`cmd display help` advertises enumeration and control of connected displays, but no creation command on this device. This does not prove Android VirtualDisplay APIs are impossible; it means this shell path provides no creation facility. Only ID 0 was observed. No app was launched and no primary-display action or fallback was performed.

The historical `broccoli_secondary_display.py` delegates to `display_lane`, which changes scheduling policy and does not create a display. Its hard-coded home library path is absent on this phone. The untracked live `tools/rish_display.py` identifies itself as Ruto-backed; it was inspected, not substituted for the original direct path or executed.

## Evidence and continuation

Raw local evidence: `reports/ondevice-20261215/` in the isolated worktree, including collection, baseline/focused logs, canonical Rish output, Python transport receipts, display help/IDs, wheel hashes and the bounded local filename census. Raw device/archive paths are not intended for public Git.

Next gates: remediate the three stale fixture failures and provider health identity; make device tests explicitly offline; reconcile all pytest discovery in CI; review seven outside-root test scripts separately; reconcile local/archive source candidates; then test a supported consented accessibility/display fixture and actual revocation. PR #80 timeout integration remains unresolved. No mutation replay, full acceptance, production certification or benchmark is claimed. Git/Drive synchronization of private raw evidence is not performed by this baseline.

Local filename census stopped at its 90-second budget after 1,082 directories. It is incomplete and did not expand archives. Candidate matches are recorded by path/size/SHA-256 locally; no missing entry point is declared recovered on that basis.
