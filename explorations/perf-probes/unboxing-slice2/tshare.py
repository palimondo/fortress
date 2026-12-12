#!/usr/bin/env python3
"""tshare.py <recording.jfr>...: in each recording of an F1 variant with T (text-f1.patch), the share of the
worker threads' execution samples whose stack holds a closure of T's product (its leaf, mma and mm:
fn@3134!5, fn@3152!5, fn@3179!5), and the share that holds a closure of the generic product (fn@3278!9,
fn@3296!9, fn@3324!9): how much of the step the product written at RR64 reaches.  It runs `jfr print`."""
import os, re, subprocess, sys
JFR = os.path.join(os.environ.get('JAVA_HOME', '/usr/lib/jvm/java-25-openjdk-amd64'), 'bin', 'jfr')
T = re.compile(r'fn@(3134\\!5|3152\\!5|3179\\!5)-'); G = re.compile(r'fn@(3278|3296|3324)\\!9-')
for path in sys.argv[1:]:
    p = subprocess.run([JFR, 'print', '--stack-depth', '64', '--events', 'jdk.ExecutionSample', path], capture_output=True,
                       text=True, errors='replace', env={k: v for k, v in os.environ.items() if k != 'JAVA_TOOL_OPTIONS'})
    n = t = g = 0; cur = None
    for line in p.stdout.splitlines():
        if line.startswith('jdk.ExecutionSample'): cur = {'th': '', 'fr': []}
        elif cur is not None:
            s = line.strip()
            if s.startswith('sampledThread'): cur['th'] = s
            elif line.startswith('}'):
                if 'ForkJoinPool' in cur['th'] and cur['fr']:
                    n += 1; fr = ' '.join(cur['fr'])
                    t += bool(T.search(fr)); g += bool(G.search(fr))
                cur = None
            elif s and not s.startswith(('startTime', 'state', 'stackTrace', ']', '...')): cur['fr'].append(s)
    print(f'{os.path.basename(path)}: {n} samples; T\'s product {100 * t / max(n, 1):.1f}%, the generic product {100 * g / max(n, 1):.1f}%')
