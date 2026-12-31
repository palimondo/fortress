# forms_generic.py FOLDER: as forms.py, with each case in a function with a static parameter T (Sg...), or in a method of an
# object with one (So...), run at six instances of T, among them a pair, a function and a trait. Fg...: in tasks alone.
# Sgtarrown and Sotarrown die at the pair by R-1708: a function over Any at T -> Any.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forms import PRE, D, wraps
V = {
 'tv': ('T', 'x0', 'a0', 'show(x)'),
 'tpair': ('(T, Any)', '(x0, k)', '(a0, "alt")', 'show(x)'),
 'tpairn': ('(Any, T)', '(x0, x0)', '(a0, a0)', 'show(x)'),
 'tarrow': ('ZZ32 -> T', '(fn (q7: Any): T => x0)', '(fn (q7: ZZ32): T => a0)', 'show(x(3))'),
 'tarrown': ('T -> Any', '(fn (q7: Any): ZZ32 => k)', '(fn (q7: T): Any => q7)', 'show(x(idd[\\T\\](d0)))'),
 'tbox': ('Src[\\T\\]', 'Bx[\\T\\](x0)', 'Bx[\\T\\](a0)', 'show(x.get())'),
 'tany': ('Any', 'x0', 'a0', 'show(x)'),
}
P = 'k: ZZ32, x0: T, a0: T, d0: T' ; A = 'k, x0, a0, d0'
def takers(E, T, alt, i):
    return {
     'param': (f'chk[\\T\\]({E}, d0)', ''),
     'ret': (f'chk[\\T\\](ret{i}[\\T\\]({A}), d0)', f'ret{i}[\\T\\]({P}): {T} = {E}\n'),
     'local': (f'do x: {T} = {E}; chk[\\T\\](x, d0) end', ''),
     'assign': (f'do var x: {T} = {alt}; x := {E}; chk[\\T\\](x, d0) end', ''),
     'capt': (f'do var x: {T} = {alt}; g = fn (): String => chk[\\T\\](x, d0); x := {E}; g() end', ''),
     'field': (f'chk[\\T\\](Hold[\\T\\]({E}).x, d0)', ''),
     'vfield': (f'do h = VHold[\\T\\]({alt}); h.x := {E}; chk[\\T\\](h.x, d0) end', ''),
     'elem': (f'chkp[\\T\\]((1, {E}), d0)', ''),
     'bind': (f'do (n: ZZ32, y: {T}) = (1, {E}); chk[\\T\\](y, d0) end', ''),
     'closure': (f'do g = fn (y: {T}): String => chk[\\T\\](y, d0); g({E}) end', ''),
     'method': (f'Hold[\\T\\]({alt}).m({E}, d0)', ''),
     'second': (f'snd[\\T\\]("a", {E}, k, d0)', ''),
     'generic': (f'chk[\\T\\](idd[\\{T}\\]({E}), d0)', ''),
     'gmethod': (f'Hold[\\T\\]({alt}).g[\\String\\]("t", {E}, d0)', ''),
     'fnres': (f'do g = fn (): {T} => {E}; chk[\\T\\](g(), d0) end', ''),
     'lfres': (f'do g(): {T} = {E}; chk[\\T\\](g(), d0) end', ''),
     'exit': (f'chk[\\T\\](label out do if k > 0 then exit out with {E} end\n {alt} end end out, d0)', ''),
     'also': (f'do var a: {T} = {alt}\n var b: {T} = {alt}\n do a := {E} also do b := {E} end\n chk[\\T\\](a, d0) || chk[\\T\\](b, d0) end', ''),
     'fsec': (f'snd[\\T\\](do wk(); "a" end, do wk(); {E} end, do wk(); k end, d0)', ''),
     'felem': (f'chkp[\\T\\]((do wk(); 1 end, do wk(); {E} end), d0)', ''),
     'fbind': (f'do (n: ZZ32, y: {T}) = (do wk(); 1 end, do wk(); {E} end); chk[\\T\\](y, d0) end', ''),
     'fobj': (f'chk[\\T\\](Two[\\T\\](do wk(); 1 end, do wk(); {E} end).b, d0)', ''),
     'wait': (f'"a" || chk[\\T\\]({E}, d0) || snd[\\T\\]("b", {E}, k, d0)', ''),
    }
INST = [('ZZ32', '5', '6', '7'), ('(ZZ32, String)', '(5, "x")', '(6, "y")', '(7, "z")'),
        ('ZZ32 -> ZZ32', 'fn (y1: ZZ32): ZZ32 => y1 + 50', 'fn (y1: ZZ32): ZZ32 => 60', 'fn (y1: ZZ32): ZZ32 => 70'),
        ('Shape', 'Square(5)', 'Circle', 'Square(7)'), ('Square', 'Square(5)', 'Square(6)', 'Square(7)'), ('Any', '"any"', '8', 'Circle')]
def write(name, v, objs=False, keep=None):
    T, e, alt, chk = V[v]
    s = PRE % name
    s += f'''trait Src[\\T\\]
  get(): T
end
object Bx[\\T\\](v: T) extends Src[\\T\\]
  get(): T = v
end
chk[\\T\\](x: {T}, d0: T): String = {chk}
chkp[\\T\\](p: (ZZ32, {T}), d0: T): String = do (n: ZZ32, y: {T}) = p; chk[\\T\\](y, d0) || n end
snd[\\T\\](s: String, x: {T}, k: ZZ32, d0: T): String = s || chk[\\T\\](x, d0) || k
object Two[\\T\\](a: ZZ32, b: {T}) end
object Hold[\\T\\](x: {T})
  m(y: {T}, d0: T): String = chk[\\T\\](y, d0)
  g[\\S\\](s: S, y: {T}, d0: T): String = show(s) || chk[\\T\\](y, d0)
end
object VHold[\\T\\](var x: {T}) end
'''
    ws = wraps(e, alt, T, T)
    if objs: s += f'object Ctx[\\T\\](k: ZZ32, x0: T, a0: T, d0: T)\n'
    i = 0; calls = []; extras = ''
    for w, E in ws.items():
        for c in takers('', T, alt, 0):
            i += 1
            expr, extra = takers(E, T, alt, i)[c]
            if keep and c not in keep: continue
            if objs and c == 'ret': continue
            if (w, c) == ('asif', 'vfield'): continue
            if objs: s += f'  c{i}(): String = {expr}\n'
            else: s += extra + f'c{i}[\\T\\]({P}): String = {expr}\n'
            calls.append((f'{w}.{c}', i))
    if objs: s += 'end\n'
    n = 40
    parts = [calls[j:j+n] for j in range(0, len(calls), n)]
    for j, p in enumerate(parts):
        s += f'part{j}[\\T\\](t: String, {P}): () = do\n' + (f'    o = Ctx[\\T\\]({A})\n' if objs else '')
        for lab, i in p: s += f'    println(t || " {lab}: " || ' + (f'o.c{i}()' if objs else f'c{i}[\\T\\]({A})') + ')\n'
        s += '  end\n'
    s += 'run(): () = do\n'
    for (t, a, b, c) in INST:
        for j in range(len(parts)): s += f'    part{j}[\\{t}\\]("{t}", 1, {a}, {b}, {c})\n'
    s += '    println("PASS")\n  end\nend\n'
    open(D + name + '.fss', 'w').write(s)
for v in V:
    write('Sg' + v, v); write('So' + v, v, True)
    write('Fg' + v, v, False, ('fsec', 'felem', 'fbind', 'fobj', 'also', 'exit'))
