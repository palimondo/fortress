(* The api of ErrorsBesideRefusedApi: three declarations and a type with an argument outside its bound. *)
api RefusedApi

trait Shown end
object Frame[\T extends Shown\]() end
trait Framed[\T extends Shown\] end

check(f: Frame[\String\]): ZZ32
object Vec()
    opr ODOT(self, other: Frame[\String\]): Vec
    size(f: Frame[\String\]): ZZ32
end
trait Way extends Framed[\String\]
    opr OTIMES(self, other: Way): Way
end
take(w: Way): ZZ32

end
