"""make-driver.py <driver> <out> <queue folder> <claims folder>: the driver of step 7 for one queue. The changes
that suite-compiled/run.sh makes (OUT, LADDER_ROOT, the source line, a prune after every program), and two more:
each program is claimed by mkdir of a numbered folder, so that several queues take from one list, and the times
are in milliseconds, with the queue's own start and end lines."""
import sys
src, out, q, claims = sys.argv[1:]
s = open(src).read()
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
sub('source "$(dirname "${BASH_SOURCE[0]}")/../../../explorations/experiment/env.sh"',
    'source /home/user/fortress/explorations/experiment/env.sh')
sub('LADDER_ROOT="${LADDER_ROOT:-$FORTRESS_HOME/tmp/ladder-r1}"', 'LADDER_ROOT=%s/root' % q)
sub('OUT="$FORTRESS_HOME/explorations/compile-ladder/repair-r1-atomic-static"', 'OUT=%s' % q)
sub('$((n % 10))', '$((n % 1))')
sub('t0=$(date +%s)', 't0=${EPOCHREALTIME/./}', 2)
sub('t1=$(date +%s); ct=$((t1-t0))', 't1=${EPOCHREALTIME/./}; ct=$(((t1-t0)/1000))')
sub('t1=$(date +%s); rt=$((t1-t0))', 't1=${EPOCHREALTIME/./}; rt=$(((t1-t0)/1000))')
sub('echo "$corpus/$base $cmd crc=$crc rrc=$rrc ${ct}s"',
    'echo "$corpus/$base $cmd crc=$crc rrc=$rrc compile ${ct} ms run ${rt} ms at $(date +%T.%3N)"')
sub('''        [ -n "$corpus" ] || continue
''', '''        [ -n "$corpus" ] || continue
        i=$((i+1)) ; mkdir "%s/$i" 2>/dev/null || continue
''' % claims)
sub('    attempt "$cmd"\n    if [', '    T0=${EPOCHREALTIME/./}\n    attempt "$cmd"\n    if [')
sub("""%s\\t%s\\n' \\""", """%s\\t%s\\t%s\\n' \\""")
sub('"$rrc" "$ct" "$rt" >> "$TSV"', '"$rrc" "$ct" "$rt" "$(((${EPOCHREALTIME/./}-T0)/1000))" >> "$TSV"')
sub('local n=0 line corpus f', 'local n=0 i=0 line corpus f\n    echo "FIRST-PROGRAM $(date +%s.%3N)"')
sub('echo "=== ladder done', 'echo "LAST-PROGRAM-DONE $(date +%s.%3N)"\n    echo "=== ladder done')
open(out, 'w').write(s)
