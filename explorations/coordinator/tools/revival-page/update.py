#!/usr/bin/env python3
"""Keep the revival page's "Where it stands" block and its state file current at a landing.

    python3 explorations/coordinator/tools/revival-page/update.py [--check] [--landing N] [--run-start T]

Reads every value from the record (PLAN.md's "Where we stand" and "The phases", the
batches' lines in the landed form in PLAN-history.md, the batch's gate summary, FACTS' F-32,
record-growth/per-batch.csv and, where they exist, record-growth/rungs.csv and yardsticks.csv), rewrites the block
between <!-- stand:begin --> and <!-- stand:end --> in revival-story.md and revival-story.html
in its fixed form, writes the state file record-growth/state.json, adds to
record-growth/landings.csv each missing row, the landing's and that of each landing that a
landed line records before it, runs record-growth/measure.py and chart.py, and sets the end of
the date range in the HTML's chart alt text to the data's last day; then it writes the GitHub
Pages copy (docs/revival-story/ with state.json, and docs/index.html, which keeps every other
page's link that it holds).  --pages writes only that copy.  With --check it reads the values
and prints the block and the state file it would write, and changes no file.  With
--running N --rungs K, before a launch, it writes only the field "running" of the state file and
of its Pages copy: that climb batch N is in progress, with K rungs, since now.  A landing's run
sets that field to null, unless it names a later batch that is in progress already, and --running none
does it for a run that is given up.  It never
publishes: it prints the commit and the republish that the coordinator then runs.

Where a source's form is not the one this script parses, it says so and stops; the one
exception is rungs.csv, whose absence, or a landing it does not cover yet, leaves the rung
counts null with a note.  The README beside this script names the source of each value.
"""
import argparse, csv, hashlib, html, json, os, re, shutil, subprocess, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=HERE, capture_output=True, text=True).stdout.strip()
EXP = os.path.join(ROOT, 'explorations')
PLAN = os.path.join(EXP, 'coordinator', 'PLAN.md')
PLAN_HISTORY = os.path.join(EXP, 'coordinator', 'PLAN-history.md')
FACTS_TOOL = os.path.join(EXP, 'coordinator', 'tools', 'facts-extract.sh')
PE = os.path.join(EXP, 'coordinator', 'process-engineering')
PAGE_MD = os.path.join(PE, 'revival-story.md')
PAGE_HTML = os.path.join(PE, 'revival-story.html')
RG = os.path.join(PE, 'record-growth')
LANDINGS = os.path.join(RG, 'landings.csv')
CHART = os.path.join(RG, 'record-growth.png')
DATA = [os.path.join(RG, f) for f in ('series.csv', 'changes.csv', 'by-day.csv', 'top-additions.csv', 'per-batch.csv')]
PER_BATCH = DATA[4]
RUNGS = os.path.join(RG, 'rungs.csv')                               # another worker's file; may be missing
STATE = os.path.join(RG, 'state.json')                              # the state file's source copy
PAGE_URL = 'https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5'   # the revival page (coordinator/BOOT.md, version 26)
DOCS = os.path.join(ROOT, 'docs')                                  # GitHub Pages: branch main, folder /docs
PAGES_DIR = os.path.join(DOCS, 'revival-story')
PAGES_HTML, PAGES_CHART = os.path.join(PAGES_DIR, 'index.html'), os.path.join(PAGES_DIR, 'record-growth.png')
PAGES_STATE = os.path.join(PAGES_DIR, 'state.json')                # what the curator's widget fetches
PAGES_FILES = [PAGES_HTML, PAGES_CHART, os.path.join(DOCS, '.nojekyll'), os.path.join(DOCS, 'index.html'), PAGES_STATE]
PAGES_URL = 'https://palimondo.github.io/fortress/revival-story/'
BEGIN, END = '<!-- stand:begin -->', '<!-- stand:end -->'
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
          'September', 'October', 'November', 'December']
LABELS = ['Phase', 'Checker count', 'Distance', 'Native bindings that both implementations can call',
          'microGPT under the interpreter', 'microGPT on the compiler', 'Speed', 'Next']
# The form before the restatement of 2026-12-15, which a run replaces with LABELS' form.
LABELS_BEFORE = ['Phase', 'Checker count', 'Distance', 'Native bindings that both implementations can call',
                 'microGPT under the interpreter', 'microGPT on the compiler', 'Next']
NUMBER_WORDS = {'one': 1, 'two': 2, 'three': 3, 'paths': 4, 'five': 5}
ALT = re.compile(r'(<img src="record-growth\.png" alt="[^"]*commit by commit from \d{2}-\d{2} to )(\d{2}-\d{2})([^"]*")')
# The quick checks by the program that each gate line names (tools/mg-run.sh, tools/mg-compiled.sh), in the block's order.
PROGRAMS = [('MicroGptFlatQuick', 'the flat program'), ('MicroGptAplQuick', 'the APL program'), ('MicroGptQuick', 'the Fable form of C5')]
# The phases' batches where no line in the landed form names them: the batches before the plan, then phases 1, 2, 2b
# and 3, by per-batch.csv's names (PLAN.md's paragraphs of phases 1 to 3; the landed-form lines start with phase 4).
PLAN_FIRST = 'batch 5'
PHASE_TABLE = {'1': ['batch 5'], '2': ['batch 6', 'batch 6b'], '2b': ['batch 6.5', 'batch 6.5b']}
PHASE_3_RANGE = ('batch 7', 'batch 22c')   # every per-batch.csv row from the first to the second, but those above
RUNGS_HEADER = ['batch', 'landing_commit', 'landing_utc', 'rung', 'phase', 'label']
RUNGS_TABLE = '| Rung | Slug | Branch head | Commit on `main` |'      # the header of a landing record's table of its rungs' commits
YARDSTICKS = os.path.join(RG, 'yardsticks.csv')                     # the cross-implementation step times; may be missing
YARDSTICKS_HEADER = ['program', 'step_ms', 'positions', 'measured_utc', 'report']
RUNG_PHASES = {'0', '1', '2', '2b', '3', '4', '5', '6', 'process'}   # 0: a rung that predates the plan of 2026-09-26


class Stop(Exception):
    pass


def stop(msg):
    raise Stop(msg)


def rel(p):
    return os.path.relpath(p, ROOT)


def git(*a):
    r = subprocess.run(('git',) + a, cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        stop('git %s failed: %s' % (' '.join(a), r.stderr.strip()))
    return r.stdout


def one(pattern, text, where, flags=0):
    ms = list(re.finditer(pattern, text, flags))
    if len(ms) != 1:
        stop('%s: expected one match of /%s/, found %d; its form changed, so the script stops rather than guess'
             % (where, pattern, len(ms)))
    return ms[0]


def day_month(iso, year=True):
    y, m, d = iso.split('-')
    return '%d %s%s' % (int(d), MONTHS[int(m) - 1], ' ' + y if year else '')


def section(text, heading_re, level):
    """The text under the first heading that matches, to the next heading of the same or a higher level."""
    m = one(r'^%s %s.*$' % ('#' * level, heading_re), text, 'PLAN.md, heading /%s/' % heading_re, re.M)
    rest = text[m.end():]
    n = re.search(r'^#{1,%d} ' % level, rest, re.M)
    return rest[:n.start()] if n else rest


def utc(commit):
    """The commit's time in UTC."""
    cdate = git('show', '-s', '--format=%cI', commit).strip()
    if not cdate:
        stop('commit %s is not in this repository' % commit)
    return datetime.fromisoformat(cdate).astimezone(timezone.utc)


def same_commit(a, b):
    return bool(a) and bool(b) and (a.startswith(b) or b.startswith(a))


def numbers_text(nums, ranges=True):
    """[1, 2, 3, 5] -> '1 to 3 and 5'; with ranges=False, '1, 2, 3 and 5'."""
    nums, items, i = sorted(nums), [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        items += ['%d to %d' % (nums[i], nums[j])] if ranges and j - i >= 2 else [str(n) for n in nums[i:j + 1]]
        i = j + 1
    return items[0] if len(items) == 1 else ', '.join(items[:-1]) + ' and ' + items[-1]


# ---------------------------------------------------------------- the values

def read_values(landing):
    v, src = {}, {}
    plan = open(PLAN, encoding='utf-8').read()
    stand = section(plan, r'Where we stand', 2)

    live = one(r'^- \*\*The live thread\.\*\* (.*)$', stand, 'PLAN.md, "Where we stand", the live thread', re.M).group(1)
    m = one(r'At the last landed gate, climb batch (\S+?)\'s \(`([0-9a-f]{7,40})`[^)]*\)', live, 'PLAN.md, the live thread\'s last landed gate')
    plan_last, plan_commit = m.group(1), m.group(2)
    v['batch'] = landing or plan_last
    current = v['batch'] == plan_last
    v['current'] = current
    if current:
        v['count_plan'] = int(one(r'the checker count (\d+)\b', live, 'PLAN.md, the live thread\'s checker count').group(1))
        v['distance_plan'] = int(one(r'the distance is (\d+)\b', live, 'PLAN.md, the live thread\'s distance').group(1))
    else:
        print('note: PLAN.md\'s "Where we stand" names climb batch %s as the last landed, not %s; its count and distance '
              'are not this landing\'s, so only the gate summary gives them' % (plan_last, v['batch']), file=sys.stderr)

    # the batch's line in the landed form, landed <date> at `<commit>`: in PLAN-history.md, under its landing, or in PLAN.md
    landed = landed_lines(plan)
    v['landed'] = landed
    if v['batch'] not in landed:
        stop('PLAN-history.md and PLAN.md: no line of climb batch %s in the landed form' % v['batch'])
    _, v['date'], v['commit'] = landed[v['batch']]
    if current and not same_commit(plan_commit, v['commit']):
        stop('PLAN.md gives climb batch %s two commits: %s ("Where we stand") and %s (its phase line)' % (v['batch'], plan_commit, v['commit']))
    cutc = utc(v['commit'])
    if cutc.strftime('%Y-%m-%d') != v['date']:
        stop('PLAN.md dates climb batch %s\'s landing %s, but its commit %s is of %s UTC' % (v['batch'], v['date'], v['commit'], cutc.isoformat()))
    v['landed_at'] = cutc.strftime('%Y-%m-%dT%H:%M:%SZ')
    summary_rel = 'explorations/compile-ladder/climb-batch-%s/gate/summary.txt' % v['batch']
    if not git('show', '--name-only', '--format=', v['commit'], '--', summary_rel).strip():
        stop('commit %s does not record %s, so it is not the gate\'s tables commit that landings.csv takes as the landing' % (v['commit'], summary_rel))

    # the phases: the "### Phase N." headings, and the preamble of "The phases" with its bullets "States." and "Interleaved."
    heads = re.findall(r'^### Phase (\d+[a-z]?)\. ', plan, re.M)
    v['phases'] = max(int(re.match(r'\d+', x).group()) for x in heads)
    phases_text = section(plan, r'The phases', 2)
    preamble = phases_text[:re.search(r'^### ', phases_text, re.M).start()]
    states = one(r'^- \*\*States\.\*\* (.*)$', preamble, 'PLAN.md, "The phases", the bullet "States."', re.M).group(1)
    entry = r'Phase (\d+[a-z]?), ([^:.]+): (done|active|open)(?:, ([^.]+))?\.'
    if not re.fullmatch(r'%s(?: %s)*' % (entry, entry), states):
        stop('PLAN.md, "The phases", the bullet "States.": not a run of "Phase N, NAME: done|active|open[, WORDS]." entries')
    v['states'] = {m.group(1): {'name': m.group(2), 'status': m.group(3), 'words': m.group(4)} for m in re.finditer(entry, states)}
    if sorted(v['states']) != sorted(heads) or len(re.findall(entry, states)) != len(heads):
        stop('PLAN.md: the bullet "States." names phases %s, the "### Phase N." headings %s; each phase must be named once'
             % (', '.join(re.findall(r'Phase (\S+),', states)), ', '.join(heads)))
    for sub in [p for p in v['states'] if not p.isdigit()]:
        base = re.match(r'\d+', sub).group()
        if v['states'][sub]['status'] != v['states'][base]['status']:
            stop('PLAN.md, "States.": phase %s is %s and phase %s %s; the block and the state file fold %s into %s and have no words for two states'
                 % (base, v['states'][base]['status'], sub, v['states'][sub]['status'], sub, base))
    if not any(s['status'] == 'active' for s in v['states'].values()):
        stop('PLAN.md, "States.": no phase is active; the block\'s form has no words for that')
    m = one(r'^- \*\*Interleaved\.\*\* Since (\d{4}-\d{2}-\d{2}) one batch can carry rungs of phases ([\d, ]+ and \d+)\.$',
            preamble, 'PLAN.md, "The phases", the bullet "Interleaved."', re.M)
    v['interleaved_since'] = m.group(1)
    v['interleaved'] = re.findall(r'\d+', m.group(2))
    if any(p not in v['states'] for p in v['interleaved']):
        stop('PLAN.md, "Interleaved." names a phase that "States." does not: %s' % ', '.join(v['interleaved']))

    # the gate summary
    summary = open(os.path.join(ROOT, summary_rel), encoding='utf-8').read()
    m = one(r'^# checker COUNT (SAME|DOWN|UP)\s+(?:\d+\s*->\s*)?(\d+)\b', summary, summary_rel + ', its COUNT line', re.M)
    v['count'] = int(m.group(2))
    m = one(r'^# distance DISTANCE (SAME|DOWN|UP)\s+(?:\d+\s*->\s*)?(\d+)\b', summary, summary_rel + ', its DISTANCE line', re.M)
    v['distance'] = int(m.group(2))
    for k in ('count', 'distance'):
        if current and v[k] != v[k + '_plan']:
            stop('the %s is %d in PLAN.md but %d in %s' % (k, v[k + '_plan'], v[k], summary_rel))
    walk = quick_checks(summary, 'microgpt-walk', summary_rel)
    # Two programs until climb batch 39 (C4 and the APL program), three from it (the Fable form of C5 too: tools/mg-run.sh).
    if len(walk) not in (2, 3):
        stop('%s has %d microgpt-walk checks, not two or three' % (summary_rel, len(walk)))
    if not all(ok for _, ok in walk):
        stop('the quick check under walk did not pass every program (%s); the block\'s form has words only for every program passing'
             % ', '.join('%s %s' % (p, 'passes' if ok else 'fails') for p, ok in walk))
    v['walk'] = walk
    # The compiled check: the commit stage's, report-only, since climb batch 41 (tools/mg-compiled.sh).
    comp = quick_checks(summary, 'microgpt-compiled', summary_rel)
    if not comp:
        stop('%s has no microgpt-compiled lines; the commit stage writes them since climb batch 41, and the block\'s form '
             'has no words for a landing without them' % summary_rel)
    m = one(r'^# microgpt-compiled all (\d+): .*\bpassed=(\d+) of (\d+)$', summary, summary_rel + ', its microgpt-compiled total', re.M)
    if (int(m.group(1)), int(m.group(3)), int(m.group(2))) != (len(comp), len(comp), sum(ok for _, ok in comp)):
        stop('%s: its microgpt-compiled total "%s" does not agree with its %d checks' % (summary_rel, m.group(0), len(comp)))
    v['compiled'] = comp
    rows = re.findall(r'^[^#\s][^\t\n]*\t(\d+)\t(\d+)\t(\d+)\t(\d+)$', summary, re.M)
    if not rows:
        stop('%s: no row of the suites\' table (suite, tests, failures, errors, skipped)' % summary_rel)
    v['tests'] = {'run': sum(int(r[0]) for r in rows), 'failed': sum(int(r[1]) + int(r[2]) for r in rows)}

    # the distance's open reading: phase 3's sentence on what the zero rests on
    if v['distance'] != 0:
        stop('the distance is %d; the block\'s form has words only for a distance of 0 under its reading' % v['distance'])
    p3 = section(plan, r'Phase 3\.', 3)
    # Two forms: the reading open for his word, or, since the queue's triage of 2026-11-23, landed and not consequential.
    if re.search(r'The zero over the fourteen rests on one reading, .*?landed, and not consequential', p3):
        v['reading_open'] = False
    else:
        m = one(r'The zero over the fourteen rests on (\w+) readings? he has not confirmed', p3, 'PLAN.md, phase 3\'s open reading')
        if NUMBER_WORDS.get(m.group(1)) != 1:
            stop('PLAN.md\'s phase 3 says the zero rests on "%s" readings; the block\'s form has words only for one' % m.group(1))
        v['reading_open'] = True

    # the speed: PLAN's bullet "Speed.", the steady compiled step against the pure-Java step
    m = one(r'^- \*\*Speed\.\*\* On climb batch (\S+?)\'s landed tree \(`([0-9a-f]{7,40})`\), microGPT\'s steady compiled training step '
            r'takes ([\d.]+) ms for C4 and ([\d.]+) ms for C5 at one thread \((F-\d+)\), against ([\d.]+) ms for the pure-Java step '
            r'with Adam \((F-\d+)\): about (\d+) and (\d+) times\b', stand, 'PLAN.md, "Where we stand", the bullet "Speed."', re.M)
    v['speed_batch'], c4, c5, java = m.group(1), float(m.group(3)), float(m.group(4)), float(m.group(6))
    if m.group(1) not in landed or not same_commit(landed[m.group(1)][2], m.group(2)):
        stop('PLAN.md, "Speed.": climb batch %s\'s landed tree `%s` is not that batch\'s landing in the landed form' % (m.group(1), m.group(2)))
    if (round(c4 / java), round(c5 / java)) != (int(m.group(8)), int(m.group(9))):
        stop('PLAN.md, "Speed.": %s and %s ms against %s ms are about %d and %d times, not %s and %s'
             % (c4, c5, java, round(c4 / java), round(c5 / java), m.group(8), m.group(9)))
    v['step_ms'] = {'c4': c4, 'c5': c5, 'java': java, 'facts': [m.group(5), m.group(7)]}
    v['times'] = (int(m.group(8)), int(m.group(9)))

    # the native bindings: F-32's count, in its body
    r = subprocess.run([FACTS_TOOL, 'F-32'], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        stop('facts-extract.sh F-32 failed: ' + r.stderr.strip())
    entry = one(r'^- F-32 \*\*(.*?)\*\*(.*)$', r.stdout, 'FACTS F-32, its entry', re.M)
    m = one(r'\b(\d+) of the one library\'s (\d+) live bindings(?:, [^,.]*,)? name a helper\.', entry.group(2), 'FACTS F-32, its count of the bindings')
    v['bindings'], v['bindings_of'] = int(m.group(1)), int(m.group(2))
    glue = one(r'[Tt]he other (\d+) name glue classes', entry.group(2), 'FACTS F-32, its glue classes')
    if v['bindings'] + int(glue.group(1)) != v['bindings_of']:
        stop('F-32: %d helpers and %s glue classes do not make %d' % (v['bindings'], glue.group(1), v['bindings_of']))

    # the landings before this one, for landings.csv: every batch with a landed line, by its commit's time
    when = {b: git('show', '-s', '--format=%ct', c).strip() for b, (_, _, c) in landed.items()}
    order = sorted(landed, key=lambda b: (int(when[b]), b))
    v['earlier'] = [(b, landed[b][2]) for b in order[:order.index(v['batch'])]]
    # PLAN's batch lines under "The phases", in its order: a line not in the landed form plans a batch
    lines = re.findall(r'^- \*\*Climb batch (\S+)\*\*, (.*)$', phases_text, re.M)

    # the next batch: the first that PLAN plans, in its order, whatever its subject; with none, "Next."'s opening sentence
    planned = [p for p in planned_batches(lines) if p['batch'] not in landed]
    v['next'] = planned[0] if planned else None
    v['planned'] = [p['batch'] for p in planned]
    if not planned:
        v['next_words'] = one(r'^- \*\*Next\.\*\* No batch is planned yet; the next is ([^;]+?), once the curator launches it\. ',
                              stand, 'PLAN.md, "Where we stand", the opening of "Next." with no batch planned', re.M).group(1)
    v['summary_rel'] = summary_rel
    return v


def quick_checks(summary, tag, where):
    """[(program, passed)] from a gate summary's '# TAG VERDICT:' and '# TAG rc=' lines, each VERDICT line followed by its
    rc line, as tools/mg-run.sh and tools/mg-compiled.sh write them; in PROGRAMS' order."""
    verdicts = re.findall(r'^# %s VERDICT: (.*)$' % tag, summary, re.M)
    rcs = re.findall(r'^# %s rc=(\d+) secs=\d+ (\w+) ' % tag, summary, re.M)
    if len(verdicts) != len(rcs):
        stop('%s has %d %s VERDICT lines and %d rc lines, not one of each per program' % (where, len(verdicts), tag, len(rcs)))
    known = dict(PROGRAMS)
    out = {}
    for verdict, (rc, prog) in zip(verdicts, rcs):
        if prog not in known or prog in out:
            stop('%s: a %s line names %s, which the block\'s form does not know or names twice' % (where, tag, prog))
        out[prog] = bool(re.fullmatch(r'(\d+) PASS, 0 FAIL of \1 -- ALL PASS', verdict)) and rc == '0'
    return [(p, out[p]) for p, _ in PROGRAMS if p in out]


# ---------------------------------------------------------------- the phases' batches and rungs

def read_rungs():
    """rungs.csv's rows, in its order, each a dict of RUNGS_HEADER's columns; None where the file is missing.  A header
    that is not RUNGS_HEADER, or a phase that is not one of RUNG_PHASES, stops the script."""
    if not os.path.exists(RUNGS):
        return None
    with open(RUNGS, encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header != RUNGS_HEADER:
            stop('%s\'s header is %s, not %s' % (rel(RUNGS), ','.join(header or []), ','.join(RUNGS_HEADER)))
        rows = [dict(zip(RUNGS_HEADER, r)) for r in reader if r]
    for r in rows:
        if r['phase'] not in RUNG_PHASES:
            stop('%s: rung %s of %s has the phase "%s", not one of %s' % (rel(RUNGS), r['rung'], r['batch'], r['phase'], ', '.join(sorted(RUNG_PHASES))))
    return rows


def read_yardsticks():
    """yardsticks.csv's rows, in its order, each {"program", "step_ms", "positions"} with the two numbers as numbers;
    None where the file is missing.  A header that is not YARDSTICKS_HEADER, an empty or repeated program, a step time
    or a position count that is not a positive number, a time that is not YYYY-MM-DDTHH:MMZ, or a report that is not a
    file of the repository stops the script."""
    if not os.path.exists(YARDSTICKS):
        return None
    with open(YARDSTICKS, encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header != YARDSTICKS_HEADER:
            stop('%s\'s header is %s, not %s' % (rel(YARDSTICKS), ','.join(header or []), ','.join(YARDSTICKS_HEADER)))
        rows = [r for r in reader if r]
    out, seen = [], set()
    num = lambda x: int(x) if re.fullmatch(r'\d+', x) else float(x) if re.fullmatch(r'\d+\.\d+', x) else None
    for r in rows:
        if len(r) != len(YARDSTICKS_HEADER):
            stop('%s: the row %s has %d cells, not %d' % (rel(YARDSTICKS), ','.join(r), len(r), len(YARDSTICKS_HEADER)))
        d = dict(zip(YARDSTICKS_HEADER, r))
        if not d['program'] or d['program'] in seen:
            stop('%s: the program "%s" is empty or repeated' % (rel(YARDSTICKS), d['program']))
        seen.add(d['program'])
        ms, pos = num(d['step_ms']), num(d['positions'])
        if not ms or not pos:
            stop('%s: %s\'s step_ms "%s" or positions "%s" is not a positive number' % (rel(YARDSTICKS), d['program'], d['step_ms'], d['positions']))
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?Z', d['measured_utc']):
            stop('%s: %s\'s measured_utc "%s" is not YYYY-MM-DDTHH:MMZ' % (rel(YARDSTICKS), d['program'], d['measured_utc']))
        if not os.path.isfile(os.path.join(ROOT, d['report'])):
            stop('%s: %s\'s report %s is not a file of the repository' % (rel(YARDSTICKS), d['program'], d['report']))
        out.append({'program': d['program'], 'step_ms': ms, 'positions': pos})
    return out


def phase_counts(v, rrows):
    """Each phase's batches and rungs for the state file.  The batches of the plan are per-batch.csv's rows and the
    landed-form lines landed no later than this landing; each has the phase it was planned under (the fixed table for
    phases 1 to 3, the landed-form line from phase 4 on).  Where rungs.csv covers every batch to this landing, a batch
    counts to each phase that one of its rungs is in, and a phase's rungs are its rows there; otherwise every rung count
    is null and each batch counts to the phase it was planned under.  The batches before the plan, and their rungs, count
    to no phase: a rung of phase 0 predates the plan.  Returns the counts, and the batches and the rungs before the plan.
    The README's "The state file" states these rules for the file's readers."""
    cutoff = datetime.strptime(v['landed_at'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
    rows = [r for r in csv.DictReader(open(PER_BATCH, encoding='utf-8'))]
    if not rows or list(rows[0])[:3] != ['batch', 'landing_commit', 'landing_utc']:
        stop('%s does not open with the columns batch, landing_commit, landing_utc' % rel(PER_BATCH))
    names = [r['batch'] for r in rows]
    for b in [PLAN_FIRST, *PHASE_3_RANGE] + [b for bs in PHASE_TABLE.values() for b in bs]:
        if names.count(b) != 1:
            stop('%s holds %d rows of %s, which the fixed table of phases 1 to 3 names' % (rel(PER_BATCH), names.count(b), b))
    first, lo, hi = names.index(PLAN_FIRST), names.index(PHASE_3_RANGE[0]), names.index(PHASE_3_RANGE[1])
    fixed = {b: p for p, bs in PHASE_TABLE.items() for b in bs}
    batches = []   # (name, commit, phase it was planned under or None before the plan)
    for i, r in enumerate(rows):
        t = datetime.strptime(r['landing_utc'], '%Y-%m-%d %H:%M:%SZ').replace(tzinfo=timezone.utc)
        if t > cutoff:
            continue
        b = r['batch']
        short = b[len('batch '):] if b.startswith('batch ') else None
        if i < first:
            ph = None
        elif b in fixed:
            ph = fixed[b]
        elif lo <= i <= hi:
            ph = '3'
        elif short in v['landed']:
            ph = str(v['landed'][short][0])
        else:
            stop('%s\'s row %s has no phase: neither the fixed table of phases 1 to 3 nor a line in the landed form names it'
                 % (rel(PER_BATCH), b))
        if short in v['landed'] and not same_commit(v['landed'][short][2], r['landing_commit']):
            stop('%s lands %s at %s, PLAN-history.md at %s' % (rel(PER_BATCH), b, r['landing_commit'], v['landed'][short][2]))
        batches.append((b, r['landing_commit'], ph))
    have = {b for b, _, _ in batches}
    for short, (ph, _, c) in v['landed'].items():   # a landing that per-batch.csv lacks yet, as before measure.py's run
        if 'batch ' + short not in have and utc(c) <= cutoff:
            batches.append(('batch ' + short, c, str(ph)))
    fold = lambda p: re.match(r'\d+', p).group()
    numbered = sorted({fold(p) for p in v['states']}, key=int)
    plan_batches = [(b, c, fold(ph)) for b, c, ph in batches if ph is not None]
    for b, c, ph in plan_batches:
        if ph not in numbered:
            stop('%s is planned under phase %s, which "States." does not name' % (b, ph))
    counts = {p: {'batches': sum(1 for _, _, ph in plan_batches if ph == p), 'rungs': None} for p in numbered}
    n_before = sum(1 for _, _, ph in batches if ph is None)
    if rrows is None:
        return counts, n_before, None
    by_batch = {}
    for r in rrows:
        match = [b for b, c, _ in batches if same_commit(c, r['landing_commit'])]
        if len(match) > 1:
            stop('%s: the landing commit %s of %s matches %d batches' % (rel(RUNGS), r['landing_commit'], r['batch'], len(match)))
        if match:
            by_batch.setdefault(match[0], []).append(r['phase'])
    if any(b not in by_batch for b, _, _ in batches):
        return counts, n_before, None
    early = [b for b, _, _ in plan_batches if '0' in by_batch[b]]
    if early:
        stop('%s gives the phase 0, before the plan, to a rung of %s, which landed under the plan' % (rel(RUNGS), ', '.join(early)))
    for p in numbered:
        counts[p]['batches'] = sum(1 for b, _, _ in plan_batches if any(fold(x) == p for x in by_batch[b] if x != 'process'))
        counts[p]['rungs'] = sum(1 for b, _, _ in plan_batches for x in by_batch[b] if x != 'process' and fold(x) == p)
    return counts, n_before, sum(len(by_batch[b]) for b, _, ph in batches if ph is None)


def still_running(v):
    """The state file's field "running" as it stands, where it names a batch that no landed line records: the next
    batch can start before the page is brought to the landing before it.  Else null: a landing ends its own run."""
    now = json.load(open(STATE, encoding='utf-8')).get('running') if os.path.exists(STATE) else None
    return now if now and now['batch'] not in v['landed'] else None


def state(v):
    """The state file: the schema of the widget session's handover, Proposal A (fortress-widget-handover-2026-12-15.md),
    with "rungs" beside each phase's "batches", "rungs_before_plan", and the array "rungs": every row of rungs.csv, in
    its order, its batch, rung, phase and label; and, where yardsticks.csv exists, the array "yardsticks": its rows, in
    its order, each program, step time in ms and positions a step."""
    rrows = read_rungs()
    counts, before, rungs_before = phase_counts(v, rrows)
    phases = []
    for p in sorted(counts, key=int):
        s = v['states'][p]
        name = s['name'] if s['name'].startswith('microGPT') else s['name'][:1].upper() + s['name'][1:]
        phases.append({'n': int(p), 'name': name, 'status': s['status'], 'batches': counts[p]['batches'], 'rungs': counts[p]['rungs']})
    tally = lambda checks: {'pass': sum(ok for _, ok in checks), 'of': len(checks)}
    yard = read_yardsticks()
    out = {
        'schema': 1,
        'batch': v['batch'],
        'landed_at': v['landed_at'],
        'commit': v['commit'][:9],
        'phases': phases,
        'batches_before_plan': before,
        'rungs_before_plan': rungs_before,
        'checker_count': v['count'],
        'distance': v['distance'],
        'bindings': {'both': v['bindings'], 'of': v['bindings_of']},
        'microgpt': {'walk': tally(v['walk']), 'compiled': tally(v['compiled'])},
        'tests': v['tests'],
        'step_ms': v['step_ms'],
        'next': v['next']['batch'] if v['next'] else None,
        'running': still_running(v),                                # a landing ends its own run; mark_running sets it
        'rungs': [{k: r[k] for k in ('batch', 'rung', 'phase', 'label')} for r in rrows or []],
    }
    if yard is not None:
        out['yardsticks'] = yard
    return out


def state_text(s):
    """The state file as JSON, one key a line, each phase and each note on a line of its own."""
    dumps = lambda x: json.dumps(x, ensure_ascii=False, separators=(', ', ': '))
    out, items = ['{'], list(s.items())
    for i, (k, val) in enumerate(items):
        comma = ',' if i < len(items) - 1 else ''
        if isinstance(val, list) and val and k != 'facts':
            out.append('  %s: [' % dumps(k))
            out += ['    %s%s' % (dumps(x), ',' if j < len(val) - 1 else '') for j, x in enumerate(val)]
            out.append('  ]' + comma)
        else:
            out.append('  %s: %s%s' % (dumps(k), dumps(val), comma))
    text = '\n'.join(out + ['}']) + '\n'
    if json.loads(text) != s:
        stop('the state file\'s text does not read back as its values')
    return text


# ---------------------------------------------------------------- the next batch

LANDED = re.compile(r'phase \d+\'s \w+ batch, landed \d{4}-\d{2}-\d{2} at `([0-9a-f]{7,40})`')
LANDED_LINE = re.compile(r'^- \*\*Climb batch (\S+)\*\*, phase (\d+)\'s (\w+) batch, landed (\d{4}-\d{2}-\d{2}) at `([0-9a-f]{7,40})`', re.M)


def landed_lines(plan):
    """{batch: (phase, date, commit)} from every line in the landed form in PLAN-history.md and PLAN.md.  A landing
    writes its batch's line into PLAN-history.md, and a line rewritten at a later landing stands there in each of its
    forms, so one batch can have several lines: they must agree on the phase, the date and the commit."""
    text = open(PLAN_HISTORY, encoding='utf-8').read() + '\n' + plan
    seen = {}
    for m in LANDED_LINE.finditer(text):
        b, key = m.group(1), (int(m.group(2)), m.group(4), m.group(5))
        k = seen.setdefault(b, key)
        if k[:2] != key[:2] or not same_commit(k[2], key[2]):
            stop('PLAN-history.md and PLAN.md give climb batch %s two landings: phase %d, %s at %s and phase %d, %s at %s'
                 % ((b,) + k + key))
        if len(key[2]) > len(k[2]):
            seen[b] = key
    return seen
RUN_2 = re.compile(r'\bIts run 2 is climb batch (\S+?)[,.;]')
RUN_OF = re.compile(r'run (\d+) of `coordinator/CLIMB-BATCH-(\S+?)\.md`')
RUN_WORDS = {2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth'}


def planned_batches(lines):
    """The batches that PLAN's batch lines under "The phases" plan, in PLAN's order, whatever their subject: each line not in
    the landed form, and each run 2 that a landed line there names ("Its run 2 is climb batch 35b, ...") while no line of that
    batch is in the landed form; the caller drops a batch that PLAN-history.md records as landed.  A batch planned both
    ways is one.  A planned line that says "run N of `coordinator/CLIMB-BATCH-M.md`" is run N of batch M.  Each is a
    dict: its name, the batch whose later run it is (or None) and the run's number, whether its own line records the
    curator's go, and where the script read it."""
    done = {b for b, t in lines if LANDED.match(t)}
    out = {}
    for b, t in lines:
        if not LANDED.match(t):
            p = out.setdefault(b, {'batch': b, 'run_of': None, 'go': False})
            p['go'] = bool(re.search(r'\bon (?:his|the same) go\b', t))
            p['source'] = 'its line not in the landed form'
            r = RUN_OF.match(t)
            if r and int(r.group(1)) > 1 and r.group(2) != b:
                p['run_of'], p['run'] = r.group(2), int(r.group(1))
        for r2 in RUN_2.findall(t) if LANDED.match(t) else []:
            if r2 not in done:
                p = out.setdefault(r2, {'batch': r2, 'run_of': None, 'go': False, 'source': ''})
                p['run_of'], p['run'] = b, 2
                p['source'] = 'climb batch %s\'s line: "Its run 2 is climb batch %s"' % (b, r2)
    return list(out.values())


def next_text(v):
    """The words of the bullet "Next": the planned batch, or, with none, the opening of PLAN's "Next."."""
    p = v['next']
    if not p:
        return 'no batch is planned yet; the next is %s, once the curator launches it.' % v['next_words']
    if p['run_of']:
        return 'batch %s, the %s run of batch %s.' % (p['batch'], RUN_WORDS.get(p.get('run', 2), 'next'), p['run_of'])
    if p['go']:
        return 'batch %s, which the curator has approved.' % p['batch']
    return 'batch %s, once the curator approves it.' % p['batch']


# ---------------------------------------------------------------- the block

def phase_text(v):
    """The bullet "Phase": the active phases, the highest first, with their words; the phases done and still to come;
    the interleaving.  Phase 2b folds into phase 2 (read_values checks that they agree)."""
    st = {p: s for p, s in v['states'].items() if p.isdigit()}
    active = sorted((p for p, s in st.items() if s['status'] == 'active'), key=int, reverse=True)
    part = lambda p, lead: (lead % (p, st[p]['name'])) + (', ' + st[p]['words'] if st[p]['words'] else '')
    clauses = [part(active[0], '%%s of %d, %%s, is active' % v['phases'])]
    clauses += [part(p, 'so is %s, %s') for p in active[1:]]
    for status, one_word, many in (('done', 'phase %s is done', 'phases %s are done'),
                                   ('open', 'phase %s is still to come', 'phases %s are still to come')):
        ps = [int(p) for p, s in st.items() if s['status'] == status]
        if ps:
            clauses.append((one_word if len(ps) == 1 else many) % numbers_text(ps))
    return '%s. Since %s one batch can carry work of phases %s.' % (
        '; '.join(clauses), day_month(v['interleaved_since'], year=False), numbers_text([int(p) for p in v['interleaved']], ranges=False))


def checks_text(checks, how):
    names = dict(PROGRAMS)
    passed = [names[p] for p, ok in checks if ok]
    failed = [names[p] for p, ok in checks if not ok]
    listing = lambda xs: xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]
    if not failed:
        return '%s, %s pass%s the quick check.' % (how, listing(passed), '' if len(passed) > 1 else 'es')
    if not passed:
        return '%s, %s fail%s the quick check.' % (how, listing(failed), '' if len(failed) > 1 else 's')
    return '%s, %s pass%s the quick check, and %s fail%s it.' % (how, listing(passed), '' if len(passed) > 1 else 'es',
                                                                 listing(failed), '' if len(failed) > 1 else 's')


def block(v):
    heading = 'Where it stands, at the landing of batch %s on %s' % (v['batch'], day_month(v['date']))
    s = v['step_ms']
    texts = [
        phase_text(v),
        '%d.' % v['count'],
        ('%d, under one reading that the curator has still to decide (section 5, phase 3).' if v.get('reading_open', True)
         else '%d, under one reading that landed at its default (section 5, phase 3).') % v['distance'],
        '%d of %d.' % (v['bindings'], v['bindings_of']),
        ('the flat program, the APL program and the Fable form of C5 pass the quick check.' if len(v['walk']) == 3
         else 'the flat and the APL program pass the quick check.'),
        checks_text(v['compiled'], 'compiled against the library'),
        'compiled, a training step takes %s ms for the flat program and %s ms for C5 at one thread, against %s ms in plain Java: '
        'about %d and %d times as long, measured at batch %s.' % (s['c4'], s['c5'], s['java'], v['times'][0], v['times'][1], v['speed_batch']),
        next_text(v),
    ]
    md = '\n'.join(['**%s**' % heading, ''] + ['- **%s:** %s' % (l, t) for l, t in zip(LABELS, texts)])
    e = lambda s: html.escape(s, quote=False)
    ht = '\n'.join(['<p><strong>%s</strong></p>' % e(heading), '<ul>'] +
                   ['<li><strong>%s:</strong> %s</li>' % (e(l), e(t)) for l, t in zip(LABELS, texts)] + ['</ul>'])
    return md, ht


def current_block(path):
    text = open(path, encoding='utf-8').read()
    if text.count(BEGIN) != 1 or text.count(END) != 1 or text.index(BEGIN) > text.index(END):
        stop('%s must hold %s and %s once each, in that order' % (rel(path), BEGIN, END))
    a = text.index(BEGIN) + len(BEGIN)
    return text, a, text.index(END)


def check_form(path, inner, is_html):
    """The block now in the file has the fixed form: the heading line and the labelled bullets, LABELS' or, before
    the restatement of 2026-12-15, LABELS_BEFORE's."""
    if is_html:
        heads = re.findall(r'^<p><strong>Where it stands, at the landing of batch \S+ on [^<]+</strong></p>$', inner, re.M)
        labels = re.findall(r'^<li><strong>([^<]+):</strong> ', inner, re.M)
    else:
        heads = re.findall(r'^\*\*Where it stands, at the landing of batch \S+ on .+\*\*$', inner, re.M)
        labels = re.findall(r'^- \*\*(.+?):\*\* ', inner, re.M)
    if len(heads) != 1 or [html.unescape(x) for x in labels] not in (LABELS, LABELS_BEFORE):
        stop('the block in %s is not in the fixed form (a heading line, then the bullets %s); the script stops' % (rel(path), ', '.join(LABELS)))


# ---------------------------------------------------------------- the chart's row

def landing_row(batch, commit, run_start, earlier=False):
    """The row of a landing that landings.csv lacks, or None; an earlier landing's row takes its run start only from base."""
    rows = list(csv.DictReader(open(LANDINGS, encoding='utf-8')))
    name = 'batch %s' % batch
    have = [r for r in rows if r['batch'] == name]
    if have:
        lc = have[0]['landing_commit']
        if not (commit.startswith(lc) or lc.startswith(commit)):
            stop('landings.csv has %s at %s, but PLAN.md lands it at %s' % (name, lc, commit))
        return None
    if earlier and run_start not in (None, 'base'):
        stop('landings.csv has no row for %s, which PLAN.md lands before this landing, and --run-start\'s time is this landing\'s: '
             'give --run-start base, or add that row first with --landing %s --run-start T' % (name, batch))
    summary_rel = 'explorations/compile-ladder/climb-batch-%s/gate/summary.txt' % batch
    if earlier and not git('show', '--name-only', '--format=', commit, '--', summary_rel).strip():
        stop('commit %s, PLAN.md\'s landing of climb batch %s, does not record %s, so it is not the gate\'s tables commit' % (commit, batch, summary_rel))
    rec = os.path.join(EXP, 'compile-ladder', 'climb-batch-%s' % batch, 'RECORD.md')
    text = open(rec, encoding='utf-8').read()
    # The table is found by its header, which every record since climb batch 36 has once: no brief names the heading over
    # it, which was "The landed commits" to climb batch 44 and is "The commits, in their order" in climb batch 44b's.
    tab = one(r'^%s\n\|[-|]+\|\n((?:\|.*\|\n)+)' % re.escape(RUNGS_TABLE), text, rel(rec) + ', the table of the rungs and their commits', re.M).group(1)
    commits = re.findall(r'^\|.*\| `([0-9a-f]{7,40})` \|$', tab, re.M)
    if len(commits) != tab.count('\n'):
        stop('%s: %d of the %d rows of the rungs\' table end in a commit' % (rel(rec), len(commits), tab.count('\n')))
    note = ('landing = the gate\'s tables commit; run start = %s; rungs\' commits from compile-ladder/climb-batch-%s/RECORD.md')
    if run_start is None:
        stop('landings.csv has no row for %s; its run start is its first agent\'s first line in the run\'s transcripts, which '
             'the record does not hold: give it with --run-start YYYY-MM-DDTHH:MM, or --run-start base for the time of the '
             'gather record\'s base commit' % name)
    if run_start == 'base':
        # The gather record names its base in one of three forms: "from the base `X`"; since climb
        # batch 35, in its preconditions, "and `X` is an ancestor of `HEAD`"; or, as climb batch 38c's
        # does, in its opening, "cut from `X`".
        base = one(r'(?:from the base `([0-9a-f]{7,40})`|and `([0-9a-f]{7,40})` is an ancestor of `HEAD`|cut from `([0-9a-f]{7,40})`)',
                   text, rel(rec) + ', its base')
        base = base.group(1) or base.group(2) or base.group(3)
        start = utc(base).strftime('%Y-%m-%dT%H:%M')
        how = 'the time of the gather record\'s base commit %s' % base[:9]
    else:
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}', run_start):
            stop('--run-start takes YYYY-MM-DDTHH:MM (UTC) or base')
        start, how = run_start, 'its first agent\'s first line (the run\'s transcripts)'
    return [name, start, commit[:9], ' '.join(c[:9] for c in commits), note % (how, batch)]


# ---------------------------------------------------------------- the chart's alt text

def alt_match(text):
    ms = list(ALT.finditer(text))
    if len(ms) != 1:
        stop('%s: expected one <img src="record-growth.png"> whose alt text reads "commit by commit from MM-DD to MM-DD", found %d'
             % (rel(PAGE_HTML), len(ms)))
    return ms[0]


def data_last_day():
    """The last commit's UTC day in series.csv, as MM-DD (the day chart.py's title ends with)."""
    rows = list(csv.DictReader(open(DATA[0], encoding='utf-8')))
    if not rows or not re.match(r'\d{4}-\d{2}-\d{2} ', rows[-1]['utc']):
        stop('%s has no last row with a UTC time' % rel(DATA[0]))
    return rows[-1]['utc'][5:10]


def rewrite_alt():
    """Set the alt text's last day to the data's; nothing else of the file changes.  Returns (was, now)."""
    text = open(PAGE_HTML, encoding='utf-8').read()
    m, last = alt_match(text), data_last_day()
    if m.group(2) != last:
        with open(PAGE_HTML, 'w', encoding='utf-8', newline='') as f:
            f.write(text[:m.start(2)] + last + text[m.end(2):])
    return m.group(2), last


# ---------------------------------------------------------------- the Pages copy

INDEX_LINK = re.compile(r'<p><a href="([^"]+)">[^<]*</a></p>')


def index_links():
    """The body lines of docs/index.html other than the revival page's link, in the file's order: the links that
    other pages' commits added by hand (the microGPT walk-through's, 89db279cfb), which each run keeps. A body line
    that is not such a link stops the script, rather than be dropped."""
    path = PAGES_FILES[3]
    if not os.path.exists(path):
        return []
    text = open(path, encoding='utf-8').read()
    m = re.search(r'<body>\n(.*)</body>\n', text, re.S)
    if not m:
        stop('%s has no <body> on lines of its own; the script keeps the links between them' % rel(path))
    keep = []
    for line in m.group(1).splitlines():
        lm = INDEX_LINK.fullmatch(line)
        if not lm:
            stop('%s: the body line %r is not a <p><a href="...">...</a></p> link, the one form the script keeps'
                 % (rel(path), line))
        if lm.group(1) != 'revival-story/':
            keep.append(line)
    return keep


def write_pages():
    """docs/revival-story/index.html: the page's HTML, which the artifact service wraps, as a whole document,
    its <title> in the head and the rest of the file, unchanged, as the body; the chart beside it; the state file
    beside them, copied from record-growth/state.json; docs/.nojekyll; docs/index.html, a refresh to revival-story/
    and its link, then every other link that the file already holds (index_links)."""
    text = open(PAGE_HTML, encoding='utf-8').read()
    m = re.match(r'<title>([^<]*)</title>\n?', text)
    if not m or text.count('<title>') != 1:
        stop('%s does not open with its one <title>; the Pages copy takes its title from there' % rel(PAGE_HTML))
    if not os.path.exists(STATE):
        stop('%s is missing; a run without --pages writes it first' % rel(STATE))
    doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           '<title>%s</title>\n</head>\n<body>\n%s%s</body>\n</html>\n'
           % (m.group(1), text[m.end():], '' if text.endswith('\n') else '\n'))
    index = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
             '<meta http-equiv="refresh" content="0; url=revival-story/">\n<title>%s</title>\n</head>\n'
             '<body>\n<p><a href="revival-story/">%s</a></p>\n%s</body>\n</html>\n'
             % (m.group(1), m.group(1), ''.join(line + '\n' for line in index_links())))
    os.makedirs(PAGES_DIR, exist_ok=True)
    for path, content in ((PAGES_HTML, doc), (PAGES_FILES[2], ''), (PAGES_FILES[3], index)):
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(content)
    shutil.copyfile(CHART, PAGES_CHART)
    shutil.copyfile(STATE, PAGES_STATE)


# ---------------------------------------------------------------- main

def mark_running(batch, rungs):
    """The field "running" alone, in the state file and its Pages copy: the batch in progress, or null for "none"."""
    was = open(STATE, encoding='utf-8').read()
    if not os.path.exists(PAGES_STATE) or open(PAGES_STATE, encoding='utf-8').read() != was:
        stop('%s is not the copy of %s: run --pages first' % (rel(PAGES_STATE), rel(STATE)))
    s = json.loads(was)
    if state_text(s) != was:
        stop('%s is not in the form that this script writes, so more than the one field would change' % rel(STATE))
    now = None if batch == 'none' else {'batch': batch, 'rungs': rungs, 'since': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
    out = {}
    for k, val in s.items():
        if k != 'running':
            out[k] = val
        if k == 'next':
            out['running'] = now
    text = state_text(out)
    for p in (STATE, PAGES_STATE):
        open(p, 'w', encoding='utf-8').write(text)
    print('"running" is %s in:' % json.dumps(now))
    print('  %s\n  %s' % (rel(STATE), rel(PAGES_STATE)))
    print('Commit both with the launch commit, before the run starts, and push main.' if now else 'Commit both, and push main.')


def digest(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else None


def main():
    ap = argparse.ArgumentParser(description='Keep the revival page\'s "Where it stands" block and its state file current at a landing.')
    ap.add_argument('--check', action='store_true', help='read the values and print the block and the state file; change no file')
    ap.add_argument('--landing', metavar='N', help='the landed batch as the record names it, such as 31b (default: the last that PLAN.md names)')
    ap.add_argument('--run-start', metavar='T', help='the run start for a new landings.csv row: YYYY-MM-DDTHH:MM UTC, or base')
    ap.add_argument('--pages', action='store_true', help='write only the GitHub Pages copy from the HTML, the chart and the state file as they are')
    ap.add_argument('--running', metavar='N', help='write only that climb batch N is in progress; "none" for a run that is given up')
    ap.add_argument('--rungs', metavar='K', type=int, help='with --running N: the number of its rungs')
    a = ap.parse_args()
    if a.running:
        if (a.running == 'none') != (a.rungs is None) or a.rungs is not None and a.rungs < 1 or not re.fullmatch(r'none|\d+[a-z]?', a.running):
            stop('--running N --rungs K, with N as 44 or 44b, or --running none')
        return mark_running(a.running, a.rungs)
    if a.rungs is not None:
        stop('--rungs goes with --running')
    if a.pages:
        before = {p: digest(p) for p in PAGES_FILES}
        write_pages()
        for p in PAGES_FILES:
            print('  %-50s %s' % (rel(p), 'changed' if digest(p) != before[p] else 'unchanged'))
        print('The Pages copy is served at %s once main is pushed.' % PAGES_URL)
        return
    v = read_values(a.landing)
    md, ht = block(v)
    tally = lambda checks: '%d of %d' % (sum(ok for _, ok in checks), len(checks))

    print('Values for climb batch %s:' % v['batch'])
    print('  landing          %s on %s, %s (PLAN.md, the live thread; climb batch %s\'s line in the landed form, PLAN-history.md; git)' % (v['commit'], v['date'], v['landed_at'], v['batch']))
    print('  phases           %s of %d; interleaved since %s: %s (PLAN.md, "The phases": "States.", "Interleaved.", the "### Phase N." headings)'
          % ('; '.join('%s %s' % (p, s['status']) for p, s in v['states'].items()), v['phases'], v['interleaved_since'], ', '.join(v['interleaved'])))
    print('  checker count    %d (%s, COUNT; PLAN.md)' % (v['count'], v['summary_rel']))
    print('  distance         %d, %s (%s, DISTANCE; PLAN.md; phase 3\'s reading)' % (v['distance'], 'one open reading' if v.get('reading_open', True) else 'its one reading landed', v['summary_rel']))
    print('  native bindings  %d of %d (FACTS F-32, its count of the bindings)' % (v['bindings'], v['bindings_of']))
    print('  microGPT walk    %s quick checks pass (%s, # microgpt-walk)' % (tally(v['walk']), v['summary_rel']))
    print('  microGPT compiled %s quick checks pass (%s, # microgpt-compiled)' % (tally(v['compiled']), v['summary_rel']))
    print('  tests            %d run, %d failed (%s, the suites\' table)' % (v['tests']['run'], v['tests']['failed'], v['summary_rel']))
    print('  speed            %s and %s ms (C4, C5) against %s ms (Java), about %d and %d times, at batch %s (PLAN.md, "Speed."; %s)'
          % (v['step_ms']['c4'], v['step_ms']['c5'], v['step_ms']['java'], v['times'][0], v['times'][1], v['speed_batch'], ', '.join(v['step_ms']['facts'])))
    print('  next             %s' % ('batch %s (PLAN.md, "The phases", %s%s)' % (v['next']['batch'], v['next']['source'],
                                     '; then %s' % ', '.join(v['planned'][1:]) if len(v['planned']) > 1 else '') if v['next']
                                     else 'none planned; the next is %s (PLAN.md, "Next.")' % v['next_words']))
    print()
    print(BEGIN); print(md); print(END)
    print()

    files = [(PAGE_MD, md, False), (PAGE_HTML, ht, True)]
    for path, new, is_html in files:
        text, s, e = current_block(path)
        check_form(path, text[s:e], is_html)
        same = text[s:e].strip('\n') == new
        print('%s: the block %s' % (rel(path), 'is the same, word for word' if same else 'differs and would be rewritten'))
    m = alt_match(open(PAGE_HTML, encoding='utf-8').read())
    print('%s: the chart\'s alt text runs to %s; %s ends at %s' % (rel(PAGE_HTML), m.group(2), os.path.basename(DATA[0]), data_last_day()))
    # the rows that landings.csv lacks: PLAN's earlier landings first, in its order, then this landing's
    # (--check reads them too, so that a record whose form changed shows before the run; without --run-start, at the base)
    start = a.run_start or ('base' if a.check else None)
    add = [r for r in [landing_row(b, c, start, earlier=True) for b, c in v['earlier']] + [landing_row(v['batch'], v['commit'], start)] if r]
    if a.check:
        st = state_text(state(v))
        print()
        print(st, end='')
        for path in (STATE, PAGES_STATE):
            have = open(path, encoding='utf-8').read() if os.path.exists(path) else None
            print('%s: %s' % (rel(path), 'is missing; the run writes it' if have is None else
                              'is the same, byte for byte' if have == st else 'differs and would be rewritten'))
        for row in add:
            print('%s: has no row for %s; the run adds it, at --run-start base: %s' % (rel(LANDINGS), row[0], ','.join(row)))
        if not add:
            print('%s: has the row of batch %s and of each landing before it' % (rel(LANDINGS), v['batch']))
        print('--check: no file changed.')
        return

    tracked = [PAGE_MD, PAGE_HTML, LANDINGS, CHART, STATE] + DATA + PAGES_FILES
    before = {p: digest(p) for p in tracked}
    for path, new, _ in files:
        text, s, e = current_block(path)
        out = text[:s] + '\n' + new + '\n' + text[e:]
        if out != text:
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(out)
    for row in add:
        with open(LANDINGS, 'a', encoding='utf-8', newline='') as f:
            csv.writer(f, lineterminator='\n').writerow(row)
        print('%s: added %s' % (rel(LANDINGS), ','.join(row)))
    for script in ('measure.py', 'chart.py'):
        r = subprocess.run([sys.executable, os.path.join(RG, script)], cwd=ROOT, capture_output=True, text=True)
        sys.stdout.write(''.join('  %s: %s\n' % (script, ln) for ln in r.stdout.splitlines()))
        if r.returncode:
            sys.stderr.write(r.stderr)
            stop('%s failed (rc %d)' % (script, r.returncode))
    # the state file, after measure.py, so that per-batch.csv holds this landing
    st = state_text(state(v))
    if not os.path.exists(STATE) or open(STATE, encoding='utf-8').read() != st:
        with open(STATE, 'w', encoding='utf-8', newline='') as f:
            f.write(st)

    old, last = rewrite_alt()
    if old != last:
        print('%s: the chart\'s alt text now runs to %s (was %s)' % (rel(PAGE_HTML), last, old))
    write_pages()
    print()
    print('Changed:')
    for p in tracked:
        print('  %-75s %s' % (rel(p), 'changed' if digest(p) != before[p] else 'unchanged'))
    paths = [rel(p) for p in (PAGE_MD, PAGE_HTML, LANDINGS, CHART, STATE, PAGES_HTML, PAGES_CHART, PAGES_STATE)]
    print()
    print('The coordinator then runs, from the repository root:')
    print('  1. git add -- %s && git commit -m "Revival page: where it stands at the landing of climb batch %s, the record chart and the state file regenerated" -- %s'
          % (' '.join(paths), v['batch'], ' '.join(paths)))
    print('     (with the footer of the fortress-repo skill\'s committing part; measure.py also rewrote its data, %s: name them too to keep the chart\'s data with it)'
          % ', '.join(os.path.basename(p) for p in DATA))
    print('  2. Artifact publish, url %s, file_path %s, files {"record-growth.png": "%s"}' % (PAGE_URL, rel(PAGE_HTML), rel(CHART)))
    print('  (the Pages copy, %s, with state.json, is served at %s once main is pushed)' % (rel(PAGES_DIR), PAGES_URL))


if __name__ == '__main__':
    try:
        main()
    except Stop as s:
        print('update.py stops: %s' % s, file=sys.stderr)
        sys.exit(2)
