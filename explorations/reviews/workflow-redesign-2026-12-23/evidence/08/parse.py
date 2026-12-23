# parse.py [RUN ...]: reads the transcripts of every run (or of the named ones) into work/<run>.json.gz, one entry for
# each agent: label and requests. A run that is there already is not read again unless it is named.
import gzip, json, os, sys
from common import *
os.makedirs(WORK, exist_ok=True)
want = sys.argv[1:]
for b, k, r in runs():
    out = f'{WORK}/{r}.json.gz'
    if (want and r not in want) or (not want and os.path.exists(out)): continue
    A = {}
    for a, (label, files) in run_agents(r).items():
        q = read_agent(files)
        A[a] = dict(label=label, bytes=sum(os.path.getsize(f) for f in files), files=files[:1], req=q)
    with gzip.open(out + '.new', 'wt') as f: json.dump(A, f)
    os.replace(out + '.new', out)
    print(b, k, r, len(A), 'agents', sum(len(x['req']) for x in A.values()), 'requests', flush=True)
