# Historical artifact preservation and CI/CD status

Baseline GitHub main: `7d113c2ec733e38383657b756a8cc6b2f7043b2f`. Snapshot date: 2026-12-12 (America/New_York).

## RDC device evidence
- Termux checkout HEAD: `d74726a6323af698fbc3364d531d417e2aa27fac`.
- Local working tree: 33 reported changes before the audit; untouched.
- Local ref inventory: 435 refs (including 368 recovery refs, four heads, 62 remote refs and one stash).
- Reachable commits: 998; reachable object enumeration: 10,930 rows; current index: 5,494 rows.
- Full Git object integrity check: PASS.
- Local all-ref Git bundle: 66 MiB; bundle verification: PASS; SHA-256 manifest written locally.
- GitHub branch snapshot: 61 pre-audit branches, with exact tip identities in [HISTORICAL_REFS.json](HISTORICAL_REFS.json).
- GitHub Actions API reported 117 artifacts; payload recovery and verification are NOT COMPLETE.

The private device audit directory contains the original ref/object/commit/index inventory, working tree status, fsck output, bundle, and bundle verification receipt. It is intentionally not uploaded wholesale. Recovered source and device artifacts may contain confidential information; keep those preserved locally and review before publication.

## Catalog scope
The provenance generator records every reachable Git object, commit-to-root-tree relation and direct tree edge (including historical paths and deletions represented by earlier trees). It reads Git metadata, not file payloads, and does not execute recovered code. Git object presence is not proof of tool functionality.

Current baseline tool entries and July historical command lists are in [TOOLS.md](TOOLS.md) and [TOOLS.json](TOOLS.json). The old tool-commit record is preserved unchanged. Treat home-directory entries as historical references, not proof of current files.

## CI/CD acceptance
1. Preserve and compare local, remote and archive refs; resolve missing objects without force-pushing.
2. Catalog source provenance and separately account for non-Git attachments, LFS, submodules, releases and retained/expired workflow artifacts.
3. Review recovered material for secrets, privacy, licensing, safety and dependencies before integrating; never bulk-execute historical scripts.
4. Run reviewed offline unit tests, approved build jobs and documented, permission-aware device acceptance separately.
5. Publish source-bound build hashes and test receipts; only label capabilities production-ready after fresh acceptance.
6. Update README, tool registry, requirements and change evidence for each restored capability.

No production deployment, historical branch merge, device mutation, credential publication or live privileged execution is authorized by this catalog. Main is unchanged by the catalog branch. Untracked/modified file contents, archived mirrors, unverified tools and historical release assets remain outstanding. A Git bundle preserves reachable ref history but is not a backup of untracked or dirty working tree bytes.

## GitHub CI and artifact index

Historical provenance workflow [run 49066067402](https://github.com/onnxscibroccoli/broccoli-core/actions/runs/49066067402) completed successfully on `f614423df64e234f1d4536c5eb2abec79ab72721`. This validates Git integrity and metadata generation only. The [Actions artifact index](HISTORICAL_ACTIONS_ARTIFACTS.json) records 118 artifact metadata entries from the two returned API pages. Payload download, hash verification, release assets and artifacts no longer listed remain outstanding.
