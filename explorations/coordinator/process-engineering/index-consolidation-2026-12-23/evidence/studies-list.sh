#!/usr/bin/env bash
# Prototype for change 1 of the index study's report: the study folders that hold three notes or more which are new,
# that is, without an INDEX line or with a line that came in the last seven days. Reads git only, writes nothing.
#   studies-list.sh COMMIT      prints "COUNT FOLDER" for the tree of COMMIT, as check-index.sh would have listed it
# A line that was only reworded does not count: its path stood in INDEX before.
set -uo pipefail
c=${1:-HEAD}; idx=explorations/coordinator/INDEX.md; chk=explorations/coordinator/check-index.sh
cd "${FORTRESS_REPO:-/home/user/fortress}" || exit 2
keys() { git show "$1:$idx" | grep -oP '^- `\K[^`]+' | sort -u; }
old=$(git rev-list -1 --before="$(( $(git log -1 --format=%ct "$c") - 604800 ))" "$c" -- $idx)
ev=$(git show "$c:$chk" | grep -oP "^evidence_dirs='\K[^']+"); runs=$(git show "$c:$chk" | grep -oP "^run_roots='\K[^']+")
tree=$(git ls-tree -r --name-only "$c" -- explorations | grep '\.md$' | sort)
notes=$(printf '%s\n' "$tree" | grep -vE "(^|/)[A-Za-z0-9_.-]+-(probes|pairs)/|(^|/)($ev)/|^explorations/($runs)/|^$idx\$")
{ comm -13 <(keys "$old") <(keys "$c") | comm -12 - <(printf '%s\n' "$tree")   # lines of the last seven days
  comm -23 <(printf '%s\n' "$notes") <(keys "$c"); } | sort -u | xargs -rn1 dirname \
  | grep -vE '^explorations(/coordinator(/process-engineering)?|/reviews|/perf-probes)?$' | sort | uniq -c | awk '$1 >= 3 {print $1, $2}'
