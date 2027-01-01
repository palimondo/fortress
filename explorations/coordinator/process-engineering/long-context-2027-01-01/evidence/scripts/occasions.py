"""occasions.py: writes ../02-the-occasions.md: each time that the curator tied trouble with the coordinator to the size of its
context, with that size, and what closed the context. The sorting into kinds is this study's reading of each message:
  says   he puts trouble of this moment, or just past, down to it      asks   he asks whether it is that
  fears  he expects it and wants to go on with a fresh context         not    he says that the size does not explain it
The size is that at his message. In two places he speaks of an earlier moment; the note gives that size."""
import os, sys
from datetime import datetime
sys.path.insert(0, '/home/user/fortress/.claude/skills/coordinator/scripts')
import workbench as w

OCC = '''54395b4a fears
61399180 asks
be40d9ec says
bdae94ab says
2e733651 says
d14d75be says
d5feaa59 asks
ee36e2da says
6afcef58 says of 600K to 700K, before a compaction
2297c509 says
6349b0c7 says
3d8da3e2 asks
85818fdb says
1920fbf4 says
c8a9904c fears
015ee3c3 says
1d03c2c8 says
947e18a7 asks of 685K to 714K, before a compaction
4a6c8b40 asks
3a295779 says
db0dde70 fears
8ec76c41 fears
1788404b fears
c5df99f3 says
6ab882a7 says
eff7ddf1 says
4334c3a4 not
f9d64848 says
bdeeae8b asks
2340c6c1 fears
4c0b95a9 fears
257d89c6 asks
9d987a4c fears
86bbb1d3 says
6411d734 says
0bb7e2b3 fears
011454eb asks
9ea9c86c says
59f599cb fears
6b9883b0 says
2fc9b2cc says
fcf4ab7b says
1ebcd944 says
5b2593c6 says
c572ee8a says
0da5bc28 says
1ffdcf07 says
65217fa7 says
85dba6e7 says'''.split('\n')

def main():
    when = lambda s: datetime.fromisoformat(s.replace('Z', '+00:00'))
    contexts = w.load('2026-08-01', 'now')
    rows = []
    for line in OCC:
        i, kind, *note = line.split(' ', 2)
        n, r, s = next((n, r, dict(s)) for n, c in enumerate(contexts) for r, s in w.states(c) if r['kind'] == 'curator' and r['id'].startswith(i))
        after = next((c[0] for c in contexts[n + 1:] if c[0]['session'] == contexts[n][0]['session']), contexts[n + 1][0])
        hours = (when(after['ts']) - when(r['ts'])).total_seconds() / 3600
        rows.append(dict(id=r['id'], ts=r['ts'], kind=kind, note=note[0] if note else '', full=round(s['full'] / 1000), end=after['text'].replace('a compaction by the curator', 'his compaction').replace('an automatic compaction', 'by itself'), hours=hours))
    close = [r for r in rows if r['kind'] in ('says', 'asks') and not r['note']]
    size = sorted(r['full'] for r in close)
    soon = [r for r in rows if r['end'] in ('his compaction', 'a /clear') and r['hours'] <= 1]
    under = [r for r in close if r['full'] < 300]
    print(len(rows), 'occasions;', {k: sum(r['kind'] == k for r in rows) for k in ('says', 'asks', 'fears', 'not')})
    print('says or asks, of the moment itself:', len(size), 'median', size[len(size) // 2], size)
    print('he compacted or cleared within an hour:', len(soon), 'of', len(rows), '; within 15 minutes:', sum(r['hours'] <= .25 for r in soon))
    out = ['| Time (UTC) | Message | Kind | Context | What ended it | After |', '|---|---|---|---|---|---|']
    out += ['| %s | `%s` | %s%s | %dK | %s | %s |' % (r['ts'][:16].replace('T', ' '), r['id'], r['kind'], ', ' + r['note'] if r['note'] else '', r['full'], r['end'],
            '%d min' % round(r['hours'] * 60) if r['hours'] < 2 else '%d h' % round(r['hours'])) for r in rows]
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'occasions-head.md')) as f:
        head = f.read()
    with open(os.path.join(here, '..', '02-the-occasions.md'), 'w') as f:
        f.write(head + '\n'.join(out) + '\n')

main()
