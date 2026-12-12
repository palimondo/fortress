#!/usr/bin/env python3
"""sites.py <recording.jfr> <RR64 MB a step> <ZZ32 MB a step>: the boxes left, by site (PLAN.md section 2, item 4), of a driver's run
(slice 3's script; slice H adds the class inmul, below, whose closure lines INMUL overrides: 3134|3152|3179|3278|3296|3324
for slice 2's S+T+G, whose library text moves the generic product's closures and adds T's)
(run.sh jfr).  The RR64 and ZZ32 allocation samples of the worker threads (each thread's first sample dropped,
as jfr-breakdown.py does), each grouped by its site: the first frame of its stack that is not a constructor, a
make, a payload class's make or a frame of java.lang.invoke (the method handle under FRR64.make).  Each site is
put in one class, by the first rule that it meets:
  store      a read from a store: the element store's and NativeArray's get, and the helpers under them
  arith      the result of arithmetic: a number type's operator or function, the arithmetic natives, Math
  cross      a value crossing into a closure, a task or a call: a range's or generator's index handed to a loop
             body or a reduction's closure (RangeInternals, the library's generators), a task's argument, and
             the indices that N's gathering hands to a view's get (RR64Ops.view)
  generic    a value at a generic place (T, Any): a cast, a coercion, a numeral made for a static parameter
  cell       a mutable variable's cell (MutableFValue)
  inmul      the own code of the product's closures (the leaf, mma and mm: $=fn@3152, 3170, 3198 on F1): on the
             floor and under slices 2 and 3 the numerals made there (the leaf's 1 of r += 1); under U also each
             box that U's pass makes there and C2 does not remove (a read, a product or a cell's value boxed at once)
  other      the rest: a literal made in a method's own code, a program's or the library's other methods
Per class and per site: the share of the type's sampled weight (JFR's estimate of the bytes each sample stands
for), then MB a step and boxes a step (bytes over 24 for an RR64, over 16 for a ZZ32): the share times the
type's MB a step that perstep.py gives (the exact allocation split by the sampled shares).  Sites under 1 %
of their type's weight are not listed.  Then, for each type, the code that made its boxes: the first frame above
the site that is not a native helper's wrapper, a number type's own method or a top-level operator of the
library (as the leaf's closure for a product's doubleMul), its 1 % and more."""
import collections, os, re, subprocess, sys

JFR = os.path.join(os.environ.get('JAVA_HOME', '/usr/lib/jvm/java-25-openjdk-amd64'), 'bin', 'jfr')
UNITS = {'bytes': 1, 'byte': 1, 'kB': 1e3, 'MB': 1e6, 'GB': 1e9, 'TB': 1e12}
BOX = {'fortress.FortressLibrary$RR64': ('RR64', 24), 'fortress.FortressLibrary$ZZ32': ('ZZ32', 16)}

def events(path):
    p = subprocess.Popen([JFR, 'print', '--stack-depth', '64', '--events', 'jdk.ObjectAllocationSample', path],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors='replace',
                         env={k: v for k, v in os.environ.items() if k != 'JAVA_TOOL_OPTIONS'})
    ev = None; frames = None
    for line in p.stdout:
        s = line.strip()
        if line.startswith('jdk.ObjectAllocationSample'):
            ev = {'thread': '', 'frames': [], 'cls': '', 'weight': 0.0}; frames = None
        elif ev is None:
            continue
        elif s.startswith('eventThread'):
            ev['thread'] = s
        elif s.startswith('objectClass'):
            ev['cls'] = s.split('=', 1)[1].strip().split(' (classLoader')[0]
        elif s.startswith('weight'):
            v, u = s.split('=', 1)[1].split()
            ev['weight'] = float(v.replace(',', '')) * UNITS.get(u, 1)
        elif s == 'stackTrace = [':
            frames = ev['frames']
        elif frames is not None and s == ']':
            frames = None
        elif frames is not None:
            if s != '...': frames.append(re.sub(r'\s+line:.*', '', s))
        elif line.startswith('}'):
            yield ev; ev = None

OWN = re.compile(r'^native\.|^fortress\.Fortress(Library|Builtin)\$(RR64|ZZ32|ZZ64|Boolean)\.|^fortress\.FortressLibrary\.[^$]*\(|^com\.sun\.fortress\.nativeHelpers\.')
SKIP = re.compile(r'\.<init>\(|\.make\(|^java\.lang\.invoke\.|LambdaForm|^jdk\.internal\.|\.makeSize\(')

RULES = [
    ('store', r'NativeArray|FortressArrayStore|FortressRR64ElementStore|arrayOps|FJavaArrayStore|RR64Specialiser'),
    ('cell', r'MutableFValue'),
    ('arith', r'simpleDoubleArith|simpleIntArith|^java\.lang\.(Math|StrictMath)|runtimeValues\.F(RR64|ZZ32)\.(plus|minus|times|negate)'
              r'|^fortress\.FortressLibrary\$(RR64|ZZ32)\.|^fortress\.FortressLibrary\.(\+|-|DOT|juxtaposition|/|\^|sqrt|exp|log|MAX|MIN|DIV|MOD|=|<|>)'
              ),
    ('generic', r'cast|coerce|Numeral|\\=Nat|CONST\.'),
    ('inmul', r'FortressLibrary\$\\=fn@(' + os.environ.get('INMUL', '3152|3170|3198') + r')\\!'),
    ('cross', r'RR64Ops\.view|^RangeInternals|Generator|\$task\d+|BaseTask|FortressTaskRunner|loop|generate|seq|reduce'),
]

def klass(site):
    for name, rx in RULES:
        if re.search(rx, site): return name
    return 'other'

def short(f):
    f = re.sub(r'com\\\|sun\\\|fortress\\\|compiler\\\|runtimeValues\\\|', '', f)
    f = re.sub(r'com\.sun\.fortress\.(compiler\.runtimeValues|runtimeSystem|nativeHelpers)\.', '', f)
    return f[:150]

def main():
    path = sys.argv[1]; per = {'RR64': float(sys.argv[2]) * 1e6, 'ZZ32': float(sys.argv[3]) * 1e6}
    seen = set(); w = collections.Counter(); ws = collections.Counter(); wc = collections.Counter()
    for ev in events(path):
        if 'ForkJoinPool' not in ev['thread'] or not ev['frames']: continue
        if ev['thread'] not in seen:
            seen.add(ev['thread']); continue
        b = BOX.get(ev['cls'])
        if not b: continue
        i = next((j for j, f in enumerate(ev['frames']) if not SKIP.search(f)), len(ev['frames']) - 1)
        site = re.sub(r'\(.*', '', ev['frames'][i])
        caller = next((re.sub(r'\(.*', '', f) for f in ev['frames'][i:] if not SKIP.search(f) and not OWN.search(f)), site)
        wc[(b[0], caller)] += ev['weight']
        k = klass(site)
        w[(b[0], k)] += ev['weight']; ws[(b[0], k, site)] += ev['weight']
    print(f'# {os.path.basename(path)}: the boxes left by site (shares of the sampled weight, scaled to perstep.py\'s MB a step)')
    for t, size in [('RR64', 24), ('ZZ32', 16)]:
        tot = sum(v for (tt, _), v in w.items() if tt == t)
        if not tot: continue
        P = per[t]
        print(f'## {t}: {P / 1e6:.2f} MB a step, {P / size:,.0f} boxes a step')
        for k in ['store', 'arith', 'cross', 'generic', 'cell', 'inmul', 'other']:
            v = w[(t, k)] / tot
            if v: print(f'  {k:8s} {100 * v:5.1f}%  {v * P / 1e6:6.2f} MB  {v * P / size:9,.0f} boxes')
        print(f'### {t}: sites of 1 % or more')
        for (tt, k, s), v in sorted(ws.items(), key=lambda x: -x[1]):
            if tt != t: continue
            v = v / tot
            if v < 0.01: break
            print(f'  {k:8s} {100 * v:5.1f}%  {v * P / 1e6:6.2f} MB  {v * P / size:9,.0f} boxes  {short(s)}')
        print(f'### {t}: the code that made them, 1 % or more')
        for (tt, c), v in sorted(wc.items(), key=lambda x: -x[1]):
            if tt != t: continue
            v = v / tot
            if v < 0.01: break
            print(f'  {100 * v:5.1f}%  {v * P / 1e6:6.2f} MB  {v * P / size:9,.0f} boxes  {short(c)}')

main()
