# kit4initA145g Co-development Map

**Target branch:** codedev/kit4init-a145g-root-execution  
**Source:** onnxscibroccoli/kit4initA145g  
**Status:** all seven requested branches are pinned in the co-development branch as independent Git submodules.

## Ownership

Device-specific kernel/module binaries, boot/init work and hardware receipts remain canonical in kit4initA145g. Broccoli Core owns reusable provider interfaces, Governor policy, event contracts, generic tests and cross-provider orchestration. The submodules preserve source histories and keep branch-specific code separate; do not flatten or overwrite the branches.

## Pinned branches

| Source branch | Ahead | Behind | Changed files | Pinned source commit | Co-dev path |
|---|---:|---:|---:|---|---|
| main | 0 | 0 | 0 | bff71caf2267337e6f10954b62144edd8256dab3 | branches/main |
| feat/agentic-blocker-resolution | 132 | 4 | 72 | 644973436f9f01a8d7d0b42830d6047aab77feb6 | branches/feat-agentic-blocker-resolution |
| feat/dirtyinit-sud-shim | 119 | 4 | 56 | 836bab3e5795642902dcc0cf99cd53fd49f123b9 | branches/feat-dirtyinit-sud-shim |
| feat/disu-kali-production-rc1 | 157 | 4 | 111 | acd954c86c112ab83d68dabffdffdb27aa6c74c1 | branches/feat-disu-kali-production-rc1 |
| feat/kali-root-gui-prompt-spec-resolution | 118 | 4 | 63 | f25bd57ccc4695f82c6fd239778e8f37b5d605b6 | branches/feat-kali-root-gui-prompt-spec-resolution |
| feat/kernelsu-lkm-a146u | 347 | 4 | 127 | 84effab04dd72f3e08223588e173d330aef41982 | branches/feat-kernelsu-lkm-a146u |
| feature/kali-nethunter | 117 | 4 | 56 | aa439e70b0e40783f05453c8bb00f289292cc69a | branches/feature-kali-nethunter |

All six feature branches are divergent from main and four commits behind the comparison base at audit time. Branch tip SHAs and tree SHAs are recorded in IMPORT_MANIFEST.json and branch-audit.json.

## Submodule workflow

Run git submodule update --init --recursive after cloning. Each branch path is a separate pinned checkout of the original repository. The submodule gitlink points at the exact branch-tip commit; no commits are squashed, rewritten or deleted.

## Workflow reuse candidates

- Adapt kit4initA145g KernelSU build/test and pinned NeoZygisk build workflows for device-specific builds.
- Use Broccoli Core offline unit tests and runtime-outcome verification for provider contracts.
- Reuse Grasshopper Android MCP / Termux-RDC supervision only where the live endpoint is available.
- A green CI run validates its own pinned commit and workflow, not a different branch tip or live device behavior. Recheck CI on pinned source commits.

## Device evidence boundary

Current RDC is connected. The latest live snapshot reports Android boot completed and Shizuku rish working as shell UID 2000. Termux's packaged su wrapper cannot find a usable su binary, and no kernelsu line appears in /proc/modules in this snapshot. Current KernelSU root execution and Sui Binder/rish remain NOT_PROVEN. See ROOT_EXECUTION_CONTEXT.md.

## Co-development CI acceptance

GitHub Actions run 51710091495 completed successfully on the integration commit containing the updated KernelSU branch pin. The workflow checks out submodules recursively and verified all seven manifest source commits, including feat/kernelsu-lkm-a146u at 84effab04dd72f3e08223588e173d330aef41982. Both Python 3.11 and 3.12 jobs passed: 190 unittest tests and 14 explicit pytest runtime checks.

This validates the Broccoli Core integration checkout and its own test suite. It does not claim that every independent kit4initA145g branch's CI passed, nor does it prove live KernelSU/Zygisk/Sui operation on the device.
