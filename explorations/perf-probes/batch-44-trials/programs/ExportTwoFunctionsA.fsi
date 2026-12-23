api ExportTwoFunctionsA
import ExportTwoFunctionsB.{Cube}
trait Square extends Object excludes Cube end
area(s: Square): ZZ32
end
