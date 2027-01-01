api TwLib
trait Shows
  abstract show(): String
end
trait Base[\T\]
  getter tag(): String
  size(): String
  how(self, x: Object): String
  second(x: Object, self): String
  many(xs: T...): String
  opr |self| : String
  narrow(): Object
end
trait Mid[\T\] extends Base[\T\]
  getter tag(): String where { T extends Shows }
  size(): String where { T extends Shows }
  how(self, x: Object): String where { T extends Shows }
  second(x: Object, self): String where { T extends Shows }
  many(xs: T...): String where { T extends Shows }
  opr |self| : String where { T extends Shows }
  narrow(): String where { T extends Shows }
end
object LibLeaf[\T\](x: T) extends Mid[\T\] end
libAll[\T\](b: Base[\T\], x: T): String
end
