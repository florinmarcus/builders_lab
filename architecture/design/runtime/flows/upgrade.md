# Flow: upgrade the server

A release tag reaching the live server, with automatic rollback. Up: [runtime design](../design.md).
Decisions: ADR 0009, ADR 0028 (tags). Commands and keys: `deploy/README.md`.

```mermaid
flowchart TD
    tag(["tag vYYYY.MM.DD-N on main<br/>Releases page or release.sh"]) --> ci["1. CI<br/>.github/workflows/ci-deploy.yml<br/>tests, version lock, tag on main"]
    ci --> run["2. Run Command<br/>OIDC role, trusts v* tags only"]
    run --> up["3. upgrade.sh<br/>settings from Parameter Store"]
    up --> b["4. build image<br/>tag = commit,<br/>hashed lock file"]
    b --> bk["5. backup.sh"]
    bk --> m["6. migrate<br/>one-off container, DB owner"]
    m --> r["7. restart, health check"]
    r -->|"healthy"| done(["version recorded;<br/>GitHub release published"])
    r -->|"not healthy"| rb(["rollback.sh: previous image,<br/>restore DB if migrated;<br/>release marked '(not deployed)'"])
```

- All scripts are in `deploy/scripts/`. The app user cannot change the schema, and the app container never gets
  the owner password: only the one-off `migrate` service has it (ADR 0025).
- Each upgrade also refreshes the app's Bedrock-only AWS keys (`app-aws-creds.sh`, then every 15 minutes by cron).
- Settings are read from Parameter Store on every upgrade, so new flags such as `rag_enabled` take effect.
- A push to a branch, `main` included, only runs the tests. To redeploy or roll back to a release: Actions, "Test and
  release", Run workflow, choose the tag.
