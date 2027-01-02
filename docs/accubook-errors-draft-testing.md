# Accubook Draft-Branch Testing Errors (Nov 5-7 2026)

**Issue:** https://github.com/onnxscibroccoli/broccoli-core/issues/121
**Scope:** Errors observed during Accubook draft-branch testing (feat/accubook-* Nov 5-7 stack) and related diagnostic runs on Android/Termux. Used to inform voice-to-text agentic mode constraints.

## Summary of Observed Errors

These are factual extracts from `.diagnostic_report.txt` and related logs. No unverified claims.

### 1. UI / Window Management Failures
- `ensure_grok_window.sh`: Permission denied writing `/tmp/broccoli_win.json` (multiple occurrences).
- Repeated "wrong window: ? — relaunch" and "FAIL ensure_grok_window after 5 tries".
- UI hierarchy dump path: `/sdcard/broccoli_window_dump.xml` (when dump succeeds).
- `self_test.sh` results: FAIL: ui_dump, FAIL: scrape_once, FAIL: rish_echo.

### 2. Subprocess / Timeout Failures
- `chat_copy_fetch.sh` timed out after 120 seconds (`subprocess.TimeoutExpired`).
- Multiple "FAIL not foreground" and ensure retries exhausted.

### 3. Accubook-Specific Smoke / Emulator Issues
- Branch `fix/accubook-emulator-smoke-section-tabs-20261107` documents modular-screen emulator smoke regression and evidence gates.
- Related draft branches (inventory layers, ledger, reporting, onboarding, offline debug) required iterative fixes for section tabs, CSV contact migration, and offline Android paths.
- No persistent large-model residency possible on target 4GB devices; any on-device inference must be lazy and gated.

### 4. General Android / Termux Constraints (from self-healing docs)
- PID file alone insufficient for process identity (race conditions).
- Android can still kill processes under resource pressure (LMKD, vendor battery policies).
- Termux:Boot + wake-lock is recovery, not immortality.

## Implications for Voice Mode

- Pure-Python keyword + slot path must be the default (zero model load) to stay within 4GB RAM and avoid OOM.
- Clarifying questions and TTS must tolerate intermittent UI/window failures; prefer in-app or simple TTS over relying on external chat windows.
- Memory gate required before any ONNX/ExecuTorch load (refuse if MemAvailable low).
- All corrections for federated learning stay local/encrypted; no raw transcripts leave device.

## References
- `.diagnostic_report.txt` (root)
- `docs/ANDROID_SELF_HEALING.md`
- Draft branches: `feat/accubook-offline-android-debug-20261105`, `feat/accubook-inventory-*-20261107`, `fix/accubook-emulator-smoke-section-tabs-20261107`
- Existing ONNX fallback: `runtime/onnx_runtime.py` and `docs/ONNX_INTEGRATION.md`

**Status:** Documentation only. No runtime changes in this commit. Prototype scaffold lives in `accubook/voice/`.
