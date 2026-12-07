(* One of two apis that declare pick at two types that do not exclude each other, with nothing at their meet. *)
api OnDemandImportsMeetA
trait S end
trait T end
object V extends { S, T } end
pick(x: S): String
end
