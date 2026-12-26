#!/bin/sh
# Builds dist/dopbase-openai-<version>.zip for platform.openai.com/plugins.
# The version comes from the Claude manifest, so both directories match.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
plugin="$root/plugins/dopbase"
version=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$plugin/.claude-plugin/plugin.json")
out="$root/dist/dopbase-openai-$version.zip"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT

mkdir -p "$stage/assets" "$root/dist"
cp -R "$plugin/skills" "$stage/skills"
cp "$plugin/LICENSE" "$plugin/README.md" "$stage/"
cp "$plugin/.claude-plugin/icon.png" "$stage/assets/icon.png"
python3 -I -c '
import json, sys
source, target, version = sys.argv[1:]
manifest = json.load(open(source))
manifest["version"] = version
with open(target, "w") as f:
    json.dump(manifest, f, indent=2)
' "$root/openai/plugin.json" "$stage/plugin.json" "$version"

rm -f "$out"
(cd "$stage" && zip -qrX "$out" . -x '*.DS_Store')
echo "$out"
