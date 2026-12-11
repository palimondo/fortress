(* A grammar api whose templates bind an Id gap as a function expression's parameter, name a function of the program that uses them, and write a typed function expression, beside a number type whose numeral coercion the api writes. *)
api GrammarApiTemplates

import FortressAst.{...}
import FortressSyntax.{...}

object Small(v: ZZ32)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
end

grammar Templates extends { Expression, Identifier }
    Expr |:= over i:Id <- e:Expr do b:Expr end => <[ ((e).loop(fn i => b)) ]>
           | dblp⦇ a:Expr ⦈ => <[ (userDouble(a)) ]>
           | lamp⦇ a:Expr ⦈ => <[ ((fn (w: ZZ32): ZZ32 => (a) + w)(10)) ]>
end

end
