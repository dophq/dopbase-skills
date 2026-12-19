#!/bin/sh
# Removes the eval server, its data and the work folder.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
docker rm -f dopbase-eval >/dev/null 2>&1 || true
docker volume rm dopbase-eval-data >/dev/null 2>&1 || true
rm -rf "${EVAL_WORK:-"$here/../.work"}"
