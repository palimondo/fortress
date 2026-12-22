(* The chosen f, and below DfmIb's f its own f of P1; pair's two narrower methods, one run by the receiver and one with self second. *)
api DfmIa
import DfmIb.{...}
f(x: P, y: Object): String
trait P1 extends P
  f(self, y: R): String
end
object P1o extends P1 end
trait P2 extends P0
  pair(self, x: Rr): String
end
object P2o extends P2 end
trait Rr end
object Rro extends Rr end
trait R2 extends Rr
  pair(x: P2, self): String
end
object R2o extends R2 end
end
