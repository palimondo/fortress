(* The api of OprParamTraitImportedWalk: a trait with an operator parameter's method, one whose operator parameter has the name of an operator that the api declares, that operator, and a function. *)
api OprParamTraitImportedWalkApi

trait Baz[\opr OP\]
    opr OP(self, y: ZZ32): ZZ32
end

trait Caz[\opr OTIMES\]
    opr OTIMES(self, y: ZZ32): ZZ32
end

opr OTIMES(a: String, b: String): String

seven(): ZZ32

end
