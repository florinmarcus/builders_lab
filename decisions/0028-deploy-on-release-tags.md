# 0028: Deploy only on release tags, not on every push to main

Date: 7 Dec 2026. Status: accepted (Florin, 7 Dec 2026: "I want a tag. I don't want to deploy it every single
time"; GitHub tags, his go-ahead the same day).
Changes: 0009 (the pipeline). Closes parking lot S32.

## Context

Every push to `main` ran the tests and deployed to the live server. A docs fix restarted the server. There was no
named version to point at, and no list of what went live when. The repo rename on 7 Dec 2026 broke the deploy login
anyway, so the trust rule had to change.

## Decision

```mermaid
flowchart TD
    push(["push to any branch"]) --> t["Tests"]
    tag(["tag vYYYY.MM.DD-N on main<br/>Releases page or release.sh"]) --> t2["Tests"]
    t2 --> c{"tag name ok<br/>and on main?"}
    c -->|"yes"| d["Deploy: OIDC role,<br/>upgrade.sh on the server"]
    c -->|"no"| x(["stop"])
    d -->|"healthy"| r["GitHub release<br/>note + commits since the last tag"]
    d -->|"failed"| f(["release marked '(not deployed)';<br/>server keeps the old version"])
    old(["Run workflow on an older tag"]) --> d
```

- Tags are `vYYYY.MM.DD-N`, the same scheme as planning-harvest (its ADR 0072). Made on the GitHub Releases page
  (works from a phone; Claude Code cloud sessions cannot push tags), or with `deploy/scripts/release.sh "<note>"`
  from a laptop. The note becomes the release text; the pipeline adds the commits and marks a failed deploy.
- `.github/workflows/ci-deploy.yml` ("Test and release"): tests on every push and pull request; the deploy job runs
  only on a `v*` tag that is on `main`; then a release job publishes the GitHub release.
- The AWS deploy role trusts only `repo:<GitHubRepo>:ref:refs/tags/v*` (and the numeric-id form). A branch push
  cannot get AWS credentials, whatever the workflow says.
- Redeploy or roll back: Actions, "Test and release", Run workflow, choose the tag. No new release is published.
  `upgrade.sh` still rolls back by itself when the new version is unhealthy.
- A GitHub ruleset keeps `v*` tags from being moved or deleted (only the repo admin can bypass; S177).

## Options considered

- **Tags made on the server with a GitHub token, as planning-harvest does (its ADR 0097):** works without GitHub
  Actions, but needs a write token on the server and more script. Here Actions already deploys through OIDC with no
  stored key.
- **A manual "Run workflow" button on main only:** no named versions and no release list.
- **Keep deploying every push to main:** the problem we are fixing.

## Consequences

- Merging to `main` is safe: nothing goes live until someone tags it. The live version can lag `main`; the latest
  GitHub release says which version runs.
- The trust rule is a stack change (DeployRole only, no server change). A new stack gets it from the template.
- Anyone with write access can push a `v*` tag and deploy; today that is Florin alone.
