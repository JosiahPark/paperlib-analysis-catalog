#!/usr/bin/env bash
# Rebuild the catalog, the list of results and the data against a checkout of
# google-deepmind/formal-papers (for example a newer commit than the one indexed here).
#
# Usage: scripts/update.sh /path/to/formal-papers
#
# Needs git and python3 (standard library only; written and run with Python 3.13). Reads the checkout as text;
# nothing is compiled. Replaces results/, data/, docs/data/, docs/index.html, RESULTS.md,
# MEGATHEOREMS.md and the results table inside README.md. The rest of README.md, INSTRUCTIONS.md
# and NOTICE are left alone.
set -euo pipefail

UP="${1:?usage: scripts/update.sh /path/to/formal-papers}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$UP/PaperLib/Analysis" ] || [ ! -d "$UP/annotations/PaperLib/Analysis" ]; then
  echo "error: $UP does not look like a formal-papers checkout (PaperLib/Analysis or annotations/PaperLib/Analysis is missing)" >&2
  exit 1
fi

SHA="$(git -C "$UP" rev-parse HEAD)"
DATE="$(git -C "$UP" log -1 --format=%cs)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

echo "Indexing formal-papers at $SHA ($DATE)"
python3 "$HERE/scripts/extract.py" "$UP" "$WORK/modules.jsonl"
python3 "$HERE/scripts/build.py" "$WORK/modules.jsonl" "$WORK/out" "$SHA" "$DATE"
python3 "$HERE/scripts/assemble.py" "$HERE/scripts/index.template.html" "$WORK/out/site/meta.json" "$WORK/out/site/index.html"

rm -rf "$HERE/results" "$HERE/data" "$HERE/docs/data"
mkdir -p "$HERE/docs"
cp -r "$WORK/out/repo/results" "$WORK/out/repo/data" "$HERE/"
cp "$WORK/out/repo/RESULTS.md" "$WORK/out/repo/MEGATHEOREMS.md" "$HERE/"
cp -r "$WORK/out/site/data" "$HERE/docs/data"
cp "$WORK/out/site/index.html" "$HERE/docs/index.html"
touch "$HERE/docs/.nojekyll"

# Replace the results table in README.md (the text between the two results-table markers).
python3 - "$HERE/README.md" "$WORK/out/repo/README.table.md" <<'PY'
import re, sys
readme, table = sys.argv[1], sys.argv[2]
text = open(readme, encoding="utf-8").read()
start, end = "<!-- results-table:start -->", "<!-- results-table:end -->"
if start not in text or end not in text:
    sys.exit("error: README.md has lost its results-table markers; the table was not updated")
body = open(table, encoding="utf-8").read().rstrip("\n")
text = text[:text.index(start) + len(start)] + "\n" + body + "\n" + text[text.index(end):]
open(readme, "w", encoding="utf-8").write(text)
PY

echo
echo "Done. Rebuilt against $SHA ($DATE)."
echo "Outside its results table, README.md still names the previous commit and its counts, as do INSTRUCTIONS.md and NOTICE: update them by hand."
