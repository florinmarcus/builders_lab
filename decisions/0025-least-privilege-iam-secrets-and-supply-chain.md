# 0025: Least privilege for AWS roles, server secrets and the build chain

Date: 1 Dec 2026. Status: accepted (Florin approved the fixes from the 30 Nov 2026 security review; he decides the
merge and runs the AWS steps). Builds on 0007 (server security) and 0009 (EC2 and CloudFormation).

## Context

A security review of this public repo found ways to get more access than intended:

- **M1.** The deploy user could create a role with any policy (for example AdministratorAccess) and pass it on.
  It could also run commands on every server in the account.
- **M2.** The app container could reach the server role through instance metadata (hop limit 2). That role could
  read and write everything under `/builders-lab/prod/`, including customer API keys under `handover/`.
- **M3.** The app's environment held the database owner password, so the "app user cannot drop tables" rule
  (0007) did not hold.
- **M4.** GitHub Actions were pinned by tag; the image installed Python packages by `>=` ranges on the server.
- **L1.** A GitHub token went into the clone URL, with `set -x` on.

## Decision

```mermaid
flowchart TB
    subgraph aws["AWS account"]
        b["permissions boundary<br/>builders-lab-prod-boundary<br/>(admin changes only)"]
        dep["deploy user<br/>(managed policy)"] -->|"may create or change roles<br/>only with the boundary"| roles
        subgraph roles["roles in the stack"]
            sr["ServerRole<br/>exact parameters, no handover"]
            ar["AppBedrockRole<br/>Bedrock only"]
            gr["DeployRole<br/>Run Command on our server"]
            dr["SnapshotRole"]
        end
        b -. caps .-> roles
    end
    subgraph ec2["server"]
        host["host scripts"] -->|"metadata, hop limit 1 (phase 2)"| sr
        host -->|"assume, every 15 min"| ar
        host -->|"creds file, read-only"| app["app container<br/>app DB user only"]
        mig["migrate (one-off)<br/>DB owner"]
    end
```

1. **Permissions boundary.** A managed policy in the template (`PermissionsBoundary`) caps every role. The deploy
   user may create a role, add a policy to it or set its boundary only if the role carries this boundary. It may
   attach only the two AWS policies the stack uses, pass roles only to EC2 and snapshots, and never edit or delete
   a policy version or a boundary. The boundary keeps `DeletionPolicy: Retain`. Changing the boundary is an admin job.
2. **The deploy user** has a managed policy now (it no longer fits the 2,048-byte inline limit). EC2 actions are the
   list the stack needs, not `ec2:*`. Run Command and Session Manager work only on servers tagged `Project=builders-lab`.
3. **Server role:** read only the parameters the scripts read (an exact list), create the random secrets once
   (overwrite denied), and an explicit deny on `/builders-lab/admin/*` and `handover/*`. Customer keys move to
   `/builders-lab/admin/handover/`.
4. **Containers never reach the server role.** Metadata hop limit is 1. The app's only AWS rights come from
   `AppBedrockRole`: the host assumes it every 15 minutes (`deploy/scripts/app-aws-creds.sh`) and the app reads
   the keys from a read-only file through `credential_process`.
5. **Migrations** run in a one-off `migrate` service (profile `tools`), the only place with the owner password.
6. **Build chain:** Actions pinned to full commit SHAs, Dependabot for Actions and pip, the image installs from a
   hashed lock file (`requirements.txt`), wheels only. The lock skips releases newer than two weeks.
7. **No GitHub token:** the repo is public, so the server clones without one.
8. **In two phases.** planning-harvest (0024) runs on this server and its containers use the server role through
   metadata (S3 originals, Parameter Store, Bedrock). So points 3 and 4 wait: phase 1 keeps hop limit 2 and the
   server role's broad rights (with a deny on customer keys and no boundary on that role); phase 2, the last commit
   on the branch, applies them once planning-harvest has its own keys file (parking lot S168).
9. **Smaller fixes:** an empty `API_KEY_PEPPER` stops the server at startup; the today card only accepts messages
   from the window that embeds it; production ids, addresses and parameter names are out of the public docs.

## Options considered

- **Keep hop limit 2 and narrow the server role only.** Simpler, but the app could still read the owner password
  from Parameter Store, which undoes point 5.
- **Static IAM keys for the app.** Long-lived keys on disk; the assumed role gives one-hour keys.
- **Boundary created by an admin outside the template.** Safest against the deploy user, but the review asked for
  it in the template. The deploy user can create only the one named boundary, only through CloudFormation, and can
  never change it, so the first stack update with this template is run by an admin (deploy/README.md).
- **Lock with pip-compile.** Same result; uv was already in use and is faster.

## Consequences

- The first stack update after this change must run with admin rights, then the new deploy policy replaces the old
  inline one. Changing the `UserData` stops and starts the server once (a few minutes down; no replacement).
- Until phase 2, any container on the server can still reach the server role, so the owner password in Parameter
  Store is not fully out of the app's reach (point 5 holds for its environment only).
- A new parameter the server needs must be added to the server role's list and the boundary allows only
  `/builders-lab/<env>/*`.
- Dependency updates arrive as Dependabot pull requests; merging one deploys.
- Shortcuts left: S167 to S172 in `requirements/parking-lot.md`.
