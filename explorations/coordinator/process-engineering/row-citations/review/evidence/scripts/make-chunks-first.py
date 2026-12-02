#!/usr/bin/env python3
"""Write the review's chunk files, and the fan-out's arguments files, from the list and the sort.

usage: make-chunks.py --list LIST.jsonl --sort SORT.tsv --chunks DIR --args DIR --out VERDICTS_DIR
                      [--size 400] [--per-run 12] [--prefix review] [--brief BRIEF]

Every place that the sort sends to the review (every reason but `auto`) goes into one chunk, in file order,
in chunks of even size, at most --size places each (a file's places may run over two chunks).
Chunk files: DIR/rNN.md. Arguments files: one per run of at most --per-run chunks, ARGS/<prefix>-<a|b|..>.json,
for explorations/coordinator/overnight-2026-12-02/fanout.js: { name, brief, out, model: 'sonnet', ext: 'tsv',
chunks: [{ name: 'rNN', items: [chunk file path] }] }.
"""

import argparse
import collections
import json
import os
import string
import sys

BRIEF = '/home/user/fortress/explorations/coordinator/overnight-2026-12-02/briefs/15-rewrite-review.md'
WHY = {
    'code-data': 'a file that a program reads, or code or data',
    'original': 'a file of the original tree',
    'aid': 'the rewrite\'s own aid.tsv doubts it',
    'sample': 'the random sample',
}


def esc(s):
    return s.replace('\n', '⏎').replace('\t', ' ')


def entry(r, reason):
    why = WHY.get(reason) or ('sign: ' + reason[5:] if reason.startswith('sign:') else reason)
    win = esc(r['before']) + '⟦' + esc(r['old']) + '⟧' + esc(r['after'])
    return '\n'.join([
        '## %s · %s:%d' % (r['id'], r['file'], r['old_line']),
        '- old: `%s`' % esc(r['old']),
        '- new: `%s`' % esc(r['new']),
        '- read for: %s; on the branch at line %d' % (why, r['new_line']),
        '',
        '> ' + win,
        '',
    ])


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', required=True)
    ap.add_argument('--sort', required=True)
    ap.add_argument('--chunks', required=True)
    ap.add_argument('--args', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--size', type=int, default=400)
    ap.add_argument('--per-run', type=int, default=12)
    ap.add_argument('--prefix', default='review')
    ap.add_argument('--brief', default=BRIEF)
    ap.add_argument('--first', type=int, default=1, help='the number of the first chunk')
    a = ap.parse_args(argv)
    reason = {}
    with open(a.sort, encoding='utf-8') as fh:
        next(fh)
        for line in fh:
            f = line.split('\t')
            reason[f[0]] = f[1]
    by_file = collections.OrderedDict()
    for l in open(a.list, encoding='utf-8'):
        r = json.loads(l)
        if reason[r['id']] != 'auto':
            by_file.setdefault(r['file'], []).append(r)
    places = [r for rs in by_file.values() for r in rs]
    k = max(1, -(-len(places) // a.size))                  # as many chunks as --size asks, of even sizes
    chunks = [places[len(places) * i // k:len(places) * (i + 1) // k] for i in range(k)]
    os.makedirs(a.chunks, exist_ok=True)
    os.makedirs(a.args, exist_ok=True)
    names = []
    for i, ch in enumerate(chunks, a.first):
        name = 'r%02d' % i
        path = os.path.join(os.path.abspath(a.chunks), name + '.md')
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write('# Chunk %s: %d places, %s to %s\n\n' % (name, len(ch), ch[0]['id'], ch[-1]['id']))
            fh.write('Each place: its id, its file and its line in the base; the old text and the new; why the review '
                     'reads it; then about 200 characters of the old text each side of it, the old citation marked '
                     '⟦ ⟧, a line break shown as ⏎.\n\n')
            for r in ch:
                fh.write(entry(r, reason[r['id']]) + '\n')
        names.append((name, path, len(ch)))
    out = os.path.abspath(a.out) + '/'
    runs = [names[i:i + a.per_run] for i in range(0, len(names), a.per_run)]
    for k, run in enumerate(runs):
        tag = string.ascii_lowercase[k]
        args = {'name': '%s-%s' % (a.prefix, tag), 'brief': a.brief, 'out': out, 'model': 'sonnet', 'ext': 'tsv',
                'chunks': [{'name': n, 'items': [p]} for n, p, _ in run]}
        ap_ = os.path.join(os.path.abspath(a.args), '%s-%s.json' % (a.prefix, tag))
        with open(ap_, 'w', encoding='utf-8') as fh:
            json.dump(args, fh, indent=1)
            fh.write('\n')
        print('%s: %d chunks, %d places' % (ap_, len(run), sum(n for _, _, n in run)))
    print('make-chunks: %d places in %d chunks (%s)' % (sum(n for _, _, n in names), len(names), a.chunks))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
