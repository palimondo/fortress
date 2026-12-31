(* Declarations with conditions beside plain ones, for another component's calls. *)
api ConditionInDispatchApi

object Vec[\nat n\](v: ZZ32) end
trait Shape end
object Sq extends Shape end

ws[\nat n\](x: Vec[\n\]): String where { n <= 4 }
both[\nat n\](x: Vec[\n\]): String where { n <= 4 }
both(x: Any): String

trait Holder[\T extends Object, nat n\]
  kind(x: Object): String
  kind(x: T): String where { T extends Shape }
  len(self): String where { n > 5 }
end

end
