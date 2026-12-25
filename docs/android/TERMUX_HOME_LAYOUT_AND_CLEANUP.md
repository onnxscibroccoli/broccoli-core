# Termux Home Layout and Cleanup Plan

**Status:** partial migration executed. Two clean single-worktree repositories were moved into ~/repos with compatibility symlinks at their old paths. No files were deleted; all dirty checkouts and linked worktrees remain untouched.

## Proposed layout

```
$HOME/
  bin/                         # stable executable launchers / shims
  scripts/                     # active top-level scripts only
  logs/current/                # current logs and latest receipts
  logs/archive/YYYY-MM/        # older logs, compressed with hashes
  repos/
    broccoli-core/
    kit4initA145g/
    Grasshopper/
    Helix/
    TCL-orc/
    AccuBook/
  workspace/shared/            # cross-repository manifests only
  .local/state/broccoli/       # state, caches and checkpoints
```

Keep canonical checkout paths if launchers, Git remotes, worktrees, Termux:Boot, scheduled jobs or RDC scripts already depend on them. Prefer stable symlinks/launchers over blind moves.

## Live inventory observations — 2026-12-24

- Termux home: /data/data/com.termux/files/home.
- Internal data filesystem: 48G total, 48G used, approximately 388 MiB available (100% used) at inventory time.
- External SD /storage/3639-6563: approximately 97 GiB available.
- Local ~/broccoli-core: approximately 420 MiB. Git branch main tracks origin/main, ahead 1 / behind 13, with numerous modified and untracked files. Preserve this checkout exactly; do not reset, clean, pull, rebase or move it until a complete manifest and backup are verified.
- ~/node_modules approximately 31 MiB; ~/.cache approximately 116 MiB. Neither is a cleanup target until cache ownership and active process use are established.
- Existing ~/bin directory is present. Top-level executables, active shell scripts, Termux:Boot entries and current logs remain in HOME.
- log2.txt is a symlink to an external-SD migration artifact; do not replace or follow it without checking its target and references.
- A non-breaking ~/repos navigation index was created. Most entries are symlinks to canonical checkout/worktree paths. Two clean repos were relocated: ~/openstudio-dev -> ~/repos/openstudio and ~/tmp/Shizuku-API -> ~/repos/Shizuku-API. Both old paths remain symlinks; their HEADs and clean status were verified after relocation.
- A path-reference scan found active dependencies on ~/broccoli-core, ~/kit4initA145g and ~/DirtyInit-source in Termux:Boot, ~/bin launchers and recovery scripts. Those canonical paths were not moved.
- kit4initA145g owns two additional linked worktrees (~/disu-gate3-work and ~/kit4initA145g-ksu). The worktree common directory remains ~/kit4initA145g/.git; no worktree was moved.
- Local Broccoli Core has 35 modified/untracked entries, DirtyInit-source has 4, measure-suite-stage/source has 5,659 tracked deletions, measure-suite-run-Qlc06H/products/source has 5,660 tracked deletions, and the staged RoofMeasure import has 108 additions. These working states are protected.
- The local Broccoli Core checkout is not the same as the clean GitHub PR branch. GitHub branch operations were performed through the GitHub connector, not by modifying this local checkout.
- A 1,594-path home inventory, 18-entry repository/worktree map including the external co-dev clone record, and 663-line path-reference scan were written to /storage/3639-6563/Broccoli/Termux-Home-Cleanup/2026-12-24. SHA256SUMS records the inventory hashes.
- A clean co-development checkout was cloned to /storage/3639-6563/Broccoli/Repositories/broccoli-core-codedev at HEAD b738f56f5a497e08b7b9baa10d1db3bb694f92d7. All seven kit4initA145g submodules were checked out at their pinned commits. A full Git status scan on the FUSE-backed SD path stalled, so its dirty count is NOT_CHECKED_FUSE. The 22 targeted root-contract/provider/submodule-manifest tests passed locally.

## Classification and migration rules

- Keep in ~: user-facing executable launchers, compatibility wrappers, actively referenced shell scripts, latest logs and current run receipts.
- Move repo-owned source/docs/tests/workflows to ~/repos/<repo>/ only after reference scanning.
- Move older dated logs to ~/logs/archive/ only after checking no process has them open.
- Archive cold snapshots and superseded build outputs to external SD only after checksum verification. SD must not be the sole copy of active source or Git history.
- Never automatically move/delete .git, uncommitted/untracked files, symlink targets, executable dependencies, Termux prefix/package data, credentials, Shizuku/rish runtime state, boot scripts, active PID/socket files, current logs or files with unknown references.

## Required process

1. Capture pwd, df -h, du -sh, git status --short --branch, git worktree list and git remote -v for every checkout.
2. Inventory home files with type, mode, owner, size, mtime and SHA-256; identify symlinks without following them.
3. Search active repos, shell startup files, Termux:Boot, scheduled jobs and launchers for absolute and relative references.
4. Build a migration manifest with old/new path, hash, executable bit, symlink target, reference locations and rollback path.
5. Move one repository group at a time using same-filesystem atomic rename; never overwrite an existing destination.
6. Update references/docs in owning repos; add compatibility symlinks only where required.
7. Run shell syntax, launcher smoke, repository tests, Git status and SHA comparisons.
8. Copy cold material to external SD only after active copy and Git history are verified; generate and verify SHA256SUMS.
9. Retain rollback manifest; do not delete source until dependent launchers/workflows pass.

**No deletion is authorized by this plan.** Two clean repositories were relocated with old-path symlinks; all other moves remain behind a dry-run migration manifest and rollback check.
