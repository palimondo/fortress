# causes.py > causes.tsv: what each lapse waited for. The span from the request before to the late one is split into the
# model's own time (until its last call was written) and the calls' time; calls of one message run one after another.
# cause: "one wait" a call that waits for a log or a process, alone past 290 s; "one command" a program in the foreground,
# alone past 290 s; "several calls" two or more calls of one message, none past 290 s alone; "model" the model's own
# time past half of the span; "sum" one call under 290 s that the model's time carried over the edge; "stop" no call open
# or a call cut by a stop of the process; "stall" a call that came back after the tool's own limit of 600 s.
import re
from common import *
from lapses import of
WAIT = re.compile(r'\bwait_for\b|\bsleep\s+[\d"$]|\btail\s+--pid|\bwait\b\s*("?\$|\d|$)|\buntil\b|while\s.*(grep|kill -0|pgrep|ps )|TaskOutput|BashOutput')
PROG = [('whole suites', r'\bant\s+[^|;&\n]*test\w*|testFast|testSystem|testSpecData'), ('the build (ant compileAll)', r'\bant\b[^|;&\n]*compile\w*|compileAll'),
        ('the count and the distance stage', r'checker-count|distance|DistanceMulti'), ('step 7, the suite on the compiled path', r'suite-compiled|suite7|step7'),
        ('the ladder of programs', r'ladder|run-subset'), ('microGPT', r'(?i)microgpt|mg-run|MicroGpt'), ('the demos', r'(?i)demo'), ('the specification\'s PDF', r'latexmk|pdflatex|\btex\b|spec'),
        ('single tests by the harness', r'harness-one|junit\.sh|\bjunit\b'), ('the library compiled anew', r'library order|FortressLibrary|compile .*Library'), ('a program of its own', r'bin/fortress|\bfortress (walk|run|compile)|\bjava\b')]
def bounds(cmd):
    """the seconds that a wait can last by its own text: wait_for LOG N, seq N with sleep S, sleep N"""
    b = [int(n) for n in re.findall(r'\bwait_for\s+\S+\s+"?(\d{2,4})\b', cmd)]
    for n, s in re.findall(r'seq (?:1 )?(\d+)[^\n]*?sleep (\d+)', cmd.replace('\n', ' ')): b.append(int(n) * int(s))
    b += [int(s) for s in re.findall(r'\bsleep (\d{2,4})\b', cmd)]
    return max(b) if b else 0
HELP = re.compile(r'wait_for\s*\(\)\s*\{.*?\n?\s*\}[;\n]?', re.S)
def log(cmd):
    """the name of the log that a wait reads: wait_for's first argument, else the last file that a grep names"""
    c = HELP.sub('', cmd)
    f = re.findall(r'wait_for\s+("?[^\s;"]+)', c) or re.findall(r"grep [^|;&]*?([\w$/.{}\"-]+\.(?:txt|out|log|tsv))", c)
    return os.path.basename(f[-1]).strip('"') if f else ''
LOGS = [('the gate\'s table, awaited by the review', r'^checker-count\.txt$'), ('the gate\'s step 7', r'^suite-compiled\.txt$'), ('whole suites', r'^(testFast|testSystem|testQuick|testOneLibrary|testSpecData|suites|ctests|diag-compiler|onelib)'),
        ('microGPT', r'^(mg-|step3)'), ('the demos', r'^demos'), ('the count and the distance stage', r'^(dist|cc-|ccv|head\.log)'), ('the ladder of programs', r'^(ladder|probe-types|s7k)'),
        ('programs run before and after the change, outputs compared', r'^(pass|run-|edit\d*-run|base[AB]|differential|diffs|perdecl|ct\d?-|stdout-diff|explore|cap-|sk-w|shapes|oneshape|after|g\d|chain|order|final|\$t)')]
def what(big, role):
    """the program that the longest call waited for or ran: by the log's name, else by the command's words"""
    if not big: return '-'
    n = log(big[1]['cmd'])
    for k, p in LOGS:
        if re.search(p, n) and not (k.startswith('the gate') and role != 'review'): return k
    c = HELP.sub('', big[1]['cmd'])
    for k, p in PROG:
        if re.search(p, c): return k
    return 'another command'
def cause(p, r):
    s0 = p['ready'] or p['t0']; end = r['ready'] or r['t0']; span = end - s0
    prev = 0; D = []; last = p['t1']
    for c in p['calls']:
        if c['end'] is None: D.append((None, c)); continue
        st = max(c['t'], prev); D.append((max(0, c['end'] - st), c)); prev = max(prev, c['end'])
    model = min((p['calls'][0]['t'] if p['calls'] else p['t1']) - s0, span)
    long = [(d, c) for d, c in D if d is not None and d >= 20]
    big = max(long, key=lambda x: x[0]) if long else None
    if big and big[0] > 620: k = 'stall'
    elif big and big[0] >= 290: k = 'one wait' if WAIT.search(big[1]['cmd']) else 'one command'
    elif not long and model < span / 2: k = 'stop'
    elif model >= span / 2: k = 'model'
    elif len(long) >= 2: k = 'several calls'
    else: k = 'sum'
    return k, model, long, big, len(p['calls'])
if __name__ == '__main__':
    print('#batch\tkind\trun\trole\tlabel\tagent\trequest\tutc\tseconds\tcontext\tagain\tcause\tmodel s\tcalls in the message\tseconds of each long call\tlongest bound in its text\tprogram\tcommand')
    for b, k, run in runs():
        for a, x in load(run).items():
            q = x['req']
            for i, ev, h, P, cr, w, again in of(q):
                if ev != 'lapse': continue
                c, m, long, big, n = cause(q[i-1], q[i]); cmd = ' '.join(z['cmd'] for d, z in long)
                txt = re.sub(r'\s+', ' ', re.sub(r'wait_for\s*\(\)\s*\{.*?\n\s*\}\n?', '', cmd, flags=re.S))[-260:]
                print('\t'.join(map(str, [b, k, run, role(k, x['label']), x['label'], a, i, iso(q[i]['t0']), round(h), P, again, c, round(m), n,
                      ','.join(str(round(d)) for d, z in long), bounds(cmd), what(big, role(k, x['label'])) if c != 'model' else 'its own answer', txt])))
