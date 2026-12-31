api Hid
trait Fruit end
trait Citrus extends Fruit end
object Lemon extends Citrus end
object Apple extends Fruit end
trait Pot
  getter size(): ZZ32
  put(x: Citrus): String
  puts(self, x: Citrus): String
  stir(): String
end
trait Big extends Pot end
trait Bigger extends Big end
object Jar extends Big end
ask(p: Pot): String
end
