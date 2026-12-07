# Building regulations

**An AI assistant for UK building firms, served as live MCP servers on AWS London.**
Claude, on the builder's own plan, does the thinking. Our servers hold the regulations library, the firm's data and
the checks. A demo firm with mock data is live.

| | |
|---|---|
| **Regulations library** | 58,032 chunks from 197 sources: Approved Documents, fire safety guides, housing law. About 1.3 s per search with re-rank |
| **MCP servers** | Regulations (3 tools) and firm data (12 tools), one key per firm in the connector link |
| **Evals** | 407-question golden set, six builder roles, retrieval metrics and an LLM judge |
| **Languages** | Romanian or English in; UK terms and quotes kept in English |

## How it fits together

```mermaid
flowchart LR
    builder(["Builder<br/>phone or web"]) --> app["Claude app<br/>+ Builders plugin<br/>skills, agents, rules"]
    app -->|"regulations connector"| regs["Regulations MCP server"]
    app -->|"firm connector"| firm["Firm MCP server"]
    regs --> cdb[("Regulations library<br/>Postgres + pgvector")]
    firm --> fdb[("Firm data<br/>Postgres")]
    regs -.->|"embed, re-rank only"| bed["Amazon Bedrock"]

    subgraph aws["AWS London, one server"]
        regs
        firm
        cdb
        fdb
    end
```

- **No chat model on our server.** The server runs search, date sums and checks in plain code. Bedrock only embeds
  and re-ranks; it never writes an answer.
- **The regulations server holds public text only** and cannot reach firm data.

## How a question is answered

The agent graph runs in the Claude app, driven by the plugin's `builders-workflow` skill.

```mermaid
flowchart TB
    q(["Builder asks<br/>Romanian or English"]) --> lang["1. Language in<br/>UK terms from lookup_terms"]
    lang --> route["2. Route<br/>pick the task skill and the job"]
    route -->|"decision about a person"| refuse(["Refuse"])
    route --> work["3. Work<br/>task skill calls the MCP tools;<br/>Haiku sub-agents for big jobs"]
    work --> draft["4. Draft<br/>each fact is a claim with a quote and a source"]
    draft --> verify{"5. verify_answer<br/>plain-code checks"}
    verify -->|"fail: fix, at most 2 rounds"| draft
    verify -->|"pass"| out(["6. Reply<br/>short spoken chunks"])
```

`verify_answer` checks that every source exists, quotes are word for word, and every £ amount and date appears in
the sources. If a check still fails after two rounds, the reply says what could not be checked.

## Regulations search

```mermaid
flowchart LR
    h["Harvest<br/>gov.uk, legislation.gov.uk"] --> p["Parse<br/>PDF, web, legislation"] --> c["Checks<br/>coverage, tables,<br/>model judge"] --> e["Chunk + embed<br/>Titan v2"] --> db[("pgvector")]
    q(["Query"]) --> s["Vector + BM25<br/>merged"] --> r["Bedrock re-rank"] --> top(["Top 5 passages<br/>with section and edition date"])
    db --> s
```

Only versions in force from 1 January 2025 are loaded. Each passage keeps its section and edition date, so an
answer can cite them.

## Evals

```mermaid
flowchart LR
    g["Golden set<br/>407 questions"] --> ret["Retrieval<br/>Recall@k, MRR, nDCG"]
    g --> ans["Answers<br/>LLM judge, blind"]
    ret --> gate{"Gate"}
    ans --> gate
```

- **Golden set:** six role-played builder roles (asbestos, building control, fire safety, housing repairs, money,
  site safety). It includes false-premise, out-of-scope and underspecified questions, and a holdout split.
- **Retrieval:** strict and pooled scoring. Pooled counts a passage the labeller missed if a separate judge
  confirms it answers the question.
- **Status:** the metrics and judge are built; the baseline on the live library is next. Reports are in
  [evals/](evals/).

## MCP tools

| Server | Tools |
|---|---|
| Regulations | `search_regulations`, `about_regulations_library`, `lookup_terms` |
| Firm | `get_firm_profile`, `show_today`, `list_jobs`, `get_job`, `get_job_timeline`, `search_job_documents`, `list_missing_items`, `get_payment_dates`, `sync_inbox`, `save_facts`, `verify_answer`, `lookup_terms` |

Full list and contracts: [system/api/README.md](system/api/README.md).

## Security

- One API key per firm, carried in the connector link. Server secrets live in AWS Parameter Store, never in git.
- Two servers in one process: the regulations side has no path to firm data.
- No chat model on the server: tool input is data, never instructions.
- Email and calendar actions go through Claude's own connectors, only with the builder's yes.

Details: [ADR 0007](decisions/0007-mcp-server-security.md), [ADR 0026](decisions/0026-key-in-connector-link.md) and the
[tool-call flow](architecture/design/runtime/flows/tool-call.md).

## Stack

Python, MCP, Postgres 16 + pgvector, Amazon Bedrock (Titan v2 embeddings, re-rank), Docker, Caddy, AWS
(CloudFormation, EC2, Parameter Store), GitHub Actions (tests and deploy on every push to `main`), Claude plugins.

## Where to read

| To... | Read |
|---|---|
| See the parts | [architecture](architecture/ARCHITECTURE.md) |
| See how it was decided | [decisions (ADRs)](decisions/) |
| Check live status and figures | [requirements/status.md](requirements/status.md) |
| Run it, or work on it with an AI agent | [AGENTS.md](AGENTS.md) |
| Deploy | [deploy/README.md](deploy/README.md) |
