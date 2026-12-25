(* A grammar that a program with a native binding of its own imports. *)
api GrammarNativeHelper

import FortressAst.{...}
import FortressSyntax.{...}

grammar Twice extends { Expression, Identifier }
    Expr |:= twicev⦇ e:Expr ⦈ => <[ ((e) + (e)) ]>
end

end
