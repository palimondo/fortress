#!/usr/bin/env python3
"""lcsum.py <log> <method-regex>: the offset-cost probe's summary of a HotSpot -XX:+LogCompilation log: for each
C2 compile of a method matching <method-regex> (the last compile of each method if it was compiled again), one
line: the method, the calls inlined, the calls of offset inlined, the boxes' factories inlined (FZZ32.make,
FBoolean.make, ConcreteTuple.make), and each call not inlined with C2's reason; and the task's nmethod size."""
import re, sys, html, collections
log, rx = sys.argv[1], re.compile(sys.argv[2])
attr = re.compile(r"(\w+)='([^']*)'")
def A(line): return {k: html.unescape(v) for k, v in attr.findall(line)}
def short(s):
    s = s.replace('com\\|sun\\|fortress\\|compiler\\|runtimeValues\\|', '').replace('fortress\\|FortressLibrary\\%', '')
    s = s.replace('com.sun.fortress.compiler.runtimeValues.', '').replace('fortress.FortressLibrary$', 'FL$').replace('fortress.FortressLibrary::', 'FL::')
    return re.sub(r'\\u([0-9a-f]{4})', lambda m: chr(int(m.group(1), 16)), s)
res = collections.OrderedDict(); t = None
for line in open(log, errors='replace'):
    if line.startswith('<task '):
        a = A(line); t = None
        if 'level' not in a and rx.search(short(a.get('method', ''))):
            t = {'name': short(a['method']).split(' (')[0], 'id': a['compile_id'], 'k': {}, 'm': {}, 'pend': None, 'inl': 0, 'off': 0, 'box': collections.Counter(), 'not': collections.Counter(), 'size': '?'}
        continue
    if t is None: continue
    if line.startswith('<klass '):
        a = A(line); t['k'][a['id']] = a['name']
    elif line.startswith('<method '):
        a = A(line); t['m'][a['id']] = short(t['k'].get(a['holder'], '?') + '::' + a['name'])
    elif line.startswith('<call '):
        t['pend'] = A(line)['method']
    elif line.startswith(('<inline_fail', '<inline_success', '<intrinsic')) and t['pend']:
        n = t['m'].get(t['pend'], '?'); t['pend'] = None
        if line.startswith('<inline_fail'):
            t['not'][(A(line)['reason'], n.split('::')[-1] if 'make' not in n else n.split('$')[-1])] += 1
        else:
            t['inl'] += 1
            if n.endswith('::offset'): t['off'] += 1
            for b in ('FZZ32::make', 'FBoolean::make', 'ConcreteTuple'):
                if b in n and n.endswith('make'): t['box'][b.split('::')[0]] += 1
    elif line.startswith('<task_done'):
        a = A(line); t['size'] = a.get('nmsize', '?') if a.get('success') == '1' else 'failed'
    elif line.startswith('</task>'):
        res[t['name']] = t; t = None
for name, t in res.items():
    nots = '; '.join(f"{c}x {callee} ({why})" for (why, callee), c in sorted(t['not'].items(), key=lambda x: -x[1]))
    print(f"{name} [compile {t['id']}, nmethod {t['size']} B]: inlined {t['inl']}, offset {t['off']}, makes {dict(t['box'])}; not inlined: {sum(t['not'].values())}{': ' + nots if nots else ''}")
