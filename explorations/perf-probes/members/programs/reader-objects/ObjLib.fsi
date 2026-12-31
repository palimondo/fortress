api ObjLib
trait Step
    abstract step(k: ZZ32): ZZ32
end
trait Cell[\X extends Any\]
    abstract got(): X
    abstract times(self, k: ZZ32): String
end
trait Source[\T extends Any\]
    abstract src(): T
    cell(): Cell[\T\]
    changing(): Step
    pair[\U extends Any\](u: U): Cell[\(T, U)\]
end
object Keeper[\T extends Any, nat n\](t: T) extends Source[\T\]
    src(): T
end
plain(k: ZZ32): Step
gen[\T extends Any\](t: T): Cell[\T\]
kept: Step
end
