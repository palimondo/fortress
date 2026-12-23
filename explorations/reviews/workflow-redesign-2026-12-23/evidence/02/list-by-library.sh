#!/bin/bash
# list-by-library.sh > list-by-library.tsv: step 7's list at each commit that changed it: how many programs run in
# the lane of the one library and how many in the prelude's. Run from the tree's root.
F=explorations/compile-ladder/gate/suite-compiled.tsv
printf '#commit\tdate (UTC)\tone\tprelude\tsubject\n'
git log --reverse --format=%h -- $F | while read -r h ; do
    git show "$h:$F" | awk -F'\t' '!/^#/ { n[$2]++ } END { printf "%d\t%d", n["one"], n["prelude"] }' > /tmp/lbl.$$
    printf '%s\t%s\t%s\t%s\n' "$h" "$(TZ=UTC git log -1 --date=format-local:'%Y-%m-%d %H:%M' --format=%ad "$h")" "$(cat /tmp/lbl.$$)" "$(git log -1 --format=%s "$h" | cut -c1-80)"
done
rm -f /tmp/lbl.$$
