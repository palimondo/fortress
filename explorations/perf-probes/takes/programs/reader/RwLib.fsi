api RwLib
object Tg[\nat n\](v: ZZ32) end
trait X[\nat n\] end
object O1 extends X[\1\] end
object O2 extends X[\2\] end
st(t: Tg[\n\]): ZZ32 where [\nat n\]
bothw[\T\](x: Tg[\n\], t: T): String where [\nat n\]
opr OPLUS(x: Tg[\n\], y: Tg[\n\]): ZZ32 where [\nat n\]
opr OPLUS(x: ZZ32, y: Tg[\n\]): ZZ32 where [\nat n\]
trait Lt[\A\]
  fm[\U\](self, u: U, a: A): String where [\nat n\]{U extends {X[\n\]}}
  dm(x: Tg[\n\], a: A): String where [\nat n\]
  abstract ab(x: Tg[\n\]): String where [\nat n\]
end
va(xs: Tg[\n\]...): ZZ32 where [\nat n\]
end
