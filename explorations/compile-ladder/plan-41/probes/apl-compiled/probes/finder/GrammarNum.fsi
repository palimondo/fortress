api GrammarNum
import FortressAst.{...}
import FortressSyntax.{...}
object Wide(z: ZZ)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
end
grammar Over extends { Expression, Identifier }
    Expr |:= over i:Id <- e:Expr do b:Expr end => <[ ((e).loop(fn i => b)) ]>
end
end
