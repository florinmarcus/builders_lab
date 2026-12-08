# 0029: Public pages for clients live in `publications/`

Date: 8 Dec 2026. Status: accepted (Florin, 8 Dec 2026: the explainer page belongs with "documentation, publication,
marketing", not with the code).

## Context

The first page for clients, an explainer on why plain AI feels shallow to an expert and what the regulations connector
changes, was written in `deploy/site/`. That mixed a marketing page into the deploy folder, and its evidence (real
Claude runs) sat in `presentation/`, which holds the deck. More pages for clients will follow.

## Decision

```mermaid
flowchart LR
    pub["publications/"] --> site["site/<br/>one folder per page"]
    pub --> ev["&lt;page&gt;-demo/<br/>runs and scripts behind a page"]
    site -->|"mounted read-only"| caddy["Caddy on the server"]
    caddy -->|"https://&lt;server&gt;/site/&lt;page&gt;/"| reader(["client, link by WhatsApp or email"])
```

- `publications/` is a document folder (AGENTS.md rule 8): pages and the evidence behind them. No code from
  `system/`.
- Only `publications/site/` is served, at `/site/`, by Caddy (`deploy/compose.yaml` mounts it read-only). Plain
  files, nothing secret. A page goes live with the next release (ADR 0028).
- Every claim on a page is backed by a saved run or an official text with a link. The rules are in
  `publications/README.md`.

## Options considered

- **Keep pages in `deploy/site/`:** works, but marketing text in the deploy folder, away from its evidence.
- **Put pages in `presentation/`:** that folder is the deck and its notes, read by us, not served.
- **A separate website repo or host:** one more thing to run and pay for. Our server already serves HTTPS.

## Consequences

- Pages and their evidence sit together and are easy to find on GitHub.
- The live server serves a folder outside `deploy/`; moving or renaming `publications/site/` needs the compose mount
  changed in the same commit.
