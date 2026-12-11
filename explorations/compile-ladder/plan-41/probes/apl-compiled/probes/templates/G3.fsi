api G3
import FortressAst.{...}
import FortressSyntax.{...}
grammar G3g extends { Expression }
    Expr |:= dblp⦇ a:Expr ⦈ => <[ (mydoublec(a)) ]>
end
end
