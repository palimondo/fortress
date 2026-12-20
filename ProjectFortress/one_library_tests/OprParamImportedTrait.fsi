(* The api of OprParamImportedInstance, OprParamImportedOwnOperator and XXXOprParamImportedOneOperatorTwice: traits with operator parameters' methods. *)
api OprParamImportedTrait

trait Baz[\opr OP\]
    opr OP(self, y: ZZ32): ZZ32
end

trait Q2[\opr OPA, opr OPB\]
    opr OPA(self, o: ZZ32): String
    opr OPB(self, o: ZZ32): String
end

end
