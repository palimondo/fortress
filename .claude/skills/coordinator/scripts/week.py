"""week.py: how much of the subscription's week is used, without the curator's usage page. "workbench.py --week" prints it, and
"workbench.py --week FROM TO" says what the week went to: the coordinator, its clones and workers, each workflow and kind of session,
and, by itself and day by day, the upkeep of the workbench, which is what runs without anybody asking for it.
"workbench.py --transcripts FROM TO" does the same by transcript.

What everybody spent is read from the transcripts, each answer once, by transcripts.py. Its head says which transcripts those are.

WHAT AN ANSWER TAKES OF THE WEEK was found with the usage pages that the curator has pasted, and is published nowhere:
- The limit counts a cache write that lives an hour like one for five minutes, though its list price is 1.6 times as high.
- Opus's cached reads count about half of their list price, and its output about a third. With one weight for all models, the pages of
  the offer foretold those of the two weeks before it with up to 17 points too much. With weights of Opus's own, 34 pages are met
  within 0.75 points, 16 of the two weeks before his reset of 22 December and 18 after it, and those 18 alone foretell the 16 within 1.5.
  The other models took a tenth to a third of those weeks, and OTHERS holds their weights. Nobody knows why Opus's differ.
- While an OFFER runs, what is used counts half, answer by answer. What one percent takes was the same before it and in it, and a
  factor of 1.9 or 2.1 in place of 2 would leave pages unmet by 3 and 1.5 points.
fits() tries many weights, and keeps all that meet the pages of this week and of the weeks before it, back to the first week that they
do not meet within a point, since what a percent takes has changed over the months. The range that is printed is what these weights
say, and as much more as they miss a page by. For a past span, the pages of that time do this.

AN OFFER is in OFFERS with its first and its last moment, as the Help Center gives them. What was used stays on his bar when it begins
and when it ends, so a week in which it ends has two rates, and a span of FROM TO is counted by the rate of its time. Until he pastes a
page from after the end, nobody has seen that, and the output says so. That page comes in by itself, like each new one, and --fit says
how well it is met, and what it would show if the whole week had been reckoned anew at the usual rate. If a page shows an offer that
OFFERS does not hold, the output asks for it.

week-points.tsv holds, for each page up to 2 January 2027, what had been spent since its week began; for later ones that is worked out
once and kept in ~/.cache/fortress-week/page-sums.tsv, in the same form. A line that ends with the message is counted again.

WHO SPENT stands in a name that a script gives: an agent has its description, a run its workflow, and a session the brief, or the
first words, that it began with. A step of the workbench's upkeep runs its sessions in a folder whose name begins with "upkeep-"
and one word, as in "upkeep-inventory-x". So a new step is counted with the others from its first run, and nobody has to add it here.

What it cannot see: use of Claude outside this container and the probe session's, as in the app, and what the probe session did since
its last backup.

THE METER. The tool get_session gives for a session external_metadata.usage.cost_usd: what it has cost since it began, at list
prices, up to the minute. It holds the main thread and the agents, not the sessions that a shell starts with claude -p. No script can
ask for it. --meter keeps a reading in ~/.cache/fortress-week/meter.tsv and holds the difference to the last one against the
transcripts of the same time. From 25 December to 2 January the meter of this session rose by 2.5 % more than its
transcripts hold, and that of the probe session by 4.7 %. What makes the difference is not known. The fit does not need the meter.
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

import lenses
import screens
import transcripts
from conversation import iso, seconds
from transcripts import CACHE, PROBES

HERE = os.path.dirname(os.path.abspath(__file__))
POINTS = (HERE + '/week-points.tsv', CACHE + '/page-sums.tsv')
BRANCH = 'refs/remotes/origin/transcripts-probes'
# Dollars for a million tokens: input, cache write for five minutes, for an hour, cache read, output. platform.claude.com, 2026-12-25.
PRICES = (('haiku', (.1, .125, .2, .01, .5)), ('sonnet-5-', (2, 2.5, 4, .1, 10)), ('sonnet', (2, 2.5, 4, .2, 10)), ('opus-5-', (4, 5, 8, .2, 20)),
          ('opus', (5, 6.25, 10, .5, 25)), ('fable-5-2', (8, 10, 16, .2, 40)), ('fable-5-1', (10, 12.5, 20, .25, 50)), ('fable', (10, 12.5, 20, 1, 50)))
OTHERS = .7, 1.2    # what a cached read and the output of a model other than Opus count of their list price
WEEK, A_RESET = 7 * 86400, seconds('2026-12-18T10:00:00Z')      # it resets each Friday at 10:00 UTC, and when the curator uses a reset
Offer = collections.namedtuple('Offer', 'start end times')
# support.claude.com/en/articles/19096155-holiday-2026-usage-promotion: from 21 December, 11 in the morning, to 3 January, 4 in the afternoon, in California
OFFERS = (Offer('2026-12-21T19:00:00.000Z', '2027-01-04T00:00:00.000Z', 2),)
ENOUGH = 12         # pages that a fit needs. If this week has fewer, those of the weeks before come in, however well they are met
Point = collections.namedtuple('Point', 'at percent fable offer message base read output fables')     # offer: what the page says


# ---- what was spent ----

def prices(model, size):
    p = next((v for k, v in PRICES if k in model), (0,) * 5)
    return [5 * x for x in p] if 'haiku' in model and size > 100000 else p


def times(ts):
    """What an offer multiplies the limits by at a moment."""
    return next((o.times for o in OFFERS if o.start <= ts < o.end), 1)


def weighed(x):
    """What an answer adds to the week, in dollars at list price: Opus's input and cache writes with all of another model, Opus's
    cached reads, Opus's output. Then its tokens: written, read, output."""
    p = prices(x.model, x.input + x.written + x.cached)
    new, read, output = ((x.input * p[0] + x.written * p[1]) / 1e6 / times(x.ts), x.cached * p[3] / 1e6 / times(x.ts), x.output * p[4] / 1e6 / times(x.ts))
    return ((new, read, output) if 'opus' in x.model else (new + OTHERS[0] * read + OTHERS[1] * output, 0., 0.)) + (x.input + x.written, x.cached, x.output)


def listed(x):
    """What an answer costs by list price, for the meter."""
    p = prices(x.model, x.input + x.written + x.cached)
    return (x.input * p[0] + (x.written - x.hour) * p[1] + x.hour * p[2] + x.cached * p[3] + x.output * p[4]) / 1e6


def plus(a, b):
    return [x + y for x, y in zip(a, b)]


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


index = functools.lru_cache(None)(transcripts.Index)


def name_of(t, own):
    if t.where == 'probe':
        return 'probe session'
    if t.name in own:
        return 'coordinator'
    there = [p for p in t.files if os.path.exists(p)]
    return label(t.folder, lenses.run_of(t.files), lenses.notes(there), there)


def jobs(w, a, b):
    """{transcript: [(answer, what it adds)]} from a to b."""
    own, clone = {p.of for p in w.everything()[0]}, functools.lru_cache(None)(lambda files: bool(lenses.notes(files).get('isFork')))
    out = collections.defaultdict(list)
    for t, x in index().answers(a, b, lambda t: 0 if t.name in own and t.folder else 2 if not t.folder and clone(t.files) else 1):
        out[t].append((x, weighed(x)))
    return {t: (name_of(t, own), found) for t, found in out.items()}


def spent(w, a, b):
    """{who: what it took from a to b, as weighed() has it}; "fable" counts again what ran on Fable."""
    out = {}
    for who, found in jobs(w, a, b).values():
        for x, s in found:
            for key in [who] + ['fable'] * ('fable' in x.model):
                out[key] = plus(out.get(key, (0,) * 6), s)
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


def probe_until(w):
    """The last record of the probe session that its backup holds."""
    return max((t.last for t in index().timeline() if t.where == 'probe'), default='')


def together(found):
    return [sum(s[i] for who, s in found.items() if who != 'fable') for i in range(3)]


# ---- the pages ----

def next_reset(t):
    return t + WEEK - (t - A_RESET) % WEEK


def kept():
    """The pages with what had been spent; None where a line has the page alone."""
    out = {}
    for path in POINTS:
        if os.path.exists(path):
            for l in open(path, encoding='utf-8'):
                x = l.rstrip('\n').split('\t')
                if l[:2] == '20':
                    out[x[4]] = Point(x[0], int(x[1]), int(x[2]) if x[2] else None, int(x[3]), x[4], *(map(float, x[5:9]) if x[5:] else [None] * 4))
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
    new = [Point(at, x['all'], x.get('fable'), x.get('offer') or (1 if x['screen'] == 'usage' else 0), one, *[None] * 4) for at, one, x in pages(w, since or found[-1].at) if one not in known]
    found = sorted(found + list({p.message: p for p in new}.values()))
    for n, p in enumerate(found):
        if p.base is not None:
            continue
        start, sums = week_of(found[:n + 1], p.at), [0.] * 4
        last = next((q for q in reversed(found[:n]) if seconds(q.at) >= start), None)
        if seconds(p.at) > start:
            s = spent(w, last.at if last else iso(start), p.at)
            sums = plus(last[5:] if last else sums, together(s) + [s['fable'][0] if 'fable' in s else 0.])
        found[n] = p._replace(offer=p.offer or (found[n - 1].offer if n else 1), **dict(zip(Point._fields[5:], sums)))
        os.makedirs(CACHE, exist_ok=True)
        with open(path or POINTS[1], 'a', encoding='utf-8') as f:
            f.write('\t'.join('' if v is None else '%.2f' % v if isinstance(v, float) else str(v) for v in found[n]) + '\n')
    return found


# ---- the fit ----

def lately(found):
    """The pages that the fit goes by: this week's, and those of the weeks before, back to the first that they do not meet together."""
    out = []
    for start in sorted({week_of(found, p.at) for p in found}, reverse=True):
        week = [p for p in found if week_of(found, p.at) == start and p.percent and seconds(p.at) > start + 300]       # one of five minutes after the reset shows the week before
        enough = sum(p.percent >= 5 for p in out) >= ENOUGH
        unknown = any(seconds(p.at) == start and p.percent > 1 for p in found)          # his reset lay somewhere before this page
        if enough and (unknown or fits(tuple(week + out))[1] > 1):
            break
        out = out if unknown else week + out
    return tuple(out)


@functools.lru_cache(None)
def fits(found):
    """All (weight of Opus's cached reads, of its output, dollars a percent) that meet every page, and how closely."""
    for slack in (.5, .6, .75, 1, 1.5, 2, 3, 5):
        good = []
        for read in (r / 20 for r in range(31)):
            for output in (o / 20 for o in range(41)):
                cost = [(p.base + read * p.read + output * p.output, p.percent) for p in found]
                for cut in (0, .5):                 # whether a page rounds or cuts off is not known
                    low, high = max(c / (x + cut + slack) for c, x in cost), min(c / max(x + cut - slack, .1) for c, x in cost)
                    if low <= high:
                        good += [(read, output, low), (read, output, (low + high) / 2), (read, output, high)]
        if good:
            return good, slack
    raise SystemExit('week.py: no weights meet the pages within 5 points. Does another session spend, or have the prices or the limits changed?')


def part(fit, s):
    """What was spent, as percent of the week."""
    return (s[0] + fit[0] * s[1] + fit[1] * s[2]) / fit[2]


def told(good, s):
    """The middle, the least and the most that the fits say."""
    v = sorted(part(f, s) for f in good)
    return v[len(v) // 2], v[0], v[-1]


def middle(good, s):
    return min(good, key=lambda f: abs(part(f, s) - told(good, s)[0]))


# ---- the output ----

def clock(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%d %b %H:%M')


def kinds(found):
    """How far the pages of each kind of week are met: [(words, pages, the most that one is off)]."""
    good = fits(found)[0]
    out = []
    for words, some in (('at the usual rate', [p for p in found if times(p.at) == 1]), ('while an offer runs', [p for p in found if times(p.at) > 1])):
        out.append((words, len(some), max((abs(told(good, p[5:8])[0] - p.percent) for p in some), default=0)))
    return out


def check(w, found):
    """How well the fit meets each page, and what it would have said of the last three without them."""
    recent = lately(found)
    good, slack = fits(recent)
    print('%d weights meet all %d pages within %.2f points: Opus\'s cached reads count %.2f to %.2f of their list price, its output %.2f to %.2f.' % (
        len(good), len(recent), slack, *(f(x[i] for x in good) for i in (0, 1) for f in (min, max))))
    for words, n, off in kinds(recent):
        print('Pages %s: %s.' % (words, '%d, met within %.1f points' % (n, off) if n else 'none'))
    early = fits(recent[:-3])[0] if len(recent) > 5 else None
    for n, p in enumerate(recent):
        print('  %s  shown %3d, fitted %.1f%s' % (p.at[:16], p.percent, told(good, p[5:8])[0], '; without the last three %.1f, between %.1f and %.1f' % told(early, p[5:8]) if early and n >= len(recent) - 3 else ''))
    for o in OFFERS:
        for p in found:
            start = week_of(found, p.at)
            if p.at >= o.end and iso(start) < o.end:
                before = together(spent(w, max(iso(start), o.start), o.end))
                print('  %s, after the offer\'s end in the same week: if the whole week were reckoned anew at the usual rate, it would show %.0f.' % (
                    p.at[:16], told(good, plus(p[5:8], [x * (o.times - 1) for x in before]))[0]))


def offers(found, now):
    """What is to say about the offers: one that no page has shown the end of, or that OFFERS does not hold."""
    o, last = OFFERS[-1], found[-1]
    if last.offer != times(last.at) and (last.offer > 1 or last.at > o.end):
        return 'ATTENTION: the page of %s shows %s. OFFERS in week.py has %dx for that time: enter the offer there, with its first and last moment.' % (
            clock(seconds(last.at)), '%dx' % last.offer if last.offer > 1 else 'no offer', times(last.at))
    if last.at < o.end:
        ends = clock(seconds(o.end))
        return ('The offer (%dx) %s %s UTC. From then on everything counts at the usual rate, and what was used before stays on the bar: so the Help Center says. '
                'No page of his from after it is there, so this is not seen yet. The next one comes in by itself: --week --fit says how well it is met.') % (o.times, 'ends' if now < seconds(o.end) else 'ended', ends)


def meter(w, readings):
    """Keep what the platform's meter says, and hold the time since its last reading against the transcripts."""
    path, now = CACHE + '/meter.tsv', iso(time.time())
    old = [l.split('\t') for l in open(path)] if os.path.exists(path) else []
    with open(path, 'a') as f:
        f.write('\t'.join([now, *readings]) + '\n')
    if old:
        s = collections.Counter()
        for who, found in jobs(w, old[-1][0], now).values():
            s['probe' if who == 'probe session' else 'shell' if who.startswith(('session', 'upkeep')) else 'own'] += sum(listed(x) for x, _ in found)
        print('Since %s the meter of this session rose by $%.2f. The transcripts hold $%.2f for the main thread and the agents, and $%.2f for the sessions that the meter leaves out.' % (
            old[-1][0][5:16], float(readings[0]) - float(old[-1][1]), s['own'], s['shell']))
        if len(readings) > 1 and len(old[-1]) > 2:
            print('That of the probe session rose by $%.2f, and its transcripts hold $%.2f.' % (float(readings[1]) - float(old[-1][2]), s['probe']))


def reached(used, pace, now, end):
    """When 100 % are reached at a pace of now, or None, and what is used at the end: after an offer the same work takes more."""
    edges = sorted(x for x in {end, *(seconds(t) for o in OFFERS for t in (o.start, o.end))} if now < x <= end)
    full, rate = None, times(iso(now))
    for edge in edges:
        here = pace * rate / times(iso(now))
        if full is None and here > 0 and used + here * (edge - now) / 3600 >= 100:
            full = now + (100 - used) / here * 3600
        used, now, pace, rate = used + here * (edge - now) / 3600, edge, here, times(iso(now))
    return full, used


def show(w, hours=1):
    """The pace by what spent it, then the estimate, its most needed lines last."""
    now, found = time.time(), points(w)
    start, end, last = week_of(found, iso(now)), next_reset(now), found[-1]
    same = seconds(last.at) >= start
    good, slack = fits(lately(found))
    fresh = spent(w, last.at if same else iso(start), iso(now))
    total = plus(last[5:8] if same else (0, 0, 0), together(fresh))
    best, low, high = told(good, total)
    fit = middle(good, total)
    hour = spent(w, iso(now - hours * 3600), iso(now))
    pace = part(fit, together(hour)) / hours
    print('The last %s, in points of the week:' % ('hour' if hours == 1 else '%g hours' % hours))
    rows = sorted(((part(fit, s), who) for who, s in hour.items() if who != 'fable'), reverse=True)
    print('\n'.join('  %5.2f  %s' % x for x in rows[:8]))
    if rows[8:]:
        print('  %5.2f  %d others' % (sum(x for x, _ in rows[8:]), len(rows) - 8))
    own = [p for p in lately(found) if p.fable]
    if own:
        print('Fable: %.0f %% of its own limit.' % (((last.fables if same else 0) + (fresh['fable'][0] if 'fable' in fresh else 0)) * sum(p.fable for p in own) / sum(p.fables for p in own)))
    print('Not in the count: use of Claude outside the two containers, as in the app, and what the probe session did after its last backup, whose last record is of %s UTC.' % clock(seconds(probe_until(w) or iso(0))))
    print(offers(found, now) or 'No offer runs.')
    print('NOW, %s UTC: %.0f %% of the week is used, between %.1f and %.1f. The last page: %d %% at %s.' % (clock(now), best, max(0, low - slack), high + slack, last.percent, clock(seconds(last.at))))
    full, used = reached(best, pace, now, end)
    print('PACE: %.1f points an hour. At this pace %s The reset: %s UTC.' % (pace, '100 %% is reached at %s UTC.' % clock(full) if full else '%.0f %% are left at the reset.' % (100 - used), clock(end)))


def fit_of(w, b):
    """The weights that the pages of a time say, up to the end of its week."""
    good = fits(lately([p for p in points(w) if seconds(p.at) <= next_reset(seconds(b))]))[0]
    return middle(good, (1., 1., 1.))


def line(fit, s, who):
    return '  %6.2f  %7.1fM written  %7.0fM read  %6.2fM output  %s' % (part(fit, s), s[3] / 1e6, s[4] / 1e6, s[5] / 1e6, who)


def added(rows):
    return functools.reduce(plus, rows, [0] * 6)


def accounts(w, a, b, words=None):
    """What a span of the talk's time went to, in points of the week and in tokens. With words: each job whose name has them."""
    fit = fit_of(w, b)
    days, t = [], seconds(a)
    while t < seconds(b):                           # by days, so that one sees whether the upkeep comes to rest
        end = min((t // 86400 + 1) * 86400, seconds(b))
        days.append((t, {k: v for k, v in spent(w, iso(t), iso(end)).items() if k != 'fable'}))
        t = end
    total = {}
    for _, s in days:
        for who, v in s.items():
            total[who] = plus(total.get(who, (0,) * 6), v)
    rows = lambda d: sorted(d.items(), key=lambda x: -part(fit, x[1]))
    if words:
        some = {k: v for k, v in total.items() if re.search(words, k, re.I)}
        print('\n'.join(line(fit, v, k) for k, v in rows(some)) or 'No job has these words in its name.')
        return
    kinds = {}
    for who, v in total.items():
        kind = re.match(r'(clone|worker)?', who)[0]
        kind = {'clone': 'clones', 'worker': 'workers'}.get(kind, who)
        kinds[kind] = plus(kinds.get(kind, (0,) * 6), v)
    upkeep = {k: v for k, v in kinds.items() if k.startswith('upkeep')}
    print('From %s to %s UTC, in points of the week:' % (clock(seconds(a)), clock(seconds(b))))
    large = [x for x in rows({k: v for k, v in kinds.items() if k not in upkeep}) if part(fit, x[1]) >= .1]
    small = [v for k, v in kinds.items() if k not in upkeep and k not in dict(large)]
    print('\n'.join(line(fit, v, k) for k, v in large))
    if small:
        print(line(fit, added(small), '%d others' % len(small)))
    print(line(fit, added(total.values()), 'ALL, with the upkeep'))
    print('The upkeep of the workbench, by step and by day:')
    print('\n'.join(line(fit, v, k) for k, v in rows(upkeep)) or '  nothing')
    for t, s in days:
        print('  %s  %5.2f' % (clock(t)[:6], sum(part(fit, v) for k, v in s.items() if k.startswith('upkeep'))))


def timeline(w, a='', b='9999', words=None):
    """The transcripts by the dates inside them, the first and the last record of each. Of a span also what each took in it, and the sum."""
    found = index().timeline(a, b)
    path = lambda t: t.files[-1].replace(os.path.expanduser('~'), '~')
    if not a:
        rows = [(t, '%-6s  %s' % (t.where, path(t)), None) for t in found]
    else:
        fit, by = fit_of(w, b), jobs(w, a, b)
        own = {p.of for p in w.everything()[0]}
        rows = [(t, '%s  %s' % (name, path(t)), added(s for _, s in x)) for t in found for name, x in [by.get(t) or (name_of(t, own), ())]]
    rows = [x for x in rows if not words or re.search(words, x[1], re.I)]
    for t, text, s in rows:
        print('%s  %s%s' % (t.first[:16], t.last[:16], '  ' + text if s is None else line(fit, s, text)))
    if a:
        print('%-34s%s' % ('SUM of %d, from %s to %s:' % (len(rows), a[5:16], b[5:16]), line(fit, added(s for *_, s in rows), '')))
    restored = sum(max(os.path.getmtime(p) for p in t.files) > seconds(t.last) + 600 for t in found if t.where == 'here')
    print('Dates are of the first and the last record. The files\' own dates %s.' % ('say the same' if not restored else 'do not: %d files are dated later than their last record, as after a restore' % restored))


def main(w, hours=1, check_it=False, readings=(), span=(), words=None):
    fetched()
    if span:
        return accounts(w, *span, words)
    if readings:
        meter(w, readings)
    if check_it:
        check(w, points(w))
    show(w, hours)
