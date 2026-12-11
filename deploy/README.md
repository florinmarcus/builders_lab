# Deploy: server set-up, upgrades, rollback

Everything to run the MCP server on AWS, repeatably. Decision: ADR 0009. Picture: [runtime design](../architecture/design/runtime/design.md#6-deployment).

| File | What it does |
|---|---|
| `cloudformation/server.yaml` | Creates the AWS side: network, server, firewall, roles, snapshots, alerts, budget, GitHub deploy role |
| `scripts/install.sh` | First-time set-up of the server (runs by itself at first boot). Safe to run again |
| `scripts/upgrade.sh` | Move to a version: backup, build, migrate, restart, health check, automatic rollback |
| `scripts/rollback.sh` | Go back to the previous version |
| `scripts/backup.sh` | Database dump (also runs daily at 02:30 UTC; newest 14 kept) |
| `scripts/env-from-ssm.sh` | Writes the server's settings file from AWS Parameter Store; creates secrets once |
| `scripts/app-aws-creds.sh` | Gives the app container one-hour, Bedrock-only AWS keys (cron, every 15 minutes; ADR 0025) |
| `compose.yaml`, `Caddyfile`, `db-init/` | The running stack: Postgres, MCP server, Caddy (HTTPS) |
| `../publications/site/` | Not in this folder: public pages for clients (ADR 0029), mounted read-only into Caddy and served at `/site/` (e.g. `/site/connector/`). Live after a release |
| `../.github/workflows/ci-deploy.yml` | Tests every push; deploys a release tag after tests pass, then publishes the GitHub release (ADR 0028) |
| `scripts/release.sh` | Makes the next release tag `vYYYY.MM.DD-N` on `origin/main` and pushes it (laptop or Claude Code, not the server) |

## First install (once)

You need: the AWS CLI logged in to your account, region `eu-west-2` (London), with the permissions in
`iam/deployer-policy.json` (scoped to `builders-lab-*` resources in London; ADR 0025). It is a managed policy:
it is too big for the 2,048-byte inline limit. An admin attaches it once:

```
aws iam create-policy --policy-name builders-lab-deployer \
  --policy-document file://deploy/iam/deployer-policy.json
aws iam attach-user-policy --user-name <deploy user> \
  --policy-arn arn:aws:iam::<account id>:policy/builders-lab-deployer
```

The deploy user can create or change a role only if it carries the stack's permissions boundary
(`builders-lab-prod-boundary`, created by the template), and can never edit or delete that boundary. So the
**first** stack create (or the first update after 1 Dec 2026) runs with admin rights; later updates can use the
deploy user. A change to the boundary itself is always an admin job (`aws iam create-policy-version`).
To change the deploy policy later: `aws iam create-policy-version --policy-arn <arn> --set-as-default
--policy-document file://deploy/iam/deployer-policy.json` (an admin; delete the oldest version if there are 5).

For the regulations corpus (embeddings and re-rank, ADR 0013), attach a second, managed policy. It is separate
because a user's inline policies may total only 2,048 bytes:

```
aws iam create-policy --policy-name builders-lab-corpus-bedrock \
  --policy-document file://deploy/iam/corpus-bedrock-policy.json
aws iam attach-user-policy --user-name <deploy user> \
  --policy-arn arn:aws:iam::<account id>:policy/builders-lab-corpus-bedrock
```

1. The repo is public, so the server clones it with no token. If it ever becomes private, see S169 first.
2. **Create the stack** (about 5 minutes; the server then installs itself in about 5 more):
   ```
   aws cloudformation deploy --region eu-west-2 --stack-name builders-lab-prod \
     --template-file deploy/cloudformation/server.yaml --capabilities CAPABILITY_NAMED_IAM \
     --parameter-overrides AlertEmail=<your email>
   ```
   Add `CreateGitHubOidcProvider=false` if your account already has the GitHub OIDC provider.
   Add `DomainName=<your domain>` if you have one (point its DNS A record at the PublicIp output). Otherwise you get `<ip>.sslip.io`.
3. **Confirm the alert email** AWS sends you.
4. **See the outputs:**
   ```
   aws cloudformation describe-stacks --region eu-west-2 --stack-name builders-lab-prod --query "Stacks[0].Outputs"
   ```
5. **Check it is up:** `https://<Domain>/healthz` should say ok.
6. **Load the demo data and make a key** (see "Run a command on the server"):
   ```
   cd /opt/builders-lab/repo/deploy && source scripts/common.sh
   dc run --rm migrate python -m builders_api.db.seed      # as the DB owner, in the one-off migrate container
   dc exec -T app python -m builders_api.admin keys create --firm oakline --label "Florin, Claude app" --expires 2026-12-31
   ```
7. **The connector addresses** (ADR 0015, ADR 0026) hold the firm's key: `https://<Domain>/mcp/<key>` (firm data)
   and `https://<Domain>/mcp/<key>/regulations` (regulations library). No header needed. Share a link like a
   password. Claude Code and scripts can use `/mcp` with `Authorization: Bearer <key>` instead. The old
   `/mcp/<path secret>` with a header key still works until parking lot S175.
   The same paths also work on the stack output `CdnDomain` (`<id>.cloudfront.net`, ADR 0030), for networks whose
   DNS cannot reach `*.sslip.io`.
8. **Turn on release deploys:** in GitHub, Settings, Secrets and variables, Actions, Variables:
   `AWS_DEPLOY_ROLE_ARN` (output DeployRoleArn), `AWS_INSTANCE_ID` (output InstanceId), `DEPLOY_ENABLED` = `true`.

## Release (ADR 0028)

Pushes only run the tests. A release tag `vYYYY.MM.DD-N` on `main` deploys. Two ways to make one:

- **On GitHub (phone or browser):** Releases, "Draft a new release", "Choose a tag": type the new tag (e.g.
  `v2026.12.07-1`), target `main`, write what changes, Publish.
- **From a laptop:** `deploy/scripts/release.sh "What changes, for whom; schema change yes/no"` (tags `origin/main`
  with the next number of the day). Claude Code cloud sessions cannot push tags: their git proxy refuses them.

GitHub Actions ("Test and release") then tests the tag, checks it is on `main`, runs `upgrade.sh` on the server
through the OIDC role, and publishes the GitHub release with the note and the commits since the last tag. If the
deploy fails, a release made on the Releases page is marked pre-release, "(not deployed)". The
[releases page](https://github.com/florinmarcus/building_regulations/releases) is the list of what went live when.

- **Redeploy or roll back:** Actions, "Test and release", Run workflow, "Use workflow from" = the tag. Deploys it
  again; publishes nothing new. `upgrade.sh` also rolls back by itself when the new version is unhealthy.
- To add once (S177): Settings, Rules, Rulesets, New tag ruleset "Release tags": target `v*`, restrict updates and
  deletions, bypass Repository admin. Then a release tag cannot be moved or deleted.
- A deploy failed? The job log shows the last 40 lines of `upgrade.sh`. The server keeps the previous version.

**If the GitHub repo is renamed or moved:** the deploy role trusts only `repo:<GitHubRepo>:ref:refs/tags/v*` and the
numeric ids. Run a stack update with the new `GitHubRepo` (and `GitHubRepoId` if the repo was re-created; a rename
keeps it), then on the server `git -C /opt/builders-lab/repo remote set-url origin <new url>`. Until then deploys
from GitHub fail. `RepoUrl` is read only when a new server installs itself, and changing it rewrites the server's
UserData, which stops and starts the server: change it only with a rebuild or at a quiet time (S176). Done for the
7 Dec 2026 rename (`builders_lab` to `building_regulations`).

## Current production

This repo is public, so the live server's id, address and key names are not written here. They are in Florin's
private notes, and the stack can tell you:

- Stack `builders-lab-prod` (t4g.medium since 24 Nov 2026: stack parameter InstanceType). Server id and address:
  `aws cloudformation describe-stacks --region eu-west-2 --stack-name builders-lab-prod --query "Stacks[0].Outputs"`
  (outputs `InstanceId`, `Domain`).
- Customer and admin API keys live under `/builders-lab/admin/handover/` (SecureString), outside the server role's
  reach (ADR 0025). List them: `aws ssm get-parameters-by-path --region eu-west-2 --path /builders-lab/admin/handover/`
  (names only without `--with-decryption`). Never paste a key into chat or Git.

## Logs and security alerts (20 Nov 2026)

- **Logs survive deploys.** The app and Caddy log to CloudWatch (`compose.aws.yaml`, added by `scripts/common.sh` on the server): log groups `/builders-lab/prod/app` and `/builders-lab/prod/caddy`, kept 90 days. `docker logs` still works on the server. Before this, each deploy wiped the log.
- **No secrets in logs.** A key in a link is masked as `<key>` and the old path secret as `<path-secret>` (app: `builders_api/mcp_server/logredact.py`; Caddy: `Caddyfile` log filter masks the whole link segment). Key headers are dropped from Caddy logs.
- **Alarms (email via the alert topic):** 10+ rejected keys in 5 minutes; any IP block; any lockdown or security alert; 100+ wrong-path requests in 5 minutes (scanner); 5+ server errors in 5 minutes. Metric namespace `BuildersLab/Security`.
- Read logs: CloudWatch console, Logs, the log group; or `aws logs tail /builders-lab/prod/app --since 1h --region eu-west-2` (in Git Bash put `MSYS_NO_PATHCONV=1` in front).

## Stack updates: server protected (20 Nov 2026)

- The server image is pinned (`ImageId` parameter). It used to resolve "latest Amazon Linux" at every stack update, so any update after Amazon published a new image would have **replaced the server and its database**.
- A stack policy (`cloudformation/stack-policy.json`, set on the stack) denies replacing or deleting `Server` and `Ip`. An update that would do that fails and rolls back. Set it again after recreating the stack: `aws cloudformation set-stack-policy --stack-name builders-lab-prod --stack-policy-body file://deploy/cloudformation/stack-policy.json --region eu-west-2`.
- Always preview a stack update as a change set and check that nothing says Replacement: True. Take a backup first (`scripts/backup.sh <label>`).
- To upgrade the OS on purpose: back up, lift the stack policy for `Server`, set a new `ImageId`, restore data if needed.

## Security update of 1 Dec 2026 (ADR 0025): steps for Florin

The work comes in two phases, because planning-harvest's containers still use the server role through instance
metadata (S3 originals, Parameter Store, Bedrock; S168).

- **Phase 1** (deploy now): everything on the branch except its last commit. Hop limit stays 2 and the server role
  keeps its broad rights (plus a deny on customer keys). Until phase 2, any container could still read the server's
  secrets through that role, the owner password included.
- **Phase 2** (the last commit, "do not deploy until planning-harvest is moved"): hop limit 1, server role narrowed
  to an exact list and capped by the boundary, Bedrock removed from it.

### Phase 1, once, in this order, with admin credentials

1. **Merge the branch up to the commit before the last one**, not the last one.
2. **The first deploy may fail once** at the migrate step: the old `upgrade.sh` runs, and it migrates from the app
   container, which no longer has the owner password (S142). Nothing changes on the live app. Run it again by hand
   (Session Manager): `sudo /opt/builders-lab/repo/deploy/scripts/upgrade.sh <commit>`.
3. **Move the customer keys** out of the server's reach, for each parameter under `/builders-lab/prod/handover/`
   (list them: `aws ssm get-parameters-by-path --region eu-west-2 --path /builders-lab/prod/handover/ --query "Parameters[].Name"`):
   ```
   v=$(aws ssm get-parameter --region eu-west-2 --with-decryption --name /builders-lab/prod/handover/<name> --query Parameter.Value --output text)
   aws ssm put-parameter --region eu-west-2 --type SecureString --name /builders-lab/admin/handover/<name> --value "$v"
   aws ssm delete-parameter --region eu-west-2 --name /builders-lab/prod/handover/<name>
   unset v
   ```
4. **The GitHub token:** revoke it in GitHub (Settings, Developer settings, tokens), then
   `aws ssm delete-parameter --region eu-west-2 --name /builders-lab/prod/secrets/github_token` if it exists.
   Do this after step 2: `upgrade.sh` now removes the token from the server's git remote.
5. **Stack update** with admin rights. Preview first and check nothing says Replacement: True:
   ```
   aws cloudformation create-change-set --region eu-west-2 --stack-name builders-lab-prod --change-set-name sec-2026-12 \
     --template-body file://deploy/cloudformation/server.yaml --capabilities CAPABILITY_NAMED_IAM \
     --parameters ParameterKey=AlertEmail,UsePreviousValue=true <other parameters, each UsePreviousValue=true>
   aws cloudformation describe-change-set --region eu-west-2 --stack-name builders-lab-prod --change-set-name sec-2026-12
   aws cloudformation execute-change-set --region eu-west-2 --stack-name builders-lab-prod --change-set-name sec-2026-12
   ```
   It adds the boundary (on every role except the server role), `AppBedrockRole`, the `Project` tag and the
   customer-key deny. The new `UserData` (no token) **stops and starts the server once**: a few minutes down, same
   disk and address. Check the planning-harvest containers come back (`docker ps`).
6. **Give the app its keys and restart:** `sudo /opt/builders-lab/repo/deploy/scripts/upgrade.sh main`, then ask a
   regulations question (the answer should say `"backend": "corpus"`).
7. **Replace the deploy user's policy.** If the user already has the managed `builders-lab-deployer` (ours did,
   from 20 Nov), add a new version: `aws iam create-policy-version --policy-arn arn:aws:iam::<account id>:policy/builders-lab-deployer
   --policy-document file://deploy/iam/deployer-policy.json --set-as-default` (undo: set the old version back as
   default). Otherwise create and attach it (first install, above) and remove the old inline one:
   `aws iam delete-user-policy --user-name <deploy user> --policy-name builders-lab-deployer`.

Phase 1 was done on 1 Dec 2026 (S172). Step 2 failed once as expected; the change set showed no replacement.

### Phase 2, after planning-harvest uses its own keys file (S168)

1. Merge the last commit. Stack update as in phase 1 step 5, with admin rights (the server role gets the boundary).
   No stop and start this time: hop limit and role changes need no restart.
2. Check: a regulations search, and planning-harvest's search and its next nightly run.
3. From inside the app container, the metadata address must no longer answer:
   `dc exec -T app python -c "import urllib.request; urllib.request.urlopen('http://169.254.169.254/latest/api/token', timeout=2)"`
   should fail.

## Run a command on the server

No SSH. Use Session Manager:

```
aws ssm start-session --region eu-west-2 --target <InstanceId>
sudo -i
```

Or the AWS console: EC2, the instance, Connect, Session Manager.

## Regulations corpus (24 Nov 2026)

The corpus lives in its own container, `corpus-db` (pgvector, own volume `corpusdata`, no ports), next to the firm
database. Set-up runs once when the volume is created: `corpus-db-init/01-corpus.sh` makes the owner and the
read-only reader (5 connections, 5-second queries), the same as `rds/corpus-setup.sql`. Passwords are created in
Parameter Store by `env-from-ssm.sh` (`secrets/corpus_owner_password`, `corpus_reader_password`,
`corpus_super_password`). The app uses the reader; an outside URL in `secrets/corpus_reader_url` wins, so delete
that parameter to stop using Frankfurt.

Load a new index: build it where the chunks and vectors are (`python -m system.rag.load` into any Postgres with
pgvector), dump the schema, copy the file to the server, restore it as the owner:

```
pg_dump -n corpus -Fc -f corpus.dump <local corpus database>
cd /opt/builders-lab/repo/deploy && source scripts/common.sh
dc exec -T corpus-db pg_restore -U builders_corpus_owner -d builders_corpus --clean --if-exists --single-transaction < corpus.dump
```

The restore is one transaction: searches see the old index until it commits. Then set `rag_enabled` to `on` in
Parameter Store and run `upgrade.sh`.

## Upgrade

- **Normal:** a release tag on main (see "Release" above). GitHub runs the tests, then `upgrade.sh <commit>` on the
  server. A push to main alone deploys nothing.
- **By hand:** `sudo /opt/builders-lab/repo/deploy/scripts/upgrade.sh <commit, tag or branch>`

If the new version is not healthy after about a minute, `upgrade.sh` restores the database from the backup it just took (only if a migration ran), goes back to the previous version and fails loudly.

## Roll back

- **Code only:** `sudo /opt/builders-lab/repo/deploy/scripts/rollback.sh`
- **Database too:** pick a file in `/opt/builders-lab/backups/`, then:
  ```
  cd /opt/builders-lab/repo/deploy && source scripts/common.sh
  dc stop app
  dc exec -T db pg_restore -U builders_owner -d builders --clean --if-exists < /opt/builders-lab/backups/<file>.dump
  dc start app
  ```
- **Whole disk:** restore a daily EBS snapshot (kept 7 days) from the EC2 console.

## Demo mail feed

The server reads new email from its demo mail folder (`MAIL_SOURCE=eml:/data/mail`) until it has a Gmail login.

```
cd /opt/builders-lab/repo/deploy && source scripts/common.sh
dc exec -T app python -m builders_api.admin feed history        # past emails (done 20 Nov 2026)
dc exec -T app python -m builders_api.admin feed today          # demo morning: the new emails arrive
```

Then in Claude: "check my emails" (sync_inbox, then save_facts per email).
After a tool is added or changed, reconnect the connector in the Claude app so it sees the new tool list.

## Demo reset (one command)

```
sudo /opt/builders-lab/repo/deploy/scripts/demo-reset.sh              # clean start + today's emails
sudo /opt/builders-lab/repo/deploy/scripts/demo-reset.sh --no-today   # clean start only
sudo /opt/builders-lab/repo/deploy/scripts/demo-reset.sh --save-baseline
```

Restores `/opt/builders-lab/demo-baseline.dump` (past emails ingested, facts saved), keeps current API keys and the
kill switch, re-applies newer migrations, empties the mail folder and feeds the demo-day emails. A backup is taken first.

## Customer keys and the off switch

```
cd /opt/builders-lab/repo/deploy && source scripts/common.sh
dc exec -T app python -m builders_api.admin keys list
dc exec -T app python -m builders_api.admin keys extend --prefix <prefix> --expires 2027-01-31
dc exec -T app python -m builders_api.admin keys revoke --prefix <prefix>
dc exec -T app python -m builders_api.admin kill on     # stop all requests within 5 seconds
dc exec -T app python -m builders_api.admin kill off
```

## Eval key (26 Nov 2026, S161)

Answer evals call the live regulations server many times (a full run is about 500 searches). They use their own
firm, `evals` (migration 0004: no firm data, 5,000 tool calls a day), so they never use up the demo firm's 500.
Make the key once, after the deploy that carries migration 0004:

```
cd /opt/builders-lab/repo/deploy && source scripts/common.sh
dc exec -T app python -m builders_api.admin keys create --firm evals --label "Evals" --expires 2027-01-31
```

Save it in Parameter Store as `/builders-lab/admin/handover/evals_api_key` (SecureString), never in chat or Git. In
claude.ai, add a second connector with this key for the regulations address (for example "Builders Regulations
Evals"); answer helpers use only that connector. `demo-reset.sh` keeps the key: it now runs migrations before it
restores the keys.

## What was tested where (20 Nov 2026)

| Part | Tested |
|---|---|
| `compose.yaml`, `Caddyfile`, `db-init`, Dockerfile | Yes, locally in Docker: HTTPS, 401 without key, 404 on wrong path, tool call with key, app database user cannot drop tables |
| `upgrade.sh` first start, broken upgrade with rollback and database restore | Yes, locally |
| `cloudformation/server.yaml` | Yes, in AWS (third attempt; two permission fixes) |
| `install.sh`, `env-from-ssm.sh` | Yes, on the real server (one bug fixed: log lines mixed into secrets) |
| `ci-deploy.yml` | Test job yes; deploy job switched on 20 Nov 2026 (repository variables set); deploy on release tags only since 7 Dec 2026, first release `v2026.12.07-1` (ADR 0028) |
| ADR 0025 changes (1 Dec 2026) | Locally in Docker: image built from the hashed lock file; `migrate` service runs migrations and seed; the app has no owner password, is healthy, and its user cannot drop tables; boto3 in the app reads the keys file (`credential_process`, refreshable). Also `cfn-lint`, `shellcheck`, tests. Not yet tried in AWS: the boundary and deploy policy, `app-aws-creds.sh` against STS, phase 2 (hop limit 1) |

## planning-harvest behind this Caddy (ADR 0024)

`/planning/*` goes to the `planning-mcp` container of the separate planning-harvest project (its `deploy/README.md`).
After a Caddyfile change: `docker compose -p builders-lab restart caddy` (S166).
