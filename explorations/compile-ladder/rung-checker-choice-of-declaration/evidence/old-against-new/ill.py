# ill.py NAME SEED COUNT: calls that make ill-formed types, alike calls among them, in scopes where T has several bounds; none is refused by the type check itself
import random, sys
name, seed, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); R = random.Random(seed)
skip = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else set()
DECLS = r"""
trait K end
object Ka extends K end
object Sz[\nat n\]() end
trait V[\T extends K\] end
trait U0[\T\] end
object Du[\T\]() extends U0[\T\] end
value object Wd[\nat b\](d: ZZ32) where { b <= 4 } end
object Kv[\T extends K\]() end
object Bx[\T\](v: T) end
object Cq[\T\](d: ZZ32)
  coerce(x: Bx[\T\]) = Cq[\T\](1)
end
trait Pr[\nat b, T\]
  getter gw(): Wd[\b\]
  mw(): Wd[\b\]
  mu(t: T): Wd[\b\]
  mg[\M\](u: M): (M, Wd[\b\])
  fw(self): Wd[\b\]
  fg[\M\](self, u: M): (Wd[\b\], M)
  opr OTIMES(self, u: ZZ32): Wd[\b\]
end
mkw[\nat b\](s: Sz[\b\]): Wd[\b\] = mkw(s)
mkw(s: String): String = s
big[\nat n\](x: Sz[\n\]): Sz[\1000000000 n\] = big(x)
arr[\nat b, T\](s: Sz[\b\], t: T): (T, Wd[\b\]) = arr(s, t)
idg[\T\](x: T): T = x
two[\T\](x: T, y: T): Bx[\T\] = Bx[\T\](x)
cq[\T\](a: T, b: Cq[\T\]): T = a
app[\A0, B0\](f: A0 -> B0, a: A0): B0 = f(a)
fst[\T, S\](a: T, b: S): T = a
"""
F = r"s9: Sz[\9\], s3: Sz[\3\], sm: Sz[\m\], p9: Pr[\9, @\], p7: Pr[\7, String\], pm: Pr[\m, @\], x: @, st: String, i32: ZZ32, w3: Wd[\3\]"
SCOPES = [(r"[\T extends K, nat m\]", "T"), (r"[\T, nat m\]", "T"), (r"[\T extends Ka, nat m\] where { m <= 4 }", "T"), (r"[\nat m\]", "Ka")]
a = R.choice
def term(d=0):
    base = [lambda: "mkw(s9)", lambda: "mkw(s3)", lambda: "mkw(sm)", lambda: "p9.gw", lambda: "p7.gw", lambda: "p9.mw()", lambda: "pm.mw()", lambda: "p9.mu(x)", lambda: "p9.mg(st)", lambda: "fw(p9)", lambda: "fg(p9, st)",
            lambda: "fw(pm)", lambda: "p9 OTIMES 1", lambda: "big(s9)", lambda: "big(s3)", lambda: "arr(s9, st)", lambda: "arr(s9, x)", lambda: r"mkw[\9\]", lambda: r"Wd[\9\]", lambda: r"mkw[\m\]", lambda: r"Wd[\7\](1)",
            lambda: r"Kv[\K\]()", lambda: "x", lambda: "st", lambda: "w3"]
    if d < 3 and R.random() < .45:
        return a([lambda: f"idg({term(d+1)})", lambda: f"two({term(d+1)}, {term(d+1)})", lambda: f"Bx({term(d+1)})", lambda: f"cq({term(d+1)}, Bx({term(d+1)}))", lambda: f"({term(d+1)}, {term(d+1)})",
                  lambda: f"app(mkw, {a(['s9', 's3', 'st', 'sm'])})", lambda: f"fst({term(d+1)}, {term(d+1)})", lambda: f"p9.mg({term(d+1)})", lambda: f"(do {term(d+1)} end)", lambda: f"(if i32 = 1 then {term(d+1)} else {term(d+1)} end)"])()
    return a(base)()
def stmt():
    return a([lambda: f"z = {term()}; ()", lambda: f"z = {term()}; w = z; y = idg(z); ()", lambda: f"z: Any = {term()}; ()", lambda: f"idg({term()}); ()".replace("idg(", "z = idg(", 1), lambda: f"q = fn (k: ZZ32) => {term()}; ()"])()
pool, bodies = [stmt() for _ in range(count // 3)], [[] for _ in SCOPES]
for i in range(count):
    c = R.choice(pool); k = R.randrange(len(SCOPES))
    if str(i) not in skip: bodies[k].append((i, c))
with open(name + ".fss", "w") as w:
    w.write("component " + name + "\nexport Executable\n" + DECLS)
    for k, (sp, T) in enumerate(SCOPES):
        ps, _, wh = sp.partition(" where ")
        w.write(f"\nobject V{k}{ps}({F.replace('@', T)})" + (" where " + wh if wh else "") + "\n")
        for i, c in bodies[k]: w.write(f"  call{i}(): () = do {c} end\n")
        w.write("end\n")
    w.write("\nrun(): () = ()\n\nend\n")
