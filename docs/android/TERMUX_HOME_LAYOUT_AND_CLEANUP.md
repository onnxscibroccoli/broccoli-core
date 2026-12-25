# Termux Home Layout and Cleanup Plan

**Status:** plan only. RDC is currently offline; no files have been moved or deleted.

## Objectives

Keep frequently used executables, shell entry points and the newest operational logs in `~`. Move repository-owned source, documentation, tests and older logs into stable repository-oriented folders. Preserve every referenced path and avoid breaking scripts, symlinks, Git worktrees or repository-relative assumptions.

## Proposed layout

```text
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
    .../
  workspace/shared/            # cross-repository manifests only
  .local/state/broccoli/       # state, caches and checkpoints
```

Keep canonical checkout paths if launchers, Git remotes, worktrees, Termux:Boot, scheduled jobs or RDC scripts already depend on them. Prefer stable symlinks/launchers over blind moves.

## Classification

- Keep in `~`: user-facing executable launchers, compatibility wrappers, actively referenced shell scripts, latest logs and current run receipts.
- Move to `~/repos/<repo>/`: source, docs, tests, workflows and repo-owned scripts/build metadata.
- Move older dated logs to `~/logs/archive/` only after checking no process has them open.
- Archive cold snapshots and superseded build outputs to external SD only after checksum verification. SD must not be the sole copy of active source or Git history.
- Never automatically move/delete `.git`, uncommitted/untracked files, symlink targets, executable dependencies, Termux prefix/package data, credentials, Shizuku/rish runtime state, boot scripts, active PID/socket files, current logs or files with unknown references.

## Reference-integrity process

1. Capture `pwd`, `df -h`, `du -sh`, `git status --short --branch`, `git worktree list`, `git remote -v` for every checkout.
2. Inventory home files with type, mode, owner, size, mtime and SHA-256; identify symlinks without following them.
3. Search active repos, shell startup files, Termux:Boot, scheduled jobs and launchers for absolute and relative references.
4. Build a migration manifest: old/new path, hash, executable bit, symlink target, reference locations and rollback path.
5. Move one repository group at a time; use same-filesystem atomic rename; never overwrite an existing destination.
6. Update references/docs in owning repos; add compatibility symlinks only where required.
7. Run shell syntax, launcher smoke, repository tests, Git status and SHA comparisons.
8. Copy cold material to external SD only after active copy and Git history are verified; generate and verify SHA256SUMS.
9. Retain rollback manifest; do not delete source until dependent launchers/workflows pass.

## Read-only inventory when RDC returns

```sh
printf '%s\\n' '== DEVICE =='; getprop ro.product.model; getprop ro.build.version.release
printf '%s\\n' '== STORAGE =='; df -h "$HOME" /storage/3639-6563 2>/dev/null
printf '%s\\n' '== HOME TOP LEVEL =='; find "$HOME" -mindepth 1 -maxdepth 1 -type f -o -type d -o -type l
printf '%s\\n' '== REPOSITORIES =='; find "$HOME" -maxdepth 5 -type d -name .git -print 2>/dev/null
printf '%s\\n' '== ACTIVE REFERENCES =='; grep -RIl --exclude-dir=.git --exclude='*.log' "$HOME/" "$HOME/.bashrc" "$HOME/.profile" "$HOME/.termux" 2>/dev/null | head -200
```

Android/BusyBox `find` may not support GNU `-printf`; use portable `stat` checks instead of assuming GNU findutils.

## Cleanup acceptance

- Active repository paths/remotes unchanged or intentionally documented.
- Uncommitted changes preserved.
- All referenced scripts resolve; modes and shebangs preserved.
- Latest logs remain accessible in `~`.
- Older logs/cold artifacts have verified SD copies and manifests.
- No secrets copied into public repositories or unencrypted archives.
- Every move has a tested rollback path.

**This plan does not authorize destructive cleanup.** Execution begins with read-only inventory and a dry-run migration manifest.
