# common.py: which runs and rungs this study reads, which briefs carried a patch, and where the digest of the transcripts lies.
# The readers of the transcripts are those of the workflow study (../../workflow-redesign-2026-12-23/evidence/05/sources.py).
import glob, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = subprocess.run(['git', '-C', HERE, 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
W05 = os.path.join(HERE, '..', '..', 'workflow-redesign-2026-12-23', 'evidence', '05')
sys.path.append(W05)
import sources
# the digest holds transcript text, so it stays out of git
DIGEST = os.environ.get('DIGEST', os.path.join(REPO, 'tmp', 'prebuilt-rungs'))
ORDER = ['38', '38b', '38c', '39', '39b', '39c', '39d', '40', '40b', '41', '42', '42b', '42c', '42d', '43']
RUNS = [(l.split('\t')[0], l.split('\t')[2]) for l in open(os.path.join(W05, 'batches.tsv'))
        if l.split('\t')[0] in ORDER and l.split('\t')[1] == 'batch'] + [('43', 'wf_e7c5453b-f43')]
# What the brief carried. full: a patch on file that the brief calls finished, or two diffs "applied as they stand", for
# the whole change; the steps beside it are tests, words or checks. part: a patch for some of the rung's items, the rest
# to be written. Every other rung: none (its brief names the cause and the place, and builds nothing).
# Read from section 4 of CLIMB-BATCH-38 to 42 and section 3 of 43, each section that names a .patch or .diff file.
# Not counted: 39b S, whose brief names a probe's hack as a pattern, not to apply.
E = 'explorations/'
C, P = E + 'compile-ladder/', E + 'perf-probes/'
def ls(p): return [x for x in subprocess.run(['git', '-C', REPO, 'ls-files', p], capture_output=True, text=True).stdout.split() if re.search(r'\.(diff|patch)$', x)]
PRE = {
 ('40', 'Y'): ('part', [C + 'plan-40/probes/loaders/loaders.patch']),
 ('40b', 'Z'): ('full', ls(C + 'plan-40/decision-d')),
 ('41', 'K'): ('part', [C + 'plan-41/probes/r1435/fix.patch', C + 'plan-41/probes/r1435/tests.patch', P + 'naive-costs/a-opened-size-table.patch', P + 'naive-costs/a-test-OpenedSizeTableJUTest.patch']),
 ('41', 'C'): ('part', [C + 'plan-41/probes/r1436/r1436-fix.patch']),
 ('41', 'A'): ('part', [C + 'plan-41/probes/apl-compiled/r1063.patch', C + 'plan-41/probes/apl-compiled/r1441.patch']),
 ('41', 'T'): ('part', [P + 'naive-costs/b-arm-in-line.patch']),
 ('41', 'G'): ('part', [P + 'microgpt-compiled/matrix-leaf.patch', P + 'microgpt-compiled/strided-grain.patch']),
 ('42', 'A'): ('full', [C + 'plan-42/probes/type-aliases/patch.diff']),
 ('42', 'C'): ('full', [C + 'plan-42/probes/getter-method-checking/prototype.patch']),
 ('42', 'Z'): ('full', [C + 'plan-43/probes/size-conditions/size-conditions.patch', C + 'plan-43/probes/binary-word-link/unformed-functional-method-guard.patch']),
 ('42', 'F'): ('full', [P + 'frames-probe/rung-f.patch']),
 ('42c', 'Q2'): ('full', [C + 'plan-42/probes/r1535-audit/fix.patch']),
 ('42d', 'C6'): ('part', [C + 'plan-42/probes/c6-mechanism/c6-prototype.patch']),
 ('43', 'Q'): ('full', ls(P + 'checker-library-growth/patches')),
 ('43', 'D'): ('full', [P + 'dispatch-functional-methods/prototype.patch']),
 ('43', 'N'): ('full', [P + 'generic-equals/%s.patch' % x for x in ('1-integer-default', '2-numeral-beside-value', '3-meeting', '4-generic-equals', '6-one-type')]),
 ('43', 'T'): ('full', [C + 'plan-43/patches/T-else-clauses.patch']),
 ('43', 'X'): ('full', [C + 'plan-43/patches/X-dead-files.patch']),
 ('43', 'K'): ('full', [C + 'plan-43/patches/K-loader-lines.patch']),
}
def kind(b, k): return PRE.get((b, k), ('none',))[0]
def T(s): return datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()
def git(*a): return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, text=True, errors='replace').stdout
def digests(role=''):
    for f in sorted(glob.glob(os.path.join(DIGEST, '*.json'))):
        if role and '__' + role + '-' not in os.path.basename(f): continue
        d = json.load(open(f))
        if d['first']: yield d
