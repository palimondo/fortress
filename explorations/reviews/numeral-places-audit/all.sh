#!/bin/bash
# all.sh: every probe of names.txt on each path, one JVM at a time (about 25 minutes); then collect.py prints the cells.
here=$(cd "$(dirname "$0")" && pwd)
for m in walk chkc comp; do
  for n in $(cat "$here/names.txt"); do "$here/one.sh" $m $n; done
done
