(* An api of q at Wide and at Any, Narrow coercing to Wide. *)
api CallerOverloadArmCoveredApi

trait Wide excludes { Narrow }
  coerce(x: Narrow)
end
trait Narrow excludes { Wide }
end
object WideOf(b: ZZ32) extends Wide end
object NarrowOf(s: ZZ32) extends Narrow end

q(x: Wide): String
q(x: Any): String

end
