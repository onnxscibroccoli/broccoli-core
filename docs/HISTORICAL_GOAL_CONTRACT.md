# Historical goal and tool contract — pass 1

This register reconciles historical requirements by stable capability ID instead of the inconsistent milestone numbering. Source baseline `126a5827ed06bd1f639eea22493664164e8325af`. Historical goal claims are retained, not promoted to current production status. The exact source paths and blob identities, all declaration rows and acceptance targets are in [HISTORICAL_GOAL_CONTRACT.json](HISTORICAL_GOAL_CONTRACT.json).

## Goal crosswalk

| Stable ID | Historical requirement | Issue sources | Evidence level | Remaining acceptance |
|---|---|---|---|---|
| `foundation` | EventBus, shared publisher, runtime and lifecycle | [#2](../../issues/2) | COMPONENT_OFFLINE | One runtime authority and clean startup/shutdown |
| `sync` | Repository health, Git synchronization, approved encrypted Drive synchronization | [#2](../../issues/2) | PARTIAL | Verify authorized round trip, conflict handling and backup |
| `recovery` | Health, heartbeat, component transitions, bounded recovery | [#2](../../issues/2) | COMPONENT_OFFLINE | Fault injection and verified recovery without duplicate processes |
| `accessibility` | Observer, semantic model, cache, incremental diff, window state | [#2](../../issues/2) | COMPONENT_OFFLINE | Fresh observations, semantic correctness and permission-denied behavior |
| `perception` | Persistent semantic cache, capability profile, path memory, incremental graph, vision fallback | Historical docs | PARTIAL | Prove freshness and semantic-first fallback |
| `workflow` | Engine, workflow governor, scheduler, verification and bounded retry | [#2](../../issues/2) | COMPONENT_OFFLINE | Verify outcomes, cancellation and bounded recovery |
| `knowledge` | Knowledge graph, learning, persistent context and adaptive planner | [#2](../../issues/2) | PARTIAL | Persistent provenance and validated feedback |
| `providers` | Provider SDK, failover, offline Echo and bounded Onyx loop | [#2](../../issues/2), [#28](../../issues/28), [#35](../../issues/35) | PARTIAL | Adapter conformance, explicit entitlement and offline fallback |
| `coordination` | Governor, distributed coordination, plugins and tool registry | [#2](../../issues/2), [#114](../../issues/114) | PARTIAL | User-authorized tasks, immutable handoff and artifact verification |
| `production` | Metrics dashboard, recovery escalation, performance and unified bootstrap | [#2](../../issues/2) | COMPONENT_OFFLINE | Fresh health evidence across all required components |
| `ingest` | Authorized exports/imports, common schema and cross-provider search | [#28](../../issues/28), [#29](../../issues/29), [#41](../../issues/41) | PARTIAL | Fixture-based normalization, consent, deduplication and encrypted retention |
| `accounts` | Explicit account selection, privacy-preserving identity mapping and conflict handling | [#28](../../issues/28), [#31](../../issues/31) | PARTIAL | Test attribution across independent authorized accounts |
| `memory` | Offline-first store, user-controlled keys, export, deletion and optional encrypted backup | [#28](../../issues/28), [#36](../../issues/36), [#40](../../issues/40) | PARTIAL | Verify at-rest protection, migrations, restoration and key lifecycle |
| `vectors` | Local embedding, incremental indexing and cross-provider retrieval | [#28](../../issues/28), [#30](../../issues/30), [#42](../../issues/42) | PARTIAL | Relevance, resource limits, encrypted persistence |
| `intent` | Intent library, Markov/ONNX/model routing, simulation, confirmation and learning | [#28](../../issues/28), [#43](../../issues/43), [#49](../../issues/49), [#52](../../issues/52) | PARTIAL | Dry/live separation, authorization and observed result |
| `bluetooth` | Bluetooth intent, actual state verification, notification and user revocation | [#28](../../issues/28), [#32](../../issues/32), [#44](../../issues/44), [#52](../../issues/52) | LIVE_PENDING | Authorized physical-device test |
| `calendar` | Calendar availability and events, local reminders, accessible confirmation | [#28](../../issues/28), [#34](../../issues/34), [#46](../../issues/46) | STUB_OR_PARTIAL | Real scheduling, notification delivery and revocation |
| `sensors` | Local voice, touch, gaze and optional camera inputs for accessibility friction insights | [#28](../../issues/28), [#33](../../issues/33), [#45](../../issues/45) | PLANNED_OR_UNLOCATED | Per-sensor consent, local processing, non-diagnostic evidence and privacy controls |
| `personal_model` | Opt-in local personalization and evaluation of reduced user friction | [#28](../../issues/28), [#37](../../issues/37) | PLANNED_OR_UNLOCATED | User-controlled corpus, no unauthorized data transfer, measured benefit |
| `progress` | Private periodic insight summaries from authorized data | [#28](../../issues/28), [#33](../../issues/33), [#45](../../issues/45) | PLANNED_OR_UNLOCATED | User review, uncertainty and no medical diagnosis claims |
| `edge` | Encrypted relay, optional edge inference and heterogeneous user-controlled compute | [#28](../../issues/28), [#48](../../issues/48), [#119](../../issues/119) | PARTIAL | Offline independence and authorized deployment proof |
| `rish` | Non-root direct Termux transport; caller-specific adapters remain optional | [#57](../../issues/57), [#70](../../issues/70), [#71](../../issues/71) | HISTORICAL_TRANSPORT_RECEIPT | Reproduce direct route; compare adapters under identical authorized conditions |
| `display` | Primary-screen separation, display lifecycle, permission-aware observation and verification | [#66](../../issues/66), [#113](../../issues/113) | OWNER_REPORTED_LIVE_NOT_REAUTHENTICATED | Recover original non-Ruto receipt and test independently |
| `clipboard` | Consent-scoped clipboard exchange, context, reporting and reviewed code handoff | [#114](../../issues/114) | HISTORICAL_DECLARATION_PARTIAL | Restore missing declared sources, protect private clipboard contents |
| `harvest` | Authorized conversation observation, normalized ingestion, research status and output capture | [#56](../../issues/56), [#113](../../issues/113) | NEGATIVE_OR_PARTIAL_RECEIPT | Distinguish message content from UI chrome; supported sessions only |
| `watchme` | User-authorized demonstration recording, search and replay | Historical docs | OFFLINE_LIVE_PENDING | Verified authorized replay without primary-screen disruption |
| `mobile_mcp` | Local tool service lifecycle and independent recovery | [#62](../../issues/62) | HISTORICAL_LIVE_RECEIPT | Fresh single-instance and recovery checks |
| `release` | Structured diagnostics, regression matrices and source-bound acceptance | [#2](../../issues/2), [#35](../../issues/35), [#47](../../issues/47), [#52](../../issues/52), [#114](../../issues/114) | OFFLINE_CI_PASS | All reviewed tests, device acceptance, reproducible release and rollback |

## Conflicting milestone labels

The master roadmap, issue #28, issue titles #29–37, and parallel build issues #38–48 reuse M1–M10 differently. M10 is both edge compute (#48) and the intent schema engine (#49). The JSON preserves all four mappings rather than overwriting earlier goals. Issue #2 reports eight completed phases on alpha-testing; that is a historical implementation claim, not current device acceptance. `docs/GOALS_STATUS.md` and `docs/RUNTIME_OUTCOME_CONTRACT.md` explicitly retain incomplete live capabilities and placeholder outcomes.

## Tool declaration retention

Every declaration in the previous audit is carried forward: 29 historical brocc commands, 31 historical home entry points (17 exact source basenames still unlocated), 14 current-source command declarations, 12 baseline bin paths and 12 commands from two additional CLI surfaces. These are 98 declaration rows, not 98 distinct functioning tools. Each row has a provisional capability association or UNCLASSIFIED. Source equivalence still requires evidence. July 10 `TOOLS_COMMIT.json` records verified clip marker `CLIP_V2_023838`, persistent loop and codev mode; this is a historical declaration, not a new clipboard or loop test. The missing source entries remain explicit recovery targets.

## Implementation selection contract

Preserve the original direct Termux/Shizuku/Rish lineage. RDC is a later testing/caller adapter, not a required runtime dependency. Ruto and AutoJS are optional. An alternative must match the authorized outcome and isolation requirements before comparing latency, CPU/RAM, retry count and failure behavior. No benchmark was run in this pass. Never silently fall back to the primary screen or an unrelated executor. Use supported permissions, explicit consent, revocation and Governor control; do not restore experimental privileged or unsupported access paths as production tools. Preserve their historical provenance separately.

## Remaining reconciliation passes

Pass 2: branch-specific research and issue history; recover exact source versions for outstanding declarations. Pass 3: canonical component mapping and negative evidence. Pass 4: coverage reconciliation across historical specs and command namespaces; identify missing tests and candidate comparisons. Pass 5 if needed: resolve outstanding evidence and freeze a source-bound device acceptance matrix. RDC/device tests are deferred until the owner-requested reconciliation passes finish. No automatic claim of production readiness.
