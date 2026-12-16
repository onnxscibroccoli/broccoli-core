# Historical reconciliation and OnDevice acceptance — pass 5

Source checkpoint `ed0b5ced69b405632357fa8351c0a168787af59f` (PR #130). Pass 4 CI succeeded (run 49653206635). This closes the fixed branch-tip metadata sweep, not the unresolved source recovery or physical acceptance.

## Reconciliation receipt

- 67/67 fixed branch tips reviewed across passes 2 and 5; 53 additional complete, non-truncated recursive trees checked. No exact missing basename found; all 17 remain unresolved.
- No root `tools/rish_display.py` in the 53 additional tips. Earlier Ruto-lineage candidate remains separate; no authenticated original direct independent-display success receipt recovered.
- Nine connected Drive accounts searched for Broccoli, with targeted primary searches and eight sampled documents. Snapshot listings corroborate the secondary-display entry point, not working display creation. Five Rish markdown samples have no independent-display markers. Raw private evidence remains in Drive, not public Git. This was a bounded sample, not a complete archive audit or synchronization.
- PR #80 remains open, draft and non-mergeable; its head is 2 commits ahead and 26 behind the fixed pass-2 baseline. Historical timeout tests cannot substitute for current integration. No merge attempted.
- 70 test-named Python files under tests/ (38 root, 32 nested), seven in runtime/integration/simulation outside that root; four files explicitly named in the existing pytest CI step. Discovery and execution must be verified; names are not test counts. No test executed in this pass.

## Source-bound acceptance matrix

Each row is NOT_RUN. Source candidates, test candidates and blob identities are inherited from [pass 4](HISTORICAL_CAPABILITY_COVERAGE.json); rebind to the actual reviewed runtime revision before physical testing. Test only owned, authorized fixtures using documented permissions. Synthetic inputs first; no implicit primary display fallback, unsupported privileged path, provider limit bypass or unapproved external action.

| Capability | Preconditions / fixture | Required pass evidence |
|---|---|---|
| foundation | One canonical bus and lifecycle; controlled start/stop with synthetic events. | No duplicate subscriptions or orphaned components; capture lifecycle and event counts. |
| sync | Isolated scratch repository and separately approved cloud test folder. | Verify hashes, conflict handling and restore; unavailable credentials produce BLOCKED, not PASS. |
| recovery | Controlled component failure in test environment. | Bounded recovery, one instance, independent fresh health, clean cancellation. |
| accessibility | Consented test application and documented permissions. | Fresh structured observations match visible fixture; permission denial and revocation fail closed. |
| perception | Synthetic stale/current/missing observations. | No stale verification; semantic-first selection and explicit unavailable state. |
| workflow | Synthetic tasks with durable local test state. | Restart recovery, cancellation and no duplicate effects; ambiguous outcomes remain unknown. |
| knowledge | Synthetic graph records and feedback. | Restart preserves graph provenance; rejected feedback does not modify approved knowledge. |
| providers | Offline Echo first; supported opted-in provider interfaces separately. | Normalized success/failure, cancellation, explicit account selection and respect service limits. |
| coordination | Synthetic multi-agent task handoff with no external actions. | Only reviewed task scope accepted; duplicate and unauthorized proposals rejected. |
| production | Isolated runtime health fixture. | Fresh health, complete evidence and reproducible rollback; failures accurately reported. |
| ingest | User-approved synthetic export fixtures. | Correct normalization, deduplication, attribution and retention; private data not logged. |
| accounts | Synthetic account IDs and supported authorized sessions. | Correct attribution and revocation; unavailable or limited sessions are not bypassed. |
| memory | Synthetic records and test keys. | Encryption at rest, restore, deletion and key lifecycle independently verified. |
| vectors | Fixed synthetic corpus. | Measure retrieval accuracy, indexing and query latency, memory and disk footprint. |
| intent | Known and unknown synthetic intents. | Dry-run no effects; unknown or stubbed results fail closed; separately authorized test outcomes verified. |
| bluetooth | Owner-approved test accessory and documented Android permission. | Observed state matches approved action; denial/revocation handled; restore initial state. |
| calendar | Isolated test calendar and local notification fixture. | Correct create/cancel and delivery; no real invitations; remove fixture. |
| sensors | Synthetic data first; separately opt-in each supported sensor. | Local processing, visible consent/revocation and no unintended capture. |
| personal_model | Opt-in synthetic or explicitly selected corpus. | No unauthorized transfer; compare measured user benefit and resource use against baseline. |
| progress | Synthetic longitudinal records. | Private accurate summaries with uncertainty; no unsupported diagnosis. |
| edge | Offline test first; optional authorized sandbox. | Core remains usable without cloud; deployment, rollback and data boundaries separately verified. |
| rish | Owner-controlled test device with supported non-root permission grant. | Read-only identity/health evidence; revocation and unavailability reported; transport completion not task success. |
| display | Consented test app on a supported secondary surface; no primary fallback. | Independent lifecycle, display-specific observations, approved fixture outcome, primary isolation, teardown and clean recovery; unsupported configurations BLOCKED. |
| clipboard | Synthetic text and explicit owner consent. | Correct authorized exchange, no payload in logs, revocation and verified recovery. |
| harvest | Synthetic conversation exports or supported user-authorized provider interface. | Correct content/chrome distinction, provenance and privacy; no unauthorized session access. |
| watchme | User-approved test-app demonstration. | Recorded and replayed fixture matches expected outcome; stop/revocation honored. |
| mobile_mcp | Authorized local test service. | Single instance, bounded restart and fresh independent health; no unnecessary exposure. |
| release | Pinned reviewed runtime revision, isolated CI and documented device setup. | All mandatory applicable gates pass with reproducible evidence and tested rollback; optional features clearly labeled. |

## OnDevice order and evidence gates

1. Read-only environment and source baseline; preserve existing data. Establish device/OS, permissions, available documented APIs, reviewed build and rollback.
2. Offline tests and synthetic fixtures, including explicit discovery reconciliation. Do not execute historical mirrors.
3. Non-root transport and supported accessibility test fixture; verify authorization denial and revocation.
4. Supported independent display feasibility; if unavailable, record BLOCKED rather than silently using display 0. Compare only authorized equivalent outcomes.
5. Durable workflow, recovery, memory, provider and sync integrations; optional capabilities separately scoped.
6. Repeat comparable benchmarks, record p50/p95 latency, CPU, peak memory, retry counts, success rates, and fixture cleanup. No performance target invented or benchmark claimed.
7. Release gate: rebind receipts to exact tested source, review applicable required gates, resolve or explicitly scope exclusions, verify rollback. No production claim from audit completion alone.

Receipt fields: `runtime_commit`, `device_and_os`, `test_id`, `permission_state`, `fixture_id`, `expected_outcome`, `observed_outcome`, `elapsed_ms`, `resource_measurements`, `status`, `sanitized_evidence_digest`, `rollback_or_cleanup`. Status vocabulary: NOT_RUN, PASS, FAIL, BLOCKED, NOT_APPLICABLE (reason required). No PASS without independent evidence.

## Remaining blockers

- 17 exact original names remain unlocated
- Original direct independent-display creation/outcome receipt not authenticated
- Complete semantic history and SD/chat/Drive archive review remain open
- Full test collection and execution reconciliation not performed
- PR #80 conflict and runtime integration remain open
- Stacked audit PRs not merged; no release certification

[Machine-readable register](HISTORICAL_ACCEPTANCE_PASS5.json) includes all 53 newly inspected branch records, test-path inventory, and 28 acceptance rows. OnDevice execution not performed; documentation checkpoint only.
