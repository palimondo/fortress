"""values.py SOURCE NEW [omit,...]: from Checks128.fss's text, or its twin's, the component NEW whose run prints each function's value but the omitted ones'."""
import re
import sys

source, new, omit = sys.argv[1], sys.argv[2], set(sys.argv[3].split(',')) if len(sys.argv) > 3 else set()
text = open(source + '.fss').read()
head, rest = text.split('\nn1():', 1)
body, tail = ('n1():' + rest).split('\ntry1(', 1)
kept = [f for f in re.split(r'\n(?=[a-z]\d+\(\): )', body) if f.split('(')[0] not in omit]
names = [f.split('(')[0] for f in kept]
run = 'run(): () = do\n' + ''.join(f'    try1("{n}", fn (): String => "" ({n}()))\n' for n in names) + 'end\nend\n'
out = head + '\n\n' + '\n'.join(kept).rstrip() + '\n\ntry1(' + tail
out = re.sub(r'run\(\): \(\) = println\("checked"\)\nend\n$', lambda m: run, out)
open(new + '.fss', 'w').write(out.replace('component ' + source, 'component ' + new))
