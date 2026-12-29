#!/bin/bash
# The numbers of evidence/view.md and of the first part of SUMMARY.md, by the scripts of this folder, in the order in which one needs the other: run.sh > out.txt
# WORK=a folder outside the tree, for what they make on the way; it is made afresh. sk.py reads the skeptics' commits on all branches of the clone; the whole takes about two minutes.
cd "$(dirname "$0")"; export WORK=${WORK:-$(mktemp -d)} PYTHONDONTWRITEBYTECODE=1
for s in orig times klass c2 fun fin top last cite second sk periods effort; do echo "##### $s.py"; python3 $s.py; done
