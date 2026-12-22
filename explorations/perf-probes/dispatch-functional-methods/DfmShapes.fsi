(* Traits whose functional methods are more specific than the top-level declarations of DfmTop. *)
api DfmShapes
trait Sh end
trait Rd extends Sh
  lab(self): String
  duo(self, other: Rd): String
  rev(x: Sh, self): String
  opr CIRCLEDAST(self, other: Rd): String
  gen(self): String
end
object Cir(n: ZZ32) extends Rd end
object Ell extends Rd
  lab(self): String
end
object Sq extends Sh end
trait Bx[\T extends Object\]
  tag(self): String
  put(self, x: T): String
end
object IntBx extends Bx[\ZZ32\] end
object StrBx extends Bx[\String\] end
end
