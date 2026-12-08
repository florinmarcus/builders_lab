#!/usr/bin/env bash
# Same question to Claude twice: A from memory (no connector, no web), B with the regulations connector only.
# Saves full transcripts in runs/. Needs: claude CLI logged in; AWS access to the handover keys (Parameter Store).
# The key goes into a temporary MCP config (mode 600) and is never printed or saved here.
# Usage: run.sh <case-id> "<question>" [repeat-number]
set -euo pipefail
id=${1:?case id}; q=${2:?question}; n=${3:-1}
here=$(cd "$(dirname "$0")" && pwd); out="$here/runs"; mkdir -p "$out"
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT          # empty folder: no project files or CLAUDE.md
model=${MODEL:-claude-sonnet-5-5}
domain=$(aws cloudformation describe-stacks --region eu-west-2 --stack-name builders-lab-prod \
  --query "Stacks[0].Outputs[?OutputKey=='Domain'].OutputValue" --output text)
name=$(aws ssm get-parameters-by-path --region eu-west-2 --path /builders-lab/admin/handover/ \
  --query "Parameters[].Name" --output text | tr '\t' '\n' | grep "/${KEY_PREFIX:-flo}[^/]*$" | head -1)
key=$(aws ssm get-parameter --region eu-west-2 --with-decryption --name "$name" --query Parameter.Value --output text)
umask 077
printf '{"mcpServers":{"regulations":{"type":"http","url":"https://%s/mcp/regulations","headers":{"Authorization":"Bearer %s"}}}}' \
  "$domain" "$key" > "$work/mcp.json"
printf '{"mcpServers":{}}' > "$work/none.json"
off="WebSearch,WebFetch,Bash,Read,Write,Edit,Glob,Grep,Task,Agent,NotebookEdit"
cd "$work"
claude -p "$q" --model "$model" --strict-mcp-config --mcp-config none.json --disallowedTools "$off" \
  --output-format stream-json --verbose > "$out/$id-A-memory-$n.jsonl"
claude -p "$q" --model "$model" --strict-mcp-config --mcp-config mcp.json --disallowedTools "$off" \
  --allowedTools "mcp__regulations__search_regulations,mcp__regulations__lookup_terms,mcp__regulations__about_regulations_library" \
  --output-format stream-json --verbose > "$out/$id-B-connector-$n.jsonl"
# the server address stays out of the repo (deploy/README.md, "Current production")
sed -i "s/$domain/<server>/g" "$out/$id-"*"-$n.jsonl"
echo "saved $out/$id-*-$n.jsonl ($model)"
