# rolecheck.py: pair each base call of a descriptor function with its head call through the diff's hunks,
# and print where the old flags (withLSemi, boxed, asInterface) differ from the new role's.
import re, subprocess, sys
ROLE = {'PARAMETERS':(1,0,0),'ELEMENT':(1,1,0),'RESULT':(1,1,0),'LOCAL':(1,1,0),'FIELD':(1,1,0),
        'CAST_TARGET':(0,1,0),'CLASS':(0,1,0),'INTERFACE':(0,1,1),'METHOD':'M'}
def old_calls(line):
    out = []
    for m in re.finditer(r'(descToInternal\(\s*NamingCzar\.)?(jvmTypeDescAsTrait|jvmBoxedTypeDesc|jvmBoxedTypeName|jvmMethodDesc|jvmTypeDesc)\(', line):
        fn = m.group(2); rest = line[m.end():]
        depth = 1; i = 0; args = ['']
        while i < len(rest) and depth:
            c = rest[i]
            if c in '([': depth += 1
            elif c in ')]': depth -= 1
            if depth == 1 and c == ',': args.append('')
            elif depth: args[-1] += c
            i += 1
        args = [a.strip() for a in args]
        strip = bool(m.group(1))
        if fn == 'jvmMethodDesc': f = 'M'
        elif fn == 'jvmBoxedTypeDesc': f = (1,1,0)
        elif fn == 'jvmBoxedTypeName': f = (0,1,0)
        elif fn == 'jvmTypeDescAsTrait': f = (0,0,1)
        else:
            if len(args) == 2: f = (1,0,0)
            elif len(args) == 3 and args[2] in ('true','false'): f = (int(args[2]=='true'),0,0)
            elif len(args) == 4: f = (int(args[2]=='true'), int(args[3]=='true'), 0)
            else: f = ('?',) + tuple(args)
        if strip and f == (1,0,0): f = ('strip', 1, 0, 0)
        out.append((fn, f, args[0] if args else ''))
    return out
def new_calls(line):
    return [(m.group(1), ROLE[m.group(1)]) for m in re.finditer(r'Flatten\.Role\.([A-Z_]+)', line)]
diff = subprocess.run(['git','diff','-U0','2350a5d511c4210636eaf4522940b0dbe9884a6d','dd28658a3a','--',
    'ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java','ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java',
    'ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java','ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java',
    'ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java'], capture_output=True, text=True).stdout
f = None; minus = []; plus = []; hunks = []; newline = 0
for l in diff.split('\n') + ['@@ end']:
    if l.startswith('+++ b/'): f = l[6:].split('/')[-1]; continue
    if l.startswith('---'): continue
    if l.startswith('@@'):
        if minus or plus: hunks.append((f, newstart, minus, plus))
        minus, plus = [], []
        m = re.search(r'\+(\d+)', l); newstart = int(m.group(1)) if m else 0
        continue
    if l.startswith('-') and not l.lstrip('-').strip().startswith('//'): minus.append(l[1:])
    elif l.startswith('+') and not l.lstrip('+').strip().startswith('//'): plus.append(l[1:])
same = differ = 0
for (fn, start, mi, pl) in hunks:
    oc = old_calls(' '.join(l.strip() for l in mi))   # a call may span lines
    nc = new_calls(' '.join(l.strip() for l in pl))
    if len(oc) != len(nc):
        print(f'UNPAIRED {fn}:{start} old={[(c[0],c[1]) for c in oc]} new={[c[0] for c in nc]}'); continue
    for o, n in zip(oc, nc):
        if o[1] == n[1]: same += 1
        else:
            differ += 1
            print(f'DIFF {fn}:{start} old {o[0]}{o[1]} arg {o[2]!r} -> {n[0]}{n[1]}')
print('same', same, 'differ', differ)
