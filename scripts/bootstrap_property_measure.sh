#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Non-destructive one-time RoofMeasure extraction. Requires user-authorized gh on Termux/Linux.
set -euo pipefail
SRC=onnxscibroccoli/broccoli-core
BRANCH=feat/roofmeasure-dev
DEST=onnxscibroccoli/property-measure
for command_name in gh git python3; do
  command -v "$command_name" >/dev/null || { echo "Missing $command_name" >&2; exit 2; }
done
gh auth status --hostname github.com >/dev/null || { echo 'Run: gh auth login' >&2; exit 2; }
if gh repo view "$DEST" >/dev/null 2>&1; then
  echo "STOP: https://github.com/$DEST already exists. Inspect before continuing." >&2
  exit 3
fi
git config user.name >/dev/null && git config user.email >/dev/null || {
  echo 'Configure git user.name and user.email first.' >&2; exit 2;
}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
git clone --depth 1 --single-branch --branch "$BRANCH" "https://github.com/$SRC.git" "$TMP/source"
SHA=$(git -C "$TMP/source" rev-parse HEAD)
mkdir -p "$TMP/property-measure/.github/workflows"
cp -a "$TMP/source/roofmeasure/." "$TMP/property-measure/"
ROOT="$TMP/property-measure" SOURCE_SHA="$SHA" python3 - <<'PY'
from pathlib import Path
import os
root=Path(os.environ['ROOT'])
source=Path(root.parent/'source'/'.github/workflows/roofmeasure.yml')
s=source.read_text(encoding='utf-8')
old="    paths: ['roofmeasure/**', '.github/workflows/roofmeasure.yml']\n"
assert old in s and 'branches: [feat/roofmeasure-dev]' in s, 'unexpected workflow; stop and inspect'
s=s.replace(old, '').replace('branches: [feat/roofmeasure-dev]', 'branches: [main]')
s=s.replace('roofmeasure/', '')
(root/'.github/workflows/roofmeasure.yml').write_text(s, encoding='utf-8')
(root/'MIGRATION_PROVENANCE.md').write_text(
    '# Migration provenance\n\n'
    'Snapshot of onnxscibroccoli/broccoli-core at source commit '
    +os.environ['SOURCE_SHA']+' (feat/roofmeasure-dev, path roofmeasure/).\n\n'
    'Source repository history is preserved upstream; this import is a snapshot, '
    'NOT a full Git history import. Original files were not deleted.\n\n'
    'Re-run all Android APK/report/emulator CI tests on the new repo and verify '
    'APK identity, licensing and private test-data exclusions before claiming migration complete.\n\n'
    'Handoff: https://github.com/onnxscibroccoli/broccoli-core/issues/120\n', encoding='utf-8')
for p in ('README.md','HANDOFF.md','CODEVELOP.md','CHANGELOG.md','LICENSE',
          'THIRD_PARTY.md','build.sh','www/index.html',
          'android/AndroidManifest.xml','tests/v0176_test.cjs',
          '.github/workflows/roofmeasure.yml'):
    assert (root/p).is_file(), f'missing required source: {p}'
print('PASS: required source files, MIT license, documentation, workflow and tests')
PY
(
  cd "$TMP/property-measure"
  if command -v node >/dev/null; then
    node tests/featurelean_test.cjs
    node tests/pitchbasis_test.cjs
    node tests/feature_review_test.cjs
  else
    echo 'Node unavailable locally: CI test execution required after push.'
  fi
  python3 -m unittest discover -s tests -p package_variant_test.py -v
  git init -q -b main
  git add -A
  git commit -q -m "Extract RoofMeasure 0.1.7.6 from broccoli-core at $SHA"
  # Creating a public repository is an explicit user request; gh uses the user's authorized session.
  gh repo create "$DEST" --public --description 'MIT-licensed free-data roof/property measurement research prototype' --source . --remote origin --push
)
echo "Created https://github.com/$DEST from $SRC@$SHA"
echo 'Check Actions, APK signatures, report/PDF and emulator on new SHA before migration acceptance.'
