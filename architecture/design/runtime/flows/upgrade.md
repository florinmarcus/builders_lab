# Flow: upgrade the server

A push to `main` reaching the live server, with automatic rollback. Up: [runtime design](../design.md).
Decision: ADR 0009. Commands and keys: `deploy/README.md`.

```mermaid
flowchart LR
    push(["push to main"]) --> ci["1. CI<br/>.github/workflows/ci-deploy.yml<br/>tests, version lock"]
    ci --> run["2. Run Command<br/>OIDC role"]
    run --> up["3. upgrade.sh<br/>settings from Parameter Store"]
    up --> b["4. build image<br/>tag = commit,<br/>hashed lock file"]
    b --> bk["5. backup.sh"]
    bk --> m["6. migrate<br/>one-off container, DB owner"]
    m --> r["7. restart, health check"]
    r -->|"healthy"| done(["version recorded"])
    r -->|"not healthy"| rb(["rollback.sh: previous image,<br/>restore DB if migrated"])
```

- All scripts are in `deploy/scripts/`. The app user cannot change the schema, and the app container never gets
  the owner password: only the one-off `migrate` service has it (ADR 0025).
- Each upgrade also refreshes the app's Bedrock-only AWS keys (`app-aws-creds.sh`, then every 15 minutes by cron).
- Settings are read from Parameter Store on every upgrade, so new flags such as `rag_enabled` take effect.
