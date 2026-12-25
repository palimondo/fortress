(* The api of ExportOwnTypeOfTwo: a trait of a name that ExportOwnTypeOfTwo.Part declares too, and functions that name one of the two. *)
api ExportOwnTypeOfTwo
import ExportOwnTypeOfTwo.Part.{ Theirs }
trait Held end
own(x: Held): ZZ32
imported(x: Theirs): ZZ32
other(x: Held): ZZ32
end
