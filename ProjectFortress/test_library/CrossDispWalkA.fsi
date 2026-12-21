(* The declaration of choose at S, and the generic declarations, with plain ones at ZZ32, that calls reach beside other components' declarations of their names. *)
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
end
