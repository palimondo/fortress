(* The api of ExportHeaderOrderDiffers: traits and a function whose clauses list several types. *)
api ExportHeaderOrderDiffers

trait A end
trait B end
trait C end

trait Fewer extends { A, B } end
trait More extends { A, B } end
trait Other extends { A, B } end
trait TwiceOther extends { A, A, B } end
trait Clause[\E\] extends { A where { E extends C }, B } end

trait Apart excludes { A, B } end
trait Whole comprises { P, Q } end
object P extends Whole end
object Q extends Whole end

pick[\T extends { A, B }\](x: T): ZZ32

trait Pair
    abstract swap(p: (A, B)): (A, B)
end

end
