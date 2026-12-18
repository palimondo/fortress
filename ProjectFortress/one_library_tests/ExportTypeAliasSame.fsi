(* The api of ExportTypeAliasSame: type aliases, plain and with a static parameter, over types that it declares, and functions declared through them. *)
api ExportTypeAliasSame

object Box[\T\](v: T) end
trait Tag end
object Red extends Tag end

type Idx = ZZ32
type Boxed[\T\] = Box[\T\]
type Tags = Box[\Tag\]

pick(b: Boxed[\Idx\]): Idx
pick(b: Box[\String\]): Idx
name(t: Tags): String

end
