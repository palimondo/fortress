(* The traits whose methods OverrideOfImportedTrait.fss overrides. *)
api OverrideOfImportedTraitApi

trait Shape end
trait Square extends Shape end
object Tile extends Square end

trait Colour
    coerce(x: ZZ32)
end
object Ink(shade: ZZ32) extends Colour
    coerce(x: ZZ32)
end

trait Pen
    draw(x: Square): String
    dip(self, x: Ink): String
    tip(self): Object
    inks(self, x: Square, n: NN32): Any
    fills[\U extends Any\](self, x: Square, u: U): Any
end
trait Quilled extends Pen
    override inks(self, x: Shape, n: NN32): String
    override fills[\U extends Any\](self, x: Shape, u: U): String
end
trait PenOf[\S extends Shape\]
    draw(x: S): String
end
trait PenInksOf[\S extends Shape\]
    inksOf(self, x: S, n: NN32): Any
end
trait QuilledOf[\S extends Shape\] extends PenInksOf[\S\]
    override inksOf(self, x: Shape, n: NN32): String
end

brushed(): Object

end
