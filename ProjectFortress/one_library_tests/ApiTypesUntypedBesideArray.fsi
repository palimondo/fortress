(* The api that types the parameters that ApiTypesUntypedBesideArray leaves out. *)
api ApiTypesUntypedBesideArray

f(a: RR64[3], n: ZZ32): ZZ32
f(a: RR64[4], n: String): String
g(a: ZZ32[2, 2], n: ZZ32): ZZ32
h(x: (RR64[3], ZZ32), n: ZZ32): ZZ32
r(a: RR64[3]): ZZ32

object O
    m(a: RR64[3], n: ZZ32): ZZ32
end

trait T
    abstract t(a: RR64[3], n: ZZ32): ZZ32
end

end
