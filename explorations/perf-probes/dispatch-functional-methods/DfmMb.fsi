(* A trait of another component whose functional method, self second, is more specific than DfmMa's; and a subtype that overloads an inherited one. *)
api DfmMb
import DfmMa.{...}
trait R
  pair(x: P, self): String
end
object Ro extends R end
trait P2 extends P
  self1(self): String
  pair(self, x: Tk): String
end
object P2o extends P2 end
object Tk end
end
