#!/bin/bash
# compall.sh <dir>: each SizeWords*.fss compiled, then run where the compile passed
cd "$1"
for f in SizeWords*.fss; do
  p=${f%.fss}
  echo "===== $p compile"
  timeout 300 $FORTRESS_HOME/bin/fortress compile $f 2>&1 | grep -v '^\s*at \|_JAVA_OPTIONS' | head -14; c=${PIPESTATUS[0]}; echo "exit=$c"
  if [ $c = 0 ]; then echo "===== $p run"; timeout 300 $FORTRESS_HOME/bin/fortress run $p 2>&1 | grep -v '^\s*at \|_JAVA_OPTIONS' | head -12; echo "exit=${PIPESTATUS[0]}"; fi
done
