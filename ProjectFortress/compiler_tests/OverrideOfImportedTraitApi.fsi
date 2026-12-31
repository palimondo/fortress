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
end
trait PenOf[\S extends Shape\]
    draw(x: S): String
end

end
