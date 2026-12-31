api WApi
trait Shape end
trait Square extends Shape end
object Tile extends Square end
trait Pen
  inks(self, x: Square): Object
  num(self, x: NN32): Object
  gen[\U extends Object\](self, x: Square, u: U): Object
end
trait PenOf[\S extends Shape\]
  ofs(self, x: S): Object
end
end
