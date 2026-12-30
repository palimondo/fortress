#!/usr/bin/env python3
"""annotations.py: two lenses of the workbench that readers made: "annotations", what the curator and the coordinator did with each stretch of
their words, and "glosses", a reader's sentence on each stretch. The steps of a reading (annotate.py) each write a file of their own while
they run (marks-, extras-, claims-, again-, topics-, episodes-, names-); this joins them for each part that is read, and stores them beside
conversation/, from where the backup takes them. marks.py asks them. What each value means: SCHEME.md (blocks.py names its folder).

  annotate.py ARGS.json --store               does all of it for a reading, by the command that made it
  annotations.py --join STEPS [NAME]          joins and stores what the steps have left for all parts; STEPS is their tag, as marks.py takes
                                              it: talk+extras-talk.small+topics-talk.large. A second time it changes nothing.
                                              NAME stands behind the names of the lenses, for a trial: annotations-NAME.
                                              --drop glosses leaves these out, --drop subject,topic,opens a field of the points;
                                              --out DIR writes to another base than the backup's workbench/
  annotations.py --check [NAME]               whether every number stands once in its message, every pointer leads to a point, and every
                                              word that is not the reader's own stands in the talk
  annotations.py --size [NAME]                how large they are beside the talk that they are about, field by field
  annotations.py --gloss ID...                the gloss of a point, or those of a message
  annotations.py --unread [NAME]              the talk that no reader has marked yet
  annotations.py --restore STEPS PART...      writes the files of the steps again, from the lenses, into READING_BASE: for a pass that is to
                                              be made anew. PART is the ID that a part starts with. annotate.py does it by itself

The first line of a file says what it is, as in every lens; then comes a line for each message or text that holds marks:

  {"id":"c2622ea3-8415","episode":"68f28ffe-4a81.1","subject":"copy hook","topic":"copies of the coordinator",
   "points":[{"n":1,"at":[0,24],"act":"accept","to":["cd095b97-1d78.3"]},{"n":3,"at":[25,61],"act":"request+standing","to":["?hook size"]}]}

These two lenses are the one home of the marks: the steps' files are made from them where they lack (restore), and a mark that is wrong is
corrected here. A part that still goes on is stored too, as far as it is read (new_talk.py): its first line says "open" where else the hash of
its conversation stands, and "until" names the last message or text that a reader has had, and "known" the last record that there was then (left() says what for). When the
rest is read, the hash comes in.

The points stand in the order of the text. "n" is a point's number in its message, and "c2622ea3-8415.3" points to it: the number, not the
place in the array. It never changes, and once a point has fallen away its number is not given again; "gone" beside the ID lists these. A
field beside the ID holds for every point that hasn't its own; null says that the point has none. A place is a string: "ID.n" a point,
"ID[a:b]" words that no point holds, "ID" a message or work, "?words" words from before that a script has to look for, "page" the passage of
a page. topics.json in the same folder has the wide topics, each with its narrow ones.

A line of glosses, by the same numbers: {"id":"c2622ea3-8415","glosses":{"1":"The curator wants the hook switched on at once."}}
A script fetches a gloss where the words of a point say too little by themselves, or are cut, and looks for a word in it too.
"""
import collections
import functools
import json
import os
import re
import sys

import blocks as B
import instruction as I

W = B.W
SHARED = ('episode', 'subject', 'topic')                # what stands beside the ID, if points agree on it
OPTIONAL = ('glosses', 'subject', 'topic', 'opens')        # what can be left out, each with less in the answers that use it
PLACE = re.compile(r'(\w{8}-\w{4}(?:\.\d+)?)(?:\[(\d+):(\d+)\])?$')
number = lambda i: int(i.partition('.')[2] or 0)


def lens(name=''):
    return 'annotations' + ('-' + name if name else '')


def beside(name=''):
    return 'glosses' + ('-' + name if name else '')


def name_of(tag):
    """The name behind the lens that a tag of marks.py means, or None if it means the files of the steps."""
    return tag[len(lens()) + 1:] if re.fullmatch(r'annotations(-[\w-]+)?', tag) else None


def home():
    """The workbench that the backup keeps. ANNOTATIONS_BASE in the environment names another folder, for a trial."""
    return os.environ.get('ANNOTATIONS_BASE') or W.BACKUP + '/workbench'


def stored(what, part, base=None):
    return B.stored(what, part, base or home())


def first_line(what, part, base=None):
    """What a stored file says of itself; {} without a file."""
    path = W.lenses.lens_file(base or home(), what, part.name)
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return json.loads(f.readline())


def left(part, head):
    """What nobody has read of a part, by the first line of its marks: (its messages and texts, IDs of those among them that came late). A
    comment on a page has the time at which it was written, so it can come to stand before what was read by then: its record is newer than the
    one that "known" names."""
    rows = [r for r in W.rows(part) if r['kind'] in ('curator', 'coordinator') and r['text'] not in ('.', '')]
    ids = [r['id'] for r in rows]
    if head.get('until') not in ids:
        return rows, []
    k, lines = ids.index(head['until']) + 1, W.lines_of(part)
    at = next((n for n, x in enumerate(lines) if W.short_id(x['uuid']) == head.get('known')), len(lines))
    new = json.dumps(lines[at + 1:])
    late = [r for r in rows[:k] if r.get('via') == 'page' and '"%s' % r['id'] in new]
    return late + rows[k:], [r['id'] for r in late]


def unread(name='', base=None, since=''):
    """The talk that no reader has marked, in the parts that begin at a moment or later: [(part, left() of it, the first line of its marks or
    {})]. A part without a word of the curator's counts for nothing, and so does the end of one."""
    out = []
    for part in W.everything()[0]:
        head = first_line(lens(name), part, base)
        if part.start < since and not head or head and not head.get('until'):
            continue
        rows, late = left(part, head)
        if late or any(r['kind'] == 'curator' for r in rows):
            out.append((part, rows, late, head))
    return out


def table(name='', base=None):
    """{narrow topic: its wide one}"""
    path = '%s/%s/topics.json' % (base or home(), lens(name))
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return {n: wide for wide, narrow in json.load(f).items() for n in narrow}


# ---- the steps' files ----

def steps(tag, part):
    """What the steps left for a part, each point with all that they say of it: ({ID: point}, {ID: episode}, [name], {message: "none", ...})."""
    tag, *more = tag.split('+')
    points, episodes, read = {}, {x['id']: x for x in B.stored('episodes-' + tag, part) or ()}, {}
    for x in B.stored('marks-' + tag, part) or ():
        read.setdefault(B.bare(x['id']), x['act'])                      # "none" for a message that a reader found empty
        if x['act'] not in ('none', 'unread', 'gone'):
            points[x['id']] = dict(x, more=list(x.get('more', ())))
    for y in more:
        for x in B.stored(y, part) or ():
            p = points.get(x['id'])
            if p:
                p['more'] += [z for z in x.get('more', ()) if z not in p['more']]
                p.update({k: [{'id': i} for i in x[k]] for k in ('restates', 'replaces') if k in x})
                p.update({k: x[k] for k in ('ground', 'asked', 'topic') if k in x})
    return points, episodes, list(B.stored('names-' + tag, part) or ()), read


def restore(tag, name, part, base=None):
    """The files of the steps, made again from the stored lenses into the folder of the steps (blocks.TRIAL): the points with their numbers,
    so that a pass can be made anew, or go on, and the join gives the same lines. What only a step of its own needs is not in the lenses: which
    points "cut" had asked about, and a claim that was not somebody else's. Gives whether something was stored of the part."""
    lines = stored(lens(name), part, base)
    if lines is None:
        return False
    head, (points, episodes, names, read), said = first_line(lens(name), part, base), unpack(lines, table(name, base)), glosses(name, part, base)
    by, out = dict(x.partition(': ')[::2] for x in head['by'].split('; ')), collections.defaultdict(list)
    for i, act in read.items():
        mine = [p for j, p in points.items() if B.bare(j) == i]
        for p in mine:
            out['marks'].append({k: v for k, v in dict(id=p['id'], at=p['at'], act=p['act'], more=[x for x in p['more'] if x == I.DONE], says=said.get(p['id'], ''), subject=p['subject'], episode=p.get('episode'), to=p['to'], retracts=p.get('retracts'), made=p.get('made')).items() if v not in (None, '', []) or k in ('to', 'at', 'more')})
            out['extras'].append(dict(id=p['id'], more=[x for x in p['more'] if x != I.DONE]))
            out['claims'] += [dict(id=p['id'], ground=p.get('ground'))] * ('ground' in p)
            out['again'].append(dict(id=p['id'], **{k: [t['id'] for t in p.get(k, ())] for k in ('restates', 'replaces')}))
            out['topics'] += [dict(id=p['id'], topic=p.get('topic'))] * ('topic' in p)
        if not mine and act != 'read':
            out['marks'].append(dict(id=i, act=act))
    out['marks'] += [dict(id='%s.%d' % (line['id'], n), at=[-1, -1], act='gone', says='', subject='') for line in lines for n in line.get('gone', ())]
    out['names'], out['episodes'] = names, list(episodes.values())
    first, *more = tag.split('+')
    for x, file in [(x, '%s-%s' % (x, first)) for x in ('marks', 'names', 'episodes')] + [(x.partition('-')[0], x) for x in more]:
        path = W.lenses.lens_file(B.TRIAL, file, part.name)
        if out[x] or x in by:
            save(path, ''.join(json.dumps(y, ensure_ascii=False) + '\n' for y in [dict(lens=file, of=part.of, part=part.part, on=head['on'], by=by.get(x, by.get('marks', '')), made=head['made']), *out[x]]))
        elif os.path.exists(path):
            os.remove(path)
    return True


# ---- the stored form ----

@functools.lru_cache(None)
def spoken():
    """Every word of the talk."""
    return {w for t in B.texts() for w, _, _ in B.words_of(t.text)}


def seekable(text):
    """Words to search for, or a name that was explained, without the words that the talk doesn't have. A reader may search with words of its
    own (instruction.py, "passage"), and it words the name itself. A search finds only a text that holds them all, so one such word would hide
    what the others lead to."""
    for w, a, b in reversed(B.words_of(text)):
        if w not in spoken():
            text = text[:a] + text[b:]
    return ' '.join(text.split())


def place(t):
    """A place of the steps, {"id", "at", "how", "seek"}, as a string. Where a point stands the range is the point's."""
    if not t.get('id'):
        return 'page' if t.get('how') == 'page' else '?' + seekable(t.get('seek', ''))
    return t['id'] + ('[%d:%d]' % tuple(t['at']) if t.get('at') and '.' not in t['id'] else '')


def placed(x):
    if x == 'page':
        return dict(how='page')
    m = PLACE.match(x)
    return dict(seek=x[1:]) if not m else dict(id=m[1], at=[int(m[2]), int(m[3])]) if m[2] else dict(id=m[1])


def pack(points, episodes, names, read, gone=None, drop=()):
    """The lines of a context, in the order of time. gone: {message: the numbers that have fallen away}"""
    when = {t.id: (t.ts, t.id) for t in B.texts()}
    by, said, gone, out = collections.defaultdict(list), collections.defaultdict(list), gone or {}, []
    for i, p in points.items():
        by[B.bare(i)].append(p)
    for n in names:
        name = seekable(n['name'])      # it is looked up as words are searched for; the range has the coordinator's own words for the thing
        if B.words_of(name):
            said[n['id']].append([name, *n['at']])
    for i in sorted({*by, *said, *read}, key=lambda i: when.get(i, ('', i))):
        line, mine = dict(id=i), sorted(by.get(i, ()), key=lambda p: (p['at'], number(p['id'])))
        fields = [{k: (p[k][1] if k == 'topic' else p[k]) for k in SHARED if k not in drop and p.get(k)} for p in mine]
        for k in SHARED:
            top = collections.Counter(f[k] for f in fields if k in f).most_common(1)
            if top:
                line[k] = top[0][0]
        if not mine and read.get(i, 'none') != 'none':
            line['unread'] = True
        line['points'] = []
        for p, f in zip(mine, fields):
            x = dict(n=number(p['id']), at=p['at'], act='+'.join([p['act'], *p['more'], *([p['ground']] if p.get('ground') in I.HELD else [])]))
            x.update({k: [place(t) for t in p[k]] for k in I.LINKS if p.get(k)})
            x.update({k: f.get(k) for k in SHARED if k in line and f.get(k) != line[k]})
            x.update({k: p[k] for k in ('made',) if k in p})
            if p['id'] in episodes and 'opens' not in drop:
                x['opens'] = {k: v for k, v in episodes[p['id']].items() if k != 'id' and v}
            line['points'].append(x)
        if gone.get(i):
            line['gone'] = sorted(gone[i])
        if i in said:
            line['names'] = said[i]
        out.append(line)
    return out


def subjects(name=''):
    """{subject: [wide topic, narrow topic]} of all that is stored: a later reading takes these topics up."""
    return {p['subject'].strip().lower(): p['topic'] for part in W.everything()[0] for p in load(name, part)[0].values() if p.get('topic') and p.get('subject')}


def explained(lines, points):
    """The glosses of a context, a line for each message of its stored form."""
    for line in lines:
        said = {str(x['n']): points[i]['says'] for x in line['points'] for i in ['%s.%d' % (line['id'], x['n'])] if points[i].get('says')}
        if said:
            yield dict(id=line['id'], glosses=said)


def glosses(name, part, base=None):
    """{point: its gloss}, as far as they are kept."""
    return {'%s.%s' % (x['id'], n): text for x in stored(beside(name), part, base) or () for n, text in x['glosses'].items()}


def unpack(lines, wide):
    """The same as steps() gives, from the lines of a stored context."""
    points, episodes, names, read = {}, {}, [], {}
    for line in lines:
        read[line['id']] = 'unread' if line.get('unread') else 'read' if line['points'] or line.get('names') else 'none'
        for x in line['points']:
            i, (act, *more) = '%s.%d' % (line['id'], x['n']), x['act'].split('+')
            p = dict({k: line[k] for k in SHARED if k in line}, **{k: v for k, v in x.items() if k not in ('n', 'opens', *I.LINKS)})
            p.update(id=i, act=act, more=[m for m in more if m not in I.CLAIMS], subject=p.get('subject') or '', to=[])
            p.update({k: [placed(t) for t in x[k]] for k in I.LINKS if k in x}, **{'ground': m for m in more if m in I.CLAIMS})
            if p.get('topic'):
                p['topic'] = [wide.get(p['topic'], ''), p['topic']]
            points[i] = {k: v for k, v in p.items() if v is not None}
            if 'opens' in x:
                episodes[i] = {'id': i, 'subject': '', 'wanted': '', 'came': '', **x['opens']}
        names += [dict(id=line['id'], name=name, at=[a, b]) for name, a, b in line.get('names', ())]
    return points, episodes, names, read


def load(name, part, base=None):
    """What steps() gives, from the stored form; four empty ones without a file."""
    lines = stored(lens(name), part, base)
    return unpack(lines, table(name, base)) if lines is not None else ({}, {}, [], {})


def save(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'w') as f:
        f.write(text)
    os.replace(path + '.tmp', path)


def topics(name, base, found):
    """Takes new narrow topics into the table. found: {narrow: wide}. Whether it is another one now."""
    wide = table(name, base)
    for n in found:
        if wide.get(n, found[n]) != found[n]:
            print('the topic "%s" stands under "%s" and now under "%s": the first one stays' % (n, wide[n], found[n]), file=sys.stderr)
    if not set(found) - set(wide):
        return False
    out = collections.defaultdict(list)
    for n, w in sorted({**found, **wide}.items(), key=lambda x: x[::-1]):
        out[w].append(n)
    save('%s/%s/topics.json' % (base, lens(name)), json.dumps(out, ensure_ascii=False, indent=0) + '\n')
    return True


def fallen(tag, name, part, points, base):
    """({message: the numbers that have fallen away}, [what is wrong]): a number stands for one point for good. What the steps call "gone"
    has fallen away, and what stood in the stored form and isn't there any more."""
    gone, wrong, there = collections.defaultdict(set), [], set()
    for x in B.stored('marks-' + tag.split('+')[0], part) or ():
        if x['act'] == 'gone':
            gone[B.bare(x['id'])].add(number(x['id']))
        elif x['act'] not in ('none', 'unread'):
            wrong += [x['id'] + ' stands twice'] * (x['id'] in there)
            there.add(x['id'])
    for line in stored(lens(name), part, base) or ():
        i = line['id']
        gone[i] |= {*line.get('gone', ())} | {x['n'] for x in line['points'] if '%s.%d' % (i, x['n']) not in points}
        wrong += ['%s.%d stands now for other words' % (i, x['n']) for x in line['points'] if '%s.%d' % (i, x['n']) in points and not B.over(x['at'], points['%s.%d' % (i, x['n'])]['at'])]
    wrong += ['%s.%d had fallen away and is given again' % (i, n) for i, L in gone.items() for n in sorted(L) if '%s.%d' % (i, n) in points]
    return gone, wrong


def made_of(tag, name, part, drop, base, until=None):
    """What the steps of a part come to: (the files' first line, {lens: lines}, {narrow topic: wide}, [what is wrong]); None without a reading.
    until: of a part that has more, (the last message or text that was read, the last record that there was then)."""
    points, episodes, names, read = steps(tag, part)
    if not read:
        return None
    gone, wrong = fallen(tag, name, part, points, base)
    on = lambda x: W.lenses.lens_file(B.TRIAL, x, part.name)
    heads = {x: W.lenses.lines(on(x))[0] for x in ['marks-' + tag.split('+')[0], *tag.split('+')[1:]] if os.path.exists(on(x))}
    ground, now = heads['marks-' + tag.split('+')[0]]['on'].get('conversation'), W.lenses.hash_of(W.lenses.lens_file(W.BACKUP + '/workbench', 'conversation', part.name))
    if part.open and not until:
        wrong.append('%s: its conversation has not ended' % part.name)
    elif not until and ground not in (now, W.lenses.OPEN):
        wrong.append('%s: its conversation has changed since it was read, so its ranges may not fit' % part.name)
    head = dict(of=part.of, part=part.part, on=dict(conversation=W.lenses.OPEN if until else now), **(dict(until=until[0], known=until[1]) if until else {}), by='; '.join('%s: %s' % (x.partition('-')[0], h['by']) for x, h in heads.items()), made=max(h['made'] for h in heads.values()))
    lines = pack(points, episodes, names, read, gone, drop)
    return head, {lens(name): lines, beside(name): [] if 'glosses' in drop else list(explained(lines, points))}, {p['topic'][1]: p['topic'][0] for p in points.values() if p.get('topic')}, wrong


def join(tag, name='', only=None, drop=(), base=None, until=None):
    """Joins what the steps have left for all parts, or for those of these names, and stores it: (parts, how many files are new or changed).
    All at once, since the pointers of one part lead into others: if anything is wrong, nothing is written, and it ends with a message.
    until: {name of a part that is not read to its end: (the last message or text that was read, the last record that there was)}"""
    base = base or home()
    parts = [p for p in W.everything()[0] if only is None or p.name in only]
    new = {p: x for p in parts for x in [made_of(tag, name, p, drop, base, (until or {}).get(p.name))] if x}
    wrong = [x for *_, L in new.values() for x in L] or faults([x[1][lens(name)] if p in new else stored(lens(name), p, base) or () for p in W.everything()[0] for x in [new.get(p)]])
    if wrong:
        sys.exit('nothing stored, %d faults: %s' % (len(wrong), '; '.join(wrong[:8])))
    changed = 0
    with W.Lock(base):
        changed += topics(name, base, {n: w for _, _, found, _ in new.values() for n, w in found.items()})
        for p, (head, files, _, _) in new.items():
            for x, lines in files.items():
                was, facts = first_line(x, p, base), lambda h: {k: v for k, v in h.items() if k not in ('by', 'made')}
                if lines and not (facts(was) == facts(dict(lens=x, **head)) and stored(x, p, base) == lines):          # by whom and when is no news
                    text = ''.join(json.dumps(y, ensure_ascii=False, separators=(',', ':')) + '\n' for y in [dict(lens=x, **head), *lines])
                    changed += bool(W.lenses.conversation.save(W.lenses.lens_file(base, x, p.name), text.encode('utf-8', 'replace'), p.start, p.end))
    return len(new), changed


def faults(files):
    """What is wrong in the lines of all parts: a number that stands twice in its message or has fallen away, a pointer that leads to no
    point, and in a name or in words to search for a word that the talk doesn't have. The other words are the reader's own."""
    there, wrong, said, size = set(), [], spoken(), {t.id: len(t.text) for t in B.texts()}
    for line in (x for lines in files for x in lines):
        for x in line['points']:
            i = '%s.%d' % (line['id'], x['n'])
            wrong += [i + ' stands twice'] * (i in there) + [i + ' has fallen away'] * (x['n'] in line.get('gone', ()))
            wrong += [i + ' goes past the end of its text'] * (x['at'][1] > size.get(line['id'], 1 << 30))
            there.add(i)
        for text in [name for name, _, _ in line.get('names', ())] + [t[1:] for x in line['points'] for k in I.LINKS for t in x.get(k, ()) if t[:1] == '?']:
            wrong += ['%s: the talk has no word "%s"' % (line['id'], w) for w, _, _ in B.words_of(text) if w not in said]
    for lines in files:
        for i, p in unpack(lines, {})[0].items():
            to = [t['id'] for k in I.LINKS for t in p.get(k, ()) if '.' in t.get('id', '')] + ([p['episode']] if p.get('episode') else [])
            wrong += ['%s -> %s leads to no point' % (i, x) for x in to if x not in there]
    return wrong


def check(name='', base=None):
    return faults([stored(lens(name), p, base) or () for p in W.everything()[0]])


def size(name='', base=None):
    base = base or home()
    talk, n, marks, extra, fields = 0, 0, 0, 0, collections.Counter()
    for part in W.everything()[0]:
        path = W.lenses.lens_file(base, lens(name), part.name)
        if os.path.exists(path):
            n += 1
            talk += sum(len(r['text']) for r in W.rows(part) if r['kind'] in ('curator', 'coordinator'))
            with open(path) as f:
                marks += len(f.read())
            if stored(beside(name), part, base):
                with open(W.lenses.lens_file(base, beside(name), part.name)) as f:
                    extra += len(f.read())
            for line in stored(lens(name), part, base):
                for p in [{k: v for k, v in line.items() if k != 'points'}, *line['points']]:
                    fields.update({k: len(json.dumps(v, ensure_ascii=False)) + len(k) + 4 for k, v in p.items()})
                fields['number of points'] += len(line['points'])
    points = fields.pop('number of points', 0)
    print('%d contexts, %d points: %d characters beside %d of talk, %.2f to 1; the glosses beside them %d, %.2f to 1' % (n, points, marks, talk, marks / max(1, talk), extra, extra / max(1, talk)))
    print('; '.join('%s %d' % x for x in fields.most_common()))


def main(*what):
    drop, base, rest = [], None, list(what)
    if '--drop' in rest:
        k = rest.index('--drop')
        drop = rest[k + 1].split(',')
        del rest[k:k + 2]
    if '--out' in rest:
        k = rest.index('--out')
        base = rest[k + 1]
        del rest[k:k + 2]
    if set(drop) - set(OPTIONAL):
        sys.exit('only these can be left out: ' + ', '.join(OPTIONAL))
    if rest[0] == '--join' and len(rest) > 1:
        print('%d parts joined, %d files new or changed' % join(*rest[1:3], drop=drop, base=base))
    elif rest[0] == '--check':
        print('\n'.join(check(*rest[1:2], base=base)) or 'every number stands once, every pointer leads to a point, every word that is not the reader\'s own stands in the talk')
    elif rest[0] == '--unread':
        for part, rows, _, begun in unread(*rest[1:2], base=base):
            print('%s to %s, %s to %s: %d messages of the curator\'s, %d characters%s' % (rows[0]['id'], rows[-1]['id'], rows[0]['ts'][:16], rows[-1]['ts'][:16], sum(r['kind'] == 'curator' for r in rows), sum(len(r['text']) for r in rows), '; what stands before in this part is read' if begun else ''))
    elif rest[0] == '--restore' and len(rest) > 2:
        for part in W.everything()[0]:
            if any(part.part.partition('-')[2].startswith(x) or part.name == x for x in rest[2:]):
                print(part.name, 'restored into ' + B.TRIAL if restore(rest[1], '', part, base) else 'is not stored')
    elif rest[0] == '--gloss':
        for part in W.everything()[0]:
            for i, text in glosses('', part, base).items():
                if any(i == x or B.bare(i).startswith(x) for x in rest[1:]):
                    print(i, text)
    elif rest[0] == '--size':
        size(*rest[1:2], base=base)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
