(* A grammar whose templates are a gap written in parentheses and a numeral, neither wrapping itself further. *)
api GrammarWholeTemplate

import FortressAst.{...}
import FortressSyntax.{...}

grammar Whole extends { Expression }
    Expr |:= parp⦇ a:Expr ⦈ => <[ (a) ]>
           | bare⦇ ⦈ => <[ 42 ]>
end

end
