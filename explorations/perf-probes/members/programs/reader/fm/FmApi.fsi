api FmApi
trait Fruit end
trait Citrus extends Fruit end
object Lemon extends Citrus end
trait Sum
  adds(self, x: NN32, y: NN32): Any
  kinds(self, x: Citrus): Any
  gens[\U extends Object\](self, x: Citrus, u: U): Any
end
trait Wider extends Sum
  override adds(self, x: Number, y: NN32): String
  override kinds(self, x: Object): String
  override gens[\U extends Object\](self, x: Object, u: U): String
end
trait SumOf[\S extends Object\]
  addsTo(self, s: S, x: NN32): Any
end
trait WiderOf[\S extends Object\] extends SumOf[\S\]
  override addsTo(self, s: Object, x: NN32): String
end
object Obj extends Wider end
object ObjOf[\S extends Object\] extends WiderOf[\S\] end
end
