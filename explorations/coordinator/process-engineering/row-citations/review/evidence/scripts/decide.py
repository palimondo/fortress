#!/usr/bin/env python3
"""S16's own verdicts: the unsure places settled, and the coordinator's ruling on data files applied.

usage: decide.py LIST.jsonl SORT.tsv VERDICT_DIR OUT.tsv
OUT.tsv: ID<TAB>verdict<TAB>reason<TAB>source, for each place whose final verdict S16 sets; it overrides the
reviewers' verdict of the same id (the merge for revert-citations.py is merge-verdicts.py).
"""
import collections, glob, json, os, re, sys

# The ruling (coordinator, 2026-12-02): one verdict per data file that a program reads or that quotes the
# record as it stood: revert, everywhere in that file. Data: the review's data extensions; and every record
# tool's input (.apply, .rewrite, .add), which record.py and ledger.py read and which quotes the record
# as it stood at its landing.
DATA_EXT = ('.csv', '.tsv', '.json', '.jsonl', '.txt', '.patch', '.rows', '.pairs', '.silent', '.apl')
INPUT_EXT = ('.apply', '.rewrite', '.add')
# A file whose row numbers are a rung's provisional numbers, which landed under other numbers (its header says so)
WHOLE_FILE = {'explorations/compile-ladder/rung-integral-ops/SKEPTIC.md':
              'provisional numbers 329-331 landed as 333-335 (header note); body left as written'}
UNSURE = {
 'c003286': ('revert', 'quotes pdftotext of the spec PDF, which keeps the old form'),
 'c003287': ('revert', 'quotes pdftotext of the spec PDF, which keeps the old form'),
 'c003288': ('revert', 'quotes pdftotext of the spec PDF, which keeps the old form'),
 'c011593': ('revert', 'quotes Specification/ text before and after; the spec keeps row~N'),
 'c026175': ('revert', 'byte-limited excerpt cut inside "Row 824": not row 8'),
 'c027021': ('keep', 'ledger row 1 is the subscript defect the item names'),
 'c028345': ('revert', 'quotes an entry\'s text "row~487" as it stood'),
 'c034353': ('revert', 'header quotes the body\'s provisional "Row 329"'),
 'c034355': ('revert', 'header quotes the body\'s provisional "row 330"'),
 'c034357': ('revert', 'header quotes the body\'s provisional "row 331"'),
 'c034385': ('revert', 'describes the tests\' assert-string form, which keeps "row N"'),
 'c049891': ('revert', 'a row of the review table (review rows 5-17 and 30)'),
 'c049892': ('revert', 'a row of the review table (review rows 5-17 and 30)'),
 'c080505': ('revert', 'quotes a report\'s old candidate numbering'),
 'c080507': ('revert', 'quotes a report\'s old candidate numbering'),
 'c080510': ('revert', 'quotes FACTS text before the renumbering'),
 'c080512': ('revert', 'quotes FACTS text before the renumbering'),
 'c080516': ('revert', 'quotes FACTS text before the renumbering'),
 'c086311': ('keep', 'ledger row 335 (LSHIFT/RSHIFT), as the section heading D8'),
 'c088982': ('revert', 'a row of article.md section 7.2\'s table'),
 'c089276': ('revert', 'a row of the PC report\'s section 2 table'),
 'c010259': ('revert', 'provisional numbers of the batch, which landed as other rows'),
 'c010289': ('revert', 'quotes JUDGE.md in its own provisional numbering'),
 'c010370': ('revert', 'provisional number of the batch, which landed as another row'),
 'c010377': ('revert', 'provisional number of the batch, which landed as another row'),
 'c010387': ('revert', 'provisional numbers of the batch, which landed as other rows'),
 'c010396': ('revert', 'quotes a skeptic\'s provisional number'),
 'c010403': ('revert', 'provisional numbers of the batch, which landed as other rows'),
 'c010452': ('revert', 'quotes the heading "Provisional row 354 is row 359"'),
 'c027472': ('revert', 'quotes test assertion strings, which keep "row N"'),
 'c027491': ('revert', 'quotes test assertion strings, which keep "row N"'),
 'c028238': ('revert', 'quotes test assertion strings, which keep "row N"'),
 'c028826': ('revert', 'quotes removed test message text'),
 'c032272': ('revert', 'quotes test assertion strings, which keep "ledger row N"'),
}

# S17's second reading found kept places citing a run's own gaps.md rows. S16 read again every place in
# explorations/process-records/, in a gaps.md file, or within 200 characters of "gaps.md", "gap row(s)",
# "gaps row(s)" or "gap list" (s17-sent.txt: 90 unread, 235 kept). The rule: a citation that names a run's own
# list (its gaps.md row, "gap row N", the run's own new row, the APL's own ledger) is reverted, whatever its
# number; one that names the ledger, or an existing ledger row the run cites, is kept. Two list rewrites that
# took a count as a row ("rows 156-163, 3 folded") are reverted too.
S17_SENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 's17-sent.txt')
S17_REVERT = set(['c000891', 'c000892', 'c000893', 'c023104', 'c023105', 'c030591', 'c030592', 'c061122', 'c061554', 'c080552', 'c080553', 'c081265', 'c081266', 'c081267', 'c081268', 'c081269', 'c081270', 'c081271', 'c081272', 'c081273', 'c081274', 'c081275', 'c081276', 'c081277', 'c081278', 'c081279', 'c081283', 'c081284', 'c081289', 'c081290', 'c081291', 'c081293', 'c081294', 'c081295', 'c081296', 'c081297', 'c081298', 'c081299', 'c081305', 'c081306', 'c081307', 'c081308', 'c081310', 'c081311', 'c081312', 'c081313', 'c081314', 'c081315', 'c081316', 'c081317', 'c081318', 'c081319', 'c081320', 'c081321', 'c081322', 'c081323', 'c081324', 'c081329', 'c081330', 'c081331', 'c081332', 'c081333', 'c081335', 'c081336', 'c081337', 'c081338', 'c081340', 'c081341', 'c081343', 'c081346', 'c081352', 'c081353', 'c081354', 'c081355', 'c081356', 'c081357', 'c081358', 'c081359', 'c081360', 'c081361', 'c081365', 'c081367', 'c081368', 'c081369', 'c081370', 'c081397', 'c081404', 'c081407', 'c089013', 'c089028', 'c089060', 'c089062', 'c089068', 'c089069', 'c089070', 'c089084', 'c089117', 'c089118', 'c089991', 'c089994', 'c089998', 'c090001', 'c090031', 'c090035', 'c090038', 'c090084', 'c090124', 'c090130', 'c090208', 'c090213'])

def main(lst, sort, vdir, out):
    reason = {l.split('\t')[0]: l.split('\t')[1] for l in open(sort, encoding='utf-8')}
    V = {}
    for f in sorted(glob.glob(os.path.join(vdir, '*.tsv'))):
        for l in open(f, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) > 1: V[p[0]] = p[1]
    unsure_left = [i for i, v in V.items() if v == 'unsure' and i not in UNSURE]
    if unsure_left: raise SystemExit('decide: unsure places not settled: %s' % ', '.join(sorted(unsure_left)))
    s17 = {l.split('\t')[0] for l in open(S17_SENT, encoding='utf-8')} if os.path.exists(S17_SENT) else set()
    assert S17_REVERT <= s17, S17_REVERT - s17
    rows, cnt, files = [], collections.Counter(), collections.defaultdict(collections.Counter)
    for l in open(lst, encoding='utf-8'):
        r = json.loads(l); i, f = r['id'], r['file']
        ext = os.path.splitext(f)[1]
        if i in s17:
            v = 'revert' if i in S17_REVERT else 'keep'
            why = 'a run\'s own list, not the ledger (S17 reread)' if v == 'revert' else 'a ledger row (S17 reread)'
            src = 's17-reread'
        elif i in UNSURE:
            v, why = UNSURE[i]; src = 'unsure'
        elif f in WHOLE_FILE:
            v, why, src = 'revert', WHOLE_FILE[f], 'whole-file'
        elif (ext in DATA_EXT and reason[i] == 'code-data') or ext in INPUT_EXT:
            v, why, src = 'revert', 'data file: the coordinator\'s ruling, revert everywhere in it', 'ruling'
        else:
            continue
        before = V.get(i, 'unread')
        cnt[(src, before, v)] += 1
        if src == 'ruling': files[f][before] += 1
        rows.append('%s\t%s\t%s\t%s\n' % (i, v, why, src))
    with open(out, 'w', encoding='utf-8') as fh:
        fh.writelines(rows)
    for k in sorted(cnt): print('%-10s %-7s -> %-6s %6d' % (k + (cnt[k],)))
    print('ruling files: %d; of them with a reviewer keep: %d' % (len(files), sum(1 for c in files.values() if c['keep'])))
    print('decide: %d verdicts written to %s' % (len(rows), out))

if __name__ == '__main__':
    main(*sys.argv[1:5])
