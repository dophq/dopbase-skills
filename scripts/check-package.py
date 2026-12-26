"""Checks the plugin folder and the built OpenAI ZIP against directory rules.

Usage: python3 scripts/check-package.py <zip>

`claude plugin validate` doesn't cover the file rules the Claude directory
applies to publishers without Verified status, so they are checked here:
https://claude.com/docs/plugins/pre-submission-checklist
The ZIP limits come from https://developers.openai.com/plugins/deploy/submission
"""
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "dopbase"
TEXT = {".md", ".txt", ".json", ".yaml", ".yml"}
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
REFUSED_NAMES = {"package.json", "CLAUDE.md", "AGENTS.md"}
MAX_TEXT_BYTES = 500 * 1024
FETCH_AND_RUN = re.compile(r"\b(curl|wget|irm|iwr)\b[^\n]*\|\s*(sh|bash|zsh|iex)\b")
CREDENTIAL_VAR = re.compile(r"\$\{?\w*(PASS|SECRET|TOKEN|KEY|CREDENTIAL|DATABASE_URL)\w*", re.I)
REMOTE_URL = re.compile(r"https?://(?!localhost|127\.0\.0\.1)")

problems = []


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", data[16:24])


def check_icon(label, data, smallest, largest):
    size = png_size(data)
    if size is None:
        problems.append(f"{label}: not a PNG")
    elif size[0] != size[1] or not smallest <= size[0] <= largest:
        problems.append(f"{label}: {size[0]}x{size[1]}, needs a square of {smallest} to {largest} px")


def check_plugin_folder():
    text_bytes = 0
    for path in sorted(PLUGIN.rglob("*")):
        name = path.relative_to(PLUGIN).as_posix()
        if path.is_symlink():
            problems.append(f"{name}: symlinks aren't accepted")
            continue
        if path.is_dir() or path.name == ".DS_Store":
            continue
        if path.suffix in IMAGES:
            continue
        if path.name in REFUSED_NAMES or (path.suffix not in TEXT and path.name != "LICENSE"):
            problems.append(f"{name}: this file can't be in the plugin folder")
            continue
        text = path.read_text(encoding="utf-8")
        text_bytes += len(text.encode())
        if text.startswith("#!"):
            problems.append(f"{name}: scripts can't be in the plugin folder")
        if FETCH_AND_RUN.search(text):
            problems.append(f"{name}: shows a command that downloads and runs a script")
        if CREDENTIAL_VAR.search(text) and REMOTE_URL.search(text):
            problems.append(f"{name}: a credential variable shares a file with a remote URL")
    if text_bytes > MAX_TEXT_BYTES:
        problems.append(f"plugin folder: {text_bytes} bytes of text, the limit is {MAX_TEXT_BYTES}")
    if (PLUGIN / "LICENSE").read_bytes() != (ROOT / "LICENSE").read_bytes():
        problems.append("LICENSE: the plugin's copy differs from the one in the repo root")
    check_icon("icon.png", (PLUGIN / ".claude-plugin" / "icon.png").read_bytes(), 512, 2048)


def check_zip(path, version):
    with zipfile.ZipFile(path) as archive:
        files = {n: archive.read(n) for n in archive.namelist() if not n.endswith("/")}
    manifest = json.loads(files["plugin.json"])
    if manifest["version"] != version:
        problems.append(f"ZIP: version {manifest['version']}, the plugin is {version}")
    if len(manifest.get("keywords", [])) > 25:
        problems.append("ZIP: more than 25 keywords")

    listing = manifest["extensions"]["com.openai"]["interface"]
    limits = {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}
    for field, limit in limits.items():
        if not 0 < len(listing[field]) <= limit:
            problems.append(f"ZIP: {field} has {len(listing[field])} characters, the limit is {limit}")
    prompts = listing["defaultPrompt"]
    if len(prompts) > 3 or any(len(p) > 128 for p in prompts):
        problems.append("ZIP: at most 3 default prompts of 128 characters each")
    for field in ("logo", "composerIcon"):
        icon = files.get(listing[field].removeprefix("./"))
        if icon is None:
            problems.append(f"ZIP: {field} points to a missing file")
        else:
            check_icon(f"ZIP {field}", icon, 48, 4096)

    skills = {p.relative_to(PLUGIN).as_posix(): p.read_bytes() for p in (PLUGIN / "skills").rglob("*") if p.is_file() and p.name != ".DS_Store"}
    if {n: d for n, d in files.items() if n.startswith("skills/")} != skills:
        problems.append("ZIP: skills/ differs from the plugin's")
    for name in skills:
        if name.endswith("/SKILL.md"):
            description = re.search(r"^description: (.+)$", skills[name].decode(), re.M)
            if not description or len(description.group(1)) > 1024:
                problems.append(f"{name}: needs a description of at most 1024 characters")


version = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())["version"]
if not re.search(rf"^## {re.escape(version)}( |$)", (ROOT / "CHANGELOG.md").read_text(), re.M):
    problems.append(f"CHANGELOG.md: no '## {version}' section")
check_plugin_folder()
check_zip(sys.argv[1], version)

for problem in problems:
    print(f"::error::{problem}")
if problems:
    sys.exit(1)
print(f"dopbase {version}: plugin folder and ZIP pass")
