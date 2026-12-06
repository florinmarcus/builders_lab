# 0027: Bigger request bodies only for planning-harvest's upload route

Date: 6 Dec 2026. Status: accepted (Florin, 6 Dec 2026: "upload limit, I think you can sort it out … rebuild the
builder's lab if you want and deploy it").
Changes: 0024 (the `/planning/*` route).

## Context

The gateway refused any request body over 256KB, for every path. Planning-harvest (its ADR 0177) added an owner-only
route, `/planning/upload/<key>/...`, where Florin's own Chrome sends council PDFs it read for blocked councils. Those
PDFs are often 1 to 30MB, so every real upload got 413 (planning-harvest parking lot P270).

## Decision

```mermaid
flowchart LR
    r["Request"] --> p{"Path"}
    p -->|"/planning/upload/*"| u["Body up to 64MB<br/>planning-harvest checks size and owner again"]
    p -->|"other /planning/*"| s["Body up to 256KB"]
    p -->|"everything else (Builders Lab)"| b["Body up to 256KB"]
```

- 64MB on `/planning/upload/*` only. Every other path keeps 256KB, as before.
- Planning-harvest still checks the key (owner only) and the size itself; Caddy's limit is the outer fence.
- `upgrade.sh` now restarts Caddy when `deploy/Caddyfile` changed, so a change like this one takes effect on deploy
  (closes S166).

## Options considered

- **Raise the limit everywhere:** simplest, but opens every MCP and app route to large bodies for no reason.
- **Uploads in pieces of 256KB:** no gateway change, but more code in planning-harvest and in the Chrome page.

## Consequences

- A bad upload link can send up to 64MB before planning-harvest says 404; the route is rate-limited there and the
  link is a secret.
- Restarting Caddy drops open connections for a second or two, for both projects; only when the Caddyfile changes.
