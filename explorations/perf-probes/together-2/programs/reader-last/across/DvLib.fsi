api DvLib
trait Base
  m(xs: Any...): String
  f(self, xs: Any...): String
end
trait Mid extends Base
  m(p: (ZZ32, String)): String
end
count(xs: Any...): ZZ32
over(xs: Any...): String
over(a: ZZ32, b: String): String
over[\T\](p: (T, T), x: ZZ32): String
arrow[\T extends Object\](f: Crate[\T\] -> String, x: Any): String
arrow(f: Any, x: Any): String
trait Crate[\T extends Object\] extends Object end
object Full[\T extends Object\](item: T) extends Crate[\T\] end
held(b: Base, x: Any): String
end
