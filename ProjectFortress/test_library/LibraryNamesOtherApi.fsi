(* An api that declares a trait of the name of one in LibraryNamesOwnApi, an operator of the name of a functional method there, and a trait below one of that api's. *)
api LibraryNamesOtherApi
import FortressLibrary.{...} except { Maybe }
import LibraryNamesOwnApi.{ Ringed }

trait Maybe
    unsure(): String
end

trait Round extends Ringed end

opr CIRCLEDAST(a: Any, b: Any): String

end
