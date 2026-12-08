(* choose at V answering String, more specific than ImportsReturnRuleA's choose at S answering ZZ32. *)
api ImportsReturnRuleB
import ImportsReturnRuleA.{...}
choose(v: V): String
end
