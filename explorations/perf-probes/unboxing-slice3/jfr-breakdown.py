#!/usr/bin/env python3
"""jfr-breakdown.py <recording.jfr> [leaf-line|mma-line|mm-line]: the time and the allocation of a driver's run
(run.sh jfr), split among the parts of the compiled runtime that REPORT.md names.  A copy of
perf-probes/unboxed-store/jfr-breakdown.py, itself the speed probe's script with the store part holding
FortressRR64ElementStore, the matrix product's closures' lines as an argument and the worker threads' exact
allocation.  Changes for slice 3 (perf-probes/unboxing-slice3): the store part also holds the specialised
array's run-time helpers (RR64Specialiser) and the specialised classes' own methods (NativeArray, as before);
a part nops holds N's Java product (RR64Ops); the stm part holds the specialiser's transaction lookup; the
default lines are F1's (3152|3170|3198: the leaf, mma, mm).

Time: the execution samples of the Fortress worker threads (ForkJoinPool-*), each put in one part by the
first rule below that it meets.  Rule 1 reads the whole stack; the others read the sample's leaf frame,
the innermost method, inlined or not, that JFR names (its own code, in HotSpot's attribution):
  lookup    a frame of RTHelpers.loadClosureClass / findGenericMethodClosure: a generic function's
            instance found at run time (the table, and on a miss the class name, the class loader)
  stm       BaseTask.inATransaction/getCurrentTransaction/getCurrentTask, FortressTaskRunner's task,
            FortressArrayStore.transaction, the Transaction classes, Thread.currentThread
  cell      MutableFValue: a mutable variable's cell
  store     the array store: nativeHelpers.arrayOps (and its generated wrapper), FortressArrayStore,
            FJavaArrayStore, FortressRR64ArrayStore, the VarHandle element access, NativeArray's arrays
  box       a payload object's construction: F*.<init>, the library's RR64/ZZ32/... make, FValue.<init>
  types     run-time type tests: RTTI, *$RTTIc (lazyInit, the Equality and other getters), ArrowRTTI,
            AbstractArrow's castTo and isA
  forkjoin  java.util.concurrent, BaseTask (not stm), FortressTaskRunner, the generated $taskN classes
  numbers   the arithmetic natives (simpleDoubleArith, simpleIntArith), java.lang.Math, the payload
            classes' other methods
  mulrec    the own code of the library matrix product's local functions mma and mm, compiled as
            closures (FortressLibrary.fss:3144 and :3170 on this tree: $=fn@3144, $=fn@3170)
  libclos   another closure or a generator of the library: RangeInternals, FortressLibrary/RangeInternals
            closures ($=fn@...), AbstractArrow's apply, CovariantCollection, List, Stream
  libobj    another method of the library's own objects and traits (array views, ranges, matrices)
  program   the program and its vocabulary: MicroGpt*, ArrayAlgebra, FlatArrays, FlatData, C4Steps, C5Steps
  jdk       any other java.*/jdk.* frame
  other     the rest
The sample's frames also give inclusive shares of named operations (the library's matrix product,
Adam, the row lift, the subarray assignment).

Allocation: the allocation samples (their weight, the bytes that each sample stands for), of the worker
threads, by class and by part: lookup where the stack holds the lookup's frames; else box for a payload
class, forkjoin for a generated task ($taskN), libclos for a closure ($=fn@...), tuples for a tuple;
else the part of the allocating stack's leaf.  The first allocation sample of each thread is dropped: its weight counts what the
thread allocated before the recording started.

It runs `jfr print --stack-depth 64` on the recording and reads its text."""
import collections, os, re, subprocess, sys

JFR = os.path.join(os.environ.get('JAVA_HOME', '/usr/lib/jvm/java-25-openjdk-amd64'), 'bin', 'jfr')

MULREC = sys.argv[2] if len(sys.argv) > 2 else '3152|3170|3198'

def part(frames):
    if any('RTHelpers.loadClosureClass' in f or 'RTHelpers.findGenericMethodClosure' in f for f in frames):
        return 'lookup'
    leaf = re.sub(r'\(.*', '', frames[0])
    rules = [
        ('stm', r'BaseTask\.(inATransaction|getCurrentTransaction|getCurrentTask)$|FortressTaskRunner\.(getTask|task)$'
                r'|FortressArrayStore\.transaction$|FortressRR64ElementStore\.outsideTransaction$|RR64Specialiser\.(transaction|outsideTransaction)$|runtimeSystem\.Transaction|Thread\.currentThread$'),
        ('cell', r'MutableFValue'),
        ('nops', r'runtimeSystem\.RR64Ops'),
        ('store', r'nativeHelpers\.arrayOps|FortressArrayStore|FortressRR64ElementStore|FJavaArrayStore|FortressRR64ArrayStore|FJavaRR64ArrayStore|runtimeSystem\.RR64Specialiser'
                  r'|VarHandle|^NativeArray'),
        ('box', r'runtimeValues\.F\w+\.<init>$|runtimeValues\.F\w+\.make$|^fortress\.Fortress(Library|Builtin)\$(RR64|RR32|ZZ32|ZZ64|NN32|NN64|ZZ|Boolean|Char)\.(make|<init>)$'),
        ('types', r'RTTI|AbstractArrow.*\.(castTo|isA)$'),
        ('forkjoin', r'^java\.util\.concurrent|runtimeSystem\.BaseTask|runtimeSystem\.FortressTaskRunner|\$task\d+\.(compute|<init>)$'),
        ('numbers', r'simpleDoubleArith|simpleIntArith|^java\.lang\.(Math|StrictMath)\.|runtimeValues\.F(RR64|ZZ32|ZZ64|RR32|NN32|NN64|Boolean)\.'
                    r'|^fortress\.Fortress(Library|Builtin)\$(RR64|RR32|ZZ32|ZZ64|NN32|NN64|Boolean)\.'),
        ('mulrec', r'FortressLibrary\$\\=fn@(' + MULREC + r')\\!'),
        ('libclos', r'^RangeInternals|^(fortress\.)?(FortressLibrary|RangeInternals)\$\\=fn@|AbstractArrow|CovariantCollection|^List|^Stream'),
        ('libobj', r'^fortress\.Fortress(Library|Builtin)|^FortressLibrary|^NatReflect|^fortress\.AnyType'),
        ('program', r'^(MicroGpt|ArrayAlgebra|FlatArrays|FlatData|C4Steps|C5Steps)'),
        ('jdk', r'^(java|jdk|sun)\.'),
    ]
    for name, rx in rules:
        if re.search(rx, leaf):
            return name
    return 'other'

ORDER = ['lookup', 'stm', 'cell', 'nops', 'store', 'box', 'types', 'forkjoin', 'numbers', 'mulrec', 'libclos', 'tuples', 'libobj', 'program', 'jdk', 'other']
MARKS = [
    ('the library matrix product (Matrix.mul, its local leaf, mma and mm, N\'s RR64Ops)',
     lambda fs: any(re.search(r'fn@(' + MULREC + r')\D', f) or re.search(r'Matrix.*\.mul\W', f) or 'RR64Ops' in f for f in fs)),
    ('Adam (adam)', lambda fs: any(re.search(r'\$adam|⚙\$adam|\badam\b', f) for f in fs)),
    ('the row lift (rows)', lambda fs: any('$rows' in f for f in fs)),
    ("a subarray assignment ([:] :=, Array's opr[r]:=)", lambda fs: any(r'\=_\{_\}\!=' in f for f in fs)),
    ('the loader of the weights and the corpus', lambda fs: any(re.search(r'loadParams|θ0|corpus|Corpus|load⟦', f) for f in fs)),
]

UNITS = {'bytes': 1, 'byte': 1, 'kB': 1e3, 'MB': 1e6, 'GB': 1e9, 'TB': 1e12}

def allocation_rate(path):
    """The worker threads' allocated bytes per second: from the jdk.ThreadAllocationStatistics events of
    each ForkJoinPool thread, the growth of its allocated total between its first and its last event."""
    p = subprocess.run([JFR, 'print', '--events', 'jdk.ThreadAllocationStatistics', path], capture_output=True,
                       text=True, errors='replace', env={k: v for k, v in os.environ.items() if k != 'JAVA_TOOL_OPTIONS'})
    per = collections.defaultdict(list); cur = {}
    for line in p.stdout.splitlines():
        s = line.strip()
        if s.startswith('jdk.ThreadAllocationStatistics'): cur = {}
        elif s.startswith('startTime'):
            m = re.match(r'startTime = (\d+):(\d+):([\d.]+)', s)
            if m: cur['t'] = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        elif s.startswith('allocated'):
            v, u = s.split('=', 1)[1].split()[:2]
            cur['a'] = float(v.replace(',', '')) * UNITS.get(u, 1)
        elif s.startswith('thread ='):
            cur['th'] = s
        elif s == '}' and 'th' in cur and 'ForkJoinPool' in cur['th'] and 'a' in cur and 't' in cur:
            per[cur['th']].append((cur['t'], cur['a']))
    tot = 0.0; span = 0.0; last = 0.0
    for th, xs in per.items():
        xs.sort()
        last += xs[-1][1]
        if len(xs) >= 2 and xs[-1][0] > xs[0][0]:
            tot += xs[-1][1] - xs[0][1]; span = max(span, xs[-1][0] - xs[0][0])
    return (tot / span if span else None), span, len(per), last

def events(path):
    p = subprocess.Popen([JFR, 'print', '--stack-depth', '64', '--events', 'jdk.ExecutionSample,jdk.ObjectAllocationSample', path],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors='replace',
                         env={k: v for k, v in os.environ.items() if k != 'JAVA_TOOL_OPTIONS'})
    ev = None; frames = None
    for line in p.stdout:
        s = line.strip()
        if line.startswith('jdk.ExecutionSample') or line.startswith('jdk.ObjectAllocationSample'):
            ev = {'type': line.split()[0], 'thread': '', 'frames': [], 'cls': '', 'weight': 0.0, 'time': None}; frames = None
        elif ev is None:
            continue
        elif s.startswith('startTime') and frames is None:
            m = re.match(r'startTime = (\d+):(\d+):([\d.]+)', s)
            if m: ev['time'] = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        elif s.startswith(('sampledThread', 'eventThread')):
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
            if s != '...': frames.append(s)
        elif line.startswith('}'):
            yield ev; ev = None

def clsgroup(c):
    if re.search(r'Fortress(Library|Builtin)\$(RR64|ZZ32|ZZ64|NN32|NN64|Boolean|Char)$|runtimeValues\.F(RR64|ZZ32|ZZ64|Boolean)$', c): return 'box: ' + c
    if 'fn@' in c: return 'closures ($=fn@...)'
    if re.search(r'\$task\d+$', c): return 'tasks ($taskN)'
    if re.match(r'^(\\=)?(Concrete)?Tuple', c): return 'tuples'
    return c

def main():
    path = sys.argv[1]
    t = collections.Counter(); n = 0; marks = collections.Counter(); leaves = collections.Counter()
    a = collections.Counter(); acls = collections.Counter(); seen = set(); atot = 0.0; threads = collections.Counter()
    t0 = t1 = None
    for ev in events(path):
        if 'ForkJoinPool' not in ev['thread'] or not ev['frames']:
            continue
        if ev['type'] == 'jdk.ExecutionSample':
            n += 1; threads[ev['thread']] += 1
            if ev['time'] is not None:
                t0 = ev['time'] if t0 is None else min(t0, ev['time']); t1 = ev['time'] if t1 is None else max(t1, ev['time'])
            p = part(ev['frames']); t[p] += 1
            leaves[(p, re.sub(r'\(.*', '', ev['frames'][0])[:110])] += 1
            for name, f in MARKS:
                if f(ev['frames']): marks[name] += 1
        else:
            if ev['thread'] not in seen:
                seen.add(ev['thread']); continue
            w = ev['weight']; atot += w
            g = clsgroup(ev['cls']); acls[g] += w
            p = part(ev['frames'])
            if p != 'lookup':
                p = {'box': 'box', 'tasks': 'forkjoin', 'closures': 'libclos', 'tuples': 'tuples'}.get(g.split(' ')[0].rstrip(':'), p)
            a[p] += w
    span = (t1 - t0) if t0 is not None else 0
    print(f'# {os.path.basename(path)}: {n} execution samples of {len(threads)} worker thread(s) over {span:.1f} s; '
          f'{atot / 1e6:.0f} MB of sampled allocation weight, {atot / 1e6 / max(span, 1e-9):.0f} MB/s')
    rate, aspan, nth, last = allocation_rate(path)
    if rate is not None:
        print(f'# exact allocation of the {nth} worker thread(s) (jdk.ThreadAllocationStatistics): {rate / 1e6:.0f} MB/s over {aspan:.1f} s;'
              f' {last / 1e6:.0f} MB allocated by them from their start to their last event')
    print('## time by part (execution samples, leaf frame; lookup by the whole stack)')
    for p in ORDER:
        if t[p]: print(f'{p:10s} {100 * t[p] / n:5.1f}%  {t[p]}')
    print('## inclusive shares of named operations (a sample counts for each operation on its stack)')
    for name, _ in MARKS:
        print(f'{100 * marks[name] / max(n, 1):5.1f}%  {name}')
    print('## allocation by part (bytes of sampled weight; box by the allocated class)')
    for p in ORDER:
        if a[p]: print(f'{p:10s} {100 * a[p] / atot:5.1f}%  {a[p] / 1e6:.0f} MB')
    print('## allocation by class (top 25)')
    for c, w in acls.most_common(25):
        print(f'{100 * w / atot:5.1f}%  {w / 1e6:8.0f} MB  {c[:150]}')
    print('## top leaf frames of each part (top 4 each)')
    for p in ORDER:
        top = sorted(((v, k[1]) for k, v in leaves.items() if k[0] == p), reverse=True)[:4]
        for v, k in top:
            print(f'{p:10s} {100 * v / n:5.1f}%  {k}')

main()
