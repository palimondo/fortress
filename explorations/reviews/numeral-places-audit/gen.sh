#!/bin/bash
# gen.sh: from src/X.fss and helper.txt, make walk/X.fss (the probe lines dropped) and chk/XC.fss (component XC, the probe lines kept).
cd "$(dirname "$0")"
mkdir -p walk chk
for f in src/*.fss; do
  n=$(basename "$f" .fss)
  python3 - "$f" "walk/$n.fss" "chk/${n}C.fss" "$n" <<'PY'
import sys
src, w, c, n = sys.argv[1:]
helper = open('helper.txt').read().rstrip('\n')
s = open(src).read().replace('(*HELPER*)', helper)
open(w, 'w').write(''.join(l for l in s.splitlines(True) if '(*CHK*)' not in l))
cs = s.replace('component %s\n' % n, 'component %sC\n' % n, 1)
open(c, 'w').write(cs)
PY
done
