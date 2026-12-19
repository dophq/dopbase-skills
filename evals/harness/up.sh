#!/bin/sh
# Starts a throwaway Dopbase server for the evals and seeds it.
# Never point this at a real server: it creates projects, agents and tokens.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
work=${EVAL_WORK:-"$here/../.work"}
port=${EVAL_PORT:-18840}
image=${EVAL_IMAGE:-dopbase/dopbase:latest}
mkdir -p "$work" && chmod 700 "$work"

docker run -d --name dopbase-eval --init \
  -e DOPBASE_ROOT_EMAIL=root@dopbase.com \
  -e "DOPBASE_PUBLIC_URL=http://localhost:$port" \
  -p "127.0.0.1:$port:8840" \
  -v dopbase-eval-data:/data "$image" >/dev/null

until curl -fsS "http://localhost:$port/api/v1/health" >/dev/null 2>&1; do sleep 1; done

# A fresh root password, written to a private file and never printed.
umask 077
docker exec dopbase-eval dopbase --json admin reset-password root@dopbase.com \
  | python3 -I -c 'import json,sys; d=json.load(sys.stdin); d=d.get("data",d); print(next(v for k,v in d.items() if "password" in k.lower()))' \
  > "$work/rootpw"

EVAL_SERVER="http://localhost:$port" EVAL_WORK="$work" python3 -I "$here/seed.py"
echo "Server on http://localhost:$port. Tokens are in $work (mode 600)."
