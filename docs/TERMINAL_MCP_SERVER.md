# Terminal MCP Server Workstream

**Repository:** `onnxscibroccoli/broccoli-core`  
**Branch:** `feat/terminal-mcp-server`  
**Status:** `PROPOSED / PARTIALLY VERIFIED`  
**Scope:** Android/Termux MCP endpoint that replaces RDC as the LLM-facing terminal tool transport.

## Existing implementation to preserve

- The Android device is a Samsung Galaxy A14 5G (SM-A146U), Android 15 / API 35, arm64.
- KernelSU root execution through `ksu-shell` has been verified locally (`uid=0`, KernelSU SELinux context, mount-master namespace).
- Termux-MCP 0.15.0 was previously recorded as installed and serving an MCP HTTP endpoint. Historical acceptance recorded HTTP 200 for `initialize` and HTTP 401 without a bearer token. The historical tunnel URL was temporary and is deliberately not treated as current.
- The bearer token was stored locally at `~/.termux-mcp/token` with restrictive permissions. Never copy its value into Git, logs, issue comments, or resolver metadata.
- A previous temporary public tunnel was started with localhost.run SSH. It is not assumed to be alive or stable.
- The `ksu-shell` helper and `tests/root_bridge_smoke.sh` are existing local artifacts; preserve them.

## Separation of responsibilities

1. **Terminal MCP server (this branch):** owns MCP transport and the local tool surface on Android/Termux.
2. **ipFOX (separate repository/workstream):** universal LLM rendezvous/routing resolver. Stores only current endpoint metadata, session generation, provider compatibility, expiry/health state, and opaque credential references. It does not proxy terminal commands.
3. **Tunnel/ingress:** supplies a network-reachable HTTPS path to the local MCP listener. It is replaceable and must not be coupled to resolver storage.
4. **LLM clients:** Grok first; ChatGPT and Gemini follow through provider-specific connection adapters.
5. **Execution boundary:** MCP tools call the existing local command bridge / KernelSU helper through explicit policy. The resolver never receives shell commands and never holds root credentials.

## Connection lifecycle

- On terminal MCP startup, generate a new session generation and register the current HTTPS endpoint and MCP transport metadata with ipFOX.
- On Grok disconnect/reconnect, Grok performs one resolver lookup using its saved ipFOX URL and reconnects to the returned MCP endpoint.
- No per-command resolver calls and no routine polling are required.
- On endpoint/session replacement, startup registration supersedes the prior record. Expired or stale sessions fail closed.
- ChatGPT and Gemini adapters use the same provider-neutral resolver schema, with provider-specific capability negotiation kept outside the core record.

## Resolver record contract (initial proposal)

```json
{
  "schema_version": "1",
  "service": "terminal-mcp",
  "device_id": "opaque-device-id",
  "session_generation": "random-session-id",
  "endpoint": "https://reachable-host.example/mcp",
  "transport": "streamable-http",
  "provider_hints": ["grok", "chatgpt", "gemini"],
  "issued_at": "RFC3339 timestamp",
  "expires_at": "RFC3339 timestamp",
  "health": "ready",
  "credential_ref": "device-bound-reference"
}
```

The record must never contain bearer tokens, OAuth refresh tokens, private keys, shell commands, or raw secrets. The resolver API must authenticate both registration and lookup, enforce endpoint validation, prevent replay/stale registration, and return only the minimum connection metadata needed by the requesting client.

## Reuse plan

- Reuse the already-installed Termux-MCP implementation rather than writing a new MCP protocol server.
- Reuse the existing `ksu-shell` helper for root execution, subject to an explicit MCP tool policy.
- Reuse the authenticated Grok control-plane boundary from Grasshopper PR #27 as a design reference for principal/session identity, idempotency, and audit semantics. PR #27 is not itself the Android endpoint resolver and must not be copied wholesale.
- Keep the resolver in ipFOX, not in this repository, so terminal execution and provider routing can evolve independently.

## Acceptance gates

| Gate | Evidence required | Initial status |
|---|---|---|
| Local MCP process | process/listener and version verified on device | `NOT_PROVEN` in this branch |
| Authenticated initialize | HTTP 200 with valid bearer; 401 without | historical verification only |
| Tunnel reachability | external client reaches the same MCP listener | historical temporary test only |
| Grok connection | Grok performs initialize + tools/list + safe tool call | `NOT_PROVEN` |
| Restart registration | new session generation replaces prior endpoint | `NOT_IMPLEMENTED` |
| Resolver lookup | one authenticated lookup returns current endpoint | `NOT_IMPLEMENTED` |
| ChatGPT adapter | connection + safe tool acceptance | `NOT_IMPLEMENTED` |
| Gemini adapter | connection + safe tool acceptance | `NOT_IMPLEMENTED` |
| RDC replacement | end-to-end terminal operation without RDC | `NOT_PROVEN` |

## Safety and recovery

- Keep the MCP listener bound to loopback behind authenticated HTTPS ingress unless a separately reviewed network design requires otherwise.
- Do not expose an unrestricted root shell as a public MCP tool. Use a bounded tool registry, command policy, audit trail, and explicit approval for destructive operations.
- Preserve all existing local changes in `broccoli-core`; do not switch, reset, stash, clean, or force-push the existing dirty checkout as part of this work.
- No tunnel credentials, bearer tokens, provider API keys, or Google credentials belong in this repository.
- Update this document and the repository README as implementation gates are completed. Claims must use evidence labels such as `VERIFIED_BY_EXECUTION`, `MODELED`, `PROPOSED`, and `NOT_PROVEN`.


## Earlier device observation (2026-12-24; superseded by the active route below)

- The active RDC device is online and reachable.
- Loopback probes to ports 8080, 8081, 17692, 3000, and 8787 all failed to connect. No active MCP listener was identified on those candidate ports.
- The running Node processes inspected belong to Desktop Commander Remote, not an identified terminal MCP server.
- `cloudflared` is installed, but `~/.cloudflared` is absent; no tunnel configuration or live HTTPS ingress is available.
- The local checkout is dirty and on `main`, ahead 1 / behind 13, with numerous tracked and untracked changes. Do not switch branches, reset, clean, stash, or overwrite it as part of this work.
- At the time of this earlier observation, no endpoint was eligible for ipFOX registration. A separate diagnostic-only MCP listener was subsequently started on 127.0.0.1:8787 and independently verified; see the active-route evidence below.

## ipFOX Google Apps Script rendezvous integration

The registry backend is now source-documented in `onnxscibroccoli/ipFOX`, branch `feat/universal-routing-resolver`, under `apps-script/`. It is a JSON metadata registry, not an MCP endpoint or command proxy.

After the active MCP listener and HTTPS ingress are independently verified, the terminal startup supervisor should invoke the ipFOX registration client once:

```sh
export IPFOX_REGISTRY_URL='https://script.google.com/macros/s/DEPLOYMENT_ID/exec'
export IPFOX_DEVICE_ID='a146u-termux'
node /path/to/ipFOX/apps-script/register-route.mjs 'https://PUBLIC-TUNNEL.example/mcp'
```

The client reads its registration token from `~/.config/ipfox/registration-token` (mode 0600) and publishes a new session identifier, endpoint, timestamp, and nonce. The raw token is sent only in the HTTPS JSON request body; the Apps Script project stores only its SHA-256 digest. The lookup token is separate and must never be stored on the phone's public MCP endpoint or committed to Git.

**Historical note:** At the time this earlier setup note was written, no verified endpoint was available and registration was correctly withheld. That state was superseded on 2026-12-24 by the separate diagnostic bridge on port 8787. The bridge is now registered and its authenticated external MCP smoke test has passed; this does not implement the planned general-purpose command bridge or Grok-side acceptance.

Historical baseline: before route registration, authenticated lookup returned `NOT_REGISTERED`; this confirmed lookup-token acceptance but reflected the pre-registration state. The later live registration was accepted, and a subsequent authenticated external lookup returned the registered A14 route. The 3/3 local Node VM contract tests also pass on-device. Grok-side connector acceptance and dynamic resolver-driven reconnection remain `NOT_PROVEN`.


## Active ipFOX diagnostic route (2026-12-24)

A separate minimal diagnostic-only MCP bridge was brought up on the A14 and registered with the deployed ipFOX Apps Script registry:

- Local MCP listener: `127.0.0.1:8787/mcp` (Streamable HTTP; bearer protected).
- Public HTTPS tunnel: `https://c5a370d9a36a3b.app.lhr.life/mcp` (localhost.run free ephemeral hostname).
- ipFOX session: `0547dc22-7874-4056-b7ad-ce19861ebe73`.
- Registration accepted by the live registry; expiry `2027-01-23T05:07:44.824Z` (`VERIFIED_BY_EXECUTION`).
- External unauthenticated POST returned HTTP 401, confirming the public endpoint enforces bearer authentication (`VERIFIED_BY_EXECUTION`).
- The bridge exposes only `device_health`, `ipfox_route_status`, and `ipfox_transport_info`. It does not expose shell, root, or file mutation.
- Authenticated external MCP `initialize` and `tools/list` returned HTTP 200; authenticated calls to `device_health`, `ipfox_route_status`, and `ipfox_transport_info` returned HTTP 200 with `isError=false`. The route call returned `ok=true`, status `registered`, and the matching endpoint/session; the external smoke process exited 0 (`VERIFIED_BY_EXECUTION`).
- Grok-side connector setup and Grok-originated tool execution remain `NOT_PROVEN`.

This diagnostic bridge is a separate proof route, not a replacement for the planned full terminal command bridge. Do not expose `ksu-shell` or unrestricted root through it. The localhost.run hostname can rotate; re-register and update Grok's MCP connector when it does.
