(* A generic trait with two generic objects. *)
api JoinOfImportedGenericObjectsApi

trait Held[\T\]
  abstract held(): T
end
object Once[\T\](t: T) extends Held[\T\]
  held(): T
end
object Twice[\T\](t: T, u: T) extends Held[\T\]
  held(): T
end

end
