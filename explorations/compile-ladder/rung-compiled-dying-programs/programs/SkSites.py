# Writes one program, s/St<G><site>.fss, for each use of a typecase clause's name at the selector's type variable T.
#   mkdir s; python3 SkSites.py <G> <T's bound> <clause's type> <instance of T> <value> <other value>
#   python3 SkSites.py Z Object ZZ32 Sq Sq Sq        a clause at an object type, an instance that it does not take
#   python3 SkSites.py M Object Marked Ms Ms Ms      a clause at a trait
#   python3 SkSites.py B Object Boolean Sq Sq Sq     a clause at a trait whose values have a class written by hand
base='''component %s
export Executable
trait Shape
  nm(): String
end
object Sq extends Shape
  nm(): String = "sq"
end
trait Marked end
trait Other end
object Ms extends { Marked, Shape, Other }
  nm(): String = "ms"
end
id[\\T\\](a: T): T = a
snd[\\T\\](k: ZZ32, a: T): T = a
sho[\\T extends Object\\](a: T): String = "" || a
object Hd[\\T extends Object\\](v: T)
  go(): String = "" || v
  take(w: T): String = "" || w
  two(k: ZZ32, w: T): String = k.asString || w
end
object Vr[\\T extends Object\\](var v: T)
  go(): String = "" || v
end
work(n: ZZ32): ZZ32 = if n < 1 then 0 else work(n - 1) + 1 end
%s
run(): () = do
  %s
  println("PASS")
end
end
'''
sites={
 'Ret':('T','x'),
 'If':('T','if true then x else b end'),
 'Do':('T','do\n        k: ZZ32 = 1\n        x\n      end'),
 'Call':('T','id[\\T\\](x)'),
 'Call2':('T','snd[\\T\\](1, x)'),
 'Bind':('T','do\n        v: T = x\n        v\n      end'),
 'Var':('T','do\n        var v: T := b\n        v := x\n        v\n      end'),
 'Var2':('T','do\n        var v: T := x\n        v\n      end'),
 'Clos':('T','do\n        g = fn (): T => x\n        g()\n      end'),
 'Loc':('T','do\n        g(): T = x\n        g()\n      end'),
 'Obj':('String','Hd[\\T\\](x).go()'),
 'Obj2':('String','Vr[\\T\\](x).go()'),
 'Meth':('String','Hd[\\T\\](b).take(x)'),
 'Meth2':('String','Hd[\\T\\](b).two(1, x)'),
 'Tup':('T','do\n        (p: T, q: ZZ32) = (x, 1)\n        p\n      end'),
 'TupR':('(T, ZZ32)','(x, 1)'),
 'Atom':('T','atomic x'),
 'Lab':('T','label L exit L with x end L'),
 'Par':('T','do\n        (p: T, q: T) = (do\n          k = work(20)\n          x\n        end, do\n          k = work(21)\n          x\n        end)\n        q\n      end'),
 'Nst':('T','typecase x of\n        y: Shape => y\n        else => b\n      end'),
 'Nst2':('T','typecase x of\n        y: Other => y\n        else => b\n      end'),
}
import sys
G=sys.argv[1]; bound,clause,inst,val,other=sys.argv[2:7]
names=[]
fs='';rs=[]
for k,(rt,e) in sites.items():
  els = 'b' if rt=='T' else '(b, 1)' if rt[0]=='(' else '"else"'
  fn='f%s[\\T extends %s\\](a: T, b: T): %s =\n  typecase a of\n    x: %s =>\n      %s\n    else => %s\n  end\n'%(k,bound,rt,clause,e,els)
  call='f%s[\\%s\\](%s, %s)'%(k,inst,val,other)
  r='println("%s " || %s)'%(k,call) if rt!='(T, ZZ32)' else '(tp, tq) = %s\n  println("%s " || tp)'%(call,k)
  n='St%s%s'%(G,k); names.append(n)
  open('s/%s.fss'%n,'w').write(base%(n,fn,r))
print(' '.join('s/%s.fss'%n for n in names))
