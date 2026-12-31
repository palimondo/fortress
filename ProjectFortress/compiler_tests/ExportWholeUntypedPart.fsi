(* The api that ExportWholeUntyped comprises, which gives the types that the component leaves out. *)
api ExportWholeUntypedPart

trait Held end
object Hold(n: ZZ32) extends Held end
held(): Held
hold(): Hold
num(h: Hold): ZZ32
box(x: ZZ32): Box[\Hold\]
start: Hold
object Box[\T extends Held\](t: T)
    k: Hold
    same(h: Hold): Hold
end
object One(t: Hold) end

end
