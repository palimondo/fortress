(* The declarations of choose at T and at V, whose api's file name comes after CrossDispA's. *)
api CrossDispB
import CrossDispTraits.{...}
choose(t: T): RightResult
choose(v: V): BothResult
end
