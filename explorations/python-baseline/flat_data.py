# flat_data -- the loaders and the corpus of the scalar-Python microGPT:
# explorations/java-baseline/FlatData.java declaration for declaration, which
# is explorations/run-c4/src/FlatData.fss.

import math


# parseFloat: the mantissa accumulated digit by digit in a double and scaled by
# one power of ten, not float(): the model starts from these values.
def parse_float(s):
    neg = s[0] == '-' or s[0] == '¯'
    m = 0.0
    scale = 0
    ex = 0
    i = 1 if neg else 0
    seen_point = False
    n = len(s)
    while i < n and s[i] != 'e' and s[i] != 'E':
        c = s[i]
        if c == '.':
            seen_point = True
        else:
            m = 10.0 * m + float(ord(c) - ord('0'))
            if seen_point:
                scale += 1
        i += 1
    if i < n:
        eneg = s[i + 1] == '-' or s[i + 1] == '¯'
        j = i + 2 if (eneg or s[i + 1] == '+') else i + 1
        ex = int(s[j:])
        if eneg:
            ex = -ex
    e10 = ex - scale
    if e10 >= 0:
        r = m * math.pow(10.0, e10)
    elif e10 >= -22:
        r = m / math.pow(10.0, -e10)
    else:
        r = (m / 1e22) / math.pow(10.0, -e10 - 22)
    return -r if neg else r


# parseRow: the space-separated numbers of a line, into out[off..]; returns how many.
def parse_row(line, out, off):
    n = len(line)
    i = 0
    k = 0
    while i < n:
        if line[i] == ' ':
            i += 1
        else:
            j = i
            while j < n and line[j] != ' ':
                j += 1
            out[off + k] = parse_float(line[i:j])
            k += 1
            i = j
    return k


# numbersOf: the numbers of a line as a list.
def numbers_of(line):
    out = [0.0] * len(line)
    cnt = parse_row(line, out, 0)
    return out[:cnt]


# readLines: the lines of a file, up to the first empty one.
def read_lines(path):
    out = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n').rstrip('\r')
            if len(line) == 0:
                break
            out.append(line)
    return out


# readVector: one number per line.
def read_vector(path, n):
    with open(path, encoding='utf-8') as f:
        return [parse_float(f.readline().rstrip('\n').rstrip('\r')) for _ in range(n)]


# loadParams: files name(0) .. name(count-1) under dir, every line's numbers
# appended in order into one vector.
def load_params(directory, name, count, total):
    p = [0.0] * total
    off = 0
    for i in range(count):
        for line in read_lines(directory + '/' + name(i) + '.txt'):
            off += parse_row(line, p, off)
    if off != total:
        raise RuntimeError('loaded %d numbers, the layout has %d' % (off, total))
    return p


# object Corpus: the token matrix, documents x (block + 1), row-major in one
# list, and a length per document.
class Corpus:
    def __init__(self, tokm, lens, blk):
        self.tokm = tokm
        self.len = lens
        self.blk = blk
        self.width = blk + 1

    def size(self):
        return len(self.len)

    def length(self, d):
        return self.len[d]

    def token(self, d, j):
        return self.tokm[d * self.width + j]

    # tokens: one key per (document, position)
    def tokens(self, b, off, out):
        blk = self.blk
        for r in range(len(b) * blk):
            out[r] = self.tokm[b[r // blk] * self.width + (r % blk) + off]

    # positions
    def positions(self, b, out):
        blk = self.blk
        for r in range(len(b) * blk):
            out[r] = r % blk

    # valid: the 0/1 validity mask
    def valid(self, b, out):
        blk = self.blk
        for r in range(len(b) * blk):
            out[r] = 1.0 if (r % blk) < self.len[b[r // blk]] else 0.0


# loadCorpus: one document per line, interned a..z, BOS before and after each
# document and in every unused slot.
def load_corpus(path, blk, bos):
    names = read_lines(path)
    width = blk + 1
    tokm = [bos] * (len(names) * width)
    lens = [0] * len(names)
    for d, name in enumerate(names):
        for j, ch in enumerate(name):
            tokm[d * width + 1 + j] = ord(ch) - ord('a')
        lens[d] = 1 + len(name)
    return Corpus(tokm, lens, blk)
