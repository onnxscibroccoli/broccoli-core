# Historical source equivalence — pass 3 checkpoint

Source baseline `81856caec90b1bc6893fbd8b98ab073d95cd9e07`; lineage parent `8cc09310bd6dc3f8c98d5573f760d43316633521` (PR #128). This is a bounded static content review of the alias set from pass 2, not an exhaustive review of all historical commits or a release.

## Content-level reconciliation

54 alias path/version records reduce to 11 unique Git blobs. All 11 were retrieved and inspected. Five declared names have content-level leads; 12 lack even these leads. All 17 exact original basenames remain unresolved and no functional equivalent has been certified. See [machine-readable results](HISTORICAL_SOURCE_EQUIVALENCE.json).

| Historical declaration | Content finding | Current mapping / missing contract |
|---|---|---|
| `broccoli_task.py` | Task queue CLI, context and durable logging | `lib/task_queue.py` retains historical durable log; `runtime/workflow/queue.py` is an in-memory deque. Do not equate them: restart recovery, stable task identity, concurrency and full queue retention need tests. |
| `broccoli_clip_prompt.py` | Bounded text formatter | `clip_promt.py` is present at baseline; formatting is not clipboard exchange. Need explicit interface and boundary cases. |
| `broccoli_clipboard.py` | Explicit clipboard helper, readers, retired variant and unsafe legacy loop | `runtime/clipboard/adapter.py` and supervisor are modern candidates. Require explicit consent, result distinction and data minimization. Legacy command loop is provenance only. |
| `broccoli_agent_loop.py` | Launcher and unbounded continuous loop | `runtime/autonomy/goal_manager.py`, executor, Governor and workflow are modern candidates, not equivalent. Require bounded attempts, cancellation and verified completion; do not restore ungoverned legacy execution. |
| `broccoli_ui.py` | Two XML capture/parser versions | `drivers/accessibility/driver.py`, `runtime/semantic/perception.py` are component candidates. Require current observation, display identity, permission-aware behavior and sanitized events. |

## Independent display: negative evidence retained

- `drivers/overlay/virtual_display.py` at blob `078ad9094cf37816cef2a7584c4c41616398fa0d` implements idle gating and console prompts, not OS display creation.
- `lib/display_lane.py` at blob `41d6904da0aa65a10a075e8cbfabd923d0f67a3b` contains lane/idle/deferred policy, not proof of a distinct display. Missing touch history can be interpreted as idle; this must not authorize a fallback to the primary display.
- `runtime/surface/protocol.py` at blob `173a1d533aac539050aeefa45912232556eef03b` defines lifecycle/session contracts; `runtime/surface/factory.py` at blob `724cf051023c65ef5d81c6056ddcbab16388d1bc` can select a partial adapter or memory fallback. A live request must distinguish these from a verified independent display.
- `tests/test_virtual_surface.py` at blob `bc4db626eb113f1af26391c725f50b0bc99afa76` tests simulated surfaces and the protocol; not Android hardware.
- Preserve the owner's original non-Ruto direct Rish architecture as a recovery target. [Display lineage](VIRTUAL_DISPLAY_LINEAGE.md) identifies the still-unlocated original creation/verification receipt. Ruto, AutoJS and RDC are optional; no primary-screen fallback without separate explicit authorization.

## Cross-component gaps found by source inspection

- `runtime/clipboard/consumers.py` logs command text; remove sensitive payloads from routine telemetry and verify consent/revocation. `runtime/clipboard/supervisor.py` emits a recovery event after start; independent post-recovery health must be established before claiming recovery.
- `runtime/semantic/perception.py` implements cache, observer and vision ordering, but does not itself establish independent freshness, display binding or authorization. A cached observation alone cannot verify a new mutation.
- `drivers/accessibility/driver.py` publishes raw XML, without a display-specific receipt in this implementation. Scope observations and sanitize logs/events; test privacy and stale results.
- `runtime/workflow/queue.py` does not implement durable queue semantics. Preserve the historical persistence objective, not the legacy implementation's assumptions.
- PR #80 is open at `e067cc084c5db664de55ddfdfedcf05316d0593e`. Its reported historical green merge tests do not establish current-main integration. Reconcile the trusted transport boundary, ambiguous outcomes, no automatic replay and independent semantic verification separately.

## Stage boundary

Pass 1 merged (PR #127). Pass 2 remains open (PR #128). This pass 3 checkpoint covers the complete 54-record alias set, not the remaining 53 uninspected branch tips, all branch-specific research, all 98 declarations, or all 28 capability families. Pass 4 must extend the canonical coverage and acceptance matrix; pass 5 must reconcile outstanding historical/negative evidence and freeze the device matrix. No historical code executed, no runtime code changed, no live device tests, no cloud deployment or benchmark. AWS/OCI excluded from current critical path. OnDevice/RDC remains deferred.
