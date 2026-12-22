(* The api's plain cv is met by the component's generic one. *)
api DfmFw
import CrossDispFnTraits.{...}
cv(x: S, y: S): String
cv[\X extends Object\](x: X, y: X): String
end
