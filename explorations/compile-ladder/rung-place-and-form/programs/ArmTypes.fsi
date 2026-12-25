api ArmTypes
trait Shape
  abstract name(): String
end
object Dot extends Shape
  name(): String
end
over(x: Any): Shape
over(x: ZZ32): Dot
sole(x: ZZ32): Dot
pairOf(x: Any): (Shape, Any)
mapper(x: Any): Any -> Shape
nope(x: Any): Shape
end
