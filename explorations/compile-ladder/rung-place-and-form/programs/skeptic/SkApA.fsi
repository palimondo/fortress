api SkApA
trait Shape
  abstract name(): String
end
object Dot(n: ZZ32) extends Shape
  name(): String
end
f(x: Any): Dot
sh(x: Any): Shape
pr(x: Any): (Shape, Any)
ob(x: Any): (Dot, Any)
ar(x: Any): ZZ32 -> Shape
end
