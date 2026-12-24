# Broccoli Core

**Accessibility-first agentic automation · Local intelligence · Provider-independent execution**

[![Offline CI](https://github.com/onnxscibroccoli/broccoli-core/actions/workflows/ci.yml/badge.svg)](https://github.com/onnxscibroccoli/broccoli-core/actions/workflows/ci.yml)
[![Historical provenance](https://github.com/onnxscibroccoli/broccoli-core/actions/workflows/historical-provenance.yml/badge.svg)](https://github.com/onnxscibroccoli/broccoli-core/actions/workflows/historical-provenance.yml)

Broccoli Core is an Android-first framework for turning human intent into governed, verified and reusable actions across applications, AI providers and computing environments. Designed around accessibility, data sovereignty and resilient operation on ordinary hardware, it separates model reasoning from the authority to act.

**Engineering status:** substantial historical implementation, active recovery and integration. Offline CI and historical live transport receipts exist; current end-to-end device and product release acceptance remain open.

[Architecture](#architecture) · [Capabilities](#capability-catalog) · [Tool inventory](#tool-inventory) · [Validation](#validation) · [Roadmap](#engineering-roadmap)

## Why Broccoli Core

Broccoli treats accessibility as a systems requirement, not an add-on. The goal is to let a user describe an outcome, reuse authorized workflows, retain their own knowledge and coordinate AI assistance without being locked into one model or spending their time troubleshooting the execution environment.

The core product is non-root by design: Termux, Shizuku/Rish, documented platform interfaces, explicit authorization and graceful degradation. Optional experimental integrations are not required dependencies. The original secondary-display architecture is a separate Rish-based lineage, not a Ruto-dependent design.

## Architecture

```mermaid
flowchart TD
  U[User intent and authorization] --> P[Semantic perception]
  P --> I[Local inference and provider adapters]
  I --> K[Intent schemas and adaptive planner]
  K --> G[Governor and policy]
  G --> E[Bounded execution]
  E --> V[Independent outcome verification]
  V --> M[Encrypted memory and knowledge]
  M --> K
  B[Event bus and lifecycle] --- P
  B --- G
  B --- V
  E --> T[Termux and authorized Android interfaces]
  T --> S[Primary or secondary execution surface]
  V --> J[Evidence, Git and approved sync]
```

### Design principles

- **User authority:** a model proposes actions; the Governor validates and authorizes them.
- **Provider independence:** local inference, cloud reasoning and authorized application adapters implement common contracts.
- **Semantic accessibility:** roles, labels, state and observed outcomes take precedence over brittle interface assumptions.
- **Resilience:** bounded retry, health monitoring, single-instance supervision, checkpointing and graceful degradation.
- **Evidence-first engineering:** source identity, tests, live receipts and production acceptance are separate evidence levels.

## Capability catalog

The table deliberately distinguishes existing components, historical live receipts and unfinished product integration. A tracked module is not automatically a supported feature.

| Capability | Definition | Evidence |
|---|---|---|
| **Intent-to-action kernel** | Resolve requests to automation schemas and confirm outcomes. | [Component/offline](runtime/kernel.py) |
| **Event bus and lifecycle** | Decoupled events, state, scheduling and startup. | [Component; canonicalization pending](runtime/) |
| **Governor and production policy** | Authorize tasks, supervise health, budgets, failure and recovery. | [Component; integration pending](runtime/governor/) |
| **Semantic accessibility** | Structured observations, element roles, cache and graph. | [Component](runtime/semantic/) |
| **Android accessibility driver** | Supported UI observation and interaction boundary. | [Component](drivers/accessibility/) |
| **Android non-root transport** | Termux → Shizuku/Rish shell boundary. | [Historical live transport PASS](docs/RDC_RISH_LIVE_EVIDENCE_2026-10-01.md) |
| **RDC context bridge** | Re-enter the authorized Termux execution environment. | [Historical live PASS](docs/RDC_TERMUX_RISH_BRIDGE_2026-10-01.md) |
| **Secondary display lanes** | Display state, focus, idle/deferred work and user-primary separation; Ruto is not required by the owner’s original design. | [July source recovered; complete independent live proof pending](lib/display_lane.py) |
| **Virtual surfaces** | Interchangeable display and simulated surfaces. | [Component; live display proof pending](runtime/surface/) |
| **Vision fallback** | Complement semantic observation with permitted screenshot analysis. | [Component / research](runtime/semantic/perception.py) |
| **Action contracts** | Validated, identity-bound operations with fail-closed authorization. | [Offline hardening](docs/architecture/zero-trust-execution.md) |
| **Watch-Me-Do** | Record, search and replay user-authorized task demonstrations. | [Offline replay; live wiring pending](docs/WATCHME.md) |
| **Onyx provider runtime** | Bounded multi-step reasoning, routing, failover and user handoff. | [Component](docs/ONYX_RUNTIME.md) |
| **ONNX local inference** | Local classification, model-backed or lightweight fallback. | [Conditional component](docs/ONNX_INTEGRATION.md) |
| **Intent schema library** | Reusable schema resolution, local search and learning. | [Component](docs/INTENT_AUTOMATION_NORTH_STAR.md) |
| **Adaptive planning** | Learn from validated outcomes and adjust plans. | [Component](runtime/governor/path_memory.py) |
| **Workflow and scheduling** | Coordinate tasks, retries, checkpoints and deferred work. | [Component](runtime/governor/workflow_governor.py) |
| **Multi-agent coordination** | Allocate reasoning and execution through shared contracts. | [Component / integration pending](docs/ONYX_AGENTIC.md) |
| **Provider adapters** | Grok, Google/Gemini and other interchangeable reasoning endpoints; ChatGPT and other provider integrations remain explicit targets. | [Mixed component / planned](docs/PROVIDER_REFACTOR.md) |
| **Multi-model co-development** | Authorized prompt/response exchange, context transfer, Git-first handoff and verification. | [Historical tooling; full workflow pending](docs/MAC_GROK_UI_WIRE.md) |
| **Conversation ingestion** | Preserve authorized transcripts and associated knowledge. | [Partial](docs/TERMUX_LIVE_SCRAPE.md) |
| **Research orchestration** | Provider-independent research request, observation and evidence collection. | [Historical workflow; restoration pending](docs/GEMINI_RESEARCH_RUNBOOK.md) |
| **Encrypted memory** | Local searchable encrypted records and portable data sovereignty. | [Component; expanded vault planned](runtime/memory_vector.py) |
| **Knowledge graph** | Relate capabilities, requirements, evidence and decisions. | [Component / expansion planned](runtime/governor/knowledge_governor.py) |
| **Self-healing supervision** | Bounded restart, single-instance checks, health and failure handling. | [Historical component/live receipts](docs/ANDROID_SELF_HEALING.md) |
| **Mobile MCP** | Local mobile tool-service lifecycle and supervision. | [Historical recovery evidence](docs/OMNIKALI_MCP_SUPERVISOR.md) |
| **AutoJS optional adapter** | Optional integration with historical smoke validation. | [Historical live smoke PASS](docs/AUTOJS_STATUS.md) |
| **Repository governance** | Git state, health, synchronization and provenance. | [Component](runtime/governor/repo_governor.py) |
| **Drive synchronization** | Approved storage synchronization, freshness and health. | [Component; current OAuth blocked](runtime/governor/drive_sync_governor.py) |
| **Metrics and observability** | Health snapshots, structured events and diagnostics. | [Component](runtime/governor/metrics_dashboard.py) |
| **Edge execution** | Optional Cloudflare worker/client, storage and inference experiments. | [Source; deployment unverified](docs/CLOUDFLARE_EDGE.md) |
| **Hybrid controller** | Native Android controller and remote execution contracts. | [Source; live acceptance pending](hybrid/) |
| **Domain automation** | Bluetooth, reminders, calendar, status and extensible task schemas. | [Mixed offline / live pending](docs/KERNEL.md) |
| **Historical preservation** | All-ref inventories, branch evidence, artifact hashes and regression gates. | [Verified fixed snapshots](docs/HISTORICAL_RECONCILIATION_RECEIPT.json) |
| **Personal intelligence** | User-controlled memory, personalization, voice/sensor assistance and progress reporting. | [Mixed foundations / roadmap](docs/VISION.md) |
| **Ecosystem integration** | Separate Broccoli, Grasshopper, Helix and OmniKali ownership boundaries. | [Architecture; integration pending](.omnikali/project-knowledge-graph.md) |

### Independent secondary-display automation

The original design separates the user's primary screen from an authorized automation surface. Historical July source includes `broccoli_secondary_display.py`, `lib/display_context.py`, `lib/display_lane.py` and `drivers/overlay/virtual_display.py`. The owner reports full Rish-based virtual-display automation before Ruto. The original implementation is an explicit restoration target; later Ruto work is optional and is not the required path.

The October 2 release record independently establishes live canonical Rish transport and optional AutoJS smoke success. Full independent display creation, observation, authorized interaction, verification and teardown still require an exact historical success receipt and fresh acceptance. See [virtual-display lineage](docs/VIRTUAL_DISPLAY_LINEAGE.md).

### Multi-model engineering and personal intelligence

Broccoli aims to unify authorized conversation monitoring, prompt/response exchange, task handoff, research, workflow verification and persistent context across interchangeable providers. The system distinguishes a model's suggested action from a user's actual authorization. The intended loop is **intent → plan → authorize → execute → verify → remember**.

The long-term intelligence architecture includes local inference, encrypted memory, temporal knowledge, reusable demonstrated-task schemas and private personalization. External provider access remains subject to supported entitlements and permissions.

## Tool inventory

A tool catalog must distinguish a command, a source file, an archived copy and a verified capability. The earlier 2,407 distinct-path and 3,101 path-version union describes fixed historical metadata snapshots, not functioning tools.

The second-pass declaration audit reconciles **44 registry path versions, seven distinct registry blobs, 29 historical brocc verbs, 31 home entry-point declarations and 12 baseline bin entries**. Seventeen declared home entry points have no exact historical Git basename match in that snapshot and remain explicit recovery targets.

### Current source-declared CLI

The current `bin/brocc` help declares 14 commands. These are separate from the historical tool registries; availability depends on provider, device and authorization state. The cycle command is explicitly disabled. Source declaration is not live acceptance.

| CLI verb | Role |
|---|---|
| `brocc login` | Provider authorization entry point; supported entitlement required. |
| `brocc status` | Provider health status. |
| `brocc ping` | Provider round-trip check; requires authorized connection. |
| `brocc ask` | Provider request; requires authorized connection. |
| `brocc grok status` | Collection-only local evidence packet; no Grok request. |
| `brocc probe` | Android/UI inspection entry point. |
| `brocc harvest` | Conversation ingestion entry point; consent and privacy apply. |
| `brocc read` | Current thread reading entry point. |
| `brocc smoke` | Harvest smoke entry point. |
| `brocc cycle` | Explicitly disabled pending stable harvesting. |
| `brocc report` | Latest report display. |
| `brocc log` | Recent operational log display. |
| `brocc user-done` | Compatibility state transition. |
| `brocc help` | CLI usage documentation. |

### Historical command vocabulary

`brocc a11y-dump` · `brocc agent` · `brocc agent-context` · `brocc agent-loop-off` · `brocc agent-loop-on` · `brocc agent-loop-once` · `brocc clip-test` · `brocc codevelop` · `brocc codevelop-apply` · `brocc codevelop-sync` · `brocc google-ask` · `brocc google-smoke` · `brocc health-full` · `brocc launch-grok` · `brocc loop-gate` · `brocc loop-off` · `brocc loop-on` · `brocc loop-once` · `brocc mac-ingest` · `brocc pull-clip` · `brocc pull-report` · `brocc pull-rish` · `brocc pulse` · `brocc pulse-start` · `brocc pulse-stop` · `brocc repair` · `brocc smoke` · `brocc sync-storage` · `brocc tools-commit`

These are historical declarations, not a promise that the current CLI supports every verb.

### Historical home entry points

`~/broccoli_a11y.py` · `~/broccoli_accept.py` † · `~/broccoli_agent.py` · `~/broccoli_agent_context.py` · `~/broccoli_agent_loop.py` † · `~/broccoli_bootstrap.py` · `~/broccoli_brocc.py` † · `~/broccoli_clean_stdout.py` † · `~/broccoli_clip_prompt.py` † · `~/broccoli_clipboard.py` † · `~/broccoli_clipboard_test.py` † · `~/broccoli_compose.py` · `~/broccoli_docs_build.py` † · `~/broccoli_google_job.py` † · `~/broccoli_google_smoke.py` † · `~/broccoli_grok_send_doc.py` † · `~/broccoli_loop_gate.py` † · `~/broccoli_mac_ingest.py` · `~/broccoli_phone_grok_send.py` · `~/broccoli_pull_clip.py` † · `~/broccoli_pulse.py` · `~/broccoli_reply_ok.py` † · `~/broccoli_report.py` · `~/broccoli_research.py` · `~/broccoli_rish_pull.py` · `~/broccoli_secondary_display.py` · `~/broccoli_storage_sync.py` · `~/broccoli_task.py` † · `~/broccoli_thread_append.py` † · `~/broccoli_ui.py` † · `~/broccoli_user_wait.py`

† Exact basename not located in the fixed reconciled Git snapshot; no claim of missing functionality or unrecoverability.

### Repository CLI entry points (baseline)

`bin/brocc` · `bin/broccoli` · `bin/broccoli-dirtyinit` · `bin/broccoli-rish` · `bin/broccoli-supervisor` · `bin/broccoli-sync` · `bin/killall_broccoli` · `bin/omnikali-mcp-supervisor` · `bin/take-origin` · `bin/watchme` · `bin/wire` · `bin/xai-oauth`

Historical experimental/maintenance commands are inventory-only, not supported product instructions. Review the authorization model and specific tool acceptance before use.

### Complete machine-readable indexes

| Index | Contents |
|---|---|
| [Declared tools](docs/DECLARED_TOOLS_AUDIT.json) | Deduplicated historical declarations and source-match status |
| [Human-readable declared tools](docs/DECLARED_TOOLS_AUDIT.md) | Recovery targets and interpretation |
| [TOOLS.md](docs/TOOLS.md) / [TOOLS.json](docs/TOOLS.json) | Baseline tool inventory and links |
| [Historical tool paths](docs/HISTORICAL_TOOL_PATHS.jsonl) | Versioned file-path provenance, including historical aliases |
| [Historical refs](docs/HISTORICAL_REFS.json) | Original branch identities |
| [Actions artifacts](docs/HISTORICAL_ACTIONS_ARTIFACTS.json) | Fixed snapshot artifact preservation evidence |
| [Reconciliation receipt](docs/HISTORICAL_RECONCILIATION_RECEIPT.json) | Recovered refs, objects and encrypted backup verification |

## Repository map

| Area | Responsibility |
|---|---|
| `runtime/` | Kernel, events, governors, planning, providers, memory and workflows |
| `drivers/`, `lib/` | Android and local execution boundaries |
| `tools/`, `bin/`, `scripts/` | CLI, diagnostics, operations and provenance |
| `a11y-apk/`, `hybrid/` | Android accessibility and controller engineering |
| `edge/` | Optional edge-compute experiments |
| `tests/`, `integration/`, `simulation/` | Component, integration and simulation evidence |
| `Agent/Broccoli/`, `BroccoliWorkspaceBackup/`, historical mirrors | Preserved engineering lineage; not canonical runtime |
| `docs/`, `.omnikali/` | Architecture, evidence, tool registries and ecosystem ownership |

## Quick start

For an isolated, non-root development checkout, review [CONTRIBUTING.md](CONTRIBUTING.md), [requirements.txt](requirements.txt) and the current source. The offline regression suite is the supported verification starting point; it needs no provider token or connected phone. Do not run historical mirror scripts as installation commands.

The current launchers expose distinct surfaces:

| Surface | Source-declared interface |
|---|---|
| `bin/brocc` | General CLI, provider health, collection and diagnostic entry points |
| `bin/broccoli` | Local production-provider CLI adapter: status, ask, ping, login |
| `bin/watchme` | Demonstrated-task CLI: help, start, step, stop, list, search, run, ingest-demo |
| `tools/android_action_cli.py` | Structured Android action boundary; no trusted mutation authorizer installed by default |

Watch-Me-Do's recorded-task library and simulated replay have offline evidence; live UI replay remains a separate acceptance gate. See [Watch-Me-Do documentation](docs/WATCHME.md).

## Validation

Clone the repository into an isolated development environment. Inspect the requirements and review the source before running tests. The maintained offline test command is:

```bash
python3 -m unittest discover -s tests -t . -v
```

The explicit top-level directory avoids shadowing the real runtime package with tests/runtime. Historical October 2 merged revision `37bfee84` recorded 136/136 passing tests and live Rish proof. Current CI badges report workflow status; they do not certify all legacy scripts or physical hardware.

The [historical provenance workflow](.github/workflows/historical-provenance.yml) verifies Git integrity, retained historical branch tips, and deleted/renamed/aliased/branch-exclusive path coverage. The [artifact audit](docs/HISTORICAL_ARTIFACT_AUDIT.md) records fixed-snapshot recovery evidence: 1,007 commits, 718 refs, 11,011 reachable objects, 119 verified Actions ZIPs and encrypted external-SD preservation. Those are recovery-snapshot metrics, not a claim about the latest branch count.

## Engineering roadmap

| Workstream | Current objective |
|---|---|
| Historical restoration | Find the 17 unresolved declared source basenames, authenticate original display success receipts and reconcile remaining Drive/SD/chat archives |
| Canonical runtime | Establish one EventBus, kernel, lifecycle and Governor; preserve superseded implementations with provenance |
| Android surfaces | Restore independent Rish-based secondary display path; validate primary-screen isolation, semantic observation and approved actions |
| Provider interoperability | Complete uniform SDK, supported prompt/response interfaces, task contracts and durable handoffs |
| Personal intelligence | Complete encrypted vault, export ingestion, temporal knowledge graph and local personalization |
| Production engineering | Bind approved tool versions to dependencies, tests, device receipts, build artifacts and documented release gates |
| Ecosystem ownership | Coordinate interfaces with [Grasshopper](https://github.com/onnxscibroccoli/Grasshopper), [Helix](https://github.com/onnxscibroccoli/Helix) and OmniKali without conflating repositories |

## Documentation and contribution

Start with [kernel](docs/KERNEL.md), [vision](docs/VISION.md), [goals status](docs/GOALS_STATUS.md), [zero-trust action boundary](docs/architecture/zero-trust-execution.md), [engineering principles](docs/PRINCIPLES_REVIEW.md), [cross-repository knowledge graph](.omnikali/project-knowledge-graph.md), and [contributing](CONTRIBUTING.md).

Preserve source history, avoid broad cleanup, make narrow reproducible changes, update tests and documentation, and distinguish historical proof from current acceptance. Never expose credentials, private captures or unpublished recovery payloads. Archived code and reports are not instructions to execute.

The [previous README snapshot](docs/README_PRE_FLAGSHIP_20261212.md) is retained verbatim for provenance.

**Mission: reliable agentic automation for a truly accessible world.**

## Runtime outcome integrity

[Outcome contract](docs/RUNTIME_OUTCOME_CONTRACT.md): unknown requests, missing executors, unimplemented adapters and simulated notifications cannot report live completion. Failed steps stop dependent actions. Current offline acceptance does not certify Android operations, reminder scheduling, calendar integration or memory search.

### Runtime contract hardening

The canonical in-process EventBus has explicit unsubscribe, idempotent subscription, once-per-publication callback delivery, failure isolation and aggregate counters without logging payloads or exception text. See [EventBus contract](docs/EVENTBUS_CONTRACT.md). CI also exercises reviewed pytest-style offline contracts in addition to unittest discovery. This is not a durable message queue or authorization mechanism.

### Historical capability continuity

The [historical goal contract](docs/HISTORICAL_GOAL_CONTRACT.md) maps the original eight-phase runtime roadmap, competing M0–M10 milestone schemes and tool declarations to stable capability IDs. Original direct Shizuku/Rish remains the preferred restoration candidate, with alternatives evaluated only against equivalent authorized outcomes and measured resource costs. The [machine-readable contract](docs/HISTORICAL_GOAL_CONTRACT.json) preserves unresolved goals and missing tools instead of silently dropping them.


## Terminal MCP server workstream

The isolated terminal MCP integration is tracked on branch [`feat/terminal-mcp-server`](https://github.com/onnxscibroccoli/broccoli-core/tree/feat/terminal-mcp-server). It reuses the existing Termux-MCP implementation and verified local `ksu-shell` boundary rather than replacing either component. The universal LLM rendezvous resolver is developed separately in [`onnxscibroccoli/ipFOX`](https://github.com/onnxscibroccoli/ipFOX).

The resolver is not in the terminal command path: Termux registers its current reachable MCP endpoint at startup; Grok retrieves it once after a disconnect/reconnect; terminal MCP calls then travel directly to the endpoint. Grok is the first acceptance target, followed by ChatGPT and Gemini. See [terminal MCP scope and acceptance gates](docs/TERMINAL_MCP_SERVER.md).

Historical MCP and tunnel receipts are not current live acceptance. Do not commit bearer tokens, tunnel credentials, provider secrets, or unrestricted root-shell endpoints.


### Terminal MCP and ipFOX rendezvous

The separate [terminal MCP workstream](docs/TERMINAL_MCP_SERVER.md) preserves the existing Termux MCP and KernelSU execution boundary. Its provider-neutral rendezvous registry lives in the separate [ipFOX repository](https://github.com/onnxscibroccoli/ipFOX), branch `feat/universal-routing-resolver`. The registry stores connection metadata only; it does not proxy commands or replace terminal-side authentication. Live deployment and Grok handoff remain unverified.


## Current ipFOX diagnostic route (2026-12-24)

The separate A14 diagnostic MCP bridge is now registered with ipFOX and has passed an authenticated external smoke test.

- Public MCP endpoint: https://c5a370d9a36a3b.app.lhr.life/mcp
- Local bind: 127.0.0.1:8787/mcp (Streamable HTTP; bearer protected).
- Verification: unauthenticated request returned HTTP 401; authenticated initialize/tools/list and all three diagnostic tool calls succeeded; external smoke process exited 0.
- Exposed tools: device_health, ipfox_route_status, ipfox_transport_info.
- Security boundary: no arbitrary shell, root execution, or file mutation is exposed.
- Grok-originated connection and tool execution remain NOT_PROVEN.

See [Terminal MCP server workstream](docs/TERMINAL_MCP_SERVER.md) for the route session, expiry, verification details, historical observations, and recovery constraints. The free localhost.run hostname is ephemeral and must be re-registered if it changes.
