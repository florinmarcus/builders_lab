# Publications

Public pages for clients and marketing, and the evidence behind them (ADR 0029). Documents, not code.

| Page | Live at | Evidence |
|---|---|---|
| [Sounds right. Priced wrong.](site/connector/index.html): why plain AI feels shallow to an expert, and what the regulations connector changes | `https://<server>/site/connector/` | [connector-demo/](connector-demo/) |
| Preview of a new, picture-first version of that page, under review (8 Dec 2026). Replaces it once approved | `https://<server>/site/connector-preview/` | the same |

## How it is served

Only `site/` is served. Caddy mounts it read-only (`deploy/compose.yaml`) and serves it at `/site/`. A page goes live
with the next release tag (ADR 0028). Anything in `site/` is public: no keys, no server address, no client names.

## Rules for a page

1. Every claim has a source: a saved run in the evidence folder, or the official text with a page link.
2. Before calling an answer wrong, check it against the official text and link that text.
3. Mock or anonymous examples only. No real client named.
4. Plain English, short sentences. Readable on a phone (no sideways scroll at 390 px).
