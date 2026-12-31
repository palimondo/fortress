#!/usr/bin/env python3
"""Keep the revival page's "Where it stands" block and its state file current at a landing.

    python3 explorations/coordinator/tools/revival-page/update.py [--check] [--landing N] [--run-start T]

Reads every value from the record (the batches' lines in the landed form in PLAN-history.md, the
batch's gate summary, PLAN.md's two tables and its bullets of planned batches, FACTS' F-32,
record-growth/per-batch.csv and, where they exist, record-growth/rungs.csv and yardsticks.csv), rewrites the block
between <!-- stand:begin --> and <!-- stand:end --> in revival-story.md and revival-story.html
in its fixed form, writes the state file record-growth/state.json, adds to
record-growth/landings.csv each missing row, the landing's and that of each landing that a
landed line records before it, and to record-growth/rungs.csv the rungs of each of these that
it lacks, runs record-growth/measure.py and chart.py, and sets the end of
the date range in the HTML's chart alt text to the data's last day; then it writes the GitHub
Pages copy (docs/revival-story/ with state.json, and docs/index.html, which keeps every other
page's link that it holds).  --pages writes only that copy.  With --check it reads the values
and prints the block and the state file it would write, and changes no file.  With
--running N --rungs K, before a launch, it writes only the field "running" of the state file and
of its Pages copy: that climb batch N is in progress, with K rungs, since now.  A landing's run
sets that field to null, unless it names a later batch that is in progress already, and --running none
does it for a run that is given up.  It never
publishes: it prints the commit and the republish that the coordinator then runs.

No value is taken from the wording of a sentence of PLAN.md.  A value that its source does not
give is not guessed and does not stop the run: its bullet on the page says that it could not be
read, its key in the state file is null, and the log and the commit's subject name it.  The
script stops only where it cannot tell which landing it writes about, or cannot write its files.
The README beside this script names the source of each value.
"""
import argparse, csv, hashlib, html, itertools, json, os, re, shutil, subprocess, sys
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
RUNGS = os.path.join(RG, 'rungs.csv')                               # may be missing; a run adds a landing's rungs
BATCH_SCRIPT = 'explorations/coordinator/climb-batch-workflow.js'   # at a landing's commit, it holds the batch's manifest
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
# What a bullet says when its source does not give its value.
UNREAD = 'not shown: the script that writes this block could not read it in the record.'
COUNTS = 'the phases\' batches and rungs'                            # the log's name for these values of the state file
# PLAN.md's two tables for this script, each found by its columns, wherever it stands.
PHASES_TABLE = ['Phase', 'Name', 'State', 'In words']
SPEED_TABLE = ['Climb batch', 'C4', 'C5', 'Java', 'Facts']
BATCH = r'\d+(?:\.\d+)?[a-z]?'                                     # a batch's name, as 45, 45b or 6.5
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
RUNG_PHASES = {'0', '1', '2', '2b', '3', '4', '5', '6', '7', 'process'}   # 0: a rung that predates the plan of 2026-09-26


class Stop(Exception):
    pass


class Unread(Stop):
    """A source that is there, in a form that does not give the value."""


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
        raise Unread('%s: expected one match of /%s/, found %d; its form changed, and the script does not guess'
                     % (where, pattern, len(ms)))
    return ms[0]


def table(text, columns, where):
    """The rows of the one table with these columns, each a list of its cells."""
    cells = lambda ln: [c.strip() for c in ln.strip()[1:-1].split('|')] if re.match(r'\s*\|.*\|\s*$', ln) else None
    lines = [cells(ln) for ln in text.split('\n')]
    at = [i for i, c in enumerate(lines) if c == columns]
    if len(at) != 1:
        raise Unread('%s: expected one table with the columns %s, found %d' % (where, ', '.join(columns), len(at)))
    rows = list(itertools.takewhile(bool, lines[at[0] + 2:]))
    if not rows or any(len(r) != len(columns) for r in rows):
        raise Unread('%s: the table with the columns %s has no rows, or a row with another number of cells' % (where, ', '.join(columns)))
    return rows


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
    plan = open(PLAN, encoding='utf-8').read()

    # the landing: the batch's line in the landed form, landed <date> at `<commit>`, which its record landing writes
    # into PLAN-history.md; without --landing, the last of them by its commit's time
    landed = landed_lines(plan)
    when = {b: git('show', '-s', '--format=%ct', c).strip() for b, (_, _, c) in landed.items()}
    order = sorted(landed, key=lambda b: (int(when[b]), b))
    v = {'landed': landed, 'batch': landing or order[-1], 'unread': {}}
    if v['batch'] not in landed:
        stop('PLAN-history.md and PLAN.md: no line of climb batch %s in the landed form' % v['batch'])
    v['earlier'] = [(b, landed[b][2]) for b in order[:order.index(v['batch'])]]
    _, v['date'], v['commit'] = landed[v['batch']]
    cutc = utc(v['commit'])
    if cutc.strftime('%Y-%m-%d') != v['date']:
        stop('PLAN-history.md dates climb batch %s\'s landing %s, but its commit %s is of %s UTC' % (v['batch'], v['date'], v['commit'], cutc.isoformat()))
    v['landed_at'] = cutc.strftime('%Y-%m-%dT%H:%M:%SZ')
    v['summary_rel'] = where = 'explorations/compile-ladder/climb-batch-%s/gate/summary.txt' % v['batch']
    if not git('show', '--name-only', '--format=', v['commit'], '--', where).strip():
        stop('commit %s does not record %s, so it is not the gate\'s tables commit that landings.csv takes as the landing' % (v['commit'], where))
    summary = open(os.path.join(ROOT, where), encoding='utf-8').read()

    # the block's bullets, and the tests for the state file: one that cannot be read costs itself, not the run
    measure = lambda name: int(one(r'^# %s (?:SAME|DOWN|UP)\s+(?:\d+\s*->\s*)?(\d+)\b' % name, summary, where, re.M).group(1))
    for label, read in [
            ('Phase', lambda: read_phases(plan)),
            ('Checker count', lambda: {'count': measure('checker COUNT')}),
            ('Distance', lambda: {'distance': measure('distance DISTANCE')}),
            (LABELS[3], read_bindings),
            ('microGPT under the interpreter', lambda: {'walk': quick_checks(summary, 'microgpt-walk', where)}),
            ('microGPT on the compiler', lambda: {'compiled': read_compiled(summary, where)}),
            ('Speed', lambda: read_speed(plan, landed)),
            ('Next', lambda: read_next(plan, landed)),
            ('Tests', lambda: {'tests': read_tests(summary, where)})]:
        try:
            v.update(read())
        except Stop as s:
            v['unread'][label] = str(s)
    return v


def read_phases(plan):
    """The phases by PLAN's table of them: each "### Phase N." heading in one row, a sub-phase such as 2b in the state
    of its phase, since the block and the state file fold it in."""
    where = 'PLAN.md, the table of the phases'
    states = {}
    for n, name, status, words in table(plan, PHASES_TABLE, where):
        if n in states or not name or status not in ('done', 'active', 'open'):
            stop('%s: the row of phase %s is its second, has no name, or has a state other than done, active or open: "%s"' % (where, n, status))
        states[n] = {'name': name, 'status': status, 'words': words}
    heads = re.findall(r'^### Phase (\d+[a-z]?)\. ', plan, re.M)
    if sorted(states) != sorted(heads):
        stop('%s has the phases %s, the "### Phase N." headings %s' % (where, ', '.join(states), ', '.join(heads)))
    for sub in [p for p in states if not p.isdigit()]:
        base = re.match(r'\d+', sub).group()
        if states[sub]['status'] != states[base]['status']:
            stop('%s: phase %s is %s and phase %s %s, and the page shows them as one' % (where, base, states[base]['status'], sub, states[sub]['status']))
    return {'states': states, 'phases': max(int(p) for p in states if p.isdigit())}


def read_compiled(summary, where):
    """The commit stage's compiled checks, report-only, since climb batch 41 (tools/mg-compiled.sh)."""
    comp = quick_checks(summary, 'microgpt-compiled', where)
    m = one(r'^# microgpt-compiled all (\d+): .*\bpassed=(\d+) of (\d+)$', summary, where + ', its microgpt-compiled total', re.M)
    if (int(m.group(1)), int(m.group(3)), int(m.group(2))) != (len(comp), len(comp), sum(ok for _, ok in comp)):
        stop('%s: its microgpt-compiled total "%s" does not agree with its %d checks' % (where, m.group(0), len(comp)))
    return comp


def read_tests(summary, where):
    rows = re.findall(r'^[^#\s][^\t\n]*\t(\d+)\t(\d+)\t(\d+)\t(\d+)$', summary, re.M)
    if not rows:
        stop('%s: no row of the suites\' table (suite, tests, failures, errors, skipped)' % where)
    return {'run': sum(int(r[0]) for r in rows), 'failed': sum(int(r[1]) + int(r[2]) for r in rows)}


def read_speed(plan, landed):
    """The steady compiled training step against the pure-Java step, in ms: the last row of PLAN's table of them."""
    where = 'PLAN.md, the table of the training step'
    batch, c4, c5, java, facts = table(plan, SPEED_TABLE, where)[-1]
    m = re.fullmatch(r'(%s) \(`([0-9a-f]{7,40})`\)' % BATCH, batch)
    if not m or m.group(1) not in landed or not same_commit(landed[m.group(1)][2], m.group(2)):
        stop('%s: "%s" is not a batch with its landing\'s commit, as 41 (`b8fccfd90d`)' % (where, batch))
    if not all(re.fullmatch(r'\d+(?:\.\d+)?', x) and float(x) for x in (c4, c5, java)):
        stop('%s: %s, %s and %s are not three times in ms' % (where, c4, c5, java))
    c4, c5, java = float(c4), float(c5), float(java)
    return {'speed_batch': m.group(1), 'times': (round(c4 / java), round(c5 / java)),
            'step_ms': {'c4': c4, 'c5': c5, 'java': java, 'facts': re.findall(r'F-\d+', facts)}}


def read_bindings():
    """F-32's count, in its body."""
    r = subprocess.run([FACTS_TOOL, 'F-32'], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        stop('facts-extract.sh F-32 failed: ' + r.stderr.strip())
    entry = one(r'^- F-32 \*\*(.*?)\*\*(.*)$', r.stdout, 'FACTS F-32, its entry', re.M)
    m = one(r'\b(\d+) of the one library\'s (\d+) live bindings(?:, [^,.]*,)? name a helper\.', entry.group(2), 'FACTS F-32, its count of the bindings')
    n, of = int(m.group(1)), int(m.group(2))
    glue = one(r'[Tt]he other (\d+) name glue classes', entry.group(2), 'FACTS F-32, its glue classes')
    if n + int(glue.group(1)) != of:
        stop('F-32: %d helpers and %s glue classes do not make %d' % (n, glue.group(1), of))
    return {'bindings': n, 'bindings_of': of}


def read_next(plan, landed):
    """The planned batches, by their numbers alone: under "The phases", the bullets that open with a bold "Climb batch N";
    where none does, the batches that the bullet "Next." names; of either, those that no landed line records.  Whether the
    curator has approved one is told only in words, so the page doesn't say it."""
    names = lambda text: sorted({b for b in re.findall(BATCH, text) if b not in landed}, key=lambda b: (float(b.rstrip('abcdefgh')), b))
    bullets = re.findall(r"^\s*- \*\*Climb batch (%s)\b(?!'s)" % BATCH, section(plan, r'The phases', 2), re.M)
    said = one(r'^\s*- \*\*Next\b.*$', section(plan, r'Where we stand', 2), 'PLAN.md, "Where we stand", the bullet "Next."', re.M).group()
    listed = re.findall(r'\b[Bb]atch(?:es)? (%s\b(?:(?:,| and|, and) %s\b)*)' % (BATCH, BATCH), said)
    return {'planned': names(' '.join(bullets)) or names(' '.join(listed))}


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
    if not out:
        stop('%s has no %s lines' % (where, tag))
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
    is null, each batch counts to the phase it was planned under, and the log says so.  The batches before the plan, and
    their rungs, count to no phase: a rung of phase 0 predates the plan.  Returns the counts, and the batches and the rungs before the plan.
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
            stop('%s is planned under phase %s, which PLAN\'s table of the phases does not name' % (b, ph))
    counts = {p: {'batches': sum(1 for _, _, ph in plan_batches if ph == p), 'rungs': None} for p in numbered}
    n_before = sum(1 for _, _, ph in batches if ph is None)
    if rrows is None:
        v['unread'][COUNTS] = '%s is missing' % rel(RUNGS)
        return counts, n_before, None
    by_batch = {}
    for r in rrows:
        match = [b for b, c, _ in batches if same_commit(c, r['landing_commit'])]
        if len(match) > 1:
            stop('%s: the landing commit %s of %s matches %d batches' % (rel(RUNGS), r['landing_commit'], r['batch'], len(match)))
        if match:
            by_batch.setdefault(match[0], []).append(r['phase'])
    lacks = [(b, c, sorted({r['landing_commit'] for r in rrows if r['batch'] == b})) for b, c, _ in batches if b not in by_batch]
    if lacks:
        v['unread'][COUNTS] = '%s holds no rung of %s, so no phase has a count of its rungs, and a batch counts to the phase it was planned under' % (
            rel(RUNGS), '; '.join('%s at its landing commit %s%s' % (b, c[:9], ' (its rows name %s)' % ', '.join(at) if at else '') for b, c, at in lacks))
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


def state(v, more=()):
    """The state file: the schema of the widget session's handover, Proposal A (fortress-widget-handover-2026-12-15.md),
    with "rungs" beside each phase's "batches", "rungs_before_plan", and the array "rungs": every row of rungs.csv, in
    its order, its batch, rung, phase and label; and, where yardsticks.csv exists, the array "yardsticks": its rows, in
    its order, each program, step time in ms and positions a step.  more: the rows that a run would add to rungs.csv."""
    rrows = read_rungs()
    if rrows is not None:
        rrows += more
    counts, before, rungs_before = phase_counts(v, rrows) if 'states' in v else ({}, None, None)
    phases = []
    for p in sorted(counts, key=int):
        s = v['states'][p]
        name = s['name'] if s['name'].startswith('microGPT') else s['name'][:1].upper() + s['name'][1:]
        phases.append({'n': int(p), 'name': name, 'status': s['status'], 'batches': counts[p]['batches'], 'rungs': counts[p]['rungs']})
    tally = lambda checks: {'pass': sum(ok for _, ok in checks), 'of': len(checks)} if checks else None
    yard = read_yardsticks()
    out = {
        'schema': 1,
        'batch': v['batch'],
        'landed_at': v['landed_at'],
        'commit': v['commit'][:9],
        'phases': phases or None,
        'batches_before_plan': before,
        'rungs_before_plan': rungs_before,
        'checker_count': v.get('count'),
        'distance': v.get('distance'),
        'bindings': {'both': v['bindings'], 'of': v['bindings_of']} if 'bindings' in v else None,
        'microgpt': {'walk': tally(v.get('walk')), 'compiled': tally(v.get('compiled'))},
        'tests': v.get('tests'),
        'step_ms': v.get('step_ms'),
        'next': (v.get('planned') or [None])[0],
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


# ---------------------------------------------------------------- the landed lines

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


# ---------------------------------------------------------------- the block

def listing(xs):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


def phase_text(v):
    """The bullet "Phase": the active phases, the highest first, with their words; the phases done and still to come.
    Phase 2b folds into phase 2 (read_phases checks that they agree)."""
    st = {p: s for p, s in v['states'].items() if p.isdigit()}
    active = sorted((p for p, s in st.items() if s['status'] == 'active'), key=int, reverse=True)
    part = lambda p, lead: (lead % (p, st[p]['name'])) + (', ' + st[p]['words'] if st[p]['words'] else '')
    clauses = [part(active[0], '%%s of %d, %%s, is active' % v['phases'])] if active else ['none of the %d is active' % v['phases']]
    clauses += [part(p, 'so is %s, %s') for p in active[1:]]
    for status, one_word, many in (('done', 'phase %s is done', 'phases %s are done'),
                                   ('open', 'phase %s is still to come', 'phases %s are still to come')):
        ps = [int(p) for p, s in st.items() if s['status'] == status]
        if ps:
            clauses.append((one_word if len(ps) == 1 else many) % numbers_text(ps))
    return '; '.join(clauses) + '.'


def checks_text(checks):
    names = dict(PROGRAMS)
    passed = [names[p] for p, ok in checks if ok]
    failed = [names[p] for p, ok in checks if not ok]
    if not failed:
        return '%s pass%s the quick check.' % (listing(passed), '' if len(passed) > 1 else 'es')
    if not passed:
        return '%s fail%s the quick check.' % (listing(failed), '' if len(failed) > 1 else 's')
    return '%s pass%s the quick check, and %s fail%s it.' % (listing(passed), '' if len(passed) > 1 else 'es',
                                                             listing(failed), '' if len(failed) > 1 else 's')


# Each bullet's words, in LABELS' order.  The one reading under the distance's zero is told in the page's own section 5.
TEXTS = [
    phase_text,
    lambda v: '%d.' % v['count'],
    lambda v: '%d%s.' % (v['distance'], '' if v['distance'] else ', under one reading that landed at its default (section 5, phase 3)'),
    lambda v: '%d of %d.' % (v['bindings'], v['bindings_of']),
    lambda v: checks_text(v['walk']),
    lambda v: 'compiled against the library, ' + checks_text(v['compiled']),
    lambda v: 'compiled, a training step takes %s ms for the flat program and %s ms for C5 at one thread, against %s ms in plain Java: '
              'about %d and %d times as long, measured at batch %s.' % (v['step_ms']['c4'], v['step_ms']['c5'], v['step_ms']['java'],
                                                                       v['times'][0], v['times'][1], v['speed_batch']),
    lambda v: ('batch %s.' if len(v['planned']) == 1 else 'batches %s.') % listing(v['planned']) if v['planned'] else 'no batch is planned yet.',
]


def block(v):
    heading = 'Where it stands, at the landing of batch %s on %s' % (v['batch'], day_month(v['date']))
    texts = [UNREAD if l in v['unread'] else text(v) for l, text in zip(LABELS, TEXTS)]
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

def rung_table(batch):
    """The landing record of a batch: its path, its text, and its rungs in their order, each (name, commit on main)."""
    rec = os.path.join(EXP, 'compile-ladder', 'climb-batch-%s' % batch, 'RECORD.md')
    text = open(rec, encoding='utf-8').read()
    # The table is found by its header, which every record since climb batch 36 has once: no brief names the heading over
    # it, which was "The landed commits" to climb batch 44 and is "The commits, in their order" in climb batch 44b's.
    tab = one(r'^%s\n\|[-|]+\|\n((?:\|.*\|\n)+)' % re.escape(RUNGS_TABLE), text, rel(rec) + ', the table of the rungs and their commits', re.M).group(1)
    rungs = re.findall(r'^\| *([A-Z]+[0-9]*)\b.*\| `([0-9a-f]{7,40})` \|$', tab, re.M)
    if len(rungs) != tab.count('\n'):
        raise Unread('%s: %d of the %d rows of the rungs\' table open with a rung\'s name and end in a commit' % (rel(rec), len(rungs), tab.count('\n')))
    return rec, text, rungs


def rung_rows(batch, commit, rrows):
    """The rows of a landing's rungs that rungs.csv lacks, or none where it holds the batch: the rungs of the landing
    record's table, each with the phase and the title that the batch's manifest gives it, in the batch script as the
    landing commit has it.  The label is the title."""
    name = 'batch %s' % batch
    if any(r['batch'] == name for r in rrows):
        return []
    where = '%s at %s' % (BATCH_SCRIPT, commit[:9])
    script = git('show', '%s:%s' % (commit, BATCH_SCRIPT))
    of = one(r"^const BATCH = '([^']+)'", script, where + ', the batch that it names', re.M).group(1)
    if of != batch:
        raise Unread('%s holds the manifest of climb batch %s, not of %s' % (where, of, batch))
    manifest = {i: (ph, t) for i, ph, t in re.findall(
        r'''^const \w+_ENTRY = \{ id: '([^']+)',.*?\bphase: '([^']+)'.*\n(?: +(?!title:).*\n)*? +title: "((?:[^"\\\n]|\\.)+)"''', script, re.M)}
    rec, _, rungs = rung_table(batch)
    lacks = [r for r, _ in rungs if r not in manifest]
    if lacks:
        raise Unread('%s gives no phase and title to rung %s of %s' % (where, ', '.join(lacks), rel(rec)))
    out = []
    for r, _ in rungs:
        ph, title = manifest[r]
        label = re.sub(r'\\(.)', r'\1', title)
        if not label[1:2].isupper():
            label = label[:1].lower() + label[1:]
        out.append(dict(zip(RUNGS_HEADER, [name, commit[:9], utc(commit).strftime('%Y-%m-%d %H:%M:%SZ'), r, ph, label])))
    return out


def landing_row(batch, commit, run_start, earlier=False):
    """The row of a landing that landings.csv lacks, or None; an earlier landing's row takes its run start only from base."""
    rows = list(csv.DictReader(open(LANDINGS, encoding='utf-8')))
    name = 'batch %s' % batch
    have = [r for r in rows if r['batch'] == name]
    if have:
        lc = have[0]['landing_commit']
        if not (commit.startswith(lc) or lc.startswith(commit)):
            stop('landings.csv has %s at %s, but PLAN-history.md lands it at %s' % (name, lc, commit))
        return None
    if earlier and run_start not in (None, 'base'):
        stop('landings.csv has no row for %s, which PLAN-history.md lands before this landing, and --run-start\'s time is this landing\'s: '
             'give --run-start base, or add that row first with --landing %s --run-start T' % (name, batch))
    summary_rel = 'explorations/compile-ladder/climb-batch-%s/gate/summary.txt' % batch
    if earlier and not git('show', '--name-only', '--format=', commit, '--', summary_rel).strip():
        stop('commit %s, PLAN-history.md\'s landing of climb batch %s, does not record %s, so it is not the gate\'s tables commit' % (commit, batch, summary_rel))
    rec, text, rungs = rung_table(batch)
    commits = [c for _, c in rungs]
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
    ap.add_argument('--landing', metavar='N', help='the landed batch as the record names it, such as 31b (default: the last landed line)')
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
    print('Values for climb batch %s, landed at %s on %s (its landed line in PLAN-history.md; git):' % (v['batch'], v['commit'], v['landed_at']))
    tally = lambda checks: '%d of %d quick checks pass' % (sum(ok for _, ok in checks), len(checks))
    where = v['summary_rel']
    for label, key, text in [
            ('Phase', 'states', lambda x: '%s (PLAN.md, its table of the phases)' % '; '.join('%s %s' % (p, s['status']) for p, s in x.items())),
            ('Checker count', 'count', lambda x: '%d (%s)' % (x, where)),
            ('Distance', 'distance', lambda x: '%d (%s)' % (x, where)),
            (LABELS[3], 'bindings', lambda x: '%d of %d (FACTS F-32)' % (x, v['bindings_of'])),
            ('microGPT under the interpreter', 'walk', lambda x: '%s (%s)' % (tally(x), where)),
            ('microGPT on the compiler', 'compiled', lambda x: '%s (%s)' % (tally(x), where)),
            ('Tests', 'tests', lambda x: '%d run, %d failed (%s)' % (x['run'], x['failed'], where)),
            ('Speed', 'step_ms', lambda x: '%s and %s against %s ms, at batch %s (PLAN.md, its table of the training step; %s)'
                                           % (x['c4'], x['c5'], x['java'], v['speed_batch'], ', '.join(x['facts']))),
            ('Next', 'planned', lambda x: '%s (PLAN.md, the bullets of batches that have not landed)' % (', '.join(x) or 'none'))]:
        print('  %s: %s' % (label, 'NOT READ' if label in v['unread'] else text(v[key])))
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
    add = []
    for b, c in v['earlier'] + [(v['batch'], v['commit'])]:
        try:
            row = landing_row(b, c, start, earlier=b != v['batch'])
        except Unread as s:   # the chart goes without this landing's line until its record can be read
            v['unread']['the chart\'s line of batch %s' % b] = str(s)
            continue
        if row:
            add.append(row)
    # the rungs that rungs.csv lacks, in the same way, so that the state file counts this landing's
    rungs, rrows = [], read_rungs()
    for b, c in v['earlier'] + [(v['batch'], v['commit'])] if rrows is not None else []:
        try:
            rungs += rung_rows(b, c, rrows)
        except (Stop, OSError) as s:
            v['unread']['the rungs of batch %s' % b] = str(s)
    not_read = lambda: ''.join('NOT READ, %s: %s\n' % x for x in v['unread'].items())
    if a.check:
        st = state_text(state(v, rungs))
        print()
        print(st, end='')
        for path in (STATE, PAGES_STATE):
            have = open(path, encoding='utf-8').read() if os.path.exists(path) else None
            print('%s: %s' % (rel(path), 'is missing; the run writes it' if have is None else
                              'is the same, byte for byte' if have == st else 'differs and would be rewritten'))
        for row in add:
            print('%s: has no row for %s; the run adds it, at --run-start base: %s' % (rel(LANDINGS), row[0], ','.join(row)))
        for r in rungs:
            print('%s: lacks a rung of %s; the run adds it: %s' % (rel(RUNGS), r['batch'], ','.join(r.values())))
        if not add and not any(k.startswith('the chart') for k in v['unread']):
            print('%s: has the row of batch %s and of each landing before it' % (rel(LANDINGS), v['batch']))
        print(not_read(), end='')
        print('--check: no file changed.')
        return

    tracked = [PAGE_MD, PAGE_HTML, LANDINGS, RUNGS, CHART, STATE] + DATA + PAGES_FILES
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
    if rungs:
        with open(RUNGS, 'a', encoding='utf-8', newline='') as f:
            csv.writer(f, lineterminator='\n').writerows(r.values() for r in rungs)
        print('%s: added the rungs %s' % (rel(RUNGS), ', '.join('%s of %s' % (r['rung'], r['batch']) for r in rungs)))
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
    paths = [rel(p) for p in (PAGE_MD, PAGE_HTML, LANDINGS, RUNGS, CHART, STATE, PAGES_HTML, PAGES_CHART, PAGES_STATE)]
    print()
    print(not_read(), end='')
    print('The coordinator then runs, from the repository root:')
    print('  1. git add -- %s && git commit -m "Revival page: where it stands at the landing of climb batch %s, the record chart and the state file regenerated%s" -- %s'
          % (' '.join(paths), v['batch'], '; not read: ' + ', '.join(v['unread']) if v['unread'] else '', ' '.join(paths)))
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
