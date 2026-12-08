(* A trait V whose functional method choose is more specific than CrossDispFnA's choose(s: S). *)
api CrossDispFnTraits
trait S end
trait V extends S
  choose(self): String
end
object Vo extends V end
end
