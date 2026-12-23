#!/bin/bash
# T=TREE X=SCRATCH memory.sh : many programs compiled in one JVM: does each come out as it does in a JVM of its own?  Every
# case has a neighbour that is compiled before it.  "Alone": a new JVM over a new copy of the caches folder, for each.
. "$(dirname "$0")/lib.sh" ; echo "TREE $(basename "$T"), stamp $(cut -c1-12 "$T/ProjectFortress/build/implementation.stamp")"
D m ; M=$PWD ; mkdir one two ; lib lm ; cd "$M"
printf 'api Twin\n  f(x: ZZ32): ZZ32\nend\n' > one/Twin.fsi ; printf 'api Twin\n  g(x: ZZ32): ZZ32\nend\n' > two/Twin.fsi
for i in "one f" "two g" ; do set -- $i ; printf "component Use_$2\nimport Twin.{...}\nexport Executable\nrun(): () = println($2(1))\nend\n" | sed 's/_//' > $1/Use$2.fss ; done
p Step "the first text" a1 ; p Step "the second text" a2 ; cp "$P"/order/* . ; cp Shapes.fsi s1 ; sed 's/double(/twice(/' s1 > s2 ; cp "$P/coercion/Seven.fss" .
cp "$L/LibraryBuiltin/CompilerBuiltin.fss" b1 ; sed '894s/jNumeralToDouble(v, r, 0)/jNumeralToDouble(v, r, 1)/' b1 > b2
printf 'component Sink\nexport Executable\ntrait Drain[\\covariant T\\]\n  put(x: T): ZZ32 = 3\nend\nrun(): () = println("PASS")\nend\n' > Sink.fss ; p Plain "plain"
cat > Opened.fss <<'F'
component Opened
export Executable
trait Foo
  mark(): ZZ32
end
object FooOne extends Foo
  mark(): ZZ32 = 7
end
trait AnyBox comprises { Box[\E\] } where [\E\] { E extends Foo }
end
object Box[\E extends Foo\](item: E) extends AnyBox
  get(): E = item
end
mkBox(): AnyBox = Box[\FooOne\](FooOne)
ofBox[\E extends Foo\](b: Box[\E\]): ZZ32 = b.get().mark()
inBox[\E extends Foo\](b: Box[\E\]): E = b.get()
rank(x: Foo): ZZ32 = x.mark()
rank(x: FooOne): ZZ32 = 2
run(): () = println(ofBox(mkBox()) + rank(inBox(mkBox())))
end
F
sed 's/component Opened/component Opened2/' Opened.fss > Opened2.fss
printf 'component BadJava\nimport java com.sun.fortress.repository.{FileNoSuch.over => jUsed}\nexport Executable\nrun(): () = println("PASS")\nend\n' > BadJava.fss
cat > steps <<F
compile $M/one/Usef.fss same-name-first
compile $M/two/Useg.fss same-name-second
copy $M/a1 $M/Step.fss
compile $M/Step.fss text-1
copy $M/a2 $M/Step.fss
compile $M/Step.fss text-2
compile $M/UseShapes.fss api-1
copy $M/s2 $M/Shapes.fsi
compile $M/UseShapes.fss api-2-refused
copy $M/s1 $M/Shapes.fsi
compile $M/UseShapes.fss api-back
compile $M/Seven.fss constant-7
copy $M/b2 $L/LibraryBuiltin/CompilerBuiltin.fss
compile $M/Seven.fss constant-0.7
copy $M/b1 $L/LibraryBuiltin/CompilerBuiltin.fss
compile $M/Opened.fss opened-1
compile $M/Opened2.fss opened-2
compile $M/Sink.fss variance-refused
compile $M/Plain.fss after-a-refusal
typecheck $M/Step.fss typechecked
compile $M/Step.fss after-a-typecheck
F
rm -rf "$X/one" "$X/alone" ; mkdir -p "$X/one" "$X/alone" "$X/cls" ; CP=$("$T/bin/fortress_classpath" | tail -1) ; rm -rf "$X/cls" ; mkdir "$X/cls" ; javac -nowarn -cp "$CP" -d "$X/cls" "$HERE/OneJvm.java" 2> /dev/null
j () { java $(grep -v '^#' "$T/bin/fortress_jvm_flags") $FLAGS -Dfile.encoding=UTF-8 -cp "$X/cls:$CP" OneJvm "$1" "$2" 2>&1 | short ; }
C m1 ; j steps "$X/one"
cp s1 Shapes.fsi ; rm -f Step.fss
while read -r a b c ; do if [ "$a" = copy ] ; then cp "$b" "$c" ; else C m2 ; echo "$a $b $c" > step1 ; j step1 "$X/alone" ; fi ; done < steps
python3 -I - "$X/one" "$X/alone" steps <<'F'
import sys, zipfile, os
one, alone, steps = sys.argv[1:4]
def jar(d, t):
    p = os.path.join(d, t + '.jar')
    if not os.path.exists(p): return None
    z = zipfile.ZipFile(p); return {n: z.read(n) for n in z.namelist()}
for l in open(steps):
    s = l.split()
    if s[0] == 'copy': continue
    a, b = [open(os.path.join(d, s[2] + '.txt'), errors='replace').read() for d in (one, alone)]
    ja, jb = jar(one, s[2]), jar(alone, s[2])
    r = 'the same' if a == b and ja == jb else ('exit code or messages differ' if a.split('\n')[0] != b.split('\n')[0] or a != b else 'class files differ')
    print('   %-20s %-30s in one JVM: %-10s alone: %s' % (s[2], r, a.split('\n')[0], b.split('\n')[0]))
    if a != b: print('       in one JVM: ' + ' '.join(x.strip() for x in a.split('\n')[1:4])[:200])
F
unset FORTRESS_SOURCE_PATH ; exit 0
