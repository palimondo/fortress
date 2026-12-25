#!/usr/bin/env python3
"""coverage.py: counts how many of the cases that earlier studies had found have their place in a cut, so that a script can prove a
cut before an agent reads it.

  coverage.py KEY.json CUT...        [--misses]  each case that is not whole, with what is missing      [--ids]  the cases by state
  coverage.py KEY.json CUT... --steps            for cases that are episodes: of the messages of each, how many stand whole in the cut, how
                                                 many of them in the one file and in the one block that hold the most
  coverage.py KEY.json --answers LINES.jsonl     how many of the cases the answers of a run name: a line names a case if it holds, in whatever
                                                 field, an ID of its first role; "whole" if it holds one of each role
  KEY   a list of cases: {"case", "title", "from", "places": [{"role", "id", "words"}]}. The files of keys/ hold them; their first
        entry says where they come from. "words" are the words that show the case, as they stand in the message "id", all of its pieces
        where a \u2026 parts them; a place without words is a whole message or a piece of work
  CUT   the files that a cut consists of. A case has to stand in one block of one file (a block starts with a line that begins with
        "## " or "**" and a number), since an agent has one file and reads a case as one

A place is in the cut if four of five of its runs of five words stand there, in one block (all its words, if it is shorter). A place
without words is in it if a run of twelve words of the message stands there, or its ID. A case is
  whole      if the block that holds its first place holds a place of each role that the case has
  one share  if one file holds a place of each role, in different blocks
  apart      if every role has a place somewhere in the cut
  half       if its first role (the fault, or the thing agreed) is there, and another is missing
  missing    if not even that is there
"""
import collections
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get('ANNOTATE') or os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../../../../.claude/skills/coordinator/scripts/annotate'))
import blocks as B          # noqa: E402

BLOCK = re.compile(r'^(?=#+ |\*\*\d+\*\* |\u00b7 )', re.M)
said = lambda text: [w for w, _, _ in B.words_of(text)]
runs = lambda L, n: {tuple(L[i:i + n]) for i in range(len(L) - n + 1)}


def plain(text):
    """A cut without what a script put between the words: the names of models, which it had replaced."""
    return re.sub(r'\bmodel [A-Z]\b', 'model', text)


class Cut:
    def __init__(self, paths):
        found = [(k, x) for k, p in enumerate(paths) for x in BLOCK.split(open(p).read()) if x.strip()]
        self.file, self.blocks = [k for k, _ in found], [x for _, x in found]
        self.of5, self.of12, self.short = collections.defaultdict(set), collections.defaultdict(set), []
        for n, b in enumerate(self.blocks):
            L = said(plain(b))
            for r in runs(L, 5):
                self.of5[r].add(n)
            for r in runs(L, 12):
                self.of12[r].add(n)
            self.short.append(' ' + ' '.join(L) + ' ')

    def holds(self, place):
        """The numbers of the blocks in which a place stands."""
        if place.get('words'):
            found = []
            for x in re.split(r'\s*(?:\u2026|\[\.\.\.\])\s*', place['words']):
                out = set()
                found.append(out)
                L = said(x)
                if len(L) < 5:
                    near = ' ' + ' '.join(L) + ' '
                    out |= {n for n, s in enumerate(self.short) if near in s and (len(L) > 2 or place['id'][:8] in self.blocks[n])}
                    continue
                R = runs(L, 5)
                count = collections.Counter(n for r in R for n in self.of5.get(r, ()))
                out |= {n for n, k in count.items() if k >= 0.8 * len(R)}
            return set.intersection(*found)
        text = TEXT.get(place['id'])
        out = {n for n, b in enumerate(self.blocks) if place['id'][:8] in b}
        if text:
            out |= {n for r in runs(said(text.text), 12) for n in self.of12.get(r, ())}
        return out


TEXT = {t.id: t for t in B.texts()}
READ = {n for n, part in enumerate(B.W.everything()[0]) if B.stored(os.environ.get('MARKS') or 'annotations', part, B.W.BACKUP + '/workbench') is not None}


def known(case):
    """Whether readers have marked the talk of a case: at least one place of each role, apart from the work, which has no text."""
    roles = collections.defaultdict(list)
    for p in case['places']:
        roles[p['role']].append(p['id'] in TEXT and TEXT[p['id']].part in READ)
    return all(any(L) for r, L in roles.items() if r != 'wrong')


def judge(case, cut):
    """(state, {role: blocks})"""
    roles = collections.OrderedDict()
    for p in case['places']:
        roles.setdefault(p['role'], set()).update(cut.holds(p))
    first = next(iter(roles))
    if not roles[first]:
        return 'missing', roles
    if any(all(n in b for b in roles.values()) for n in roles[first]):
        return 'whole', roles
    files = [{cut.file[n] for n in b} for b in roles.values()]
    return 'one share' if set.intersection(*files) else 'apart' if all(roles.values()) else 'half', roles


def steps(case, paths):
    """(messages, those whole in some file, the most in one file, the most in one block) of an episode. A message is whole if four of
    five of its runs of five words stand there; the lines that it quotes don't count."""
    files = [(set(), []) for _ in paths]
    for (every, each), p in zip(files, paths):
        for b in BLOCK.split(open(p).read()):
            each.append(runs(said(plain(b)), 5))
            every |= each[-1]
    ids = list(dict.fromkeys(p['id'] for p in case['places']))
    need = {i: runs(said(B.own(TEXT[i].text)), 5) for i in ids}
    short = {i: ' '.join(said(B.own(TEXT[i].text))) for i in ids if len(said(B.own(TEXT[i].text))) < 5}
    text = [' '.join(said(open(p).read())) for p in paths]

    def whole(i, have, k):
        return i[:8] in open(paths[k]).read() and short[i] in text[k] if i in short else len(need[i] & have) >= 0.8 * len(need[i])
    in_file = [[i for i in ids if whole(i, every, k)] for k, (every, _) in enumerate(files)]
    in_block = [sum(whole(i, x, k) for i in ids if i not in short) for k, (_, each) in enumerate(files) for x in each]
    return len(ids), len({i for L in in_file for i in L}), max(map(len, in_file)), max(in_block), [i for i in ids if not any(i in L for L in in_file)]


def named(cases, path):
    """{state: [case]} of a run's answers. A case with several messages of one role is named by any of them; one line alone has to do it."""
    with open(path) as f:
        lines = [set(re.findall(r'\b[0-9a-f]{8}\b', x)) for x in f if x.strip()]
    out = collections.defaultdict(list)
    for c in cases:
        roles = collections.OrderedDict()
        for p in c['places']:
            roles.setdefault(p['role'], set()).add(p['id'][:8])
        first = next(iter(roles.values())) if 'objected' not in roles else roles['objected']
        mine = [x for x in lines if x & first]
        out['whole' if any(all(x & r for r in roles.values()) for x in mine) else 'named' if mine else 'missing'].append(c['case'])
    return out


def main(key, *what):
    show, ids = '--misses' in what, '--ids' in what
    every = [c for c in json.load(open(key)) if 'case' in c]
    cases = [c for c in every if known(c)]
    if len(cases) < len(every):
        print('%d of %d cases lie in talk that no reader has marked yet' % (len(every) - len(cases), len(every)))
    if '--answers' in what:
        found = named(cases, what[what.index('--answers') + 1])
        return print('%s: %d cases: %s%s' % (os.path.basename(key), len(cases), ', '.join('%s %d' % (k, len(found[k])) for k in ('whole', 'named', 'missing')), '; missing: ' + ' '.join(found['missing']) if show and found['missing'] else ''))
    cut = Cut([x for x in what if not x.startswith('--')])
    if '--steps' in what:
        for c in cases:
            n, some, one, block, gone = steps(c, [x for x in what if not x.startswith('--')])
            print('%s: %d messages, %d whole in the cut, %d in one file, %d in one block%s' % (c['case'], n, some, one, block, '; not whole: ' + ' '.join(i[:8] for i in gone) if show and gone else ''))
        return
    count, by = collections.Counter(), collections.defaultdict(list)
    for c in cases:
        state, roles = judge(c, cut)
        count[state] += 1
        by[state].append(c['case'])
        if show and state != 'whole':
            print('%s %s: %s | %s' % (state, c['case'], c['title'][:110], '; '.join('%s %s' % (r, 'in %d' % len(b) if b else 'MISSING ' + ', '.join(p['id'][:8] for p in c['places'] if p['role'] == r)) for r, b in roles.items())))
    if ids:
        for s, L in by.items():
            print(s, ' '.join(map(str, L)))
    print('%s: %d cases: %s' % (os.path.basename(key), len(cases), ', '.join('%s %d' % (s, count[s]) for s in ('whole', 'one share', 'apart', 'half', 'missing'))))


if __name__ == '__main__':
    main(*sys.argv[1:])
