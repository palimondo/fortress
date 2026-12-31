# Makes rounds.json: the stretches of our work on our own way of working that get an episode, each from one or more phases of the lens `phases`
# (../phases/map.py N shows a phase). The grouping is the coordinator's, of 31 December 2026; a writer may cut it otherwise and say so.
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open('/home/user/fortress-transcripts-blinded/workbench/phases/phases.json'))['phases']
KEEP = [('11-08-static-numerals', [70], None)]   # written by the coordinator as the example
GROUPS = [
 ('08-21-first-rules', [2, 4, 6, 7], ['navigation-retrospective.md']), ('08-30-claims-and-fair-runs', [9, 10], []),
 ('09-17-the-first-batches', [14, 15, 16, 17, 18], ['coordinator/postmortem-2026-09-19/REPORT.md']),
 ('09-19-a-lean-boot', [19, 24, 26, 34], ['coordinator/postmortem-2026-09-27-record-keeping-REPORT.md']),
 ('09-20-decided-without-them', [20, 21], []), ('09-23-what-a-batch-costs', [23, 28, 29, 31, 33], ['coordinator/postmortem-2026-09-29/REPORT.md', 'reviews/process-review-6b-7-7R.md']),
 ('09-27-maps-nobody-opens', [27], []), ('09-29-true-to-the-spirit', [32], []),
 ('10-02-the-leaner-batch', [35, 36, 39, 43], ['coordinator/process-engineering/batch-redesign.md']), ('10-03-the-worker-skill', [37, 38, 42, 45], []),
 ('10-08-the-ledger-made-safe', [40], ['coordinator/process-engineering/gap-ledger-archaeology.md']),
 ('10-10-the-great-cut', [47, 48], []), ('10-13-questions-they-can-decide', [50, 53, 55], []), ('10-19-the-wrong-model', [52], ['coordinator/postmortem-2026-10-19-haiku/REPORT.md']),
 ('10-20-whose-decisions', [57, 58, 59, 61], ['coordinator/postmortem-2026-10-20-record/REPORT.md', 'coordinator/postmortem-2026-10-28/REPORT.md']),
 ('10-29-rules-pages-and-landing', [62, 64, 65, 67, 68], []), ('11-16-rules-loaded-not-followed', [72], ['coordinator/postmortem-2026-11-16-light-boot/ANALYSIS.md']),
 ('11-18-is-it-the-model', [74, 78, 88], []), ('11-23-dead-ends-and-ritual', [75, 92], ['reviews/process-dead-ends-2026-11-23.md', 'reviews/p102-test-first-2026-12-18.md']),
 ('11-23-the-record-grew-back', [76, 77, 79, 80], ['coordinator/postmortem-2026-11-24-record-regrowth/REPORT.md', 'coordinator/postmortem-2026-11-30-row-932/REPORT.md']),
 ('12-01-the-landing-corrected', [81], []), ('12-07-a-lost-decision', [82, 83, 84, 85], ['coordinator/process-engineering/plan-consolidation-2026-12-07/REPORT.md', 'reviews/register-regression-2026-12-08.md']),
 ('12-11-claims-that-come-back', [86], []), ('12-14-how-to-measure', [90], ['reviews/jvm-benchmarking-method-2026-12-14.md']), ('12-14-promises-in-the-chat', [91], []),
 ('12-16-settled-from-the-sources', [93, 96], ['reviews/process-map-2026-12-19.md']), ('12-18-context-and-copies', [95, 97, 101], ['reviews/copy-practice-2026-12-24.md', 'reviews/clone-hook-2026-12-25.md']),
 ('12-22-the-batch-rebuilt', [98, 105], ['reviews/workflow-redesign-2026-12-23/REPORT.md', 'coordinator/process-engineering/record-landing-2026-12-25/REPORT.md']),
 ('12-23-a-project-memory', [100, 102], ['coordinator/process-engineering/index-consolidation-2026-12-23/REPORT.md', 'reviews/project-memory-2026-12-24/HISTORY.md']),
 ('12-24-the-workbench', [103, 104, 107], []), ('12-25-what-facts-are-for', [106], ['coordinator/process-engineering/question-walkthrough-2026-12-25/WALKTHROUGH.md']),
 ('12-28-why-the-ledger-grows', [108, 110], ['coordinator/process-engineering/ledger-origins-2026-12-28/SUMMARY.md', 'coordinator/process-engineering/prompt-layers-2026-12-30/REPORT.md']),
]
days = {}   # phase number: (first day, last day), as map.py prints them
for l in subprocess.run(['python3', os.path.join(HERE, '../phases/map.py'), '--rounds'], capture_output=True, text=True).stdout.split('\n'):
    m = re.match(r'\s+(\d+) (?:way|work)\s+(?:before )?(?:to )?(\d\d-\d\d)?(?: to (\d\d-\d\d|goes on))?', l)
    if m: days[int(m.group(1))] = (m.group(2), m.group(3) or m.group(2))
out = []
for key, ns, docs in GROUPS:
    ps = [P[n - 1] for n in ns]; bad = [n for n, p in zip(ns, ps) if p['track'] != 'way']
    assert not bad, (key, bad)
    out.append({'id': key, 'phases': [{'number': n, 'name': p['name'], 'from': '2026-' + days[n][0], 'to': '2026-12-31' if days[n][1] == 'goes on' else '2026-' + days[n][1]} for n, p in zip(ns, ps)], 'documents': docs})
used = {n for _, ns, _ in GROUPS + KEEP for n in ns}
print('phases of the way of working in no account:', [(i + 1, p['name']) for i, p in enumerate(P) if p['track'] == 'way' and i + 1 not in used])
missing = [d for r in out for d in r['documents'] if not os.path.exists('/home/user/fortress/explorations/' + d)]
print('documents not there:', missing)
json.dump(out, open(os.path.join(HERE, 'rounds.json'), 'w'), indent=1, ensure_ascii=False)
print(len(out), 'stretches')
