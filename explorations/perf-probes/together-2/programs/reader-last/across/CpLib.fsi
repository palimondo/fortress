api CpLib
trait Shape end
object Ring extends Shape end
object Sq extends Shape end
object Plain end
trait Base
  kind(a: Shape): String
  how(self, a: Shape): String
end
trait Mid[\V\] extends Base
  kind(a: V): String where { V extends Shape }
  how(self, a: V): String where { V extends Shape }
end
object Holder[\T\](x: T)
  ret(self): T
  told(self): String where { T extends Shape }
  pick[\U\](self, u: U): (T, U)
end
baseKind(b: Base, s: Shape): String
midHow[\V\](b: Mid[\V\], s: Shape): String
appR[\U\](f: Holder[\U\] -> U, h: Holder[\U\]): U
end
