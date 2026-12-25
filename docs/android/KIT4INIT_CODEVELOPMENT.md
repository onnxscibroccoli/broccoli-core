# kit4initA145g Co-development Map

**Target branch:** `codedev/kit4init-a145g-root-execution`  
**Source:** [onnxscibroccoli/kit4initA145g](https://github.com/onnxscibroccoli/kit4initA145g)  
**Status:** GitHub branch-name inventory verified; code import remains pending.

## Ownership

Device-specific kernel/module binaries, boot/init work and hardware receipts remain canonical in kit4initA145g. Broccoli Core owns reusable provider interfaces, Governor policy, event contracts, generic tests and cross-provider orchestration. Do not copy device-specific code and then treat the copy as canonical.

## Source branches

| Branch | Intended review scope |
|---|---|
| `feat/agentic-blocker-resolution` | Agentic blocker-resolution workflow |
| `feat/dirtyinit-sud-shim` | DirtyInit / temporary init-context shim |
| `feat/disu-kali-production-rc1` | DISU broker and Kali production RC1 |
| `feat/kali-root-gui-prompt-spec-resolution` | Kali root GUI prompt / authorization contract |
| `feat/kernelsu-lkm-a146u` | SM-A146U KernelSU LKM, NeoZygisk and Sui path |
| `feature/kali-nethunter` | Kali NetHunter environment |
| `main` | Repository baseline / common source |

This is a branch-name snapshot, not proof that branches are unique or mergeable. A GitHub compare against `main` found the following deltas (base tip `bff71caf2267337e6f10954b62144edd8256dab3`):

| Branch | Ahead | Behind | Changed files | Compare status |
|---|---:|---:|---:|---|
| `feat/agentic-blocker-resolution` | 132 | 4 | 72 | diverged |
| `feat/dirtyinit-sud-shim` | 119 | 4 | 56 | diverged |
| `feat/disu-kali-production-rc1` | 157 | 4 | 111 | diverged |
| `feat/kali-root-gui-prompt-spec-resolution` | 118 | 4 | 63 | diverged |
| `feat/kernelsu-lkm-a146u` | 343 | 4 | 125 | diverged |
| `feature/kali-nethunter` | 117 | 4 | 56 | diverged |
| `main` | 0 | 0 | baseline | base |

The shared `main` baseline is 4 commits ahead of each feature branch at comparison time. The branch deltas overlap heavily (e.g. DISU companion, broker and workflow paths), so importing each as a full copy into one shared directory would create duplicate/conflicting trees. Preserve each source ref and consolidate shared files only after per-branch diff review. Exact feature branch tip SHAs are still `UNAVAILABLE` from the current connector response; pin them during the fetch/import step.

## Integration sequence

1. Fetch all seven branch tips; record SHA, parent lineage, tree SHA, timestamp, CI and source URL.
2. Compare every branch with `main`; classify unique commits/files, shared ancestry, conflicts, binaries and generated artifacts.
3. Preserve original refs; never force-push, rewrite or delete source branches.
4. Import into a namespaced, reviewable form under `integrations/kit4initA145g/` only after duplicate and secret scanning. Avoid overwriting Broccoli runtime modules.
5. Add `IMPORT_MANIFEST.json` mapping each imported path to source repo, branch, SHA, date and evidence status.
6. Extract generic contracts only: provider discovery, scoped authorization, typed operation envelopes, event receipts, health checks and tests.
7. Keep KernelSU, Magisk, Shizuku/rish, DISU and Kali as separate adapters.
8. Run Broccoli offline regression and applicable source CI. Broccoli tests do not certify device behavior.
9. Submit a PR; do not merge into `main` until provenance and tests are reviewable.

## Workflow reuse candidates

Inspect and adapt the kit4initA145g KernelSU build/test and pinned NeoZygisk build workflows; Broccoli historical-provenance, offline unit-test and runtime-outcome CI; and Grasshopper Android MCP / Termux-RDC supervision only where documented and currently executable. Reuse contracts, not credentials, device assumptions or undocumented scripts.

## Evidence anchors

- Recent GitHub commit search result: `bff71caf2267337e6f10954b62144edd8256dab3`, “test(kernelsu): execute preflight in simulated canonical init”, 2026-12-24T20:01:03Z. This is a recent commit result, not independently confirmed as every branch tip.
- Recorded hardware working branch: `feat/kernelsu-lkm-a146u`.
- Prior successful CI: KernelSU run `51690252206` (4/4 jobs) and NeoZygisk build run `51690210139`.
- RDC device `localhost` is OFFLINE. Post-Zygote-refresh state and Sui Binder/rish acceptance are `NOT_PROVEN`.

## Required import manifest

Create `integrations/kit4initA145g/IMPORT_MANIFEST.json` during actual import. Each record must contain `source_repo`, `source_branch`, `source_commit`, `source_tree`, `import_path`, `source_url`, `ci_status`, `evidence_status`, `secret_scan_status`, `imported_at`. Never synthesize missing values; use `UNAVAILABLE` or `NOT_PROVEN`.
