(* The api of ErrorsOfApiAndComponent: the type argument of check's parameter does not meet its bound. *)
api ErrorsOfApi

trait Shown end
object Frame[\T extends Shown\]() end
check(f: Frame[\String\]): ZZ32
size(n: ZZ32): ZZ32

end
