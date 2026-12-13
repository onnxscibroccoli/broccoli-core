# Runtime outcome contract

This increment closes false-completion defects in the automation engine and schema executor. It is an offline component acceptance change, not a certification of Android actions.

| Operation | Contract |
|---|---|
| Unresolved intent | `unresolved`, not a successful dry or live run |
| Missing executor | Preflight `blocked` before any step executes |
| Failed or exceptional step | Stop dependent steps; record skipped entries |
| Placeholder reminder/calendar/memory | Explicit failure with unimplemented status in engine health |
| Simulated notification | Not a verified live success |
| Dry run of a known schema | Plan only; no device execution |
| Existing boolean executor | Only explicit true is success; structured results must not be simulated, stubbed or dry |

A partial result can still mean that an earlier step changed state. It is not permission to replay the entire sequence. Independent outcome verification, trusted Governor integration, real scheduler/calendar/memory adapters and device acceptance are separate remaining gates.

The new unittest suite uses synthetic inputs and mocks. CI also invokes the existing pytest-style engine/kernel checks that unittest discovery previously omitted. No historical scripts are installed or run by this increment.
