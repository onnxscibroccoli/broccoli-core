# Broccoli Core

**Status:** Active historical automation platform / experimental runtime  
**Repository:** `onnxscibroccoli/broccoli-core`  
**Documentation snapshot:** 2026-09-28 23:12 EDT

Broccoli Core is the oldest and largest automation-oriented repository in this account. It contains an Android/Termux-centric agent runtime, local execution kernel, provider integrations, UI observation, agent state, operational tooling, and a very large historical mirror.

It is **not the current canonical OmniKali production implementation**. New production work should inspect Helix, Grasshopper, and grasshopper-kubernetes first.

## Core execution model

The documented kernel is:

```
text → classify → resolve schema → execute → confirm
```

The repository exposes a direct local smoke invocation:

```bash
python -c "from runtime.kernel import Kernel; print(Kernel().tick('turn on bluetooth'))"
```

The project also contains a provider-agnostic problem-solving pipeline and managed transports for accessibility, clipboard, provider, workflow, planning, knowledge, agent coordination, and plugins.

## Contents

The tree contains roughly **5,900 entries**, far more than a normal application repository. Major areas include:

- `runtime/` — kernel/runtime implementation.
- `Agent/Broccoli/` — agent source, bootstrap, worker, context, tools, and state.
- `Agent/Broccoli/mirror/` — large historical Android/Termux automation mirror.
- `Agent/Broccoli/docs/` — tool and workflow documentation.
- `Agent/Broccoli/meta/` — queues, iteration state, health, task metadata, and operational records.
- `.github/workflows/` — CI and edge workflows.
- historical `runs/`, `done/`, `fail/`, UI captures, diagnostics, and generated artifacts.

Some historical paths look like credential or secret-storage locations. **Never expose or publish credential material.** The repository's existence does not mean every historical artifact is safe to redistribute.

## Development cycle

**MATURE PROTOTYPE / HISTORICAL PLATFORM.**

Recent September 2026 commits still touch the runtime and observer/Watch-Me-Do work, but the repository has accumulated years-equivalent experimental state and mirrors. It should therefore be maintained by provenance, not by indiscriminate cleanup.

The engineering rule is: **extract, preserve, and selectively reuse.**

### Validation

Run the complete offline Python suite from the repository root with:

```bash
python3 -m unittest discover -s tests -t . -v
```

The explicit `-t .` is required: using `unittest discover -s tests` alone can put `tests/` on the import path and allow `tests/runtime` to shadow the real `runtime` package. On 2026-10-02 the rooted suite passed 136/136 tests on the Android/Termux target. CI uses the same command.

## How to use it

For kernel experiments:

```bash
cd broccoli-core
python -c "from runtime.kernel import Kernel; print(Kernel().tick('turn on bluetooth'))"
```

For the documented Termux provider path:

```bash
cd "$HOME/broccoli-core"
chmod +x bin/broccoli bin/xai-oauth bin/brocc
./bin/broccoli status
./bin/broccoli ping
./bin/broccoli ask "Say hello from Broccoli Core."
```

OAuth setup is documented through `bin/xai-oauth`. Keep credentials outside Git.

## AI model instructions

Before changing anything, classify the target:

1. current runtime;
2. provider integration;
3. Android/Termux automation;
4. historical state;
5. mirror/provenance;
6. documentation.

Never treat generated state, queues, logs, captures, or mirror artifacts as authoritative source without verifying their provenance.

For OmniKali work, compare the requested change against Helix/Grasshopper before copying architecture forward.

A model should use the sequence:

**inspect → establish provenance → reproduce a narrow behavior → test → document → modify.**

Do not recursively “clean” this repository. Doing so can destroy the evidence that explains later architecture.

## What this repository proves

It proves that substantial local agent/runtime and Android automation code exists, that a local kernel model is implemented, that provider integration exists, and that extensive operational tooling was developed.

It does **not**, by itself, prove current production availability, current credentials, current device state, or equivalence with the current OmniKali production system.

**Bottom line:** Broccoli Core is an important ancestor and experimental laboratory for the agent-control lineage, not the current production source of truth.


## Cross-Repository Knowledge Graph

**GRAPH TAG: `OMNIKALI-KG-2026-09-28`**

This repository participates in the OmniKali cross-project knowledge graph. **Future AI agents MUST read the graph before making cross-repository architectural changes.** It records repository ownership, dependencies, validated evidence, known failure modes, development state, and consolidation rules.

Graph file: [`.omnikali/project-knowledge-graph.md`](.omnikali/project-knowledge-graph.md)

**Agent rule:** do not treat this README or repository name as proof of runtime capability. Verify against tests, acceptance evidence, production contracts, and live behavior. Preserve restore points before risky changes, make the smallest atomic change, record evidence and timestamps, and update the graph whenever architecture, ownership, dependencies, proof, or failure knowledge changes.

## Android authorization hardening (source review, 2026-11-04)

The standard Android action dispatcher now validates strict action schemas and requires a trusted, identity-bound governor ALLOW decision before any device-changing action. Shared-storage UI dumps and APK exports count as mutations. The unprivileged JSON action CLI has no trusted governor adapter and intentionally blocks all mutations until an authorized controller integration is complete. Read-only inspections remain available.

This increment is **offline verification only** and does not establish an end-to-end governor across legacy Rish callers or live Shizuku readiness. See [Android zero-trust execution boundary](docs/architecture/zero-trust-execution.md) and [governor regression tests](tests/test_android_governor_boundary.py). No production Android access is claimed.

## Android / Termux transport status (2026-10-02)

On the Samsung Android 15 device, privileged Android automation from Remote Desktop Commander must use `tools.android_transport.RishTransport`. RDC/background children can lack Android runtime variables such as `BOOTCLASSPATH`; direct `rish` calls from that reduced environment can return misleading results. `RishTransport` re-enters the full Termux context through `RunCommandService` and then invokes the canonical `lib/rish_run.sh` wrapper.

Legacy callers using `lib/broccoli_rish_shell.py` also delegate to `RishTransport`; its `rish_ok()` contract is `(ok: bool, evidence: str)`, matching the tracked self-test callers.

For a fail-closed live transport proof from either Termux or an RDC/background caller, run `bash lib/rish_transport_probe.sh`. The probe writes its target-side evidence to `/sdcard/OmniKali/broccoli/rish-transport-proof.txt`.

AutoJS remains an **optional** adapter. The installed default package is `org.autojs.autojs.modify`. Verify the package/activity/transport without Grok-specific payloads with:

```bash
cd "$HOME/broccoli-core"
python3 scripts/autojs_run.py smoke
```

The legacy `read` and `fsm` modes require `/sdcard/broccoli/autojs/grok_read_chat.js` and `/sdcard/broccoli/autojs/grok_button_fsm.js`. If those payloads are absent, the adapter now fails immediately instead of waiting for an output file that cannot be produced. The side-effect-free `smoke` check uses a bounded two-attempt retry for cold-start or transient Rish launch failures because AutoJS/Shizuku can be reclaimed under memory pressure; `read` and `fsm` remain single-shot to avoid duplicate UI actions. The primary production-capable Android path remains Rish + UIAutomator / accessibility surfaces; AutoJS should not be made a hard dependency.


## Historical artifact recovery and CI/CD audit (2026-12-12)

Preservation precedes consolidation. The device's all-ref Git bundle was created and verified without modifying its working tree. The [historical audit](docs/HISTORICAL_ARTIFACT_AUDIT.md), [branch snapshot](docs/HISTORICAL_REFS.json), [tool registry](docs/TOOLS.md) and [machine-readable tool registry](docs/TOOLS.json) distinguish recovered metadata, historical claims and current acceptance. The read-only provenance generator in `scripts/historical_catalog.py` catalogs reachable Git objects and tree relationships without executing archived code. Physical-device acceptance, release/attachment recovery, review of untracked artifacts and complete cross-archive reconciliation remain open; do not label this inventory a production release.

The provenance CI also indexes historical path versions and tool candidates. See the [Actions artifact inventory](docs/HISTORICAL_ACTIONS_ARTIFACTS.json) and [RDC reconciliation evidence](docs/HISTORICAL_ARTIFACT_AUDIT.md). No local-only recovered content is published automatically.

A versioned [historical tool-path register](docs/HISTORICAL_TOOL_PATHS.jsonl) retains 3,092 tool-candidate path versions (2,407 distinct paths) from verified CI. Synthetic regression tests verify deleted, renamed, aliased and branch-only path coverage. The register is a historical provenance index, not an executable tool allowlist.

## Reconciled recovery receipt

[HISTORICAL_RECONCILIATION_RECEIPT.json](docs/HISTORICAL_RECONCILIATION_RECEIPT.json) records the completed private reconciliation, encrypted SD backup and successful post-merge CI. All 2,407 distinct tool-candidate paths in the reconciled device snapshot match the versioned remote path register. Nine additional historical versions across five already-listed paths remain preserved privately pending content review. The fixed-snapshot union comprises 3,101 path/version records; this is not a count of working tools.
