# calls.py NAME FAMILIES SEED [SKIP]: writes NAME.fss, a component with one method for each call of the families (f1, a2, op+, ...),
# in the seed's order, without the calls whose numbers the file SKIP lists. The calls differ in how their arguments are written, and
# many not in their types. Each is there without an expected type and with one.
import random, sys
name, families, seed = sys.argv[1], sys.argv[2].split(","), int(sys.argv[3])
skip = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else set()

ONE = ["n32", "n64", "q", "r", "r32", "an", "nu", "s", "nn", "x", "bx", "ba", "sz", "prn", "prg",
       "5", "300", "(5)", "3000000000", "-3", "0.5", "-0.5", "(0.5)", "2.5", "2.0",
       "1.0/3.0", "2.0/3", "1/3", "2/3", "(1/3)", "0.25 - 0.75", "(0.25 - 0.75)", "0.5 - 2.75", "4/2", "7.0/2.0", "2 + 3", "-(1/3)",
       "mk()", r"mk[\X\]()", "wrap(x)", r"wrap[\X\](x)", r"wrap[\A\](x)", "same(sz)", r"same[\3\](sz)", "pair(sz)", r"pair[\3, X\](sz)",
       "idg(5)", "idg(n32)", r"idg[\ZZ32\](n32)", "idg(q)", "idg(0.25 - 0.75)", "idg", "inc", "ov",
       "(if b then 1 else 2 end)", "(if b then n32 else n32 end)", "(1, 2)", "(n32, 5)", "pv", "(n64 asif Number)", "dg", "ow"]
LEFT = ["n32", "n64", "q", "r", "r32", "an", "nu", "5", "0.5", "-0.5", "1.0/3.0", "0.25 - 0.75", "0.5 - 2.75", "1/3", "2/3",
        "mk()", r"mk[\X\]()", "wrap(x)", r"wrap[\X\](x)", "ba", "bx", "same(sz)", r"same[\3\](sz)", "sz", "dg", "ow", "idg", "inc",
        "pv", "(1, 2)"]
RIGHT = LEFT + ["pair(sz)", r"pair[\3, X\](sz)", "prn", "2.0/3", "300", "-3", "2.0", "idg(n32)", r"idg[\ZZ32\](n32)", "s"]
SIZES, PAIRS = ["same(sz)", r"same[\3\](sz)", "sz"], ["pair(sz)", r"pair[\3, X\](sz)", "prn"]
BOXES = ["bx", "ba", "mk()", r"mk[\X\]()", "wrap(x)", r"wrap[\X\](x)"]
EXPECTED = dict(f1="String", f2="String", g1="QQ", h1="String", u1="String", v1="X", a2="String", b2="QQ", c2="String", d2="String",
                e2="RR32", k2="String", m2=r"Bx[\X\]", o2="String", w2="ZZ64", t3="String")

def of(f):
    if f == "t3": return [f"t3({a}, {c}, {d})" for a in SIZES for c in PAIRS for d in BOXES]
    if f == "m2": return [f"m2({a}, {c})" for a in SIZES for c in PAIRS]
    if f[:2] == "op": return [f"(({a}) {f[2:]} ({c}))" for a in LEFT[:15] for c in RIGHT[:15]]
    if f[1] == "1": return [f"{f}({a})" for a in ONE]
    # A reference to the generic idg at Any or at a type parameter is refused by a later stage, one place at a time: 'Unbound type: T'.
    return [f"{f}({a}, {c})" for a in LEFT for c in RIGHT if f not in ("b2", "c2") or "idg" not in (a, c)]

calls = []
for f in families:
    cs = [(c, None) for c in of(f)] + [(c, EXPECTED.get(f, "RR64")) for c in of(f)]
    calls += random.Random(11).sample(cs, min(420, len(cs)))
order = [i for i in range(len(calls)) if str(i) not in skip]
random.Random(seed).shuffle(order)
with open(name + ".fss", "w") as w:
    w.write("component " + name + r"""
export Executable

trait A end
object X extends A end
object Bx[\T extends A\]() end
object Sz[\nat n\]() end
object Pr[\nat n, T extends A\]() end
value object Dg(v: ZZ32)
  coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Dg(v)
  coerce(x: RR64) = Dg(1)
  getter asString(): String = "dg"
  opr -(self): Dg = Dg(-1)
end
value object Ow(v: ZZ32)
  coerce(x: QQ) = Ow(1)
  coerce(x: Dg) = Ow(2)
  getter asString(): String = "ow"
end

mk[\T extends A\](): Bx[\T\] = Bx[\T\]()
wrap[\T extends A\](x: T): Bx[\T\] = Bx[\T\]()
same[\nat n\](s: Sz[\n\]): Sz[\n\] = s
pair[\nat n, T extends A\](s: Sz[\n\]): Pr[\n, T\] = Pr[\n, T\]()
idg[\T\](x: T): T = x
inc(x: ZZ32): ZZ32 = x
ov(x: ZZ32): ZZ32 = x
ov(x: String): String = x

f1(a: QQ): String = "QQ"
f1(a: RR32): String = "RR32"
f2(a: Any): String = "Any"
f2(a: QQ): String = "QQ"
g1[\T\](a: T): T = a
h1(a: Ow): String = "Ow"
h1(a: Dg): String = "Dg"
u1(a: ZZ32 -> ZZ32): String = "arrow"
u1(a: Bx[\X\]): String = "Bx"
v1[\T extends A\](a: Bx[\T\]): T = v1[\T\](a)
a2(a: QQ, b: QQ): String = "QQ"
a2(a: QQ, b: RR64): RR64 = 1.0
b2[\T\](a: T, b: T): T = a
c2(a: ZZ64, b: ZZ64): String = "ZZ64"
c2(a: ZZ64, b: ZZ32): String = "ZZ32"
c2(a: Any, b: Any): String = "Any"
d2[\T extends A\](a: Bx[\T\], b: Bx[\T\]): String = "Bx"
d2(a: Bx[\X\], b: Bx[\X\]): String = "BxX"
e2(a: RR32, b: RR32): RR32 = a
e2(a: QQ, b: QQ): QQ = a
k2(a: Ow, b: Dg): String = "OwDg"
k2(a: Dg, b: Ow): String = "DgOw"
m2[\nat n, T extends A\](a: Sz[\n\], b: Pr[\n, T\]): Bx[\T\] = Bx[\T\]()
o2[\T, U\](a: T -> U, b: T): String = "app"
w2[\T\](a: (T, T), b: T): T = b
w2(a: Number, b: Number): Number = a
t3[\nat n, T extends A\](a: Sz[\n\], b: Pr[\n, T\], c: Bx[\T\]): String = "t3"

object V(n32: ZZ32, n64: ZZ64, q: QQ, r: RR64, r32: RR32, an: Any, nu: Number, s: String, nn: NN32, x: X, bx: Bx[\X\], ba: Bx[\A\], """
r"""sz: Sz[\3\], prn: Pr[\3, A\], prg: Pr[\3, X\], b: Boolean, pv: (ZZ32, ZZ32), dg: Dg, ow: Ow)
""")
    for i in order:
        c, t = calls[i]
        w.write(f"  call{i}(): () = do z{': ' + t if t else ''} = {c}; () end\n")
    w.write("end\n\nrun(): () = ()\n\nend\n")
print(f"{name}: {len(order)} of {len(calls)} calls")
