(* The api of OprParamImportedInstance, OprParamImportedOwnOperator and OprParamImportedOneOperatorTwice: traits with operator parameters' methods. *)
api OprParamImportedTrait

trait Baz[\opr OP\]
    opr OP(self, y: ZZ32): ZZ32
end

trait Q2[\opr OPA, opr OPB\]
    opr OPA(self, o: ZZ32): String
    opr OPB(self, o: ZZ32): String
end

trait TypeAndOpr[\T extends Object, opr OP\]
    opr OP(self, y: T): T
end

end
