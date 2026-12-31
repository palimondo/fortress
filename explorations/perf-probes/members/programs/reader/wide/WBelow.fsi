api WBelow
import WApi.{...}
trait Quil extends Pen
  override inks(self, x: Shape): String
  override num(self, x: Number): String
  override gen[\U extends Object\](self, x: Shape, u: U): String
end
object Ob extends Quil end
object ObOf[\S extends Shape\] extends PenOf[\S\]
  override ofs(self, x: Shape): String
end
end
