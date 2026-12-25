(* The api of ErrorsBesideRefusedApi: three declarations and two types with an argument outside its bound. T is also the name of many a static parameter of the library. *)
api RefusedApi

trait Shown end
object Frame[\X extends Shown\]() end
trait Framed[\X extends Shown\] end

check(f: Frame[\String\]): ZZ32
object Vec()
    opr ODOT(self, other: Frame[\String\]): Vec
    size(f: Frame[\String\]): ZZ32
end
trait Way extends Framed[\String\]
    opr OTIMES(self, other: Way): Way
end
take(w: Way): ZZ32
trait T extends Framed[\String\] end

end
