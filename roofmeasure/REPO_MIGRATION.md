<!-- SPDX-License-Identifier: MIT -->
# RoofMeasure → PropertyMeasure: independent repository handoff

**Status: TARGET REPOSITORY CREATION PENDING.** Do not claim a completed migration before source files exist and CI passes at the destination.

- **Destination:** https://github.com/onnxscibroccoli/property-measure (currently a proposed repository, not a verified live URL).
- **Source:** https://github.com/onnxscibroccoli/broccoli-core/tree/feat/roofmeasure-dev/roofmeasure
- **Grokbot/Gemini/ChatGPT handoff:** https://github.com/onnxscibroccoli/broccoli-core/issues/120
- **Authorized migration helper:** https://github.com/onnxscibroccoli/broccoli-core/blob/feat/roofmeasure-dev/scripts/bootstrap_property_measure.sh

## What must move intact

The entire `roofmeasure/` source tree, including `LICENSE`, `THIRD_PARTY.md`, `README.md`, `HANDOFF.md`, `CODEVELOP.md`, `CHANGELOG.md`, `docs/research/`, `www/`, `android/`, `web-dev/`, `tests/`, and `build.sh`. The current root-level workflow `.github/workflows/roofmeasure.yml` also must move and be rewritten to run from the new root on `main`.

The new repo is a **property-measurement research prototype**, currently implementing **RoofMeasure 0.1.7.6**. Do not invent complete whole-property measurement capabilities. Keep the Android version and unique test-alpha package ID policy until reviewed by the owner.

## Verification before switching development ownership

1. Check source SHA in `MIGRATION_PROVENANCE.md` and compare the destination file tree and licenses to the source snapshot.
2. Run local regression tests, GitHub Actions APK build, headless report/PDF tests and emulator smoke on a **new destination commit SHA**. CI success proves only its tested scope.
3. Keep user property photos, private addresses, private PDFs and signing material **out** of public Git, logs and uploaded artifacts.
4. Preserve user correction evidence: the falsely identified front skylight was a chimney; another chimney to the right; back-side skylights; rotated depictions; manually overridden 12/12 pitch is **not measured**. Feature classification, orientation and slope remain separately evidenced with PASS / FAIL / NOT_PROVEN.
5. Do not erase the Broccoli Core source. After destination verification, add a stable redirect to Broccoli Core and update the public portfolio through a separate review.
6. **Only after destination acceptance:** create future development PRs/issues in `property-measure`. Grokbots must stop writing new RoofMeasure features into Broccoli Core and must include destination issue/commit/CI links in handoff.
7. Parent universal engineering system should consume property-measure via immutable source and evidence contracts, not through a hard runtime dependency. This app is a valuable **multimodal/geospatial testing case** for the agentically augmented knowledge graph, but raw customer or homeowner information stays private.

## Safe failure behavior

If `property-measure` already exists, the bootstrap helper refuses to overwrite it. Inspect its source, provenance and CI before resuming. If only an issue or branch exists, **do not report extraction complete**. If GitHub CLI lacks authority to create repositories, request an authorized operator to create an empty public destination and use a reviewed copy process; never bypass repository or account permissions.


## Superseding four-product extraction direction (2026-12-16)
The owner now requests independent `roof-measure`, `property-measure`, `gutter-measure`, and `tree-measure` repositories. See [trade split](docs/TRADE_PRODUCT_SPLIT_AND_FORESTRY_RESEARCH.md) and [staged migration helper](../scripts/bootstrap_measure_suite.sh). The earlier single-destination extraction is historical guidance. Preserve both upstream branches, exact runtime and documentation snapshots, existing tests and source history. Do not use the old one-destination helper for new migration. All destinations must pass independent CI and product-specific package isolation before redirecting source or distributing binaries.
