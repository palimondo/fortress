api RdLibX
object Cx end
xone[\T\](x: T): String
xany(x: Any): String
xmany[\T\](xs: T...): String
xbound[\T extends Object\](x: T): String
xtwo[\T\](x: T, y: T): String
object Xb[\T\](x: T) end
trait Xt[\E\]
  m[\T\](x: T): String
  v[\T\](xs: T...): String
  fm[\T\](self, x: T): String
  fv[\T\](self, xs: T...): String
end
object Xo[\E\]() extends Xt[\E\] end
end
