(* The api whose functions with a varargs parameter give the return types that VarargsReturnFromApi.fss leaves out. *)
api VarargsReturnFromApi

count(xs: ZZ32...): ZZ32
countAfter(x: String, ys: ZZ32...): ZZ32
countAfterGeneric[\T\](x: T, ys: T...): ZZ32

end
