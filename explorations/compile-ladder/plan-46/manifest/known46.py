# known.tsv, the list of the class check, is changed by pieces 4 and 6 and by a mend of 4, each at neighbouring lines. So git
# stops at it, though the lines have nothing to do with one another. by_rows() joins it line by line: stack46.py and
# restack46.py use it.
KNOWN = 'explorations/coordinator/tools/link-check/known.tsv'


def by_rows(onto, before, after):
    """The text `onto` with the change from `before` to `after`, a line being named by its first column. The comments are those
    of `after` where the change edits them."""
    def lines(t):
        return {l.split('\t')[0]: l for l in t.split('\n') if l and not l.startswith('#')}
    b, a, words = lines(before), lines(after), lambda t: [l for l in t.split('\n') if l.startswith('#')]
    out = [l for l in onto.split('\n') if l]
    if words(before) != words(after):
        # the frame is the new text; the lines that only `onto` has come in by their numbers
        extra = [l for k, l in lines(onto).items() if k not in b and k not in a]
        kept = lines(onto)
        out = [kept[l.split('\t')[0]] if l.split('\t')[0] in kept and b.get(l.split('\t')[0]) == a.get(l.split('\t')[0]) else l for l in after.split('\n') if l]
    else:
        out = [a.get(l.split('\t')[0], l) if b.get(l.split('\t')[0]) != a.get(l.split('\t')[0]) else l for l in out if not (l.split('\t')[0] in b and l.split('\t')[0] not in a)]
        extra = [l for k, l in a.items() if k not in b and k not in lines(onto)]
    number = lambda l: int(l.split('\t')[0][2:]) if l.startswith('R-') else -1
    for l in extra:
        i = next((i for i, o in enumerate(out) if number(o) > number(l)), len(out))
        out.insert(i, l)
    return '\n'.join(out) + '\n'
