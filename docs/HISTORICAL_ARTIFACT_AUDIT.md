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

No production deployment, historical branch merge, device mutation, credential publication or live privileged execution is authorized by this catalog. Main is unchanged by the catalog branch. Unverified tools, ignored local file contents, remaining external archives and historical release assets remain outstanding. A Git bundle preserves reachable ref history but is not a backup of untracked or dirty working tree bytes.

## GitHub CI and artifact index

Historical provenance workflow [run 49066067402](https://github.com/onnxscibroccoli/broccoli-core/actions/runs/49066067402) completed successfully on `f614423df64e234f1d4536c5eb2abec79ab72721`. This validates Git integrity and metadata generation only. The [Actions artifact index](HISTORICAL_ACTIONS_ARTIFACTS.json) records 118 artifact metadata entries from the two returned API pages. Payload download, hash verification, release assets and artifacts no longer listed remain outstanding.

## RDC reconciliation receipt

- Both December 7 SD-card mirrors: 880 commits and 10,154 reachable objects each. Each contained 61 objects missing from the original live checkout's reachable set.
- A new isolated bare repository reconciled both SD mirrors, all original device refs, and 62 current GitHub heads/tags without changing the original checkout or remote main.
- Reconciled result: 718 refs, 1,007 commits, 11,011 reachable objects; full Git fsck and all-ref bundle verification passed.
- All 10,841 objects reachable from the fetched GitHub heads/tags were present in the combined repository. 170 additional local/archive objects are not reachable from that GitHub snapshot: 50 commits, 92 trees and 28 blobs. These are preserved and cataloged privately; no claim that they are absent from every GitHub hidden ref.
- Private additional-object manifest SHA-256: `1dbb3c96bbf5c6027cee93408b82f1c98f2b69ad813a39ba8ecfa9f58c910c3c`.
- Original object store (including two dangling objects reported by fsck) preserved in a 124 MiB tar; SHA-256 verification passed. The 66 MiB reconciled bundle is verified separately.
- The tracked dirty diff (22,669 bytes) and all 28 nonignored untracked files (4,477,321 bytes of regular files, archive member count verified) were backed up privately. 696 ignored paths were separately indexed, not copied wholesale.
- RDC provenance generator completed for the original live checkout: 435 refs, 998 commits, 10,930 objects, 284,286 tree edges. The revised generator additionally resolves unique historical path versions and marks tool candidates using filename/directory/mode metadata; candidate status is not an execution approval.
- Existing offline Python CI passed for both the initial PR revision (run 49066097011) and the Actions-index revision (run 49066162084). These do not certify live Android, build signing, deployment, or historical tool restoration.

The 170 additional objects and ignored path index require classification and review before any remote publication. Do not overwrite or merge recovered refs into production merely to increase a count.

## Fixed-snapshot Actions payload preservation

RDC downloaded all **119 of 119** available Actions ZIP artifacts in the fixed snapshot (272,311,282 bytes). Every downloaded ZIP matched its API SHA-256 digest and passed ZIP CRC verification, without extraction or execution. The private receipts manifest SHA-256 is `4e1276ae9f628dc943a6e4c5ef047b5ba62c274b1b39a0d8a6bb177c6d02552f`; snapshot SHA-256 is `890610ffd8b81f6513068189061e671304c4a563aae50efae6205c7153b865ec`. The API returned zero releases and zero release assets at this check. The updated artifact metadata index binds the verified IDs; later CI runs can create new artifacts outside this snapshot.

The enhanced provenance workflow [49066371211](https://github.com/onnxscibroccoli/broccoli-core/actions/runs/49066371211) and offline Python CI [49066374579](https://github.com/onnxscibroccoli/broccoli-core/actions/runs/49066374579) passed on `bc6b19827ac67128b79472c3ffda0c9b0a288463`. Downloaded catalog artifact 16656111515 contained 63 refs, 958 commits, 10,852 objects, 279,649 tree edges, **7,640 historical file path versions and 3,092 tool-candidate path versions**. These counts describe the fetched CI ref set, not the wider private reconciled archive. All 61 original branch tips were checked by the CI gate. No live tool execution or production deployment is certified.

## Follow-up preservation and acceptance

The final December 12 provenance and offline regression runs 49066601418 and 49066605033 both passed. The original 696 ignored paths were privately archived and verified file-by-file against source hashes (696/696, 2,662,400-byte tar). Private archive SHA-256: `e2c15050af9839addbefa6eff622feaeaa14274cbbdddf585b9957d6db3aebf7`. No ignored content is published. Workflow-run metadata snapshot contains 1,689 records. The permanent tool-path register is now versioned in Git. The Termux rclone Drive connection has an empty OAuth token; cloud synchronization has not occurred.

## Post-merge receipt

PR #122 merged as `c49b6bc6062a5fc8c9ba1deb88ad2db12c1e27cd`; main provenance run 49067311901 and offline CI 49067311851 both passed. The reconciled private catalog completed with 7,663 historical path versions and 3,100 tool-candidate versions. All 2,407 distinct tool paths agree with the fixed GitHub registry. The encrypted external-SD backup passed authenticated readback, including the completed reconciled catalog. See [the machine-readable receipt](HISTORICAL_RECONCILIATION_RECEIPT.json). The private nine-version delta is derived from the two preserved catalogs; the underlying contents are not published. Cloud sync remains blocked by missing authorization. This does not establish historical tool execution or deployment readiness.
