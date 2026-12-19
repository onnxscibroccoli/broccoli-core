# Accubook Draft-Branch Testing Errors (Nov 5-7 2026)

## Summary
Errors and limitations observed during testing of the Accubook offline Android MVP across feat/accubook-* branches (Nov 5-7 stack). These are documented for voice-mode integration and future hardening. No production claims.

## Observed Issues

### Storage and Persistence
- Multi-file writes are not transactional. Job index totals are denormalized caches; crash/power-loss can leave inconsistent state. Journaled recovery required (see README release blockers).
- App-private files deleted on uninstall; users must export ZIP before uninstalling.
- No schema migration / fail-safe restoration tested.

### UI / Interaction
- Emulator smoke tests showed section-tab issues (fix/accubook-emulator-smoke-section-tabs-20261107).
- Dialog-based forms have limited validation feedback beyond exception messages.
- No accessibility audit completed; voice mode will need TTS/STT integration carefully.

### Build / CI
- Successful debug APK build on Nov 5 (run 42157304551, SHA-256 0cf88d42108a4dfc8bb6230e4b4f92044084dbd880f8af067d1a97cbd9b5c451) but no device installation verification in CI.
- Android SDK setup notes: avoid legacy tools package; use preinstalled cmdline-tools.

### Feature Gaps (from release blockers)
- Backup restore not implemented.
- Attachment / photographic evidence import missing.
- Payment accounting absent.
- No multi-device sync, PDF conversion, or runtime AI (intentional for MVP).
- Localization and operational testing incomplete.

### Security / Privacy
- No INTERNET permission (good for offline).
- SAF used only for explicit user export.
- Encryption of active data is a P0 acceptance item (issue #86).

## Recommendations for Voice Mode
- Voice actions must go through the same WorkspaceStore atomic paths.
- Clarifying questions should confirm before mutating storage.
- Log corrections locally for federated learning without network.
- Prefer hybrid zero-model path to avoid on-device model failures on low-RAM devices.

## Sources
- experiments/accubook/android/README.md (feat/accubook-offline-android-debug-20261105)
- Related branches: feat/accubook-security-accounting-ux-20261106, feat/accubook-integrated-crm-20261106, etc.
- Issue #83, #86.
