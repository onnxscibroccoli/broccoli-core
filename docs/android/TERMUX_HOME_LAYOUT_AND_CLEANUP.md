# Termux Home Layout and Cleanup Plan

**Status:** read-only inventory started; no files moved or deleted. Internal storage is nearly full and the main local checkout contains uncommitted work, so migration remains staged behind a full path/reference audit.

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
- Existing ~/bin directory is present. Top-level scripts and launchers are retained in place for now.
- log2.txt is a symlink to an external-SD migration artifact; do not replace or follow it without checking its target and references.
- The local Broccoli Core checkout is not the same as the clean GitHub PR branch. GitHub branch operations were performed through the GitHub connector, not by modifying this local checkout.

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

**No destructive cleanup is authorized by this plan.** Begin with a complete read-only inventory and dry-run migration manifest.
