api BagApi
trait Shows
  abstract show(): String
end
object Word extends Shows end
object Plain end
trait Sized[\T\]
  size(): String
  told(t: T): String where { T extends Shows }
end
object Bag[\V\](v: V) extends Sized[\V\]
  getter mark(): String where { V extends Shows }
  size(): String where { V extends Shows }
  fun(self, x: V): String where { V extends Shows }
  low(): String
end
object Bits[\nat b\]()
  low(): Bits[\b-1\] where { b > 0 }
  width(): ZZ32
end
mk[\T\](t: T): Bag[\T\]
end
