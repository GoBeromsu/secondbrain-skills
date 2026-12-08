#!/bin/sh
set -eu
V=${1:?usage: scripts/release.sh <version>}; export V
cd "$(git rev-parse --show-toplevel)"
[ "$(git branch --show-current)" = main ] || { echo "release from main only" >&2; exit 1; }
git diff --quiet HEAD || { echo "working tree not clean" >&2; exit 1; }
git fetch -q origin && [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] || { echo "main is not at origin/main" >&2; exit 1; }
# Security gate before any file changes: Hermes must pass the plugin and its scan must say safe.
command -v hermes >/dev/null || { echo "hermes not found: the release security scan needs Hermes" >&2; exit 1; }
hermes plugins validate plugin --json | python3 -c '
import json, sys
r = json.load(sys.stdin)
scan = next((c for c in r.get("checks", []) if c.get("name") == "security scan"), {})
if r.get("ok") is not True or scan.get("ok") is not True or scan.get("detail") != "safe":
    sys.exit("hermes plugins validate failed: ok=%s, security scan=%s" % (r.get("ok"), scan or "missing"))
'
perl -pi -e 's/^(  "version": )".*"/$1"$ENV{V}"/; s/^(      "version": )".*"/$1"$ENV{V}"/' plugin/.claude-plugin/plugin.json .claude-plugin/marketplace.json plugin/.codex-plugin/plugin.json plugin/plugin.json
python3 - <<'PY'
import json
import os
from pathlib import Path

for path in ("plugin/.claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "plugin/.codex-plugin/plugin.json", "plugin/plugin.json"):
    manifest = json.loads(Path(path).read_text())
    versions = [manifest["version"]]
    if path == ".claude-plugin/marketplace.json":
        versions.extend(plugin["version"] for plugin in manifest["plugins"])
    if any(version != os.environ["V"] for version in versions):
        raise SystemExit(f"{path}: versions must all equal {os.environ['V']}")
PY
python3 scripts/validate.py
git commit -qam "release: $V"
git tag "$V"
git push --atomic origin main "$V"
gh release create "$V" --prerelease --generate-notes --title "$V"
