# Connector demo: Claude from memory vs Claude with the regulations connector

Evidence for the explainer page `deploy/site/connector/index.html` (served at `/site/connector/`).

- `run.sh <id> "<question>" [n]`: asks Claude (headless, empty folder, no web search) the question from memory, then
  with only the regulations connector. Transcripts go to `runs/<id>-A-memory-<n>.jsonl` and `<id>-B-connector-<n>.jsonl`.
- `show.py runs/<file>.jsonl`: prints the tool calls and the final answer.

Runs of 8 December 2026, Claude Sonnet 5.5, each question twice each way:

| id | Question in short | What it showed |
|---|---|---|
| `fitout-fire-rating` | Doors to the stair, six-storey office fit-out | Memory priced FD60S (Table C1 item 2(c)); the rule for offices is 2(b), E 30 Sa / FD 30 S |
| `shower-cable` | 9.5 kW shower cable and breaker | Memory gave different ratings on each run; connector: BS 7671 not held, no figures |
| `pay-when-paid-email` | Reply to a pay-when-paid email | Both right on the law; connector linked every section and named its gaps |
| `garage-door` | Door from integral garage | Memory: FD30 then FD30S, self-closer "not strictly required"; AD B Diagram 5.1 and C5 require one |
| `asbestos-register`, `loft-escape`, `pay-less-notice` | Common questions | Memory right on all three |

Before quoting a memory answer as wrong, check it against the official text in the library and link that text.
