api CondApi
trait Show
  tell(): String
end
trait Box[\T extends Object\] extends { Show where { T extends Show } }
  mine(): String
end
object Str extends Show end
end
