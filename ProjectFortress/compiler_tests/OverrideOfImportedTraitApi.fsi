(* The trait whose method XXXOverrideOfImportedTrait.fss overrides. *)
api OverrideOfImportedTraitApi
trait Shape end
trait Square extends Shape end
trait Pen
  draw(x: Square): String
end
end
