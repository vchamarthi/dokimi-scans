#!/usr/bin/env bash
# Rerun the free vendor skill scan exactly as it was run.
# Usage: ./vendor-scan.sh [owner/repo ...]     (no argument = all 14 repositories)
# Needs: git, python3 (3.11 or newer). No AI model, no account, no secret.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=${WORK:-$PWD/dokimi-rerun}
dokimi_sha=$(python3 -c "import json;print(json.load(open('$here/pins.json'))['dokimi']['vendor_skill_scans'])")
mkdir -p "$work/repos" "$work/results"

# 1. Install Dokimi at the exact commit used for the scan, with its locked dependencies.
if [ ! -x "$work/venv/bin/dokimi" ]; then
  python3 -m venv "$work/venv"
  "$work/venv/bin/pip" install -q --no-deps --require-hashes \
    -r "https://raw.githubusercontent.com/intel/dokimi/$dokimi_sha/dokimi/requirements.lock.txt"
  "$work/venv/bin/pip" install -q --no-deps \
    "dokimi @ git+https://github.com/intel/dokimi@$dokimi_sha#subdirectory=dokimi"
fi
dokimi="$work/venv/bin/dokimi"

# 2. For each repository: fetch the pinned commit, then run the six free checks.
python3 -c "import json;[print(p['repository'],p['sha']) for p in json.load(open('$here/pins.json'))['vendor_skill_scans']]" |
while read -r repo sha; do
  if [ $# -gt 0 ] && [[ " $* " != *" $repo "* ]]; then continue; fi
  name=${repo/\//__}; dir="$work/repos/$name"; out="$work/results/$name"
  echo "== $repo @ ${sha:0:9}"
  if [ ! -d "$dir/.git" ]; then
    git init -q "$dir"
    git -C "$dir" fetch -q --depth 1 "https://github.com/$repo" "$sha"
    git -C "$dir" checkout -q FETCH_HEAD
  fi
  mkdir -p "$out"
  "$dokimi" repo scan "$dir" --json                              > "$out/scan.json"    || true
  "$dokimi" repo inspect "$dir" --json                           > "$out/inspect.json" || true
  "$dokimi" repo budget "$dir" --json                            > "$out/budget.json"  || true
  "$dokimi" catalog formats --root "$dir" --json                 > "$out/formats.json" || true
  "$dokimi" catalog check --root "$dir" --kind skills --strict --json > "$out/check.json" || true
  "$dokimi" catalog eval "$dir" --tier static --out-dir "$out/evaluation" --json > "$out/eval.json" || true
done
echo "Done. Compare $work/results/<repo>/ with studies/01-vendor-skill-scans/proof/<repo>/"
