# forms.py FOLDER: writes one program for each kind of value (V), which has every expression that hands a value on (wraps)
# at every place that takes one (takers), 20 by 24. The value is of a narrower type than the place's, and another arm's is of a
# third type. Each program prints a line for each pair. The compiled path, on both libraries and at one and four threads,
# prints what walk prints. The Fk... programs have the takers that run in tasks alone.
import sys, os
D = os.path.join(sys.argv[1], '')
PRE = '''component %s
export Executable

object Boom(code: ZZ32) extends CheckedException end
trait Shape
  name(): String
end
object Square(n: ZZ32) extends Shape
  name(): String = "sq" || n
end
object Circle extends Shape
  name(): String = "circle"
end
var ticks: ZZ32 = 0
tick(): () = do ticks := ticks + 1 end
av(k: ZZ32): Any = if k > 0 then 3 else "s" end
cond(k: ZZ32): Boolean = k > 0
over(x: ZZ32): ZZ32 = x + 40
over(x: String): String = x || "?"
over(x: Any): Any = "other"
show(x: Any): String = typecase x of
    n: ZZ32 => "" || n
    m: ZZ64 => "L" || m
    s: String => s
    c: Shape => c.name()
    b: Boolean => "" || b
    (p: Any, q: Any) => "(" || show(p) || "," || show(q) || ")"
    f: (ZZ32 -> Any) => "f" || show(f(3))
    else => "?"
  end
wk(): () = do var i: ZZ32 = 0; while i < 2 do i := i + 1 end end
idd[\\T\\](x: T): T = x
'''
# value kinds: wanted type, narrow type of e, e, alt, check
V = {
 'arrow': ('ZZ32 -> Any', 'Any -> ZZ32', '(fn (x9: Any): ZZ32 => k + 6)', '(fn (x8: ZZ32): String => "alt")', 'show(x(3))'),
 'pair': ('(Any, Any)', '(String, ZZ32)', '("s", k)', '(4, "alt")', 'show(x)'),
 'fpair': ('(ZZ32 -> Any, Shape)', '(Any -> ZZ32, Square)', '((fn (x9: Any): ZZ32 => k + 6), Square(k))', '((fn (x8: ZZ32): String => "alt"), Circle)', 'do (f: ZZ32 -> Any, c: Shape) = x; show(f(3)) || c.name() end'),
 'shape': ('Shape', 'Square', 'Square(k)', 'Circle', 'x.name()'),
 'any': ('Any', 'ZZ32', 'k', '"alt"', 'show(x)'),
 'over': ('ZZ32 -> ZZ32', None, 'over', '(fn (x8: ZZ32): ZZ32 => 0)', 'show(x(3))'),
 'opair': ('(ZZ32 -> ZZ32, Any)', None, '(over, k)', '((fn (x8: ZZ32): ZZ32 => 0), "alt")', 'do (f: ZZ32 -> ZZ32, c: Any) = x; show(f(3)) || show(c) end'),
 'nest': ('(Any, (Any, Shape))', '(ZZ32, (String, Square))', '(k, ("s", Square(k)))', '("alt", (k, Circle))', 'show(x)'),
 'unit': ('()', '()', 'tick()', '()', 'do u: () = x; "unit" end'),
 'wide': ('ZZ64', None, 'k', 'widen(k)', 'show(x)'),
 'wpair': ('(ZZ64, Any)', None, '(k, 2)', '(widen(k), "alt")', 'show(x)'),
}
def wraps(e, alt, T, N):
    w = {
     'plain': e,
     'block': f'(do z9: ZZ32 = k + 1; {e} end)',
     'if': f'(if cond(k) then {e} else {alt} end)',
     'ifelse': f'(if cond(k - 9) then {alt} elif k = 77 then {alt} else {e} end)',
     'tcase': f'(typecase av(k) of\n      s9: String => {alt}\n      else => {e}\n    end)',
     'tcase2': f'(typecase av(k) of\n      s9: ZZ32 => {e}\n      s8: String => {alt}\n    end)',
     'try': f'(try {e} catch q9 Boom => {alt} end)',
     'tryc': f'(try (if cond(k) then throw Boom(k) else {alt} end) catch q9 Boom => {e} end)',
     'tryf': f'(try {e} finally tick() end)',
     'trycf': f'(try do if cond(k) then throw Boom(k) end\n {alt} end catch q9 Boom => {e} finally (try tick() finally tick() end) end)',
     'label': f'(label lb do if cond(k) then exit lb with {e} end\n {alt} end end lb)',
     'label2': f'(label lb do if cond(k - 9) then exit lb with {alt} end\n {e} end end lb)',
     'atomic': f'(atomic do tick(); {e} end)',
     'let': f'(do y9: {T} = {e}; y9 end)',
     'mut': f'(do var y9: {T} = {alt}; y9 := {e}; y9 end)',
     'cap': f'(do var y9: {T} = {alt}; g9 = fn (): () => do y9 := {e} end; g9(); y9 end)',
     'letfn': f'(do q8(): {T} = {e}; q8() end)',
     'asif': f'({e} asif ({T}))',
     'nested': f'(if cond(k) then (try (typecase av(k) of\n      n9: ZZ32 => (label l7 exit l7 with {e} end l7)\n      else => {alt}\n    end) catch q9 Boom => {alt} end) else {alt} end)',
    }
    if N: w['gen'] = f'idd[\\{N}\\]({e})'
    return w
def takers(E, T, chk, alt, i, v):
    c = {
     'param': (f'chk{v}({E})', ''),
     'ret': (f'chk{v}(ret{i}(k))', f'ret{i}(k: ZZ32): {T} = {E}\n'),
     'local': (f'do x: {T} = {E}; chk{v}(x) end', ''),
     'assign': (f'do var x: {T} = {alt}; x := {E}; chk{v}(x) end', ''),
     'capt': (f'do var x: {T} = {alt}; g = fn (): String => chk{v}(x); x := {E}; g() end', ''),
     'field': (f'chk{v}(Hold{v}({E}).x)', ''),
     'vfield': (f'do h = VHold{v}({alt}); h.x := {E}; chk{v}(h.x) end', ''),
     'elem': (f'chkp{v}((1, {E}))', ''),
     'bind': (f'do (n: ZZ32, y: {T}) = (1, {E}); chk{v}(y) end', ''),
     'closure': (f'do g = fn (y: {T}): String => chk{v}(y); g({E}) end', ''),
     'method': (f'Hold{v}({alt}).m({E})', ''),
     'second': (f'snd{v}("a", {E}, k)', ''),
     'generic': (f'chk{v}(idd[\\{T}\\]({E}))', ''),
     'gmethod': (f'Hold{v}({alt}).g[\\String\\]("t", {E})', ''),
     'fnres': (f'do g = fn (): {T} => {E}; chk{v}(g()) end', ''),
     'lfres': (f'do g(): {T} = {E}; chk{v}(g()) end', ''),
     'exit': (f'chk{v}(label out do if k > 0 then exit out with {E} end\n {alt} end end out)', ''),
     'also': (f'do var a: {T} = {alt}\n var b: {T} = {alt}\n do a := {E} also do b := {E} end\n chk{v}(a) || chk{v}(b) end', ''),
     'top': (f'chk{v}(top{i})', f'top{i}: {T} = do k: ZZ32 = 1; {E} end\n'),
     'fsec': (f'snd{v}(do wk(); "a" end, do wk(); {E} end, do wk(); k end)', ''),
     'felem': (f'chkp{v}((do wk(); 1 end, do wk(); {E} end))', ''),
     'fbind': (f'do (n: ZZ32, y: {T}) = (do wk(); 1 end, do wk(); {E} end); chk{v}(y) end', ''),
     'fobj': (f'chk{v}(Two{v}(do wk(); 1 end, do wk(); {E} end).b)', ''),
     'wait': (f'"a" || chk{v}({E}) || snd{v}("b", {E}, k)', ''),
    }
    return c
def make(v, only=None):
    T, N, e, alt, chk = V[v]
    names = []
    body = f'chk{v}(x: {T}): String = {chk}\nchkp{v}(p: (ZZ32, {T})): String = do (n: ZZ32, y: {T}) = p; chk{v}(y) || n end\nsnd{v}(s: String, x: {T}, k: ZZ32): String = s || chk{v}(x) || k\n'
    body += f'object Two{v}(a: ZZ32, b: {T}) end\nobject Hold{v}(x: {T})\n  m(y: {T}): String = chk{v}(y)\n  g[\\S\\](s: S, y: {T}): String = show(s) || chk{v}(y)\nend\nobject VHold{v}(var x: {T}) end\n'
    i = 0
    ws = wraps(e, alt, T, N)
    cases = []
    for w, E in ws.items():
        for c in takers('', T, chk, alt, 0, v):
            i += 1
            expr, extra = takers(E, T, chk, alt, i, v)[c]
            if only and (w, c) not in only: continue
            cases.append((f'{w}.{c}', i, expr, extra))
    return body, cases
def write(name, v, skip=(), only=None, keep=None):
    body, cases = make(v, only)
    if keep: cases = [c for c in cases if c[0].split('.')[1] in keep]
    if v == 'unit': body = body.replace('object VHoldunit(var x: ()) end\n', '')
    s = PRE % name + body
    calls = []
    for lab, i, expr, extra in cases:
        w, c = lab.split('.')
        if (w, c) in skip or w in skip or c in skip: continue
        s += extra + f'c{i}(k: ZZ32): String = {expr}\n'
        calls.append(f'    println("{lab}: " || c{i}(1))')
    # runs in parts, since one method has a size limit
    n = 60
    parts = [calls[j:j+n] for j in range(0, len(calls), n)]
    for j, p in enumerate(parts): s += f'part{j}(): () = do\n' + '\n'.join(p) + '\n  end\n'
    s += 'run(): () = do\n' + '\n'.join(f'    part{j}()' for j in range(len(parts))) + '\n    println("PASS")\n  end\nend\n'
    open(D + name + '.fss', 'w').write(s)
if __name__ == '__main__':
    F = ('fsec', 'felem', 'fbind', 'fobj', 'also', 'exit')
    W = lambda v: ('asif',) if v in ('wide', 'wpair') else ()  # walk refuses a number at a type that it only converts into
    for v in V: write('Fk' + v[0].upper() + v[1:], v, skip=W(v), keep=F)
    for v in V: write('Sk' + v[0].upper() + v[1:], v, skip=W(v) + (('asif','vfield'),) + (('vfield', 'generic', 'gen') if v == 'unit' else ()))
