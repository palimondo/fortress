#!/usr/bin/env python3
"""mistakes.py: cuts out of the marked conversation what the study of the coordinator's mistakes needs, by script alone.

  mistakes.py --out DIR [--from TIME] [--to TIME] [--share 240000]        DIR/mistakes-01.md and so on, and mistakes.json

An occasion is a message of the curator's, or a text of the coordinator's, at which something went wrong (cuts.py, Occasion): what was wrong,
with the state at that moment, the curator's words, the admission, what followed, and what had been said before on the matter. The occasions
stand in order of time, and a share is a stretch of days, so that an agent sees a kind come back. Between them stands every other message of the
curator's in one line, since a fault can hide in a plain question. After them stand, for the same stretch, the curator's words that no mark
holds, the rules of the skill, and the contexts.
"""
import collections
import datetime
import functools
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')
import cuts as C                 # noqa: E402

W, bare, stamp, cut = C.W, C.bare, C.stamp, C.cut
PATH = '.claude/skills/coordinator/SKILL.md'
SECTIONS = ('The standing goal', 'The curator\'s role and decisions', 'Talking to the curator', 'The record: what goes where')         # not the boot, the parts and the facts of the machine

HEAD = '''# The coordinator's mistakes: what the talk of %(a)s to %(z)s UTC holds (share %(n)d of %(of)d)

**Who is who.** The curator is the person in charge of the revival of the programming language Fortress. The coordinator is an AI session that talks to the curator, briefs workers (AI agents) and keeps the record. The curator often dictates, so a word may be misheard.

**How this was made.** Models had marked every point of the talk: what it does, what it goes back to, how it is meant. A script cut these passages by the marks, and nobody chose them by reading. Words in quotation marks are the talk's own; [...] is a cut of the script's, and what stands after "in short" is a marking model's sentence, not the talk's. "Model A" and so on stand for names of models.

**An occasion** starts with its number in the whole study, the time and the ID of the message that shows it. After the bar stands what the marks say: the curator *finds fault* or *says no*; it *led to an admission* of the coordinator's, though the words may name no fault; the curator *could not follow*; they *had to say it again*; or *the coordinator tells of it unasked*. Whether it was a mistake at all, whose, and of which kind, is for you to judge: a no can be a change of mind, and the coordinator can admit too much. One occasion can hold several mistakes, and several occasions can be about one.
- **faulted**: the words or the work that this goes back to, or that the admission takes back, with their time and ID. "On somebody's word": the text says that it has this from a worker or a report.
- **in hand**: the state at that very text or piece of work: the context (K1 and so on, listed at the end), how full it was in thousands of tokens, how long it had been open, and the tool calls between what had set the coordinator off and these words.
- **CURATOR**: the message, whole, or of a long one the sentences on this matter and, after "else in it", what the rest is about. **ADMITTED**: the coordinator's words, whole. **then**: what else it answered, promised or settled.
- **stood before**: what had been said earlier on the matter, in a marking model's words, the likeliest by ties, topic and words in common. Some of it won't belong.

**The lines with a dot** between the occasions are all other messages of the curator's: a short one in its words, a longer one in a marking model's words. The marks see no fault in them, but one can hide there: a question that is a reproach, or a wish that corrects.
'''


def loose(T, some, shown):
    """The curator's words that no mark holds, in messages that no occasion shows and whose line gives glosses alone: runs of eight words or more."""
    out = []
    for i, at in T.loose:
        t = T.M.text[i]
        said = T.clean(t.text[slice(*at)])
        if some[0][0] <= t.ts <= some[-1][0] and i not in shown and len(T.own(i)) > 400 and len(said.split()) > 7:
            out.append('- %s %s: "%s"' % (stamp(t.ts), i, cut(said, 250)))
    return out


git = lambda *a: C.B.lenses.git('-C', C.B.ROOT, *a).stdout.decode()


@functools.lru_cache(None)
def skill(commit):
    text = git('show', commit + ':' + PATH)
    text = text.split('---', 2)[-1]
    return text[text.index('## The standing goal'):] if '## The standing goal' in text else text


def written(a, z):
    """The rules of the coordinator's skill, the start of each, as main held them when a stretch began, and what came to it later."""
    first, last = (git('rev-list', '-1', '--before=' + x[:19] + 'Z', 'origin/main', '--', PATH).strip() for x in (a, z))
    if not first and not last:
        return ['The coordinator had no skill of its own yet.']
    out, known = [], set()
    if first:
        on = True
        for x in skill(first).split('\n'):
            if x.startswith('#'):
                on = x.strip('# ') in SECTIONS or not any(s in skill(first) for s in SECTIONS)
                out += ['*%s*' % x.strip('# ')] * on
            elif on and re.match(r' *(-|\d+\.) ', x) and not x.rstrip().endswith(':') and not re.match(r' *- its ', x):
                L = re.split(r'(?<=[.:]) ', x.lstrip(' -0123456789.'))
                out.append('- ' + cut(C.B.LINK.sub(']', ' '.join(L[:2] if L[0].endswith(':') else L[:1])), 130))
        known = {k.strip(' -') for k in re.split(r'(?<=[.:]) |\n', skill(first))}
    when = collections.OrderedDict()
    for h in reversed([x for x in git('log', '--first-parent', '--format=%H %cI', (first + '..' if first else '') + last, '--', PATH).split('\n') if x]):
        h, at = h.split()
        for x in re.split(r'(?<=[.:]) |\n', skill(h)):
            y = x.strip(' -')
            if y not in known and len(y) > 75 and not y.endswith((':', ';')):
                known.add(y)
                if y in skill(last):
                    when.setdefault(datetime.datetime.fromisoformat(at).astimezone(datetime.timezone.utc).strftime('%m-%d %H:%M'), []).append(y)
    if when:
        out.append('*Sentences that came into it in the stretch and were still there at its end, by the time when main got them:*')
        out += ['- %s: %s' % (at, ' | '.join(cut(y, 130) for y in L[:8]) + (' | and %d more' % (len(L) - 8) if len(L) > 8 else '')) for at, L in when.items()]
    return out


def contexts(T, some):
    """Each context of a stretch: when, how it opened, how full it was, and what of the skill and the record it had read, with the time."""
    out = []
    T.rows
    for k, c in enumerate(T.contexts):
        L = [r for r in c if r['kind'] == 'coordinator' and some[0][0] <= r['ts'] <= some[-1][0]]
        if not L:
            continue
        full, loads = [W.size(r) for r in c if r['kind'] == 'answer'], []
        clock = {r['id']: r['ts'] for r in c if r['kind'] == 'call'}
        part = W.part_named(c)[0]
        path = C.B.lenses.lens_file(os.path.join(W.BACKUP, 'workbench'), 'files', part.name)
        for x in C.B.lenses.lines(path)[1:] if os.path.exists(path) else ():
            f = x.get('file') or ''
            m, r = re.search(r'skills/([\w-]+)/(?:references/)?([\w.-]+?)(?:\.md)?$', f), re.search(r'coordinator/(BOOT|PLAN|HELD|POSITIONS|FACTS|INDEX|review-queue)\.md$', f)
            name = (m[1] if m[2] == 'SKILL' else m[1] + '/' + m[2]) if m else r[1] if r else ''
            if name and '.py' not in name and '.sh' not in name and name not in {n for n, _ in loads}:
                loads.append((name, stamp(x.get('timestamp') or clock.get(x['id']) or c[0]['ts'])[6:]))
        out.append('- K%d, %s to %s, after %s; %dK to %dK; %d texts; read: %s' % (k + 1, stamp(c[0]['ts']), stamp(c[-1]['ts']), c[0]['text'], min(full, default=0) // 1000, max(full, default=0) // 1000, len(L), ', '.join('%s %s' % x for x in loads) or 'nothing found'))
    return out


def counts(T, L):
    """What a script can count over all occasions, for whoever puts the shares together."""
    out, days, talk = ['# Counts by script, %d occasions' % len(L)], collections.Counter(), collections.Counter()
    for o in L:
        days[T.M.text[o.i].ts[:7]] += 1
    for t in T.M.text.values():
        talk[t.ts[:7]] += t.who == 'curator' and T.inside(t.ts) and t.part in T.read
    out.append('- by month, occasions (messages of the curator\'s): ' + ', '.join('%s %d (%d)' % (d, days[d], talk[d]) for d in sorted(talk) if talk[d]))
    kinds = collections.Counter(w for o in L for w in {w for x in o.why.values() for w in x})
    out.append('- by what the marks say, one occasion can have several: ' + ', '.join('%s %d' % (C.WHY[k], v) for k, v in kinds.most_common()))
    bands = ((0, 200), (200, 300), (300, 400), (400, 500), (500, 600), (600, 1000))
    band = lambda full: next(('%d-%dK' % b for b in bands if b[0] * 1000 <= full < b[1] * 1000), 'more')
    at = collections.Counter(band(T.rows[bare(x[0])][0][3]) for o in L for x in T.places(o)[:1] if bare(x[0]) in T.rows)
    every = collections.Counter(band(full) for i, some in T.rows.items() for k, n, r, full in some[:1] if r['kind'] == 'coordinator')
    out.append('- how full the context was at the faulted words or work, of all the coordinator\'s texts there: ' + ', '.join('%s %d of %d' % ('%d-%dK' % b, at['%d-%dK' % b], every['%d-%dK' % b]) for b in bands))
    return '\n'.join(out) + '\n'


def main(*argv):
    o = C.options(list(argv), out='', share='240000', to=None, **{'from': None})
    if not o['out']:
        sys.exit(__doc__)
    T = C.Talk(o['from'], o['to'])
    L = T.occasions
    shown = {x.i for x in L}
    blocks = sorted([(T.M.text[x.i].ts, C.block(T, x, before=2, least=12), x) for x in L] + [(ts, line, None) for ts, line in T.log(shown)], key=lambda b: b[0])
    parts, texts = C.shares(blocks, int(o['share']) - 24000), []
    for n, some in enumerate(parts, 1):
        lost = loose(T, some, shown)
        texts.append('\n\n'.join([HEAD % dict(a=stamp(some[0][0]), z=stamp(some[-1][0]), n=n, of=len(parts)), '# The occasions (%d), with the other messages between them' % sum(bool(b[2]) for b in some), C.together(some),
                                  '# Words of the curator\'s that no mark holds (%d)\nParts of the messages above that stand there in short.\n' % len(lost) + '\n'.join(lost),
                                  '# The rules of the coordinator\'s skill\nAs they stood when this stretch began, the first sentence of each; without the boot, the parts and the machine.\n' + '\n'.join(written(some[0][0], some[-1][0])),
                                  '# The contexts\nA context opens after a compaction or a clear; what came before is then known only by a summary and by the files that are read.\n' + '\n'.join(contexts(T, some))]) + '\n')
    C.lay(o['out'], 'mistakes', texts, dict(occasions=len(L), shares=[dict(share=n, of=[some[0][0], some[-1][0]], occasions=[b[2].i for b in some if b[2]]) for n, some in enumerate(parts, 1)]))
    with open(o['out'] + '/mistakes-counts.md', 'w') as f:
        f.write(counts(T, L))


if __name__ == '__main__':
    main(*sys.argv[1:])
