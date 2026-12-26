#!/usr/bin/env python3
"""unpassed.py: the entries of FACTS that somebody wrote or reworded, and that no workflow which makes good entries has had in hand since.

Two kinds of writer come here: a climb batch's record writer, and whoever files a fact beside the batches, as a probe, a review or the
coordinator. The clarity workflow takes a batch's entries after its push and before its record landing, so the landing and the skills read
the corrected text, and those from beside the batches after the landing.

  python3 -I explorations/coordinator/tools/record-clarity/unpassed.py            one line each: number, `batch` or `beside`, when it was
                                                                                  written, how much of it is new, opening
  python3 -I explorations/coordinator/tools/record-clarity/unpassed.py --numbers  the numbers alone, as the workflow's `entries` want them
      --batch, --beside    only the entries of one kind of writer
      --words N            the entries that are new or have at least N changed words; 40 if it is not given (WORDS, below)

It reads who wrote each block of FACTS-history.md, and compares today's text with the text of the last pass:

- A block of the clarity workflow, of its re-sort or of a consolidation is a pass. Its label in `record.py apply --by` has to say so, as
  README.md gives it: 'the re-sort, chunk NAME' or 'the clarity workflow, chunk NAME'.
- A record landing had every entry in hand that its batch had changed, also those that it left as they were. So what a batch wrote before
  the last landing's own blocks counts as passed.
- A change of numbers alone, such as the line of a method that moved, is no rewording. The count of changed words leaves them out. Nor is
  what `rewrite-row-citations.py` did to the numbers of the ledger's rows.

It sees who had an entry in hand, not whether the entry is good now.
"""
import argparse
import difflib
import pathlib
import re

here = pathlib.Path(__file__).resolve().parents[2]
LANDING = re.compile(r'· by [^:]*landing workflow')
PASSED = re.compile(r'· by [^:]*(landing workflow|clarity|re-sort|consolidation chunk)')
BATCH = re.compile(r'· by [^:]*climb batch')
SCRIPT = 'rewrite-row-citations.py'
# From how many changed words on an entry goes through the workflow, the same at every landing. An entry costs 130K to 300K tokens, and most
# rewordings are a few words. The coordinator's choice of 26 December 2026, for the curator to set: it takes 47 of the 94 entries that climb
# batch 46 wrote or reworded. The others are named by number in the last line. A batch's among them get the record landing's pass alone.
WORDS = 40
STAMP = re.compile(r'(\d{4}-\d\d-\d\d \d\d:\d\d)Z · ')

parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
parser.add_argument('--numbers', action='store_true')
parser.add_argument('--batch', action='store_true')
parser.add_argument('--beside', action='store_true')
parser.add_argument('--words', type=int, default=WORDS)
args = parser.parse_args()

facts, opening = {}, {}
for line in (here / 'FACTS.md').read_text().splitlines():
    m = re.match(r'- (F-\d+) (\*\*(.*?)\*\*.*)$', line)
    if m:
        facts[m.group(1)], opening[m.group(1)] = m.group(2), m.group(3)

blocks, number = {}, None                  # number -> its blocks: [time, header line, the text that stood before it]
for line in (here / 'FACTS-history.md').read_text().splitlines():
    m = re.match(r'### (F-\d+)$', line)
    if m:
        number = m.group(1)
        continue
    m = STAMP.match(line)
    if m and number:
        blocks.setdefault(number, []).append([m.group(1), line, None])
        continue
    m = re.match(r'- (F-\d+) (.*)$', line)
    if m and number == m.group(1) and number in blocks and blocks[number][-1][2] is None:
        blocks[number][-1][2] = m.group(2)
landed = max((t for bs in blocks.values() for t, head, _ in bs if LANDING.search(head)), default='')


def words(text):
    text = re.sub(r'(?<=[\w`)]):\d[\d, –-]*', '', text)
    return re.sub(r'\d+', '#', text).split()


def changed(old, new):
    ops = difflib.SequenceMatcher(None, words(old), words(new), autojunk=False).get_opcodes()
    return sum(max(b - a, d - c) for tag, a, b, c, d in ops if tag != 'equal')


left, small = [], []
for n, text in facts.items():
    open_blocks = []                       # what was written since the last pass
    for t, head, before in sorted(blocks.get(n, []), key=lambda b: b[0]):
        if PASSED.search(head) or (BATCH.search(head) and t <= landed):
            open_blocks = []
        elif SCRIPT not in head:
            open_blocks.append((t, head, before))
    if not open_blocks:
        continue
    before = open_blocks[0][2]
    count = None if before is None else changed(before, text)
    if count == 0:
        continue
    kind = 'batch' if any(BATCH.search(head) for _, head, _ in open_blocks) else 'beside'
    if (args.batch or args.beside) and not getattr(args, kind):
        continue
    if count is not None and count < args.words:
        small.append(n)
        continue
    left.append((n, kind, open_blocks[-1][0], count))
if args.numbers:
    print(' '.join(n for n, *_ in left))
else:
    for n, kind, when, count in left:
        size = 'new' if count is None else f'{count} words of {len(words(facts[n]))}'
        print(f'{n}  {kind}  {when}  {size}  {opening[n][:150]}')
    new = sum(1 for *_, count in left if count is None)
    print(f'{len(left)} of {len(facts)} entries: {new} new, {len(left) - new} reworded; '
          f'{sum(1 for _, kind, *_ in left if kind == "batch")} of a batch, {sum(1 for _, kind, *_ in left if kind == "beside")} from beside')
    if small:
        print(f'{len(small)} more have fewer than {args.words} changed words: {" ".join(small)}')
