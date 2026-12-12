(* A grammar whose templates read a name through an Id gap juxtaposed with a function, once beside a binder that the template names itself. *)
api GrammarIdGapRead

import FortressAst.{...}
import FortressSyntax.{...}

grammar Reads extends { Expression, Identifier }
    Expr |:= readv⦇ n:Id ⦈ => <[ (sameZZ32 n) ]>
           | shadowv⦇ n:Id ⦈ => <[ ((fn k => (sameZZ32 n))(0)) ]>
end

end
