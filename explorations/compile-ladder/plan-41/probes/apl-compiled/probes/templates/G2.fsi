api G2
import FortressAst.{...}
import FortressSyntax.{...}
grammar G2g extends { Expression }
    Expr |:= dblp⦇ a:Expr ⦈ => <[ (mydoublec(a)) ]>
           | lamp⦇ a:Expr ⦈ => <[ ((fn (w: ZZ32): ZZ32 => (a) + w)(10)) ]>
           | parp⦇ a:Expr ⦈ => <[ (a) ]>
           | bare⦇ ⦈ => <[ 42 ]>
end
end
