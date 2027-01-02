"""week.py: how much of the subscription's week is used, without the curator's usage page. "workbench.py --week" prints it, and
"workbench.py --week FROM TO" says what the week went to: the coordinator, its clones and workers, each workflow and kind of session,
and, by itself and day by day, the upkeep of the workbench, which is what runs without anybody asking for it.

What everybody spent comes from the workbench: the coordinator's answers from the conversation, a worker's from the lens "workers",
and one by one through the same filter where a worker still runs or was at work across the edge of a span. The probe session's
transcripts, on the branch transcripts-probes, go through that filter too; they lie in ~/.cache/fortress-week/probes, and only what
has changed is written there. Tokens are weighed by the list prices below, with one exception that the usage pages show.

THE LIMIT COUNTS EVERY CACHE WRITE LIKE ONE FOR FIVE MINUTES. By list price, a write that lives an hour costs 1.6 times as much, and
the sessions write such ones, the agents the others. Until 2 January 2027 this file weighed them by list price. Nobody could see the
fault as long as few sessions wrote much. In the last night of 2026 the sessions of the episodes wrote 120M tokens, and it came out
at 102 % where the page showed 91. With one weight for both, the pages of the week to 25 December alone foretell those of the week after it
within 1.5 points, where they were off by up to 12, and all 17 pages of the two weeks are met within 0.75.

What a percent of the week costs is not published, nor what the limit counts for a cached read. Both are fitted to the usage pages
that the curator has pasted, which the lens "screens" holds; one that was just sent counts at once. week.py tries many weights and
keeps all that meet the pages of this week within their rounding, or of the last weeks, as long as this one has too few. The range that it prints is what these say of now.
week-points.tsv holds, for each page up to 1 January 2027, what had been spent since its week began; for later ones that is worked out
once and kept in ~/.cache/fortress-week/points.tsv, in the same form.

WHO SPENT stands in a name that a script gives: an agent has its description, a run its workflow, and a session the brief, or the
first words, that it began with. A step of the workbench's upkeep runs its sessions in a folder whose name begins with "upkeep-"
and one word, as in "upkeep-inventory-x". So a new step is counted with the others from its first run, and nobody has to add it here.

What it cannot see: use of the subscription outside this container and the probe session's; the probe session's last minutes, until
its next backup; and calls that Claude Code makes without a line in a transcript, about a twentieth, which the fit takes in.

THE METER. The tool get_session gives for a session external_metadata.usage.cost_usd: what it has cost since it began, at list
prices, up to the minute. It holds the main thread and the agents, not the sessions that a shell starts with claude -p. No script can
ask for it. --meter keeps a reading in ~/.cache/fortress-week/meter.tsv and holds the difference to the last one against the
workbench's count of the same time. The fit does not need it.
"""
import collections
import datetime
import functools
import glob
import json
import os
import re
import subprocess
import time

import conversation
import lenses
import screens
from conversation import iso, seconds
from rows import rows_of

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.expanduser('~/.cache/fortress-week')
POINTS = (HERE + '/week-points.tsv', CACHE + '/points.tsv')
PROBES = CACHE + '/probes'
BRANCH = 'refs/remotes/origin/transcripts-probes'
# Dollars for a million tokens: input, cache write for five minutes, for an hour, cache read, output. platform.claude.com, 2026-12-25.
# The sums in week-points.tsv were made with these, and with every cache write at the price for five minutes.
PRICES = (('haiku', (.1, .125, .2, .01, .5)), ('sonnet-5-', (2, 2.5, 4, .1, 10)), ('sonnet', (2, 2.5, 4, .2, 10)), ('opus-5-', (4, 5, 8, .2, 20)),
          ('opus', (5, 6.25, 10, .5, 25)), ('fable-5-2', (8, 10, 16, .2, 40)), ('fable-5-1', (10, 12.5, 20, .25, 50)), ('fable', (10, 12.5, 20, 1, 50)))
WEEK, A_RESET = 7 * 86400, seconds('2026-12-18T10:00:00Z')      # it resets each Friday at 10:00 UTC, and when the curator uses a reset
ENOUGH = 12         # pages that a fit needs. If this week has fewer, those of the weeks before come in: what a percent costs has changed
                    # over the months, by a third and more, but little from one week to the next
LISTED = False      # the meter counts by list price, where a cache write for an hour has a price of its own; the limit does not
Point = collections.namedtuple('Point', 'at percent fable offer message wrote read output fables')


# ---- what was spent ----

def price(model, new, written, cached, output, hour):
    """[input and cache writes, cache reads, output], weighed, and then the same three in tokens."""
    p = next((v for k, v in PRICES if k in (model or '')), None)
    if not p:
        return [0., 0., 0., new + written, cached, output]
    if 'haiku' in model and new + written + cached > 100000:
        p = [5 * x for x in p]
    return [(new * p[0] + written * p[2 if hour and LISTED else 1]) / 1e6, cached * p[3] / 1e6, output * p[4] / 1e6, new + written, cached, output]


@functools.lru_cache(400)
def answers(files, name, clone=False):
    """The answers in the transcripts of one worker or session, through the workbench's filter."""
    raw = (json.loads(x) for p in files for x in open(p, 'rb') if x.endswith(b'\n') and x.strip())
    out = [r for part, lines in conversation.Filter().parts(json.dumps(dict(r, isSidechain=False, promptSource=None)) for r in raw) for r in rows_of(lines, name, part) if r['kind'] == 'answer']
    return out[1:] if clone else out                # a clone's transcript opens with the answer that launched it


@functools.lru_cache(None)
def launched():
    """The name of each run that was started from a file: its result tells the run's ID and the file."""
    out = {}
    for folder in glob.glob(os.path.expanduser('~/.claude/projects/*/*/workflows')):
        for path in glob.glob(folder + '/wf_*.json'):
            with open(path) as f:
                out[os.path.basename(path)[:-5]] = json.load(f).get('workflowName')
    return {x: y for x, y in out.items() if y}


@functools.lru_cache(None)
def begun(path):
    """The first words that a session was given."""
    with open(path, 'rb') as f:
        for line in f:
            if b'"type":"user"' in line:
                text = json.loads(line).get('message', {}).get('content') or ''
                return text if isinstance(text, str) else ' '.join(x.get('text', '') for x in text if isinstance(x, dict))
    return ''


def session(folder, files):
    """What a session was for: its step of the upkeep, the folder of its run, its brief, or its first words."""
    m = re.match(r'-tmp-.*?upkeep-([a-z]+)', folder)
    if m:
        return 'upkeep: ' + m[1]
    if folder.startswith('-home-user-fortress-transcripts-') and 'new-talk' in folder:
        return 'upkeep: annotations'
    first = begun(files[0]) if files else ''
    if folder.startswith('-tmp-tmp') and first.startswith('A language-model session, the coordinator, runs'):
        return 'upkeep: inventory'                  # until 2 January 2027 it ran in a folder without a name
    m = re.search(r'scratchpad-(.*?)(-part-\d.*)?(-empty)?$', folder)
    if m:
        return 'session: ' + '-'.join(m[1].split('-')[:2])
    brief = re.search(r'([\w.-]+/[\w.-]+)\.md', first[:400])
    return 'session: ' + ('skill writer' if 'skill writer' in first[:200] else brief[1] if brief else ' '.join(re.sub(r'[#<>!-]+', ' ', first[:200]).split()[:6]) or 'others')


def label(folder, run, notes, files):
    """Who spent, in the words of the pace."""
    if run:
        script = glob.glob('%s/workflows/scripts/*%s.js' % (files[0].split('/subagents/')[0], run)) if files else []
        return 'workflow ' + (os.path.basename(script[0])[:-len(run) - 4] if script else launched().get(run, run))
    if not folder:
        return '%s: %s' % ('clone' if notes.get('agentType') == 'fork' else 'worker', notes.get('description') or '?')
    return session(folder, files)


def add(out, who, model, usage, hour):
    s = price(model, *usage, hour)
    for key in [who] + ['fable'] * ('fable' in (model or '')):
        out[key] = [x + y for x, y in zip(out.get(key, (0,) * 6), s)]


@functools.lru_cache(2)
def on_disk(root):
    return {key: (tuple(files), max(map(os.path.getmtime, files))) for key, files in lenses.worker_files(root).items()}


def here(w, a, b):
    """{who: its dollars} of this container from a to b; "fable" counts again what ran on Fable."""
    out, four = {}, lambda r: (r['input'], r['written'], r['cached'], r['output'])
    for r in (r for c in w.load(a, b) for r in c if r['kind'] == 'answer' and a <= r['ts'] < b):
        add(out, 'coordinator', r.get('model'), four(r), True)
    live, own = on_disk(w.LIVE), {p.of for p in w.everything()[0]}
    single = []
    for r in w.workers(a, b):
        key = lenses.who(r)
        files, changed = live.get(key, ((), 0))
        if r['start'] >= a and r['end'] < b and changed < seconds(r['end']) + 300:
            add(out, label(key[0], r.get('runId'), r, files or on_disk(w.BACKUP + '/projects').get(key, ((), 0))[0]), r['model'], tuple(r['usage'].get(x) or 0 for x in lenses.USAGE), bool(key[0]))
        else:                                       # at work across the edge, or gone on since the lens was brought up to date
            single.append((key, files or on_disk(w.BACKUP + '/projects').get(key, ((), 0))[0]))
    ended = {lenses.who(r) for r in w.workers(a, '9999-12-31')}       # those in the lens began after b, or are counted already
    single += [(key, files) for key, (files, changed) in live.items() if changed >= seconds(a) and key[1] not in own and key not in ended and lenses.opened(files[0]) < b]
    for key, files in single:
        notes, who = lenses.notes(files), None
        for r in answers(files, key[1], bool(notes.get('isFork'))):
            if a <= r['ts'] < b:
                who = who or label(key[0], lenses.run_of(files), notes, files)
                add(out, who, r.get('model'), four(r), bool(key[0]))
    return out


def git(*args):
    return subprocess.run(['git', '-C', HERE, *args], capture_output=True, text=True).stdout


def fetched():
    """Bring the probe session's transcripts up to date."""
    os.makedirs(PROBES, exist_ok=True)
    env = dict(os.environ, GIT_INDEX_FILE=CACHE + '/index', GIT_WORK_TREE=PROBES, GIT_DIR=git('rev-parse', '--path-format=absolute', '--git-common-dir').strip())
    try:
        subprocess.run(['git', '-C', HERE, 'fetch', '-q', 'origin', 'transcripts-probes:' + BRANCH], capture_output=True, timeout=30)
    except subprocess.TimeoutExpired:
        pass
    subprocess.run(['git', 'read-tree', '--reset', '-u', BRANCH], cwd=PROBES, env=env, capture_output=True)


@functools.lru_cache(None)
def probe_answers():
    out = []
    for (folder, name), files in lenses.worker_files(PROBES + '/projects').items():
        if min(map(seconds, map(lenses.opened, files))) >= A_RESET:          # the branch also holds a session of October
            out += [(r, bool(folder)) for r in answers(tuple(files), name, bool(lenses.notes(files).get('isFork')))]
    return out


def spent(w, a, b):
    out = here(w, a, b)
    for r, hour in probe_answers() if b > iso(A_RESET) else ():
        if a <= r['ts'] < b:
            add(out, 'probe session', r.get('model'), (r['input'], r['written'], r['cached'], r['output']), hour)
    return out


def together(found):
    return [sum(s[i] for who, s in found.items() if who != 'fable') for i in range(3)]


# ---- the pages ----

def next_reset(t):
    return t + WEEK - (t - A_RESET) % WEEK


def kept():
    out = {}
    for path in POINTS:
        if os.path.exists(path):
            for l in open(path, encoding='utf-8'):
                x = l.rstrip('\n').split('\t')
                if l[:2] == '20':
                    out[x[4]] = Point(x[0], int(x[1]), int(x[2]) if x[2] else None, int(x[3]), x[4], *map(float, x[5:9]))
    return sorted(out.values())


def week_of(found, at):
    """When the week began in which a moment lies: on a Friday, or at a page that shows nothing used, or less than the one before."""
    start = next_reset(seconds(at)) - WEEK
    before = [p for p in found if start <= seconds(p.at) and p.at <= at]
    for old, p in zip([None] + before, before):
        if old and (p.percent == 0 or p.percent < old.percent - 1):
            start = seconds(p.at)
    return start


def pages(w, since):
    """The pages of the lens "screens" since a moment, and those in newer talk, which the lens does not hold yet: (time, ID, screen)."""
    out = []
    for c in w.load(since, 'now'):
        path = lenses.lens_file(os.path.join(w.BACKUP, 'workbench'), 'screens', w.part_named(c)[0].name)
        held = lenses.lines(path)[1:] if os.path.exists(path) else []
        times = {r['id']: r['ts'] for r in c if r['kind'] == 'curator'}
        last = max((times.get(x['id'], '') for x in held), default='')
        out += [(times[x['id']], x['id'], x) for x in held if x['id'] in times]
        out += [(r['ts'], r['id'], x) for r in c if r['kind'] == 'curator' and r['ts'] > last for x in screens.read(r['text'])]
    return sorted((x for x in out if x[0] >= since and 'all' in x[2]), key=lambda x: x[0])


def points(w, since=None, path=None):
    """All pages with what had been spent since their week began; new ones are worked out and kept."""
    found = kept()
    known = {p.message for p in found}
    for at, one, x in pages(w, since or found[-1].at):
        if one in known:
            continue
        p = Point(at, x['all'], x.get('fable'), x.get('offer', found[-1].offer if found and x['screen'] == 'words' else 1), one, 0., 0., 0., 0.)
        start = week_of(found + [p], at)
        last = max((q for q in found if q.at < at and seconds(q.at) >= start), default=None)
        if seconds(at) > start:
            s = spent(w, last.at if last else iso(start), at)
            p = p._replace(**{k: y + v for k, v, y in zip(Point._fields[5:], together(s) + [sum(s.get('fable', ())[:3])], last[5:] if last else (0, 0, 0, 0))})
        found = sorted(found + [p])
        known.add(one)
        os.makedirs(CACHE, exist_ok=True)
        with open(path or POINTS[1], 'a', encoding='utf-8') as f:
            f.write('\t'.join('' if v is None else '%.2f' % v if isinstance(v, float) else str(v) for v in p) + '\n')
    return found


# ---- the fit ----

def lately(found):
    """The pages that the fit goes by: this week's, and the weeks before as long as they are too few."""
    out, weeks = [], sorted({week_of(found, p.at) for p in found}, reverse=True)
    for start in weeks:
        out = [p for p in found if week_of(found, p.at) == start and p.percent] + out
        if sum(p.percent >= 5 for p in out) >= ENOUGH:
            break
    return out


def fits(found):
    """All (weight of a cached read, weight of output, dollars a percent) that meet every page, and how closely."""
    for slack in (.5, .6, .75, 1, 1.5, 2, 3, 5):
        good = []
        for read in (r / 20 for r in range(21)):
            for output in (o / 20 for o in range(12, 27)):
                cost = [((p.wrote + read * p.read + output * p.output) / p.offer, p.percent) for p in found]
                for cut in (0, .5):                 # whether a page rounds or cuts off is not known
                    low, high = max(c / (x + cut + slack) for c, x in cost), min(c / max(x + cut - slack, .1) for c, x in cost)
                    if low <= high:
                        good += [(read, output, low), (read, output, (low + high) / 2), (read, output, high)]
        if good:
            return good, slack
    raise SystemExit('week.py: no weights meet the pages within 5 points. Does another session spend, or have the prices or the limits changed?')


def part(fit, s, offer):
    """Dollars as percent of the week."""
    return (s[0] + fit[0] * s[1] + fit[1] * s[2]) / fit[2] / offer


def told(good, s, offer):
    """The middle, the least and the most that the fits say."""
    v = sorted(part(f, s, offer) for f in good)
    return v[len(v) // 2], v[0], v[-1]


def offer_now(w, found):
    """What multiplies the limits now: the last page's offer, unless the day has passed that stands there."""
    until = next((x['offer_until'] for _, one, x in reversed(pages(w, found[-1].at[:10])) if 'offer_until' in x), None)
    try:
        ends = datetime.datetime.strptime('%s %d' % (until, datetime.datetime.fromisoformat(found[-1].at[:10]).year), '%b %d %Y')
        ends = ends.replace(year=ends.year + (ends.month < int(found[-1].at[5:7])))
        return 1 if time.time() > ends.timestamp() + 86400 else found[-1].offer
    except ValueError:
        return found[-1].offer


# ---- the output ----

def clock(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%d %b %H:%M')


def check(found):
    """How well the fit meets each page, and what it would have said of the last three without them."""
    recent = lately(found)
    good, slack = fits(recent)
    print('%d weights meet all %d pages within %.2f points: a cached read counts %.2f to %.2f of its list price, output %.2f to %.2f.' % (
        len(good), len(recent), slack, *(f(x[i] for x in good) for i in (0, 1) for f in (min, max))))
    early = fits(recent[:-3])[0] if len(recent) > 5 else None
    for n, p in enumerate(recent):
        print('  %s  shown %3d, fitted %.1f%s' % (p.at[5:16], p.percent, told(good, p[5:8], p.offer)[0], '; without the last three %.1f, between %.1f and %.1f' % told(early, p[5:8], p.offer) if early and n >= len(recent) - 3 else ''))


def meter(w, readings):
    """Keep what the platform's meter says, and hold the time since its last reading against the workbench's count."""
    path, now = CACHE + '/meter.tsv', iso(time.time())
    global LISTED
    LISTED = True
    old = [l.split('\t') for l in open(path)] if os.path.exists(path) else []
    with open(path, 'a') as f:
        f.write('\t'.join([now, *readings]) + '\n')
    if old:
        a, s = old[-1][0], spent(w, old[-1][0], now)
        own, there = {k: v for k, v in s.items() if k not in ('fable', 'probe session')}, s.get('probe session', (0, 0, 0))
        own, there = {k: v[:3] for k, v in own.items()}, there[:3]
        shell = sum(sum(v) for k, v in own.items() if k.startswith(('session', 'upkeep')))
        print('Since %s the meter of this session rose by $%.2f. The workbench has $%.2f for the main thread and the agents, and $%.2f for the sessions that the meter leaves out.' % (
            a[5:16], float(readings[0]) - float(old[-1][1]), sum(map(sum, own.values())) - shell, shell))
        if len(readings) > 1 and len(old[-1]) > 2:
            print('That of the probe session rose by $%.2f, and its transcripts hold $%.2f.' % (float(readings[1]) - float(old[-1][2]), sum(there)))
    LISTED = False


def show(w, hours=1):
    """The pace by what spent it, then the estimate, its most needed lines last."""
    now, found = time.time(), points(w)
    start, end, last, offer = week_of(found, iso(now)), next_reset(now), found[-1], offer_now(w, found)
    same = seconds(last.at) >= start
    good, _ = fits(lately(found))
    fresh = spent(w, last.at if same else iso(start), iso(now))
    total = [x + y for x, y in zip(last[5:8] if same else (0, 0, 0), together(fresh))]
    best, low, high = told(good, total, offer)
    fit = min(good, key=lambda f: abs(part(f, total, offer) - best))
    hour = spent(w, iso(now - hours * 3600), iso(now))
    pace = part(fit, together(hour), offer) / hours
    print('The last %s, in points of the week:' % ('hour' if hours == 1 else '%g hours' % hours))
    rows = sorted(((part(fit, s, offer), who) for who, s in hour.items() if who != 'fable'), reverse=True)
    print('\n'.join('  %5.2f  %s' % x for x in rows[:8]))
    if rows[8:]:
        print('  %5.2f  %d others' % (sum(x for x, _ in rows[8:]), len(rows) - 8))
    print('  The probe session is counted up to %s.' % max((r['ts'] for r, _ in probe_answers()), default='no time')[11:16])
    own = [p for p in lately(found) if p.fable]
    if own:
        print('Fable: %.0f %% of its own limit.' % (((last.fables if same else 0) + sum(fresh.get('fable', ())[:3])) / offer * sum(p.fable for p in own) / sum(p.fables / p.offer for p in own)))
    print('NOW, %s UTC: %.0f %% of the week is used, between %.1f and %.1f. The last page: %d %% at %s.' % (clock(now), best, low, high, last.percent, clock(seconds(last.at))))
    full = now + (100 - best) / pace * 3600 if pace > 0 else end + 1
    print('PACE: %.1f points an hour. At this pace %s The reset: %s UTC.' % (pace, '100 %% is reached at %s UTC.' % clock(full) if full < end else '%.0f %% are left at the reset.' % (100 - best - pace * (end - now) / 3600), clock(end)))


def accounts(w, a, b, words=None):
    """What a span of the talk's time went to, in points of the week and in tokens. With words: each job whose name has them."""
    found = points(w)
    near = [p for p in found if seconds(p.at) <= next_reset(seconds(b))]
    good, _ = fits(lately(near))
    offer = near[-1].offer if b <= found[-1].at else offer_now(w, found)
    fit = sorted(good, key=lambda f: part(f, (1., 1., 1.), offer))[len(good) // 2]
    line = lambda s, who: '  %6.2f  %7.1fM written  %7.0fM read  %6.2fM output  %s' % (part(fit, s, offer), s[3] / 1e6, s[4] / 1e6, s[5] / 1e6, who)
    days, t = [], seconds(a)
    while t < seconds(b):                           # by days, so that one sees whether the upkeep comes to rest
        end = min((t // 86400 + 1) * 86400, seconds(b))
        days.append((t, {k: v for k, v in spent(w, iso(t), iso(end)).items() if k != 'fable'}))
        t = end
    total = {}
    for _, s in days:
        for who, v in s.items():
            total[who] = [x + y for x, y in zip(total.get(who, (0,) * 6), v)]
    rows = lambda d: sorted(d.items(), key=lambda x: -part(fit, x[1], offer))
    if words:
        some = {k: v for k, v in total.items() if re.search(words, k, re.I)}
        print('\n'.join(line(v, k) for k, v in rows(some)) or 'No job has these words in its name.')
        return
    kinds = {}
    for who, v in total.items():
        kind = re.match(r'(clone|worker)?', who)[0]
        kind = {'clone': 'clones', 'worker': 'workers'}.get(kind, who)
        kinds[kind] = [x + y for x, y in zip(kinds.get(kind, (0,) * 6), v)]
    upkeep = {k: v for k, v in kinds.items() if k.startswith('upkeep')}
    print('From %s to %s UTC, in points of the week:' % (clock(seconds(a)), clock(seconds(b))))
    large = [x for x in rows({k: v for k, v in kinds.items() if k not in upkeep}) if part(fit, x[1], offer) >= .1]
    small = [v for k, v in kinds.items() if k not in upkeep and k not in dict(large)]
    print('\n'.join(line(v, k) for k, v in large))
    if small:
        print(line([sum(v[i] for v in small) for i in range(6)], '%d others' % len(small)))
    print(line([sum(v[i] for v in total.values()) for i in range(6)], 'ALL, with the upkeep'))
    print('The upkeep of the workbench, by step and by day:')
    print('\n'.join(line(v, k) for k, v in rows(upkeep)) or '  nothing')
    for t, s in days:
        print('  %s  %5.2f' % (clock(t)[:6], sum(part(fit, v, offer) for k, v in s.items() if k.startswith('upkeep'))))


def main(w, hours=1, check_it=False, readings=(), span=(), words=None):
    fetched()
    if span:
        return accounts(w, *span, words)
    if readings:
        meter(w, readings)
    if check_it:
        check(points(w))
    show(w, hours)
