api XXXExportHeaderOrder
trait A end
trait B end
trait Below extends { A, B } end
trait Apart excludes { A, B } end
trait Whole comprises { P, Q } end
object P extends Whole end
object Q extends Whole end
end
