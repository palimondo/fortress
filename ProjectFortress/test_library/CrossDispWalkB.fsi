(* The declarations of choose at T and at V, and of echo at Tk, a third owner's beside the generic echo. *)
api CrossDispWalkB
import CrossDispWalkTraits.{...}
choose(t: T): RightResult
choose(v: V): BothResult
object Tk(s: String) end
echo(x: Tk): Tk
end
