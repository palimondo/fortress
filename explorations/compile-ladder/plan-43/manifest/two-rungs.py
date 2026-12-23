# two-rungs.py SCRIPT RUN1SCRIPT OUT: writes OUT, a copy of SCRIPT, whose block holds rung S alone, with rung K of run 1 beside it, from
# RUN1SCRIPT (the batch script as run 1 had it, in git). For workflow-scenarios.js, whose scenarios name a second rung.
import re,sys
t=open(sys.argv[1]).read(); o=open(sys.argv[2]).read()
sec=re.search(r'^const K_SECTION = \[.*?^\]\.join\(\'\\n\'\)\n',o,flags=re.M|re.S).group(0)
ent=re.search(r'^const K_ENTRY = \{.*?\] \}\n',o,flags=re.M|re.S).group(0)
a='const RUNGS = [S_ENTRY]\n'; assert t.count(a)==1
open(sys.argv[3],'w').write(t.replace(a,sec+ent+'const RUNGS = [S_ENTRY, K_ENTRY]\n'))
