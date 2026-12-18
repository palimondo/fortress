#!/bin/bash
# runall.sh <dir> <label>: each SizeWords*.fss under walk, then compile and run
cd "$1"
for f in SizeWords*.fss; do
  p=${f%.fss}
  echo "===== $p walk"
  timeout 300 $FORTRESS_HOME/bin/fortress $f 2>&1 | grep -v '^\s*at ' | head -12; echo "exit=${PIPESTATUS[0]}"
  echo "===== $p compile"
  timeout 300 $FORTRESS_HOME/bin/fortress compile $f 2>&1 | grep -v '^\s*at ' | head -12; c=${PIPESTATUS[0]}; echo "exit=$c"
  if [ $c = 0 ]; then echo "===== $p run"; timeout 300 $FORTRESS_HOME/bin/fortress run $p 2>&1 | grep -v '^\s*at ' | head -12; echo "exit=${PIPESTATUS[0]}"; fi
done
