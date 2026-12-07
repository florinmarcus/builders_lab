# Building regulations

[![Test and release](https://github.com/florinmarcus/building_regulations/actions/workflows/ci-deploy.yml/badge.svg?branch=main)](https://github.com/florinmarcus/building_regulations/actions/workflows/ci-deploy.yml)
[![Live release](https://img.shields.io/github/v/release/florinmarcus/building_regulations?label=live%20release&sort=date)](https://github.com/florinmarcus/building_regulations/releases/latest)

**A live MCP server that grounds AI answers for UK building firms in the actual regulations.**

Small building firms already use AI to answer client emails, plan jobs and check what they must do. A model on its
own answers from memory: an old edition, the wrong country, or a clause that does not exist. On fire doors,
asbestos or a payment notice date, one wrong answer costs money or puts people at risk.

Connect this server to Claude, and every answer about the rules comes from the official text, with a quote and a
source. Where the library has no answer, Claude says so and names who to ask.

```mermaid
flowchart LR
    b(["Builder<br/>emails, jobs, questions on site"]) --> c["Claude<br/>app or Claude Code"]
    c -->|"MCP connector"| s["Building regulations<br/>server"]
    s --> a(["Answer with quote, section,<br/>edition date and link"])
    s -.->|"not in the library"| n(["'Not covered yet':<br/>ask building control,<br/>an engineer or the HSE"])
```

## What it does

- **Grounded answers wherever the builder uses Claude.** Replying to a client, checking a job, or asking on site:
  the rules come from the library, not from the model's memory.
- **Every point is cited:** document, section, edition date and a link to the official page.
- **Never says "compliant" or "safe".** It says what the rules say and what the builder must check.
- **Built for Romanian-speaking builders in the UK.** They ask in Romanian and get the UK rules explained in Romanian,
  with the official English quote, its section and a link. Official UK terms stay in English.

## What it covers (England)

| Area | Examples |
|---|---|
| Building Regulations | Building Regulations 2010, all Approved Documents, building control approval, competent person schemes |
| Fire safety | Fire Safety Order 2005, Fire Safety (England) Regulations 2022, fire doors |
| Site health and safety | CDM 2015, asbestos (CAR 2012 and HSE guidance), work at height, noise, vibration, COSHH, RIDDOR |
| Building safety | Building Safety Act 2022, higher-risk buildings, dutyholders |
| Housing and repairs | HHSRS, Awaab's Law, electrical safety standards, landlord repair duties |
| Payment and tax | Construction Act payment notices, the Scheme for Construction Contracts, CIS, VAT reverse charge |
| Other | Party Wall Act 1996, permitted development |

Only versions in force from 1 January 2025 are loaded, each with its edition date.

## What it does not cover

- **British Standards, PAS and NHBC Standards** (for example BS 7671 wiring, BS 5250 moisture). They are copyright,
  so the library lists them with links only.
- **Building contracts** (JCT, NEC): links and clause headings only, not the text.
- **Wales and Scotland.** Their text is marked and not shown by default.
- **Editions before 2025.**
- **Legal advice or sign-off.** It helps a builder find and read the rules; building control, an engineer or a
  solicitor still decide.

## Status

- **Regulations server: live, with real users.** Romanian-speaking builders in the UK use it through Claude to check
  the UK rules. It runs on AWS London. Answers come in Romanian; official terms and quotes stay in English (ADR 0012).
- **Firm server: still a demo.** It runs on mock data only (the firm "Marcus Limited", `system/data/mock/`). No real
  firm data.
- **Next steps:** see [requirements/status.md](requirements/status.md).

Every push runs the tests. A release tag deploys to the live server and publishes a
[release](https://github.com/florinmarcus/building_regulations/releases): the record of what went live when (ADR 0028).

## For engineers

| To... | Read |
|---|---|
| See how it works: servers, agents, the regulations library, search and evals | [architecture/ARCHITECTURE.md](architecture/ARCHITECTURE.md) |
| Work on it, with or without an AI agent | [AGENTS.md](AGENTS.md) |
| See why it was built this way | [decisions/](decisions/) |
| Release, deploy, roll back | [deploy/README.md](deploy/README.md#release-adr-0028) |

## Licence

[MIT](LICENSE) for the code and docs. Quoted official texts (legislation, Approved Documents, HSE and gov.uk
guidance) are Crown copyright, used under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
