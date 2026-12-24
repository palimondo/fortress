(* The api that ExportWholeOwnType comprises: a trait, an object below it, and declarations whose types name them. *)
api ExportWholeOwnTypePart

trait Held
    num(): ZZ32
    abstract next(): Held
end
object Hold(x: ZZ32) extends Held
    num(): ZZ32
    next(): Held
end
trait Either comprises { Free, Third } end
object Free extends { Held, Either }
    num(): ZZ32
    next(): Held
end
object Third extends Either end
object Box[\T extends Held\](kept: T) end

held(x: ZZ32): Held
boxed(x: Hold): Box[\Hold\]
apply(f: Held -> ZZ32, x: Held): ZZ32
pair(x: Hold): (Held, ZZ32)
bounded[\T extends Held\](x: T): ZZ32
start: Held

end
