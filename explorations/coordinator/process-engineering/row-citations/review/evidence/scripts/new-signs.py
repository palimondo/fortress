#!/usr/bin/env python3
"""The signs that the review's sample showed, applied to the places run2's sort kept unread (reason auto).

usage: new-signs.py LIST.jsonl SORT.tsv VERDICT_DIR OUT.tsv
OUT.tsv: id, new reason, file, old_line, old, new for each auto place that a new sign sends to the review;
prints the count per sign, and, on the sample, how many keeps and reverts each sign would have sent.
"""
import collections, glob, json, re, sys

NEW_SIGNS = [
    # (a record tool's input, .apply/.rewrite/.add, is not here: the coordinator's ruling
    # on data files that a program reads or that quote the record as it stood reverts it whole, unread)
    # the re-approval lists, and the provisional numbers of a rung written before the gather
    ('own-list-file', 'path', r're-?approval'),
    ('provisional', 'before', r'provisional[^.]{0,30}$', 40),
    # a list whose first number the rewrite took and whose rest it left bare: "(R-450, 451)"
    ('list-left', 'after', r'^(?:\s*\([^)]{0,40}\))?(?:,\s*|\s+and\s+)\d{1,4}\b(?!\s*(?:%|ms|s\b|KB|MB|bytes|lines))'),
    # a search string, and a table of commits quoting their subjects
    ('searched', 'window', r'Searched \[', 40),
    ('commit-table', 'line', r'^\|\s*[0-9a-f]{7,40}\s*\|'),
    # inside a quotation on the same line, beside a time or a commit, or after a word that introduces words
    # quoted: a person's words in chat, a commit's subject, an earlier text
    ('quotation', 'quote', None),
]

EVIDENCE_INPUT = r'\.(?:apply|rewrite|add)$'   # every record tool's input: settled whole by the coordinator's ruling

def window(r, w):
    return r['before'][-w:] + ' ⟦' + r['old'] + '⟧ ' + r['after'][:w]

def in_quote(r):
    b = r['before'].split('\n')[-1]
    a = r['after'].split('\n')[0]
    # straight double quotes: an odd count before and at least one after; curly quotes: an open one not closed
    if b.count('"') % 2 == 1 and '"' in a:
        return True
    if b.rfind('“') > b.rfind('”') and '”' in a:
        return True
    return False

def sign_of(r):
    for s in NEW_SIGNS:
        name, scope, pat = s[0], s[1], s[2]
        if scope == 'path' and re.search(pat, r['file'], re.I): return name
        if scope == 'window' and re.search(pat, window(r, s[3]), re.I): return name
        if scope == 'after' and re.search(pat, r['after']): return name
        if scope == 'before' and re.search(pat, r['before'][-s[3]:], re.I): return name
        if scope == 'line' and re.search(pat, r['new_lines'].split('\n')[0]): return name
        if scope == 'quote' and in_quote(r) and (
                re.search(r'\b\d\d:\d\d(?::\d\d)?\b|\b[0-9a-f]{9,12}\b', r['before'][-100:] + r['after'][:60]) or
                re.search(r'\b(?:said|wrote|words|answer(?:ed|s)?|asked|replied|subject|message|title)\b', r['before'][-150:], re.I)):
            return name
    return None

def main(lst, sort, vdir, out):
    reason = {}
    for l in open(sort, encoding='utf-8'):
        p = l.split('\t')
        if p[0] != 'id': reason[p[0]] = p[1]
    V = {}
    for f in glob.glob(vdir + '/*.tsv'):
        for l in open(f, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) > 1: V[p[0]] = p[1]
    counts, samp = collections.Counter(), collections.defaultdict(collections.Counter)
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write('id\treason\tfile\told_line\told\tnew\n')
        for l in open(lst, encoding='utf-8'):
            r = json.loads(l)
            rs = reason[r['id']]
            if rs not in ('auto', 'sample'): continue
            if re.search(EVIDENCE_INPUT, r['file']): continue
            s = sign_of(r)
            if not s: continue
            if rs == 'sample':
                samp[s][V[r['id']]] += 1
                continue
            counts[s] += 1
            fh.write('%s\tsign:%s\t%s\t%d\t%s\t%s\n' % (r['id'], s, r['file'], r['old_line'],
                     r['old'].replace('\n', '\\n'), r['new'].replace('\n', '\\n')))
    print('newly sent from auto: %d' % sum(counts.values()))
    for s, *_ in NEW_SIGNS:
        print('  %-16s auto %5d   sample %s' % (s, counts[s], dict(samp[s])))

if __name__ == '__main__':
    main(*sys.argv[1:5])
