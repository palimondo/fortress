api TpLib
trait Shape end
object Circle extends Shape end
object Square extends Shape end
did(s: String): ()
ran(): String
ident[\T\](x: T): T
ident(x: (Circle, Circle)): (Circle, Circle)
twice[\T\](x: T): T
twice(x: Circle, y: Circle): (Circle, Circle)
own[\U\](x: U): U
own[\A extends Shape, B extends Shape\](a: A, b: B): (A, B)
trait Has[\S\]
  fm[\U\](self, x: U): U
  fm(self, x: (Circle, Circle)): (Circle, Circle)
  dot[\U\](x: U): U
  dot(x: Circle, y: Circle): (Circle, Circle)
end
after(x: Any, ys: ZZ32...): String
pairs(xs: (String, ZZ32)...): ZZ32
beside(x: Any, ys: ZZ32...): String
beside(a: String, b: String): String
within[\S\](s: S): String
end
