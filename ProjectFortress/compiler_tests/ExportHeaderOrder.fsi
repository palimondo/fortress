(* The api of ExportHeaderOrder: traits, an object and functions whose clauses list several types. *)
api ExportHeaderOrder

trait A
    abstract a(): ZZ32
end
trait B
    abstract b(): ZZ32
end

trait Below extends { A, B } end

trait Apart excludes { A, B } end

trait Whole comprises { P, Q } end
object P extends Whole end
object Q extends Whole end

(* an entry with a where clause *)
trait Cond[\E\] extends { A, B where { E extends Below } } end

(* one type twice *)
trait Twice extends { A, B, A } end

trait Holds[\T extends { A, B }\]
    abstract held(): T
end

object Leaf(x: ZZ32) extends { A, B }
    a(): ZZ32
    b(): ZZ32
end

sum[\T extends { A, B }\](x: T): ZZ32

both[\T, U\](x: T, y: U): ZZ32 where { T extends { A, B }, U extends { A, B } }

below(x: ZZ32): Below

whole(first: Boolean): Whole

end
