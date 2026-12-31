api Orchard
trait Fruit end
trait Citrus extends Fruit end
object Lemon extends Citrus end
object Apple extends Fruit end
trait Basket
  put(x: Citrus): String
  puts(self, x: Citrus): String
end
trait Big extends Basket
  override put(x: Fruit): String
  override puts(self, x: Fruit): String
end
trait Quiet extends Basket end
trait Gen[\T extends Object\] extends Big
  put(x: Fruit): String
  only(x: T): String
end
object Crate extends Big end
fill(b: Basket): String
end
