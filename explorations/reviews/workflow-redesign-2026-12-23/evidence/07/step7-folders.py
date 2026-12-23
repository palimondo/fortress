"""step7-folders.py <run folder>...: did an agent give step 7's runner a work folder from before a rebuild of the compiler?

suite-compiled/run.sh keeps the one library that its work folder holds (run.sh, one_library: "[ -f ...FortressLibrary.jar ] &&
return 0"), whatever compiler made it. For each agent of the runs, this lists each start of run.sh with its work folder, and
marks REUSED a start whose folder the same agent had given before, with the count of ant compileAll starts between the two and
whether the command removes the folder first. It reads commands alone.
"""
import json, sys, glob, re, os
RUN = re.compile(r'suite-compiled/run\.sh["\']? +(\S+) +(\S+) +(\S+) +(\S+)')
ANT = re.compile(r'(?:^|[;&(\n\'"]\s*|nice -n \d+ )ant (?:-\S+ )*(compileAll|test\w+)')
for d in sys.argv[1:]:
    print('===', os.path.basename(d.rstrip('/')))
    for f in sorted(glob.glob(d + '/agent-*.jsonl'), key=os.path.getmtime):
        try: label = json.load(open(f[:-6] + '.meta.json')).get('description', '?')
        except OSError: label = '?'
        last, ants, out = {}, 0, []
        for line in open(f, errors='replace'):
            try: o = json.loads(line)
            except ValueError: continue
            c = (o.get('message') or {}).get('content')
            if not isinstance(c, list): continue
            for x in c:
                if x.get('type') != 'tool_use' or x.get('name') != 'Bash': continue
                cmd = x['input'].get('command', '')
                if re.match(r'\s*(cd \S+ *(&&|;) *)?(sed|grep|cat|head|tail|ls)\b', cmd) and 'nohup' not in cmd: continue
                for m in ANT.finditer(cmd):
                    if m.group(1) == 'compileAll': ants += 1
                for m in RUN.finditer(cmd):
                    w = m.group(3)
                    note = ''
                    if w in last:
                        note = 'REUSED, %d compileAll between%s' % (ants - last[w], ', the folder removed in the command' if re.search(r'rm -rf[^;\n]*/' + re.escape(w.rsplit('/', 1)[-1]) + r'(?:/one)?(?:\s|/\s|$)', cmd) else '')
                    last[w] = ants
                    out.append('   %s %s %s' % (o['timestamp'][5:16], w, note))
        if out: print('##', label, os.path.basename(f)[6:14]); print('\n'.join(out))
