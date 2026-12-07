(* One of two apis that declare pick at two types that do not exclude each other, with nothing at their meet. *)
api OnDemandImportsMeetWalkZ
import OnDemandImportsMeetWalkA.{ T }
pick(x: T): String
end
