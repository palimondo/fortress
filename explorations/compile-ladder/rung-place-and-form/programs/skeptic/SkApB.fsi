api SkApB
import SkApA.{Shape, Dot}
object Mark extends Shape
  name(): String
end
f(x: ZZ32): Dot
sh(x: ZZ32): Dot
sh(x: String): Mark
pr(x: ZZ32): (Dot, ZZ32)
pr(x: String): (Mark, String)
ob(x: ZZ32): (Dot, ZZ32)
ar(x: ZZ32): Any -> Dot
ar(x: String): Any -> Mark
end
