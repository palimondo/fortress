(* The types of the test of a caller's overload sets whose members' apis differ by a dot. *)
api CrossDispDotTraits
trait Aa excludes Bb end
trait Bb excludes Aa end
object Oa extends Aa end
object Ob extends Bb end
object Pa extends Aa end
object Pb extends Bb end
end
