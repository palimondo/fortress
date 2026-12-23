# gate-steps.py > gate-steps.tsv: each step of each gate, read out of the gate agents' transcripts (and the
# microGPT checks out of the commit agents'): run, agent's label, step, start, end, seconds, how the end is known.
# A step starts at the call that launches it. Its end is, in this order of trust:
#   ant    the start plus the "Total time" that ant printed for it (seconds);
#   file   a .start and .end file that the step wrote (the repair batch);
#   poll   the end of the first call that shows its log's EXIT= line (a wait loop looks every 5 s, so up to about
#          10 s late; later where the agent was waiting for another log: then the seconds are an upper bound, "poll>");
#   inline the step ran inside the call itself.
#   cut    the step was launched again before its log showed an end: this launch was killed, no end.
# A step whose agent was stopped can end in the next gate agent of the same run.
import re
from sources import run_agents, calls, tsv, T, iso
STEP = [('mg-compiled', r'mg-compiled\.sh'), ('mg-walk', r'mg-run\.sh'), ('suite-compiled', r'suite-compiled/run\.sh'),
        ('count', r'checker-count(/run\.sh|-run)|checker-count\.sh'), ('distance', r'distance(/run\.sh|\.sh)'),
        ('monitor', r'library-monitor'), ('ladder', r'run-subset\.sh|/ladder\.sh'), ('ladder-microgpt', r'microgpt-(phase|run)\.sh'),
        ('library-order', r'fortress compile \S*(AnyType|CompilerLibrary|\$c|\$\{?f)|compile \S*\$c'), ('atomic', r'atomic'),
        ('testSpecData', r'\bant\b.*\btestSpecData\b'), ('testSystem', r'\bant\b.*\btestSystem\b'),
        ('testFast', r'\bant\b.*\btestFast\b'), ('compileAll', r'\bant\b.*\bcompileAll\b')]
INLINE = re.compile(r'(?:time +)?(?:timeout +(?:-\S+ +)*(?:\S+ +)?)?(?:bash +)?(?:ant( -\S+)* (?:compileAll|testFast|testSystem|testSpecData)\b|'
                    r'\S*(?:distance|checker-count|suite-compiled)/run\.sh |\S*run-subset\.sh|\S*microgpt-phase\.sh|\S*mg-run\.sh|\S*mg-compiled\.sh)')
def secs(t):
    m = re.search(r'(?:(\d+) hours? )?(?:(\d+) minutes? ?)?(?:(\d+) seconds?)?', t)
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)
def launches(cs):
    for i, (s, e, tool, inp, o) in enumerate(cs):
        if tool != 'Bash' or e is None: continue
        cmd = inp.get('command', '')
        body = re.sub(r"<<-?\s*['\"]?(\w+)['\"]?.*?\n\1(?=\n|$)", '<<H', cmd, flags=re.S)
        found = False
        for m in re.finditer(r"(?:nohup|setsid)\s+(?:nice -n \d+ )?(?:env )?(?:bash|sh)\s+-c\s+(['\"])(.*?)\1\s*(?:>|&|$)", body, flags=re.S):
            c = m.group(2); lg = re.findall(r'>>?\s*"?([\w./$-]+\.(?:txt|log|out))', c)
            found = True; yield i, s, c, (lg[-1].split('/')[-1] if lg else ''), True
        for m in re.finditer(r'(?:^|&&|;|\}|\{)\s*run_bg\s+(?!\()(\S+)\s+(.*)$', body, flags=re.M):
            found = True; yield i, s, m.group(2), m.group(1).strip('"').split('/')[-1], True
        for m in re.finditer(r"^\s*(?:nohup|setsid)\s+(?!.*-c\s+['\"])(.*)$", body, flags=re.M):
            lg = re.findall(r'>>?\s*"?([\w./$-]+\.(?:txt|log|out))', m.group(1))
            found = True; yield i, s, m.group(1), (lg[-1].split('/')[-1] if lg else ''), True
        if inp.get('run_in_background') and not found:
            yield i, s, body, '', True; found = True
        if not found:
            for ln in re.split(r'[\n;]+|&&', body):
                ln = ln.strip().lstrip('( ')
                if INLINE.match(ln): yield i, s, ln, '', False
def steps(cs):
    every = list(launches(cs))
    for i, s, c, base, bg in every:
        names = [k for k, x in STEP if re.search(x, c)]
        if not names: continue
        names0 = names
        if 'ladder' in names: names = [n for n in names if n != 'ladder-microgpt']
        name = '+'.join(reversed(names))
        end = tot = None; how = 'none'
        if not bg:
            m = re.findall(r'Total time: ([^\n"]*)', cs[i][4])
            end, how, tot = cs[i][1], 'inline', (m[-1] if m else None)
        else:
            waited_other = False
            for j in range(i, len(cs)):
                s2, e2, tool, inp2, o2 = cs[j]
                if tool != 'Bash' or e2 is None: continue
                cmd2 = inp2.get('command', '')
                if base and base not in cmd2:
                    if T(e2) - T(s2) > 30: waited_other = True
                    else: pass
                    continue
                if j == i and not re.search(r'wait_for \S|while |until |\bwait\b', cmd2.split('nohup')[-1]): continue
                m = re.findall(r'Total time: ([^\n"]*)', o2)
                w = re.findall(r'(?:wait_for|waitfor|wait_exit) +"?(\S+?\.(?:txt|log|out))', cmd2)
                if 'still running' in o2 and any(x.endswith(base) for x in w): waited_other = False; continue
                if name in ('testFast', 'testSystem', 'testSpecData', 'compileAll') and not m: continue
                if re.search(r'EXIT=\d', o2) or (m and not base):
                    end, how = e2, 'poll'
                    first = T(e2) - T(s2) < 4
                    if first and waited_other: how = 'poll>'
                    tot = m[-1] if m and len(names) == 1 and names[0] in ('testFast', 'testSystem', 'testSpecData', 'compileAll') else None
                    break
        if bg and end and base and any(b2 == base and s < s2 < end and [k for k, x in STEP if re.search(x, c2)] == names0 for _, s2, c2, b2, _ in every):
            end, how, tot = None, 'cut', None     # launched again before that end: this launch was killed
        if tot is not None and len(names) == 1:
            en = T(s) + secs(tot)
            if end and en <= T(end) + 10: end, how = iso(en), 'ant'
        yield name, s, end, how
if __name__ == '__main__':
    print('#run\tlabel\tagent_start\tstep\tstart\tend\tseconds\thow')
    byrun = {}
    for kind, run, lab, a, b, mn, bm, n, ag in tsv('agents.tsv'):
        if kind == 'batch' and re.match(r'(gate|commit)', lab): byrun.setdefault(run, []).append((a, lab, ag))
    for run, ags in byrun.items():
        files = run_agents(run); ags.sort(); cs = {ag: calls(files[ag][1]) for _, _, ag in ags}
        for k, (a, lab, ag) in enumerate(ags):
            chain = list(cs[ag]); own = len(chain)
            for a2, lab2, ag2 in ags[k+1:]:           # a stopped agent's step can end in the next one's calls
                if lab2.split(':attempt')[0] == lab.split(':attempt')[0] or lab.startswith('gate') and lab2.startswith('gate'): chain += cs[ag2]
            cut = T(cs[ag][-1][0]) if cs[ag] else 0
            for name, s, e, how in steps(chain):
                if T(s) > cut or T(s) < T(a) - 1: continue
                print('\t'.join([run, lab, a, name, s[:19], (e or '')[:19], str(round(T(e[:19]) - T(s[:19]))) if e else '', how]))
