# scopes.py NAME SEED COUNT [SKIP]: a component whose objects are scopes: one call text stands in several, where T has another bound or
# where another condition holds; each call in a method of its own, so that calls of one scope share its analyzer.
import random, sys
name, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
skip = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else set()
R = random.Random(seed)
DECLS = r"""
trait A excludes { Number, HasRank, String, P[\A\] }
  getter ga(): ZZ32 = 1
  mm(a: A): String = "A.mm"
  mm(a: ZZ32): ZZ32 = 1
  fa(self): String = "fa"
  fb(self, o: A): String = "fbA"
  opr TRI(self, o: A): String = "TA"
end
trait B extends A
  getter ga(): ZZ32 = 2
  getter gb(): String = "gb"
  mm(a: B): String = "B.mm"
  fb(self, o: B): String = "fbB"
  opr TRI(self, o: B): String = "TB"
end
object X extends B end
object Y extends A end
trait P[\T extends Any\] excludes { Number, HasRank, String }
  getter v(): T
  pm(t: T): String = "pm"
  pn[\U extends T\](u: U): P[\T\] = self
  pf(self, t: T): String = "pf"
  pg[\U extends A\](self, u: U): U = u
  opr [i: ZZ32]: T = self.v
end
object Q[\T extends Any\](v: T) extends P[\T\]
  pm(t: T): String = "Qpm"
end
object Sz[\nat n\]() end
value object Dg(d: ZZ32)
  coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Dg(v)
  coerce(x: RR64) = Dg(1)
  opr -(self): Dg = Dg(-1)
end
value object Wd[\nat b\](d: ZZ32) where { b <= 8 }
  coerce(x: Sz[\b\]) = Wd[\b\](1)
end

p1(a: A): String = "p1A"
p1(a: B): String = "p1B"
q2[\T extends A\](a: T, b: T): T = a
q2(a: X, b: X): X = a
r1[\T\](a: T): String = "any"
r1[\T extends A\](a: T): String = "A"
r1[\T extends B\](a: T): String = "B"
i1[\T\](a: T): T = a
w2[\T extends A\](a: P[\T\], b: T): P[\T\] = a
w2[\T extends B\](a: P[\T\], b: T): Q[\T\] = Q[\T\](b)
h2[\T, U\](f: T -> U, a: T): U = f(a)
hb(f: B -> ZZ32, a: B): ZZ32 = f(a)
ma[\T extends A\](a: T): ZZ32 = 1
mb[\T extends B\](a: T): ZZ32 = 1
va(a: A...): ZZ32 = 1
va(a: ZZ32): String = "va32"
n2(a: ZZ32, b: ZZ32): String = "32"
n2(a: ZZ64, b: ZZ64): String = "64"
n2(a: RR64, b: RR64): String = "R"
n2(a: Any, b: Any): String = "Any"
c2(a: Dg, b: RR32): String = "DgR"
c2(a: QQ, b: QQ): String = "QQ"
ha[\nat n\](a: Sz[\n\]): String where { n <= 4 } = "small"
hs[\nat n\](a: Sz[\n\]): ZZ32 where { n <= 4 } = 1
hl[\nat n\](a: Sz[\n\]): ZZ32 where { n > 4 } = 2
ca[\nat n, nat k\](a: Sz[\n\], b: Sz[\k\]): Sz[\n + k\] = Sz[\n + k\]()
eq[\nat n\](a: Sz[\n\], b: Sz[\n\]): Sz[\n\] = a
wd(a: Wd[\4\]): String = "Wd4"
wi[\nat b\](a: Wd[\b\]): String = "Wdb"
nx[\T extends A\](): P[\T\] = nx[\T\]()
co(a: A, b: A): String = "AA"
co(a: B, b: A): String = "BA"
co(a: A, b: B): String = "AB"
co(a: B, b: B): String = "BB"
ti(a: B, b: A): String = "BA"
ti(a: A, b: B): String = "AB"
"""
FIELDS = r"x: @, y: @, pt: P[\@\], qt: Q[\@\], ft: @ -> ZZ32, tb: B, ta: A, xx: X, yy: Y, pa: P[\A\], pb: P[\B\], sn: Sz[\N\], sm: Sz[\3\], sl: Sz[\7\], i32: ZZ32, i64: ZZ64, rr: RR64, r3: RR32, qq: QQ, an: Any, dg: Dg, st: String, tt: (@, @)"
SCOPES = [(r"[\T extends A, nat m\] where { m <= 4 }", "T", "m"), (r"[\T extends B, nat m\] where { m <= 8 }", "T", "m"), (r"[\T, nat m\]", "T", "m"),
          (r"[\T extends X, nat m\]", "T", "m"), (r"[\T extends Object, nat m\] where { m > 4 }", "T", "m"),
          (r"[\S extends A, T extends S, nat m\]", "T", "m"), (r"[\T extends Q[\ZZ32\], nat m\]", "T", "m"), ("", "B", "3"), (r"[\T extends {A, P[\ZZ32\]}, nat m\] where { m <= 2 }", "T", "m")]
AS = ["x", "y", "tb", "ta", "xx", "yy"]
PS = ["pt", "qt", "pa", "pb", "w2(pt, x)", "nx()", r"nx[\B\]()", "Q(x)", r"Q[\A\](xx)"]
SS = ["sn", "sm", "sl", "ca(sn, sm)", "ca(sm, sm)", r"eq[\3\](sm, sm)", "eq(sn, sn)"]
NS = ["i32", "i64", "rr", "r3", "qq", "5", "300", "0.5", "-3", "-0.5", "1/3", "1.0/3.0", "0.25 - 0.75", "dg", "an", "3000000000", "tb.ga", "x.ga", "4/2", "(2/3)"]
FS = ["ft", "p1", "ma", "mb", "i1", "r1", "inc", "(fn (z: B) => 1)", "(fn z => 1)", r"ma[\B\]", "q2"]
def a(k): return R.choice(k)
def term(k, d=0):
    if d < 2 and R.random() < 0.25:
        if k is AS: return a([lambda: f"i1({term(AS, d+1)})", lambda: f"q2({term(AS, d+1)}, {term(AS, d+1)})", lambda: f"({rc(PS, d+1)}).v", lambda: f"({rc(PS, d+1)})[1]", lambda: f"pg({a(PS[:4])}, {a(AS)})",
                              lambda: f"(if i32 = 1 then {term(AS, d+1)} else {term(AS, d+1)} end)", lambda: f"(do {term(AS, d+1)} end)", lambda: f"({a(AS)} asif A)"])()
        if k is NS: return a([lambda: f"i1({term(NS, d+1)})", lambda: f"ma({term(AS, d+1)})", lambda: f"hs({term(SS, d+1)})", lambda: f"({term(NS, d+1)} asif Number)"])()
        if k is PS: return a([lambda: f"w2({term(PS, d+1)}, {term(AS, d+1)})", lambda: f"({rc(PS, d+1)}).pn({term(AS, d+1)})", lambda: f"i1({term(PS, d+1)})"])()
        if k is SS: return a([lambda: f"ca({term(SS, d+1)}, {term(SS, d+1)})", lambda: f"eq({term(SS, d+1)}, {term(SS, d+1)})", lambda: f"i1({term(SS, d+1)})"])()
    return a(k)
def rc(k, d=0):
    while True:
        t = term(k, d)
        if "(if" not in t: return t
def call():
    t = lambda k: term(k)
    any_ = lambda: t(a([AS, PS, SS, NS, FS, ["tt", "st", "()", "(x, y)", "(x, xx)", "(5, x)"]]))
    return a([lambda: f"p1({t(AS)})", lambda: f"q2({t(AS)}, {t(AS)})", lambda: f"r1({any_()})", lambda: f"i1({any_()})", lambda: f"w2({t(PS)}, {t(AS)})",
              lambda: f"h2({t(FS)}, {t(AS)})", lambda: f"hb({t(FS)}, {t(AS)})", lambda: f"va({t(AS)}, {t(AS)}, {t(AS)})", lambda: f"va({t(AS+NS)})", lambda: f"n2({t(NS)}, {t(NS)})",
              lambda: f"c2({t(NS)}, {t(NS)})", lambda: f"ha({t(SS)})", lambda: f"{a(['hs','hl'])}({t(SS)})", lambda: f"ca({t(SS)}, {t(SS)})", lambda: f"eq({t(SS)}, {t(SS)})", lambda: f"wd({t(SS)})", lambda: f"wi({t(SS)})",
              lambda: f"co({t(AS)}, {t(AS)})", lambda: f"ti({t(AS)}, {t(AS)})", lambda: f"({rc(AS)}).mm({t(AS+NS)})", lambda: f"({rc(AS)}).ga", lambda: f"({rc(AS)}).gb", lambda: f"fa({t(AS)})",
              lambda: f"fb({t(AS)}, {t(AS)})", lambda: f"({t(AS)}) TRI ({t(AS)})", lambda: f"({rc(PS)}).pm({t(AS+NS)})", lambda: f"pf({a(PS[:4])}, {a(AS)})", lambda: f"({rc(PS)}).pn({t(AS)})",
              lambda: f"pg({a(PS[:4])}, {a(AS)})",  lambda: f"({a(NS)}) {a(['+','=','<','-','/'])} ({a(NS)})", lambda: f"({a(AS)}) = ({a(AS)})",
              lambda: f"q2(tt)", lambda: f"co(tt)", lambda: f"ft({t(AS)})", lambda: f"i1(({t(AS)}, {t(NS)}))"])()
EXP = [None] * 26 + ["A", "B", "@", "String", "ZZ32", "ZZ64", "RR64", "QQ", r"P[\@\]", r"P[\A\]", "Any", r"Sz[\N\]", "Dg", "Boolean", r"(@, @)"]
pool, bodies = [call() for _ in range(count // 3)], [[] for _ in SCOPES]
for i in range(count):
    s = R.randrange(len(SCOPES))
    c, e = R.choice(pool), R.choice(EXP)
    generic = R.random() < 0.15
    if generic: c = c.replace("yy", "u")
    if str(i) not in skip: bodies[s].append((i, c, e, generic))
if skip:
    DECLS = DECLS.replace('ti(a: B, b: A): String = "BA"\nti(a: A, b: B): String = "AB"\n', '')
    bodies = [[b for b in bs if 'ti(' not in b[1]] for bs in bodies]
with open(name + ".fss", "w") as w:
    w.write("component " + name + "\nexport Executable\n" + DECLS + "\ninc(x: ZZ32): ZZ32 = x\n")
    for k, (sp, T, N) in enumerate(SCOPES):
        sub = lambda s: s.replace("@", T).replace(r"[\N\]", "[\\" + N + "\\]")
        params, _, where = sp.partition(" where ")
        w.write(f"\nobject V{k}{params}({sub(FIELDS)})" + (" where " + where if where else "") + "\n")
        for i, c, e, g in bodies[k]:
            w.write(f"  call{i}{'[' + chr(92) + 'U extends ' + T + chr(92) + ']' if g else ''}({'u: U' if g else ''}): () = do z{': ' + sub(e) if e else ''} = {c}; () end\n")
        w.write("end\n")
    w.write("\nrun(): () = ()\n\nend\n")
