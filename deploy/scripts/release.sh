#!/usr/bin/env bash
# Make and push the next release tag (vYYYY.MM.DD-N) on origin/main. GitHub Actions then tests it, deploys it to
# the live server and publishes the GitHub release (ADR 0028). Runs on a laptop or in a Claude Code session, not on
# the server. Usage: deploy/scripts/release.sh "<what changes; schema change yes/no>" [sha, default origin/main]
set -euo pipefail
note=${1:?usage: release.sh \"<what changes; schema change yes/no>\" [sha]}
git fetch --quiet --tags origin main
sha=$(git rev-parse --verify "${2:-origin/main}^{commit}")
git merge-base --is-ancestor "$sha" origin/main || { echo "release.sh: $sha is not on origin/main" >&2; exit 1; }
if old=$(git describe --tags --exact-match --match 'v*' "$sha" 2>/dev/null); then
  echo "release.sh: $sha is already released as $old (redeploy it from Actions, Run workflow)" >&2; exit 1
fi
day=v$(date -u +%Y.%m.%d)
n=1
while git rev-parse -q --verify "refs/tags/$day-$n" >/dev/null; do n=$((n + 1)); done
tag=$day-$n
git tag -a "$tag" "$sha" -m "$note"
git push origin "refs/tags/$tag"
echo "$tag -> ${sha:0:12}: https://github.com/florinmarcus/building_regulations/actions"
