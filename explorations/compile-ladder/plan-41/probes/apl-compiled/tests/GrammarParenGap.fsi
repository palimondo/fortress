(* A grammar whose template applies a function expression to a gap that it writes in parentheses. *)
api GrammarParenGap

import FortressAst.{...}
import FortressSyntax.{...}

grammar Bindv extends { Expression, Identifier }
    Expr |:= bindv x:Id gets e:Expr inv b:Expr endv => <[ (fn x => (b))((e)) ]>
end

end
