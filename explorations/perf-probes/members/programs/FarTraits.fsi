api FarTraits
trait FarNamed
  abstract name(): String
  loud(): String
  held[\V extends Any\](v: V): V
end
object FarOne extends FarNamed
  name(): String
end
trait FarCell[\T extends Any\]
  abstract item(): T
end
end
