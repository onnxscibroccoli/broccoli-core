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
# Make extracted documentation authoritative for the new repository, not the old branch.
readme=root/'README.md'
readme_text=readme.read_text(encoding='utf-8')
marker='> **property-measure migration handoff (pending):**'
assert marker in readme_text, 'source README migration banner missing'
start=readme_text.index(marker)
end=readme_text.index('\\n\\n',start)
readme_text=(readme_text[:start] +
    '> **Independent property-measure prototype:** This repository owns new RoofMeasure development. '
    'Its source was migrated from Broccoli Core. Read MIGRATION_PROVENANCE.md, '
    'HANDOFF.md and CODEVELOP.md before modifying code.' +
    readme_text[end:])
readme.write_text(readme_text,encoding='utf-8')
codevelop=root/'CODEVELOP.md'
rules=codevelop.read_text(encoding='utf-8')
needle='- Work on branch `feat/roofmeasure-dev` only. No other branches, no PR merges, no force-push, no published releases without Ian.'
assert needle in rules, 'co-developer branch rule differs; stop'
rules=rules.replace(needle,
    '- Work in onnxscibroccoli/property-measure on reviewed feature branches. '
    'No force-push, PR merge or release without owner approval. '
    'Broccoli Core feat/roofmeasure-dev is historic source, not the active feature branch.')
codevelop.write_text(rules,encoding='utf-8')
handoff=root/'HANDOFF.md'
h=handoff.read_text(encoding='utf-8')
needle_h='- Use GitHub Actions (free runners) for heavy work. Push to `feat/roofmeasure-dev` only; no merges to main or force-pushes without Ian.'
assert needle_h in h, 'handoff branch rule differs; stop'
h=h.replace(needle_h,
    '- Use GitHub Actions for heavy work in onnxscibroccoli/property-measure. '
    'Create reviewed feature branches; no merges to main or force-pushes without owner approval.')
handoff.write_text(h, encoding='utf-8')
migration=root/'REPO_MIGRATION.md'
mt=migration.read_text(encoding='utf-8')
assert '**Status: TARGET REPOSITORY CREATION PENDING.**' in mt
migration.write_text(mt.replace('**Status: TARGET REPOSITORY CREATION PENDING.**',
    '**Status: EXTRACTED INTO NEW REPOSITORY; DESTINATION CI AND DEVICE ACCEPTANCE PENDING.**'),
    encoding='utf-8')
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
