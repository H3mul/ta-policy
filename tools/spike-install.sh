#!/usr/bin/env bash
# Spike (ta-v1-scope-reset onboarding): outcome decides whether the broker can install the Pusher itself. Delete or promote after.
# Spike: can a GitHub App add a repo to its OWN installation with an installation access token?
# usage: PEM=/path/to/pusher.pem ./spike-install.sh
# Prints statuses and repo names only. Never prints the JWT or the installation token.
set -euo pipefail
OUT=$(mktemp); trap 'rm -f "$OUT"' EXIT

CID="${CID:-Iv23limRCQY2lISA4WbN}"      # Pusher client id (the broker signs with it as `iss`)
INST="${INST:-185616548}"                # Pusher installation id
REPO="${REPO:-H3mul/containers}"
PEM="${PEM:?set PEM=/path/to/pusher.pem}"
[ -r "$PEM" ] || { echo "cannot read $PEM" >&2; exit 2; }

b64() { openssl base64 -e -A | tr '+/' '-_' | tr -d '='; }
NOW=$(date +%s)
H=$(printf '{"alg":"RS256","typ":"JWT"}' | b64)
P=$(printf '{"iat":%d,"exp":%d,"iss":"%s"}' $((NOW-60)) $((NOW+540)) "$CID" | b64)
S=$(printf '%s.%s' "$H" "$P" | openssl dgst -sha256 -sign "$PEM" | b64)
JWT="$H.$P.$S"

api() { # method path [token]  -> prints "HTTP <code>" then the message/field of interest
  curl -s -o "$OUT" -w 'HTTP %{http_code}\n' -X "$1" \
    -H "Accept: application/vnd.github+json" -H "X-GitHub-Api-Version: 2022-11-28" \
    -H "Authorization: Bearer $3" "https://api.github.com$2"
}

echo "== 1. mint installation token (JWT)"
code=$(api POST "/app/installations/$INST/access_tokens" "$JWT")
echo "$code"
TOK=$(jq -r '.token // empty' "$OUT")
[ -n "$TOK" ] || { jq -r '.message' "$OUT"; echo "no token: JWT/PEM/client id/installation id wrong"; rm -f "$OUT"; exit 1; }

echo "== 2. repos the installation covers now"
api GET "/installation/repositories?per_page=100" "$TOK"
jq -r '.repositories[]?.full_name' "$OUT" | sed 's/^/   /'

RID=$(gh api "repos/$REPO" --jq .id)
echo "== 3. PUT /user/installations/$INST/repositories/$RID  (installation token)"
api PUT "/user/installations/$INST/repositories/$RID" "$TOK"
jq -r '.message // empty' "$OUT"

echo "== 4. repos the installation covers after"
TOK2=$(curl -s -X POST -H "Authorization: Bearer $JWT" -H "Accept: application/vnd.github+json" \
  "https://api.github.com/app/installations/$INST/access_tokens" | jq -r .token)
api GET "/installation/repositories?per_page=100" "$TOK2"
jq -r '.repositories[]?.full_name' "$OUT" | sed 's/^/   /'

