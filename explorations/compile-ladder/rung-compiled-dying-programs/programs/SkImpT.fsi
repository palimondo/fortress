api SkImpT
trait Baz[\opr OP\]
    opr OP(self, y: ZZ32): ZZ32
end
trait Mid[\opr OQ\] extends Baz[\OQ\]
    midd(): ZZ32
end
trait Pre[\opr OP\]
    opr OP(self): String
end
trait Rev[\opr OP\]
    opr OP(y: ZZ32, self): String
end
trait Szd[\nat n, opr OP\]
    opr OP(self, y: ZZ32): ZZ32
end
trait Two[\opr OPA, opr OPB\]
    opr OPA(self, o: ZZ32): String
    opr OPB(self, o: String): String
end
trait Slf[\S extends Slf[\S, OP\], opr OP\]
    opr OP(self, y: S): String
end
object Made extends Baz[\OTIMES\]
end
object Gn[\T extends Object\](t: T) extends Baz[\OPLUS\]
end
object Go[\opr OP\](k: ZZ32)
    opr OP(self, y: ZZ32): String
end
end
