#!/bin/bash
# walkall.sh <dir>: each SizeWords*.fss under walk, private caches
cd "$1"
for f in SizeWords*.fss; do
  echo "===== ${f%.fss} walk"
  timeout 300 $FORTRESS_HOME/bin/fortress $f 2>&1 | grep -v '^\s*at \|_JAVA_OPTIONS' | head -12; echo "exit=${PIPESTATUS[0]}"
done
