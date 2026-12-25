(* An api that declares an operator and a trait of names that the library has too (components/source-code.tex, section "Import Statements"). *)
api LibraryNamesOwnApi
import FortressLibrary.{...} except { Maybe }

object Lone end
object Counted(n: ZZ32) end

opr +(a: Lone, b: Lone): ZZ32
said(a: Lone): String

trait Maybe
    sure(): String
end

trait Ringed
    ring(): String
    opr CIRCLEDAST(self, other: Ringed): String
end

end
