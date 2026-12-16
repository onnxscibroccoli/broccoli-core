#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Stage the four independent product repos. Publishing is a separate explicit step.
set -euo pipefail
SRC=onnxscibroccoli/broccoli-core
BASE=44a3392e97df82cb725324fd9030154525f1fc4a
DOCREF=docs/roofmeasure-fusion-gutter-roadmap
products=(roof-measure property-measure gutter-measure tree-measure)
mode=${1:-}
dest=${2:-}
[[ -n "$dest" && ( "$mode" == stage || "$mode" == publish ) ]] || {
  echo "Usage: bash $0 stage NEW_DIRECTORY | publish STAGED_DIRECTORY --private|--public" >&2; exit 2;
}
command -v git >/dev/null
command -v python3 >/dev/null
if [[ "$mode" == stage ]]; then
  [[ ! -e "$dest" ]] || { echo "Refusing existing staging directory" >&2; exit 2; }
  mkdir -p "$dest"
  dest="$(cd "$dest" && pwd)"
  git clone --no-checkout --single-branch --branch "$DOCREF" "https://github.com/$SRC.git" "$dest/source"
  git -C "$dest/source" fetch origin refs/heads/feat/roofmeasure-dev
  DOCSHA=$(git -C "$dest/source" rev-parse "${MEASURE_DOC_SHA:-HEAD}^{commit}")
  git -C "$dest/source" cat-file -e "$BASE^{commit}"
  git -C "$dest/source" merge-base --is-ancestor "$BASE" "$DOCSHA"
  git -C "$dest/source" diff --exit-code "$BASE" "$DOCSHA" -- roofmeasure/www roofmeasure/android roofmeasure/tests roofmeasure/build.sh .github/workflows/roofmeasure.yml
  for product in "${products[@]}"; do
    root="$dest/$product"
    mkdir -p "$root/.github/workflows" "$root/docs"
    git -C "$dest/source" archive "$DOCSHA" roofmeasure scripts/bootstrap_measure_suite.sh | tar -xf - -C "$root"
    git -C "$dest/source" ls-tree -r "$DOCSHA" roofmeasure scripts/bootstrap_measure_suite.sh > "$root/docs/UPSTREAM_TREE.txt"
    git -C "$dest/source" show "$BASE:.github/workflows/roofmeasure.yml" > "$root/docs/UPSTREAM_ROOFMEASURE_CI.yml"
    python3 - "$root" "$product" "$BASE" "$DOCSHA" <<'PY'
from pathlib import Path
import sys
root, product, base, docs = Path(sys.argv[1]), *sys.argv[2:]
scope = {
    'roof-measure':'Roof measurements, material takeoffs and roofing inspection assistance.',
    'property-measure':'Whole-property geometry, terrain, drainage and site feature inventory.',
    'gutter-measure':'Independent gutter installation and cleaning workflows, downspout placement and debris exposure.',
    'tree-measure':'Independent tree inventory, clearance, cleanup and service planning; not a certified hazard assessment.'
}[product]
(root/'README.md').write_text(f'''# {product}

{scope}

**Status: inherited RoofMeasure prototype snapshot; dedicated product implementation and acceptance pending.**

See [trade scope](roofmeasure/docs/TRADE_PRODUCT_SPLIT_AND_FORESTRY_RESEARCH.md),
[research](roofmeasure/docs/DEEP_RESEARCH_COMMISSION.md), and [migration provenance](docs/MIGRATION_PROVENANCE.md).
Existing code, licenses and regressions are in roofmeasure/. Do not publish an inherited RoofMeasure APK as this product.
New product-specific package identity, UI, data contracts and acceptance tests are mandatory before distribution.
Zero paid services; no autonomous merge or production release.
''')
(root/'docs/MIGRATION_PROVENANCE.md').write_text(f'''# Migration provenance
Source: onnxscibroccoli/broccoli-core
Preserved runtime baseline: {base}
Extracted documentation/source snapshot: {docs}
Original branch: feat/roofmeasure-dev; documentation branch: docs/roofmeasure-fusion-gutter-roadmap.
UPSTREAM_TREE.txt records the tracked source tree. This is a snapshot, not full history; original branches and source history remain upstream.
CURRENT PROVEN device APK remains untouched. Destination CI/device acceptance pending.
''')
# Preserve the original workflow in docs and offer the full historical matrix manually.
# Explicitly review historical address fixtures and capacity before running it.
legacy = (root/'docs/UPSTREAM_ROOFMEASURE_CI.yml').read_text()
start, end = legacy.index('\non:\n'), legacy.index('\npermissions:\n')
legacy = legacy[:start] + '\non:\n  workflow_dispatch:\n' + legacy[end:]
(root/'.github/workflows/inherited-roofmeasure-full.yml').write_text(legacy)
PY
    cat > "$root/.github/workflows/inherited-baseline.yml" <<'YAML'
name: Inherited RoofMeasure baseline (not product acceptance)
on: [push, pull_request, workflow_dispatch]
permissions:
  contents: read
concurrency:
  group: inherited-baseline-${{ github.ref }}
  cancel-in-progress: true
jobs:
  offline-regressions:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
      - name: Existing offline regressions
        run: |
          node roofmeasure/tests/featurelean_test.cjs
          node roofmeasure/tests/pitchbasis_test.cjs
          node roofmeasure/tests/feature_review_test.cjs
          python3 -m unittest discover -s roofmeasure/tests -p package_variant_test.py -v
      - name: Provenance present
        run: test -s docs/MIGRATION_PROVENANCE.md && test -s docs/UPSTREAM_TREE.txt
YAML
    cp "$root/roofmeasure/LICENSE" "$root/LICENSE"
    (
      cd "$root"
      git init -q -b main
      git add -A
      git diff --cached --check -- README.md docs/MIGRATION_PROVENANCE.md .github/workflows/inherited-baseline.yml
      git commit -m "Import reviewed RoofMeasure lineage $DOCSHA (inherited prototype)"
    )
  done
  echo "Staged four repos at $dest. Review all tracked files, private data, licenses, workflow triggers and free CI quotas before publication."
  echo "No remote repositories were created. No device packages were changed."
else
  command -v gh >/dev/null
  visibility=${3:-}
  [[ "$visibility" == --private || "$visibility" == --public ]] || { echo "Explicit visibility required" >&2; exit 2; }
  gh auth status --hostname github.com >/dev/null
  [[ "$(gh api user --jq .login)" == onnxscibroccoli ]] || { echo "Wrong authorized account" >&2; exit 2; }
  dest="$(cd "$dest" && pwd)"
  for product in "${products[@]}"; do
    root="$dest/$product"
    [[ -d "$root/.git" && -f "$root/docs/MIGRATION_PROVENANCE.md" ]] || exit 2
    [[ -z "$(git -C "$root" status --porcelain)" ]] || { echo "Uncommitted changes: $root" >&2; exit 2; }
    if gh repo view "onnxscibroccoli/$product" >/dev/null 2>&1; then
      echo "Existing repository: $product; inspect manually. No overwrite." >&2; exit 3
    fi
  done
  for product in "${products[@]}"; do
    (cd "$dest/$product" && gh repo create "onnxscibroccoli/$product" "$visibility" --source . --remote origin --push)
    echo "Created $product; verify remote SHA and Actions."
  done
  echo "Publication attempted for all four. Destination CI, device and commercial acceptance remain pending."
fi
