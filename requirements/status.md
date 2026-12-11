# Status

Where the project is now. The one place for live figures and status (ADR 0020); AGENTS.md and ADRs link here.
Update this file in the same change as the work. Updated 11 Dec 2026.

## Branch

Branch `claude/wonderful-wright-rd0v80` (the parked WhatsApp note N23 and key links, ADR 0026) was merged into main
on 4 Dec 2026 with Florin's yes. Next: Florin reconnects both connectors with key links and sends Robert his.

## Security fixes (1 Dec 2026)

On branch `claude/security-hardening`, not merged: fixes from the 30 Nov security review (ADR 0025): permissions
boundary and a smaller deploy policy, migrations in their own container, pinned Actions, Dependabot and a hashed
lock file, no GitHub token, Bedrock-only keys for the app. Phase 2 (narrow server role, hop limit 1) is the branch's
last commit and waits for planning-harvest to get its own keys (S168). After the merge Florin runs the AWS steps in
`deploy/README.md` (S172). Not yet tried in AWS (S171).

## Release tags; repo rename fixed (7 Dec 2026)

- **Repo rename fixed 7 Dec 2026.** `builders_lab` is now `florinmarcus/building_regulations`. Stack
  `builders-lab-prod` updated (deploy role only, no server change) and the server's git remote set to the new name;
  backup `pre-rename` taken first. Both MCP servers checked after: firm 12 tools, regulations 3. The stack's
  `RepoUrl` keeps the old name on purpose (S176).
- **Deploy only on release tags (ADR 0028).** Pushes only run the tests. A tag `vYYYY.MM.DD-N` on `main`: GitHub
  Actions tests, deploys and publishes the
  [release](https://github.com/florinmarcus/building_regulations/releases). The AWS deploy role now trusts only `v*`
  tags. First release `v2026.12.07-1` on 7 Dec 2026: tests, deploy and release all passed in 2m 49s; the server runs
  it and both MCP servers answered after. Tags are made on the Releases page (cloud sessions cannot push tags).
- **Docs in step (7 Dec 2026):** deployment diagram (runtime design 6), upgrade flow, ADR 0028, `deploy/README.md`
  and `deploy/rds/README.md` show the tag pipeline and the new repo name; the live stack template matches
  `deploy/cloudformation/server.yaml`. Names that keep `builders-lab` (stack, server paths, package) are listed in
  AGENTS.md.

## Connector explainer page (8 Dec 2026)

Live since 8 Dec 2026 (main `fff6b68`, deployed by `upgrade.sh` through SSM, no tag: S181):
`publications/site/connector/index.html`, served at `https://<server>/site/connector/` (ADR 0029). It shows, with real runs, why plain Claude feels shallow to an
expert and what the regulations connector changes (estimating stair doors, a door-width row copied from the
houses volume, ask-twice numbers, a pay-when-paid email). Library gaps found on the way: S179, S180. Runs and the script to repeat them: `publications/connector-demo/`.

## Live

- **CloudFront in front (11 Dec 2026, ADR 0030).** The same server also answers at the stack output `CdnDomain`
  (`*.cloudfront.net`), same paths and keys, because Florin's laptop DNS sends `*.sslip.io` elsewhere. Change set
  `cdn-2026-12-11` added only the distribution. From the laptop: `/healthz` ok, `/mcp/regulations` without a key 401.
  The sslip.io address still works. Risk: per-IP limits see CloudFront addresses (S182).

- **Regulations server has real users (7 Dec 2026).** Romanian-speaking builders in the UK use it through Claude to
  check the UK rules; answers in Romanian, official terms and quotes in English (ADR 0012). The firm server is still on mock data.
- Two MCP servers on AWS London behind the same API keys (ADR 0015): firm data at `/mcp/<key>` (12 tools; `show_today` opens a card in the chat; each firm gets its own client file with the instructions) and
  regulations at `/mcp/<key>/regulations` (3 tools). The key is in the link (ADR 0026); the old shared path still works until S175. Tool list: `system/api/README.md`. Deploy: `deploy/README.md`.
- The same gateway also serves the separate planning-harvest MCP server at `/planning/mcp/<key>` (ADR 0024). Its
  owner-only upload route `/planning/upload/*` takes bodies up to 64MB; everything else 256KB (ADR 0027).
- Mock firm "Marcus Limited" (`system/data/mock/`), ingestion of demo email, plain-code answer checks
  (`verify_answer`).
- Regulations search on the London server since 24 Nov 2026: `corpus-db` container, 58,032 chunks from 197 sources,
  about 1.3 s per search with re-rank.

## Built, tried by Florin only

- The Builders plugin (`plugin/`): skills and rules; Haiku sub-agents only for big jobs (ADR 0019).
- The demo Gmail tool.

## Regulations corpus

- Parsing done for PDFs, web pages and legislation in scope (versions in force from 1 Jan 2025, ADR 0016). Coverage
  check 0 open items, crop check clean, model checks 0 open in scope. English only (S130).
- The five laws (car2012, fso2005, housing-act-2004-p1, ess2020, awaab-regs-2025) are parsed, 9 versions in scope.
  Their raw files are not in git or S3; a new session fetches them again with
  `python -m system.rag.harvest --only car2012 fso2005 housing-act-2004-p1 ess2020 awaab-regs-2025 --accept-refetch`
  (S126).
- Semantic check (a model judges raw against parse, judge Opus 5.5, 23 Nov 2026), pages with a serious finding:
  Approved Documents 12% (tables 13%), guidance PDFs 14% (tables 12%), fire guides 4%, legislation 1%, web pages 0%.
  Judge noise 1.4%. Smaller causes parked in S128; S131 open. Details: `evals/experiments/P-semantic-validation.md`.

## Evals

Plan and step status: [evals/PLAN.md](../evals/PLAN.md). Rule coverage is the main score since 25 Nov 2026; no
baseline is set yet (S151, S153).
Answer judge: design agreed 26 Nov 2026 (ADR 0021); reference answers cleaned (S146); the first Sonnet run on dev stopped at 17 of 342 on the demo firm's daily limit; next, the eval key (S161), then the run.

## Next, in order

1. Move both connectors to key links (ADR 0026) and send Robert his link; then S175.
2. Florin's spot check of the corpus and a sample of rules and verdicts.
3. Chunk, embed, load and switch the live index.
4. Set the eval baseline (S151) and measure.
5. The ADR 0016 retrieval work: lanes, "too broad", `get_section`, `read_document`.

Gaps and shortcuts: [parking-lot.md](parking-lot.md).
