# Accubook Draft-Branch Testing Errors (Nov 5-7 Stack)

**Source branches:** feat/accubook-offline-android-debug-20261105 and subsequent Nov 6-7 Accubook feature branches.
**Status:** Documentation of known issues observed during draft testing. Not a complete production bug list.

## Known Issues from Draft Testing

1. **Workspace initialization failure on first launch (edge case)**
   - Symptom: `Workspace unavailable` screen shown when `getFilesDir()` cannot be created or is not writable.
   - Impact: User cannot proceed; records are not reset, but no recovery path beyond reinstall.
   - Mitigation in code: Catch-all in `MainActivity.onCreate` displays error message and advises against uninstall until backup is secured.
   - Status: Open. Needs explicit directory creation + permission check before WorkspaceStore construction.

2. **Multi-file writes are not transactional**
   - Symptom: Partial updates possible if process is killed mid-write (e.g., job total cache vs. line-item files).
   - Impact: Denormalized job total can drift from canonical line items.
   - Documented in android/README.md as a known limitation; journaled recovery is future work.
   - Status: Known architectural gap. Not a crash, but data-consistency risk.

3. **Export destination handling**
   - Symptom: If user cancels the Storage Access Framework picker, export state is cleared but no explicit "cancelled" feedback is given in all paths.
   - Impact: Minor UX confusion.
   - Status: Low priority.

4. **No crash/power-loss recovery testing completed**
   - The README lists "Crash/power-loss and schema migration/fail-safe restoration tests" as a release blocker.
   - No automated or manual evidence of these tests on the Nov 5-7 branches.
   - Status: Not proven.

5. **CI APK build succeeds but device installation not verified in all branches**
   - Successful GitHub Actions runs exist (e.g., run 42157304551 on the offline-android-debug branch).
   - Manual Android 15 installation and smoke-test evidence is incomplete across the full Nov 5-7 stack.
   - Status: Partial evidence only.

6. **Section tabs / emulator smoke issues (fix branch exists)**
   - Branch `fix/accubook-emulator-smoke-section-tabs-20261107` indicates prior smoke-test failures related to UI section navigation on emulator.
   - Status: Addressed in a separate fix branch; not merged into all draft stacks.

## Recommendations
- Add an explicit `WorkspaceStore.ensureDirectory()` method with clear error messages.
- Implement a simple write-ahead log or single-file journal for job totals before claiming transactional safety.
- Capture device smoke-test results (create customer, schedule job, add line, export invoice/backup) as artifacts on future PRs.
- Keep Accubook isolated under `experiments/` until the above gaps are closed.

**Note:** These observations are derived from code review of the Nov 5-7 branches and existing README statements. No new runtime errors were reproduced in this scaffolding pass.
