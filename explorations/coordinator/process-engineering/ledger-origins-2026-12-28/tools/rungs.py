#!/usr/bin/env python3
"""The size of each landed rung since climb batch 11, for the study of the ledger's gaps (../PLAN.md): rungs.py > ../evidence/rungs.tsv

A rung and its commit come from the table of the rungs in the batch's RECORD.md, its lines from `git show --numstat`: added and deleted
together, without tests and without the two generated parsers. `patch` is 1 where the worker was given a finished patch or a probe's commit
to apply, read from the batches' manifests for the count of 25 December (question-walkthrough-2026-12-25/evidence/17-...); climb batch
46 was made of finished pieces. A line that was only moved counts twice, so a consolidation looks large.
"""
import csv, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R = '/home/user/fortress'; L = R + '/explorations/compile-ladder/'
PATCH = set('''11/W 14/A 14/S 15/B 15/C 15/L 17/W 18/W 19/P 19/S 20/A 20/I 21/B 21/S 21/X 21b/C 21b/D 21b/E 22/E 22/R 22/T 22c/A 22c/B 22c/L 22c/O 23/C 23/W 24/F
24/H 24/K 24/S 24/W 24/Z 25/A 25/D 25/N 25/P 25/R 25/U 26/T 29/C 29/F 29/N 29b/A 33b/G 33b/N 34b/C 37/G 40/Y 40b/Z 41/A 41/C 41/G 41/K 41/T 42/A 42/C
42/F 42/Z 42c/Q2 42d/C6 43/D 43/K 43/N 43/Q 43/T 43/X 43b/S 44/C 44/D 44/J 44b/A 44b/B 44b/E 44b/F 44b/G 44b/K 44b/M 44b/W 45/N 27/N 27/A 27/E 28/K
31b/O 39b/S'''.split())
git = lambda *a: subprocess.run(['git', '-C', R, *a], capture_output=True, text=True, check=True).stdout
TEST = re.compile(r'JUTest|/tests/|_tests/|/demos/|\.test$|/SpecData/')
GEN = ('parser/Fortress.java', 'templateparser/TemplateParser.java')

def lines(commits):
    j = f = 0
    for c in commits:
        for l in git('show', '--numstat', '--format=', '--no-renames', c).split('\n'):
            p = l.split('\t')
            if len(p) < 3 or p[0] == '-' or p[2].startswith(('explorations/', 'research/', 'docs/', '.claude/', 'Specification')) or TEST.search(p[2]) or p[2].endswith(GEN): continue
            n = int(p[0]) + int(p[1])
            if p[2].endswith(('.java', '.scala', '.rats', '.ast')): j += n
            elif p[2].endswith(('.fss', '.fsi')): f += n
    return j, f

def rungs(batch):
    seen = {}
    for l in open(f'{L}climb-batch-{batch}/RECORD.md'):
        m = re.match(r'\|(?: \d+ \|)? ([A-Z]+[0-9]*)\b(?:, |[^|]*\| )`(rung-[\w-]+)` \|(.*)\|\s*$', l)
        if m and m.group(1) not in seen:
            c = re.findall(r'`([0-9a-f]{7,40})`', m.group(3).split('|')[-1])
            if c: seen[m.group(1)] = (m.group(2), c)
    return seen

if __name__ == '__main__':
    todo = []
    for r in csv.DictReader(open(R + '/explorations/coordinator/process-engineering/record-growth/landings.csv')):
        m = re.match(r'batch (\d+\w*)', r['batch']); b = m and m.group(1)
        if not b or int(re.match(r'\d+', b).group()) < 11 or not os.path.exists(f'{L}climb-batch-{b}/RECORD.md'): continue
        got = rungs(b)
        if not got: print(f'climb batch {b}: no table of the rungs read', file=sys.stderr)
        todo += [(b, k, slug, c) for k, (slug, c) in got.items()]
    print('batch\trung\tslug\tcommit\tpatch\tjava_scala_lines\tfortress_lines')
    for (b, k, slug, c), n in zip(todo, ThreadPoolExecutor(4).map(lambda t: lines(t[3]), todo)):
        print('\t'.join(map(str, (b, k, slug, ' '.join(c), int(f'{b}/{k}' in PATCH or b == '46'), *n))))
