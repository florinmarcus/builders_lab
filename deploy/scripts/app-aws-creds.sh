#!/usr/bin/env bash
# Give the app container short-lived AWS keys that can only call Bedrock (regulations search, ADR 0013/0025).
# The server's metadata hop limit is 1, so containers cannot use the server role. This script, on the host,
# assumes the stack's AppBedrockRole (Parameter Store: $SSM_PREFIX/app_bedrock_role_arn) and writes the keys
# to $BASE/aws-app/creds.json. The app reads them through credential_process in $BASE/aws-app/config, and
# boto3 re-reads the file before the keys expire. Cron runs this every 15 minutes (keys last 60 minutes).
# Until the stack has the role, it writes an empty config, so boto3 falls back to its other sources.
source "$(dirname "$0")/common.sh"
export AWS_DEFAULT_REGION=${AWS_DEFAULT_REGION:-eu-west-2}

dir="$BASE/aws-app"
mkdir -p "$dir"
chown 10001 "$dir" 2>/dev/null || true   # the app user (uid 10001) must read it
chmod 700 "$dir"

write() {  # write FILE CONTENT: atomic, readable only by the app user
  local file=$1 tmp
  tmp=$(mktemp "$dir/.tmp.XXXXXX")
  printf '%s\n' "$2" > "$tmp"
  chown 10001 "$tmp" 2>/dev/null || true
  chmod 400 "$tmp"
  mv -f "$tmp" "$file"
}

role=$(aws ssm get-parameter --name "$SSM_PREFIX/app_bedrock_role_arn" --query Parameter.Value --output text 2>/dev/null || true)
if [ -z "$role" ] || [ "$role" = "None" ]; then
  log "no $SSM_PREFIX/app_bedrock_role_arn yet (stack not updated): app uses its default AWS credentials"
  write "$dir/config" "[default]"
  exit 0
fi

# credential_process format: Version, AccessKeyId, SecretAccessKey, SessionToken, Expiration
creds=$(aws sts assume-role --role-arn "$role" --role-session-name builders-app --duration-seconds 3600 \
  --query '{Version: `1`, AccessKeyId: Credentials.AccessKeyId, SecretAccessKey: Credentials.SecretAccessKey, SessionToken: Credentials.SessionToken, Expiration: Credentials.Expiration}' \
  --output json) || die "could not assume $role"
write "$dir/creds.json" "$creds"
write "$dir/config" "[default]
credential_process = cat /run/aws-app/creds.json"
log "app AWS keys refreshed"
