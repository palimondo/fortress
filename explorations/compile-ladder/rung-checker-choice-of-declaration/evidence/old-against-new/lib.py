# lib.py NAME SEED COUNT [SKIP]: the one library's operators, arrays, reductions, comprehensions, case expressions, assignments and a program's own numeral types
import random, sys
name, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); R = random.Random(seed)
skip = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else set()
DECLS = r"""
value object Own(d: ZZ32)
  coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = Own(v)
  opr +(self, o: Own): Own = self
  opr =(self, o: Own): Boolean = true
  opr -(self): Own = self
end
value object Frac(d: RR64)
  coerce(x: RR64) = Frac(x)
  coerce(x: QQ) = Frac(1.0)
  coerce(x: ZZ32) = Frac(2.0)
end
object Hold(var h: ZZ64, var o: Own, var f: RR32, var a: Any)
  getter gt(): ZZ64 = h
  setter st(x: ZZ64): () = h := x
  opr [i: ZZ32]: RR64 = 1.0
  opr [i: ZZ32, j: ZZ32]: RR64 = 1.0
  opr [i: ZZ32] := (x: RR64): () = ()
end
fo(x: Own): String = "o"
ff(x: Frac): String = "f"
fr(x: RR32): String = "r"
fq(x: QQ, y: QQ): QQ = x
fa(x: Array[\RR64, ZZ32\]): RR64 = x[0]
fm[\T\](x: Maybe[\T\]): T = x.get
fg[\N extends Number\](x: N, y: N): N = x
fe[\T extends Equality[\T\]\](x: T, y: T): Boolean = x = y
"""
N = ["i32", "i64", "zz", "r", "r3", "q", "n32", "5", "300", "-7", "3000000000", "0.5", "-0.25", "2.0", "1/2", "7/2", "4/2", "1.0/3.0", "0.25 - 0.75", "-(1/2)", "own", "h.h", "h.gt", "h[0]", "h[1, 2]", "2^40", "a[0]", "|a|", "s.size"]
OTH = ["st", "b", "a", "own", "h", "(1, 2)", "(i32, r)", "Just(5)", r"Just[\ZZ64\](5)", "Just(i64)", r"Nothing[\ZZ32\]", "0#5", "i32:9", "[1 2 3]", "[0.5 i32]", "<|i32, 1|>", "'c'", "\"x\"", "fo", "ff", "s", "()"]
a = R.choice
OPS = ["+", "-", "DOT", "=", "=/=", "<", "<=", "MIN", "MAX", "/", "DIV", "^", "", "SEQV", "IN"]
def par(s): return s if s.replace("_", "").isalnum() or s[0] in "([<|\"'" and s != "(1" else "(" + s + ")"
def at(): return par(a(N + N + N + ['st', 'b', 'a', 'h', '0#5', '"x"', 's', '(1, 2)', '(i32, r)', "'c'"]))
def n(d=0):
    if d < 2 and R.random() < .25: return a([lambda: f"({at()} {a(OPS[:3] + OPS[7:11])} {at()})", lambda: f"fg({n(d+1)}, {n(d+1)})", lambda: f"(if b then {n(d+1)} else {n(d+1)} end)", lambda: f"(SUM[k <- 0#i32] {par(a(N))})", lambda: f"fm({a(OTH[7:11])})"])()
    return a(N)
def x(): return n() if R.random() < .75 else a(OTH)
def stmt():
    E = a(["", "", "", ": RR64", ": QQ", ": ZZ64", ": Own", ": Frac", ": Any", ": RR32", ": Boolean", ": String", r": Array[\RR64, ZZ32\]"])
    return a([lambda: f"z{E} = {at()} {a(OPS)} {at()}; ()", lambda: f"z{E} = {at()} {a(OPS)} {at()}; ()", lambda: f"z{E} = {a(['fo', 'ff', 'fr', 'fa', 'fm'])}({x()}); ()", lambda: f"z{E} = fq({x()}, {x()}); ()", lambda: f"z{E} = {a(['fg', 'fe'])}({x()}, {x()}); ()", lambda: f"z{E} = {x()}; ()",
              lambda: f"h.{a(['h', 'o', 'f', 'a', 'st'])} := {x()}", lambda: f"h[{a(N)}] := {x()}", lambda: f"a[{a(N)}] := {x()}", lambda: f"z{E} = {a(['SUM', 'PROD', 'BIG MAX', 'BIG MIN'])}[k <- {a(['0#i32', '0#5', 'a', 's'])}] {par(x())}; ()", lambda: f"z{E} = <|{x()} | k <- 0#i32|>; ()",
              lambda: f"z{E} = case {par(x())} of {par(x())} => {x()}; else => {x()} end; ()", lambda: f"var v{E or ': ZZ64'} = {x()}; v := {x()}; ()", lambda: f"for k <- {a(['0#i32', 'a', 's'])} do z{E} = {at()} {a(OPS)} k end", lambda: f"z{E} = [{par(x())} {par(x())}]; ()"])()
pool = [stmt() for _ in range(count // 2)]
with open(name + ".fss", "w") as w:
    w.write("component " + name + "\nimport List.{...}\nexport Executable\n" + DECLS + "\nobject V(i32: ZZ32, i64: ZZ64, zz: ZZ, r: RR64, r3: RR32, q: QQ, n32: NN32, own: Own, h: Hold, a: Array[\\RR64, ZZ32\\], b: Boolean, st: String, s: List[\\ZZ64\\])\n")
    for i in range(count):
        c = R.choice(pool)
        c = c.replace(" ^ ", "^")
        if str(i) not in skip: w.write(f"  call{i}(): () = do {c} end\n")
    w.write("end\n\nrun(): () = ()\n\nend\n")
