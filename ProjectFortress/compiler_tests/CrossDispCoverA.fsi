(* A plain cv of two parameters, which the component meets by its generic one. *)
api CrossDispCoverA
import CrossDispFnTraits.{...}
cv(x: S, y: S): String
cv[\X extends Object\](x: X, y: X): String
end
