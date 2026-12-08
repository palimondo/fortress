(* The traits of the Return Type Rule test over two imports, and choose at S answering ZZ32. *)
api ImportsReturnRuleA
trait S end
trait V extends S end
object Vo extends V end
choose(s: S): ZZ32
end
