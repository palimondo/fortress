(* A trait whose functional method, self second, stands between two declarations of DfmIa. *)
api DfmIb
trait P end
object Pp extends P end
trait R
  f(x: P, self): String
end
object Ro extends R end
trait P0
  pair(self, x: Object): String
end
object Po extends P0 end
end
