#!/usr/bin/env python3
"""lctree.py <log> <method-regex> [--calls REGEX] [--max N]: the offset-cost probe's reader of a HotSpot
-XX:+LogCompilation log.  For each C2 compile (a task without a level) of a method whose holder and name match
<method-regex>, it prints the tree of calls that C2's parser met: '@bci callee (bytes) decision', indented by
inlining depth, the decision being C2's inline_success or inline_fail reason, or 'intrinsic'.  With --calls,
only the calls whose callee matches REGEX are printed, each with the chain of inlined callers above it.  The
long runtime-value package names are shortened."""
import re, sys, html
args = sys.argv[1:]; log = args[0]; rx = re.compile(args[1]); calls = None; mx = 10**9
if '--calls' in args: calls = re.compile(args[args.index('--calls') + 1])
if '--max' in args: mx = int(args[args.index('--max') + 1])
attr = re.compile(r"(\w+)='([^']*)'")
def A(line): return {k: html.unescape(v) for k, v in attr.findall(line)}
def short(s):
    s = s.replace('com\\|sun\\|fortress\\|compiler\\|runtimeValues\\|', '').replace('fortress\\|FortressLibrary\\%', '')
    s = s.replace('com.sun.fortress.compiler.runtimeValues.', '').replace('fortress.FortressLibrary$', 'FL$')
    s = re.sub(r'\\u([0-9a-f]{4})', lambda m: chr(int(m.group(1), 16)), s)
    return s
shown = 0; task = None
for line in open(log, errors='replace'):
    if line.startswith('<task '):
        a = A(line)
        task = None
        if 'level' not in a and rx.search(short(a.get('method', ''))):
            task = {'k': {}, 'm': {}, 'stack': [], 'out': [], 'pend': None, 'bci': None, 'hdr': f"== compile {a['compile_id']} {short(a['method'])} ({a.get('bytes')} bytes)"}
        continue
    if task is None: continue
    if line.startswith('</task>'):
        if task['out'] or calls is None:
            print(task['hdr']); print('\n'.join(task['out'])); shown += 1
            if shown >= mx: break
        task = None; continue
    if line.startswith('<klass '):
        a = A(line); task['k'][a['id']] = a['name']
    elif line.startswith('<method '):
        a = A(line); task['m'][a['id']] = (task['k'].get(a['holder'], '?') + '::' + a['name'], a.get('bytes', '?'), a.get('compiler', ''), a.get('level', ''))
    elif line.startswith('<bc '):
        task['bci'] = A(line).get('bci')
    elif line.startswith('<call '):
        a = A(line); task['pend'] = (a['method'], task['bci'], a.get('count', ''), a.get('receiver', ''), a.get('virtual', ''))
    elif line.startswith('<inline_fail') or line.startswith('<inline_success') or line.startswith('<intrinsic'):
        if task['pend']:
            mid, bci, cnt, rcv, virt = task['pend']
            name, b, comp, lev = task['m'].get(mid, (mid, '?', '', ''))
            dec = A(line).get('reason', 'intrinsic ' + A(line).get('id', ''))
            ok = line.startswith('<inline_success') or line.startswith('<intrinsic')
            depth = len(task['stack'])
            entry = f"{'  ' * depth}@{bci} {short(name)} ({b} bytes{', compiled ' + comp + ' ' + lev if comp else ''}{', virtual' if virt else ''}) count {cnt}: {'INLINE ' if ok else 'NOT '}{dec}"
            if calls is None or calls.search(short(name)):
                if calls is not None:
                    chain = ' <- '.join(short(task['m'].get(x, (x,))[0]).split('::')[-1] + '@' + str(bb) for x, bb in reversed(task['stack']))
                    entry = entry.strip() + '   [in ' + chain + ']'
                task['out'].append(entry)
            task['last'] = mid
        task['pend'] = None
    elif line.startswith('<parse method='):
        a = A(line); task['stack'].append((a['method'], task['bci']))
    elif line.startswith('</parse>'):
        if task['stack']: task['stack'].pop()
