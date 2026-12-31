#!/usr/bin/env python3
"""What did the workers of a batch no longer get, or newly get, against the batch before?

It compares, run by run, the sentences that at least 60 % of a run's rung workers were given: the standing text, wherever it
stood, in the script, in a role file or in the batch's record. Numbers, hashes, paths and rung letters are made alike first.
Of what is lost or new, the short list holds the sentences that rank one text over another, forbid or limit, or name a
decision (P-N). A trial on past batches for REPORT.md, "How would he see a change?"; told-diff.txt is what it printed.

  told-diff.py PROMPTS.json                 the table: a line for each run, whole and short list
  told-diff.py PROMPTS.json --show RUN      the short list of one run (the beginning of its ID)

PROMPTS.json: [{"run", "start", "prompt"}, ...], the first prompts of the rung workers. Those of climb batches 9 to 46 were
taken from the transcripts for prompts-over-time.md and lie in no file of the repository. The role files are added to a
prompt that names them, as they stood on main at that time."""
import collections, json, re, subprocess, sys
SHARE = 0.6
SHORT = re.compile(r"\bP-\d+|\b(holds? over|they hold|brief holds|whole of what|nothing (but|beyond|else)|beyond (its|your|the) section|none takes|not yours|is not your|never|do not|must not|only)\b", re.I)
def alike(s):
    s = re.sub(r'/home/user/\S+|wip/\S+|rung-[\w-]+|tmp/\S+', '@', s)
    s = re.sub(r'\b[0-9a-f]{7,40}\b', '#', s); s = re.sub(r'\b[A-Z]\d?\b', 'X', s); s = re.sub(r'\d+[a-d]?\b', '9', s)
    return re.sub(r'\s+', ' ', s).strip()
def sentences(t): return {alike(s): s.strip() for s in re.split(r'(?<=[.:;?!])\s+|\n', t) if len(s.strip()) > 40}
def git(*a): return subprocess.run(('git',) + a, capture_output=True, text=True)
def role_files(start):
    c = git('rev-list', '-1', '--before=' + start, 'main', '--', 'explorations/coordinator/batch-roles').stdout.strip()
    got = {f: git('show', c + ':explorations/coordinator/batch-roles/' + f) for f in ('every-role.md', 'rung.md', 'rung-new.md', 'rung-patch.md')} if c else {}
    return {f: r.stdout for f, r in got.items() if r.returncode == 0}
runs = collections.OrderedDict()
for x in sorted(json.load(open(sys.argv[1])), key=lambda x: x['start']): runs.setdefault(x['run'], []).append(x)
before = None
for run, xs in runs.items():
    roles, n, text = role_files(xs[0]['start']), collections.Counter(), {}
    for x in xs:
        t = x['prompt'] + ''.join('\n' + v for f, v in roles.items() if 'batch-roles/' + f in x['prompt'])
        for k, v in sentences(t).items(): n[k] += 1; text[k] = v
    now = {k: text[k] for k, c in n.items() if c >= max(2, SHARE * len(xs))}
    if before is not None:
        lost = [v for k, v in before.items() if k not in now]; new = [v for k, v in now.items() if k not in before]
        sl, sn = [s for s in lost if SHORT.search(s)], [s for s in new if SHORT.search(s)]
        if '--show' not in sys.argv:
            print('%s %s %2d rungs | lost %3d (%5d characters), new %3d (%5d) | short list: lost %2d, new %2d, %5d characters' % (xs[0]['start'][5:16].replace('T', ' '), run[:11], len(xs), len(lost), sum(map(len, lost)), len(new), sum(map(len, new)), len(sl), len(sn), sum(map(len, sl + sn))))
        elif run.startswith(sys.argv[-1]):
            print('\n'.join(['LOST'] + ['- ' + s for s in sl] + ['NEW'] + ['+ ' + s for s in sn]))
    before = now
