# Accubook Draft-Branch Testing Errors (Nov 5-7 2026)

**Source branches (broccoli-core):**
- feat/accubook-offline-android-debug-20261105
- feat/accubook-integrated-crm-20261106
- feat/accubook-workflows-20261106
- feat/accubook-security-accounting-ux-20261106
- feat/accubook-csv-contact-migration-20261107
- feat/accubook-custom-workflows-20261107
- feat/accubook-inventory-layers-20261107
- feat/accubook-inventory-ledger-20261107
- feat/accubook-local-annotations-jiggle-20261107
- feat/accubook-modular-reporting-20261107
- feat/accubook-onboarding-foundation-20261107
- feat/accubook-v05-frictionless-reporting-20261107
- feat/accubook-v05-report-privacy-20261107
- fix/accubook-emulator-smoke-section-tabs-20261107

## Observed Issues (from branch inspection and related issues)

1. **Emulator smoke failures (section tabs)**  
   Branch: fix/accubook-emulator-smoke-section-tabs-20261107  
   Symptom: UI section tabs failed to render or switch correctly in emulator smoke tests.  
   Status: Fix branch exists; not yet merged to canonical path.

2. **Contact import limits and role confusion**  
   Related issue: onnxscibroccoli/accubook#8  
   Symptom: Contact import capped or required manual paging; contacts incorrectly promoted to customers.  
   Impact: Field workflow friction.

3. **Long-press / drag-to-reorder conflicts**  
   Symptom: Photo/attachment reorder jiggle mode required extra long-press; conflicted with existing long-press actions.  
   Related: local-annotations-jiggle branch.

4. **Offline Android debug APK packaging**  
   Branch: feat/accubook-offline-android-debug-20261105  
   Symptom: Debug APK build and signing pipeline incomplete; source still partially in broccoli-core rather than standalone accubook repo.  
   Status: Extraction to onnxscibroccoli/accubook in progress (see accubook#3, #5).

5. **Onboarding questionnaire not re-entrant**  
   Related issue: accubook#7  
   Symptom: Changing business profile after initial setup risked data loss or forced migration.  
   Status: Design captured; implementation pending.

6. **Memory pressure on 4 GB devices**  
   Related: broccoli-core#135 (LMKD kills).  
   Symptom: Any additional native process or model load risks LOW_MEMORY exit on Galaxy A14-class hardware.  
   Mitigation required for voice path: lazy load, memory gates, pure-Python fallback.

7. **CI / workflow duplication**  
   Multiple parallel Accubook feature branches with overlapping changes; no single canonical stack.  
   Recommendation: consolidate after extraction to standalone repo.

## Recommendations

- Prioritize extraction of Android UI to onnxscibroccoli/accubook.  
- Add memory-pressure gates before any on-device model load.  
- Keep voice agent prototype pure-Python + optional ONNX so it can run under Termux without APK.  
- Document all device acceptance as NOT_PROVEN until physical phone evidence is attached.
