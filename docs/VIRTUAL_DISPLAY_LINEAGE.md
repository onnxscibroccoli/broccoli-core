# Virtual-display automation: historical lineage and restoration requirements

## Owner correction (2026-12-12)

The original Broccoli architecture achieved full virtual-display automation according to the project owner, using the integrated Rish/Shizuku, Termux, accessibility and automation architecture without Ruto. Ruto is a later optional experiment, not a dependency or proof of the original implementation. Preserve this as a first-class historical restoration requirement. The exact successful headless display-creation and end-to-end receipt has not yet been authenticated in this audit.

## Source lineage recovered

| Date | Commit | Artifact | Verified finding |
|---|---|---|---|
| July 18 | [ea2b8df](https://github.com/onnxscibroccoli/broccoli-core/commit/ea2b8df3c4c4a51f1669e060d38bcb08c783576c) | `drivers/overlay/virtual_display.py` | Earlier VirtualSecondaryDisplay class; idle/activity/prompt methods, not by itself proof of OS display creation |
| July 28 | [25f12fc](https://github.com/onnxscibroccoli/broccoli-core/commit/25f12fc06c543c6cffa8650310c59706181cc430) | Same driver | Later tracked revision |
| July 28 | [c4ed7b2](https://github.com/onnxscibroccoli/broccoli-core/commit/c4ed7b20faf326554fadfba383d8d5e38d571ff3) | `broccoli_secondary_display.py` | Tracked secondary-display entry point; 18 basename matches in fixed history |
| July 28 | [b61620c](https://github.com/onnxscibroccoli/broccoli-core/commit/b61620c3c2ed8afe855516502e8b7a5331876420) | `lib/display_context.py`, `lib/display_lane.py` | Display context, user-primary/secondary lane policy and deferred work |
| October 1–2 | [37bfee8](https://github.com/onnxscibroccoli/broccoli-core/commit/37bfee84ef29da016d73262b7b6f006468d101ed) | Canonical Rish transport | Historical live shell proof and optional AutoJS smoke; 136/136 rooted offline suite on merged revision |
| October 2 | [3df908e](https://github.com/onnxscibroccoli/broccoli-core/commit/3df908ede1babf1e5e02f3e5b34eff527e211818) | `tools/rish_display.py` branch history | Later Ruto surface implementation, separate lineage |

The repository also retains July 7 pull bundles, Agent/Broccoli/mirror, BroccoliWorkspaceBackup, and state/walk_stage_4 versions. These are evidence candidates, not interchangeable production implementations.

## What evidence does and does not prove

- October 2 Drive release record corroborates the Rish bridge and two consecutive AutoJS smoke passes. It explicitly says the primary path is Rish + UIAutomator/accessibility, with AutoJS optional.
- July Drive verification report contains component successes for accessibility, planner, provider, knowledge and other modules, but two unit errors and two integration errors. Preserve negative results.
- Current tracked July display report JSONs at `reports/display_after_chat_fg.json`, `reports/display_at_chat_fg.json`, and `reports/quarry_display.json` contain empty observations. They cannot certify a successful display session.
- The tracked `meta/display_policy.json` describes an idle-gated foreground fallback and a Ruto option. That policy does not invalidate the owner's recollection of a separate implementation, and must not be elevated into a mandatory design requirement.
- Historic conversation records mention secondary displays 30/31 and Rish, but an immutable display-creation/attachment receipt with independently confirmed end-to-end automation remains unlocated.

## Required independent-display acceptance

The canonical target is a permission-aware, user-authorized automation surface distinct from the primary screen. Display lifecycle, target-specific observation, authorized action, independent state verification, primary-screen isolation, teardown and recovery must each be evidenced separately. Provider adapters should support authorized prompt submission and response observation through supported interfaces without credential capture, access-control bypass or unapproved background actions. The Governor is the execution authority. Ruto and AutoJS must remain optional; an unavailable display path degrades explicitly instead of silently using the user's primary screen.

No live display operations were performed during this documentation pass. Do not describe this as proof of restored headless automation.

## September architecture and additional Drive receipts

Historical September 6 discussions independently describe a provider-agnostic secondary-display interface, local Python/OpenCV perception, and a governed execution/verification loop. A September 6 implementation report recorded four action tests passing, but only display 0 was observed in the captured state; a visible overlay experiment was distinguished from an independent virtual display. September 7 handoff instructions specifically required preservation of an untracked OnDevice display adapter. These are further leads for recovery, not a successful independent-display receipt.

Four additional Google Drive JSON receipts were inspected. Three display reports reproduce empty focus, activity and display observations; the Google secondary test record declares secondary-lane policy but contains no creation, action or verification result. These corroborate the existence of the engineering effort, not full independent display acceptance. The owner-reported prior capability remains an explicit restoration target, independent of Ruto.


## Pass 5 supplemental evidence

The remaining 53 fixed branch-tip trees contained no root `tools/rish_display.py`. Three sampled Drive snapshots list `broccoli_secondary_display.py` (July 5), corroborating the entry-point history without proving independent display creation or a successful session. Five sampled Rish automation markdown copies contain no independent-display markers. Original direct non-root display receipt remains unresolved; supported independent display feasibility and isolation are explicit [OnDevice gates](HISTORICAL_ACCEPTANCE_PASS5.md).
