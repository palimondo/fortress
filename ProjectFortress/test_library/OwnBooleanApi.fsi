(* An api whose trait has the name of a library's type, which its import leaves out (components/source-code.tex, section "Import Statements"). *)
api OwnBooleanApi
import FortressBuiltin.{...} except { Boolean }

trait Boolean
    abstract word(): String
end

end
