(* The declaration of choose at S, and the generic declarations, with plain ones at ZZ32, that calls reach beside other components' declarations of their names; the component declares covered by its generic declaration alone. *)
api CrossDispWalkA
import CrossDispWalkTraits.{...}
choose(s: S): LeftResult
ident[\X extends Object\](x: X): X
ident(x: ZZ32): ZZ32
echo[\X extends Object\](x: X): X
echo(x: ZZ32): ZZ32
pick(x: ZZ32): String
two[\X extends Object\](x: X, y: X): String
opr CIRCLEDAST[\X extends Object\](a: X, b: X): String
rim[\X extends Object\](x: X): String
covered[\X extends Object\](x: X): String
covered(x: ZZ32): String
lone[\X extends Object\](p: (X, X)): String
duo[\X extends Object\](p: (X, X)): String
trait Sized[\nat n\] end
object Three extends Sized[\3\] end
sized[\nat n\](x: Sized[\n\]): String
end
