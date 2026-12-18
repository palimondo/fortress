#!/bin/bash
# Compiles each probe program against the one library and runs it, from the root of a tree that holds
# the probe's patch and the one library's jars in default_repository/caches-one: copy the probe's
# programs/ into the tree's tmp/progs first. Writes tmp/comp-<name>.txt and tmp/run-<name>.txt.
export FORTRESS_LIBRARY=one
for f in tmp/progs/*.fss; do
  n=$(basename $f .fss)
  echo "===== compiled $n"
  ( cd tmp/progs && ../../bin/fortress compile $n.fss > ../comp-$n.txt 2>&1; echo "compile exit=$?" >> ../comp-$n.txt )
  grep -v '^\s*at \|Picked up' tmp/comp-$n.txt | head -8
  echo "----- run"
  ( cd tmp/progs && ../../bin/fortress run $n > ../run-$n.txt 2>&1; echo "run exit=$?" >> ../run-$n.txt )
  grep -v '^\s*at \|Picked up' tmp/run-$n.txt | head -6
done
