#!/bin/sh
# Prints the path of a copy of the plugin with evals/ inside it.
# `claude plugin eval` only reads cases from inside the plugin folder, and
# plugins/dopbase can't hold them: the Claude directory refuses the fixtures.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
stage="$here/../.work/plugin"
rm -rf "$stage"
mkdir -p "$stage/evals"
cp -R "$here/../../plugins/dopbase/." "$stage/"
for entry in "$here"/../*/; do
  cp -R "${entry%/}" "$stage/evals/"
done
(cd "$stage" && pwd)
