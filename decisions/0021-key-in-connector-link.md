# 0021: One secret link per firm: the API key sits in the connector address

Date: 4 Dec 2026. Status: accepted (Florin, 4 Dec 2026: "I want to change the way we authenticate against the
server", like the planning server's "URL per key"; "Go ahead, please").
Changes: 0007 (where the key is sent), 0015 (the two server addresses).

## Context

Today a caller needs two things: the shared secret path `/mcp/<MCP_PATH_SECRET>` and an API key in a header. In the
Claude app that means an address plus a header to type in, for each of two connectors. Florin's planning server
(planning-harvest, its ADR 0026) puts each builder's key in the address instead, and that is easier to hand out.

## Decision

```mermaid
flowchart LR
    c["Claude app connector<br/>/mcp/&lt;key&gt; or /mcp/&lt;key&gt;/regulations"] --> g{"Gateway<br/>key valid?"}
    h["Claude Code, scripts<br/>/mcp or /mcp/regulations<br/>+ Authorization: Bearer"] --> g
    g -->|"bad key in link"| x["404, failure counted"]
    g -->|"bad header key"| y["401, failure counted"]
    g -->|yes| r["Router sees only /mcp or /mcp/regulations<br/>the key decides the firm"]
```

- Each firm's link is `https://<server>/mcp/<key>` (firm data) and the same plus `/regulations`. No header needed.
- A key in the link wins over any header. A bad or revoked link answers 404, like any unknown page.
- `/mcp` and `/mcp/regulations` with the key in a header still work, for Claude Code, scripts and evals.
- Keys, hashing, expiry, grace, revoking, rate limits, IP blocks and lockdown do not change (ADR 0007).
- The key never reaches the MCP layer: the Gateway rewrites the path. Logs mask any `bl_...` key as `<key>`
  (`logredact.py`); Caddy masks the whole link segment.
- The old shared secret path keeps working while connectors move over, then goes (parking lot S160).

## Options considered

- **Keep path secret plus header key:** two locks, but the shared secret adds little once every key is long and
  random, and the header is the hard part for builders.
- **OAuth per person:** still the long-term aim (ADR 0007, S16); more to build.

## Consequences

- Handing out access is one link per firm. Whoever has the link has the firm's access, as with a key today: share it
  like a password, revoke it if it leaks.
- Florin reconnects both connectors with the new links once this is deployed.
- `MCP_PATH_SECRET` becomes optional; when it is removed, S31 (the secret seen in a screenshot) is closed too.
