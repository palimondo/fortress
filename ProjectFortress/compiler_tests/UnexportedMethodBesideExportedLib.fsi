api UnexportedMethodBesideExportedLib

object Reach end
object Whole end
trait Indexes
    pick(r: Whole): Indexes
end
trait Zero extends Indexes
    abstract pick(r: Reach): Zero
end

use(z: Zero): Zero

end
