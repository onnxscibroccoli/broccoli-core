# Declared tool and entry-point audit

The raw historical path register is a provenance inventory, not an accurate count of tools. This second pass inspected 44 historical TOOLS.md/TOOLS.json/TOOLS_COMMIT.json path versions (7 unique blobs), deduplicated the declared verbs, and matched home entry-point basenames against all historical paths in the fixed reconciled snapshot. Three Drive copies corroborated the original July list. A filename match is not proof of byte identity or runnable functionality.

## Declared brocc verbs (29)

- `brocc a11y-dump`
- `brocc agent`
- `brocc agent-context`
- `brocc agent-loop-off`
- `brocc agent-loop-on`
- `brocc agent-loop-once`
- `brocc clip-test`
- `brocc codevelop`
- `brocc codevelop-apply`
- `brocc codevelop-sync`
- `brocc google-ask`
- `brocc google-smoke`
- `brocc health-full`
- `brocc launch-grok`
- `brocc loop-gate`
- `brocc loop-off`
- `brocc loop-on`
- `brocc loop-once`
- `brocc mac-ingest`
- `brocc pull-clip`
- `brocc pull-report`
- `brocc pull-rish`
- `brocc pulse`
- `brocc pulse-start`
- `brocc pulse-stop`
- `brocc repair`
- `brocc smoke`
- `brocc sync-storage`
- `brocc tools-commit`

## Declared home entry points (31)

| Declared path | Matching historical paths | Finding |
|---|---:|---|
| `~/broccoli_a11y.py` | 16 | Candidate(s), not accepted |
| `~/broccoli_accept.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_agent.py` | 21 | Candidate(s), not accepted |
| `~/broccoli_agent_context.py` | 16 | Candidate(s), not accepted |
| `~/broccoli_agent_loop.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_bootstrap.py` | 18 | Candidate(s), not accepted |
| `~/broccoli_brocc.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_clean_stdout.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_clip_prompt.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_clipboard.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_clipboard_test.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_compose.py` | 13 | Candidate(s), not accepted |
| `~/broccoli_docs_build.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_google_job.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_google_smoke.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_grok_send_doc.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_loop_gate.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_mac_ingest.py` | 16 | Candidate(s), not accepted |
| `~/broccoli_phone_grok_send.py` | 2 | Candidate(s), not accepted |
| `~/broccoli_pull_clip.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_pulse.py` | 18 | Candidate(s), not accepted |
| `~/broccoli_reply_ok.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_report.py` | 2 | Candidate(s), not accepted |
| `~/broccoli_research.py` | 13 | Candidate(s), not accepted |
| `~/broccoli_rish_pull.py` | 13 | Candidate(s), not accepted |
| `~/broccoli_secondary_display.py` | 18 | Candidate(s), not accepted |
| `~/broccoli_storage_sync.py` | 6 | Candidate(s), not accepted |
| `~/broccoli_task.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_thread_append.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_ui.py` | 0 | Source not located in fixed Git snapshot |
| `~/broccoli_user_wait.py` | 13 | Candidate(s), not accepted |

None of the 31 exact home paths existed as regular files in the live Termux HOME when checked. There are 17 declared paths without a historical exact basename match; these remain recovery targets, not deleted from the registry.

## Tracked bin entries (12 at baseline)

- `bin/brocc`
- `bin/broccoli`
- `bin/broccoli-dirtyinit`
- `bin/broccoli-rish`
- `bin/broccoli-supervisor`
- `bin/broccoli-sync`
- `bin/killall_broccoli`
- `bin/omnikali-mcp-supervisor`
- `bin/take-origin`
- `bin/watchme`
- `bin/wire`
- `bin/xai-oauth`

The experimental privileged research and maintenance entries are historical inventory items only; they are not part of the supported non-root product interface. No archived script was executed during this audit.

## Evidence hierarchy

- Declared command names: historical registry evidence.
- Tracked paths and basename matches: source provenance only.
- Synthetic/offline tests: component acceptance, not physical-device results.
- Historical device receipts: date- and commit-specific observations.
- Current support: requires reviewed implementation, permissions, tests and current acceptance.

[Machine-readable registry](DECLARED_TOOLS_AUDIT.json) · [Historical path register](HISTORICAL_TOOL_PATHS.jsonl) · [Virtual display investigation](VIRTUAL_DISPLAY_LINEAGE.md)

## Current CLI source audit

The source at `1b07fb070338f791d6cd4f46f7771b02f1eb2dcf` declares 14 commands in `bin/brocc` help, including collection-only `grok status` and explicitly disabled `cycle`. Only `smoke` overlaps the 29 older declarations, giving 42 distinct command names across these two sources. This is a union of declared names, not a count of supported or functioning tools.

| Command | Definition |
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

Additional source-declared interfaces: `bin/broccoli` delegates to `runtime/prod.py` (status, ask, ping, login); `bin/watchme` delegates to `runtime/watchme/cli.py` (help, start, step, stop, list, search, run, ingest-demo). These are distinct namespaces from the 42-name brocc vocabulary and not added to that count.
