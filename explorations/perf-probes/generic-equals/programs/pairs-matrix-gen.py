N='ZZ8 ZZ16 NN8 NN16 ZZ32 ZZ64 NN32 NN64 ZZ QQ RR64 RR32'.split()
none={frozenset(p) for p in [(a,b) for a in ('ZZ64','NN32','NN64','ZZ','QQ') for b in ('RR64','RR32')]}
o=['(* Every ordered pair of two number types: = and =/= of equal and of different values. *)','component PairsMatrix','export Executable','bad(s: String, got: Boolean, want: Boolean): () = if got =/= want then println(s " gives " got) end']
calls=[]
for i,a in enumerate(N):
    o.append(f'p{i}(): () = do'); o.append(f'  x: {a} = 1')
    for j,b in enumerate(N):
        c = 'false' if frozenset((a,b)) in none else 'true'; nc={'true':'false','false':'true'}[c]
        o.append(f'  y{j}: {b} = 1; z{j}: {b} = 2')
        o.append(f'  bad("{a} 1 = {b} 1", (x = y{j}), {c}); bad("{a} 1 =/= {b} 1", (x =/= y{j}), {nc})')
        o.append(f'  bad("{a} 1 = {b} 2", (x = z{j}), false); bad("{a} 1 =/= {b} 2", (x =/= z{j}), true)')
    o.append('end'); calls.append(f'  p{i}()')
o+=['run(): () = do']+calls+['  println("done")','end','end']
open('PairsMatrix.fss','w').write('\n'.join(o)+'\n')
