"""noyes2.py: the older cases of 'acted without a yes' that hold after reading each of the 52 (chosen by eye, without seeing the fullness), one for each
occasion, and the same test for the nine days by occasion."""
import pandas as pd, numpy as np
from model import T, F
from kinds import perm
OLD = [103, 308, 320, 330, 338, 399, 651, 920, 925, 967, 1010, 1011, 1204, 1227, 1249, 1451, 1834, 1888, 2100]
m = F[(F.look == 'marks') & F.n.isin(OLD)].merge(T[['tid', 'K', 'ts', 'msgs']], left_on='tid_imp', right_on='tid', suffixes=('', '_t'))
print(m[['n', 'how', 'ts', 'K']].round(2).to_string())
b = T[(T.ts >= '2026-09-13T20:44') & (T.ts < '2026-12-15T23:02') & T.K.notna()]
for w in ('day', 'ctx'): print('old', len(m), 'cases; mean fullness, drawn from the same', w, [round(float(x), 3) for x in perm(set(m.tid_imp), b, w)])
print('over 600K: %d of %d; all turns there: %.2f' % ((m.K >= 6).sum(), len(m), (b.K >= 6).mean()))
n = F[(F.look == 'judged') & (F.kind == 10)].merge(T[['tid', 'K', 'ts']], left_on='tid_imp', right_on='tid', suffixes=('', '_t')).drop_duplicates('tid')
b = T[(T.ts >= '2026-12-15T23:02') & (T.ts < '2026-12-24T15:24') & T.K.notna()]
for w in ('day', 'ctx'): print('nine days', len(n), 'turns; the same', w, [round(float(x), 3) for x in perm(set(n.tid), b, w)])
print('over 600K: %d of %d; all turns there: %.2f' % ((n.K >= 6).sum(), len(n), (b.K >= 6).mean()))
