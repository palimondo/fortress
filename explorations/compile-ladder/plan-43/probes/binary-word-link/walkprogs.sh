#!/bin/bash
# Runs each probe program under walk, from the root of a tree that holds the probe's patch:
# copy the probe's programs/ into the tree's tmp/progs first. Writes tmp/walk-<name>.txt for each.
for f in tmp/progs/*.fss; do
  n=$(basename $f .fss)
  echo "===== walk $n"
  ( cd tmp/progs && ../../bin/fortress $n.fss > ../walk-$n.txt 2>&1; echo "exit=$?" >> ../walk-$n.txt )
  grep -v '^\s*at \|Picked up' tmp/walk-$n.txt | head -8
done
