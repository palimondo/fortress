(* Two generic postfix ^T of one name, of two and three size parameters, declared in an api, as FlatArrays.fsi:31-32 declares the model's pair. *)
api TwoGenericPostfixApi
object M2[\nat r, nat c\]()
  rows(): ZZ32
end
object M3[\nat a, nat b, nat c\]()
  rows(): ZZ32
end
opr (m: M2[\r,c\])^T[\nat r, nat c\]: M2[\c,r\]
opr (t: M3[\a,b,c\])^T[\nat a, nat b, nat c\]: M3[\a,c,b\]
end
