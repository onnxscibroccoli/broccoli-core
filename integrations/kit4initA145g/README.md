# kit4initA145g source branches

This directory pins all seven requested source branches as Git submodules. Each path is a separate checkout pinned to an exact source commit; the original repository and histories remain canonical upstream.

## Initialize

```sh
git submodule update --init --recursive
```

Clone the Broccoli Core co-development branch with submodules:

```sh
git clone --branch codedev/kit4init-a145g-root-execution --recurse-submodules https://github.com/onnxscibroccoli/broccoli-core.git
```

See IMPORT_MANIFEST.json for exact source commit/tree SHAs, compare deltas, paths and evidence labels. The branches/ submodules are independent pinned snapshots. Do not merge the divergent branches into one kit4init source tree: overlapping files and separate workstreams are intentionally preserved.

No source branch was rewritten or deleted.
