# misc.py NAME SEED COUNT [SKIP]: calls inside local functions, object expressions, function expressions and typecase arms, of overridden methods, getters,
# a conditional extension and generic coercions; they need nothing that only one of the two libraries has.
import random, sys
name, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
skip = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else set()
R = random.Random(seed)
DECLS = r"""
trait A excludes { String }
  getter ga(): ZZ32 = 1
  mm(a: A): String = "A.mm"
  mm(a: ZZ32): ZZ32 = 1
  ov(a: A): String = "A.ov"
  op1(self, o: A): String = "op1A"
end
trait B extends A
  getter ga(): ZZ32 = 2
  mm(a: B): String = "B.mm"
  override ov(a: Object): String = "B.ov"
  op1(self, o: B): String = "op1B"
end
trait C extends A
  getter gc(): ZZ32 = 3
end
object X extends B end
object Y extends { C } end
trait Ord[\T\] excludes { String, A }
  lo(o: T): Boolean = true
end
object Lst[\E extends Object\](e: E) extends Ord[\Lst[\E\]\] where { E extends A }
  hd(): E = e
  tl(x: E): Lst[\E\] = self
  tm(x: ZZ32): ZZ32 = 3
end
object Cell[\T extends Object\](var v: T)
  put(x: T): () = v := x
  opr [i: ZZ32]: T = v
end
object Kk(tag: String)
  coerce(x: A) = Kk("A")
  coerce(x: B) = Kk("B")
  coerce[\T extends Object\](x: Lst[\T\]) = Kk("L")
end
object Tie(tag: String)
  coerce(x: B) = Tie("B")
  coerce(x: C) = Tie("C")
end
object Bc extends { B, C }
  override ov(a: Object): String = "Bc.ov"
end

ord[\T extends Ord[\T\]\](a: T, b: T): Boolean = true
pk(a: A): String = "A"
pk(a: B): String = "B"
pk(a: Bc): String = "BC"
kk(a: Kk): String = a.tag
kk2(a: Kk, b: Kk): String = a.tag
kk2(a: B, b: Kk): String = b.tag
tie(a: Tie): String = a.tag
id1[\T extends Object\](a: T): T = a
ls[\T extends Object\](a: T): Lst[\T\] = Lst[\T\](a)
ls2[\T extends A\](a: T, b: T): Lst[\T\] = Lst[\T\](a)
hd[\T extends Object\](a: Lst[\T\]): T = a.hd()
ap[\T extends Object, U extends Object\](f: T -> U, a: T): U = f(a)
apa(f: A -> String, a: A): String = f(a)
apa(f: ZZ32 -> String, a: ZZ32): String = f(a)
n1(a: ZZ32): String = "32"
n1(a: ZZ64): String = "64"
n1(a: RR64): String = "R"
n3(a: ZZ64, b: ZZ32): String = "6432"
n3(a: ZZ64, b: ZZ64): String = "6464"
rec1(a: A) = pk(a)
rec2(a: A) = rec1(a)
"""
AS = ["x", "tb", "ta", "xx", "yy", "bc", "u", "tc"]
LS = ["lt", "la", "lx", "li", "ls"]
NS = ["i32", "i64", "rr", "5", "300", "0.5", "-3", "3000000000", "x.ga", "tb.ga", "1.5"]
FS = ["pk", "n1", "id1", "ls", "ft", "lf", "(fn (z: A) => pk(z))", "(fn z => pk(z))", "(fn z => n1(z))", "kk", "hd", r"id1[\A\]", "rec1"]
def a(k): return R.choice(k)
def term(k, d=0):
    if d < 2 and R.random() < 0.3:
        if k is AS: return a([lambda: f"id1({term(AS, d+1)})", lambda: f"hd({term(LS, d+1)})", lambda: f"(do {term(AS, d+1)} end)", lambda: f"(if b then {a(AS)} else {a(AS)} end)", lambda: f"({term(AS,d+1)} asif A)", lambda: f"ap({a(FS)}, {term(AS, d+1)})"])()
        if k is LS: return a([lambda: f"ls({term(AS+NS, d+1)})", lambda: f"ls2({term(AS, d+1)}, {term(AS, d+1)})", lambda: f"id1({term(LS, d+1)})", lambda: f"({a(LS[:4])}).tl({a(AS)})"])()
        if k is NS: return a([lambda: f"id1({a(NS)})", lambda: f"({a(LS[:4])}).tm({a(NS)})", lambda: f"(do {a(NS)} end)", lambda: f"(if b then {a(NS)} else {a(NS)} end)"])()
    return a(k)
def rc(k):
    while True:
        t = term(k)
        if "(if" not in t: return t
def call():
    t = term
    return a([lambda: f"pk({t(AS)})", lambda: f"kk({t(AS+LS)})", lambda: f"kk2({t(AS+LS)}, {t(AS+LS)})", lambda: f"tie({t(AS)})", lambda: f"ord({t(LS+AS)}, {t(LS)})", lambda: f"({rc(LS[:4])}).lo({t(LS)})",
              lambda: f"({rc(AS)}).mm({t(AS+NS)})", lambda: f"({rc(AS)}).ov({t(AS+NS+LS)})", lambda: f"op1({t(AS)}, {t(AS)})", lambda: f"({rc(AS)}).ga", lambda: f"ap({a(FS)}, {t(AS+NS+LS)})", lambda: f"apa({a(FS)}, {t(AS+NS)})",
              lambda: f"n1({t(NS)})", lambda: f"n3({t(NS)}, {t(NS)})", lambda: f"ce[{a(NS)}]", lambda: f"ce.put({t(AS)})", lambda: f"rec2({t(AS)})", lambda: f"lf({t(AS)})", lambda: f"ls2({t(AS)}, {t(AS)})", lambda: f"hd({t(LS)})",
              lambda: f"({rc(LS[:4])}).tl({t(AS+NS)})", lambda: f"id1({t(AS+NS+LS)})"])()
EXP = [None] * 12 + ["A", "T", "String", "Kk", r"Lst[\T\]", r"Lst[\A\]", "ZZ64", "RR64", "Object", "Tie"]
WRAP = ["({z})", "do g(q: T): Object = do {z}; q end; () end", "do o = object extends A\n    k(): () = do {z}; () end\n    end\n    () end", "do h = fn (q: T): () => do {z}; () end; () end",
        "typecase x of\n    x1: B => do {z}; () end\n    else => do {z}; () end\n  end", "do g(q: ZZ32) = {c}; {z}; () end"]
SCOPES = [r"[\T extends A\]", r"[\T extends B\]", r"[\T extends C\]", r"[\T extends Object\]", r"[\T extends {B, C}\]", r"[\S extends B, T extends S\]", r"[\T extends Object\] where { T extends A }", ""]
F = r"(x: T, ta: A, tb: B, tc: C, xx: X, yy: Y, bc: Bc, lt: Lst[\T\], la: Lst[\A\], lx: Lst[\X\], li: Lst[\ZZ32\], ce: Cell[\T\], ft: T -> String, i32: ZZ32, i64: ZZ64, rr: RR64, b: Boolean)"
pool, bodies = [call() for _ in range(count // 3)], [[] for _ in SCOPES]
for i in range(count):
    s, c, e, w, g = R.randrange(len(SCOPES)), R.choice(pool), R.choice(EXP), R.choice(WRAP + ["do {z}; () end"] * 8), R.random() < .2
    if str(i) not in skip: bodies[s].append((i, c, e, w, g))
if skip:
    DECLS = DECLS.replace('  coerce(x: C) = Tie("C")\n', '')
with open(name + ".fss", "w") as f:
    f.write("component " + name + "\nexport Executable\n" + DECLS + "\n")
    for k, sp in enumerate(SCOPES):
        sub = (lambda s: s) if sp else (lambda s: s.replace("q: T", "q: B").replace(": Tie", ": @ie").replace(": T", ": B").replace("@ie", "Tie").replace(r"[\T\]", r"[\B\]"))
        ps, _, wh = sp.partition(" where ")
        f.write(f"\nobject V{k}{ps}{sub(F)}" + (" where " + wh if wh else "") + "\n  lf(z: A): String = pk(z)\n  lf(z: B): String = \"lfB\"\n")
        for i, c, e, w, g in bodies[k]:
            c = c if g else c.replace("(u)", "(x)").replace("(u ", "(x ").replace("(u,", "(x,").replace(" u)", " x)").replace(" u ", " x ")
            z = f"z{': ' + e if e else ''} = {c}"
            w = w.replace("{z}", z).replace("{c}", c)
            if w.startswith("(z"): w = "do " + z + "; () end"
            w = sub(w).replace("\n", " ") if "typecase" not in w and "object ext" not in w else sub(w)
            hdr = f"call{i}" + (r"[\U extends T\](u: U)" if g and sp else "(u: B)" if g else "()")
            lines = (f"  {hdr}: () = {w}").split("\n")
            f.write("\n".join(l + f" (* {i} *)" if len(lines) > 1 else l for l in lines) + "\n")
        f.write("end\n")
    f.write("\nrun(): () = ()\n\nend\n")
