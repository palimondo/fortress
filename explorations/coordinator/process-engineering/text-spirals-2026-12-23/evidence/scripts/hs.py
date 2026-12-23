import json,sys
d,mx=sys.argv[1],int(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 else 1; b=int(sys.argv[4]) if len(sys.argv)>4 else 999
E=json.load(open(f'/tmp/claude-0/s/942566632896/scratchpad/spiral-study/spans/{d}.json')); last=None; acc=0
for e in E:
    if e['k']=='C': last=e['n']; acc+=len(e['x'])
    if e['k']=='X' : print('  ['+e['x']+' '+e['ts'][11:16]+']')
    if e['k']=='H':
        if a<=e['n']<=b: print(f"H{e['n']} {e['sent'][11:16]} (C{last}, {acc} since): {e['x'][:mx].strip()}\n")
        acc=0
