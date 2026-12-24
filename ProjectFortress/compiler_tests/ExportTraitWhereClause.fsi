(* The api of ExportTraitWhereClause: two traits and an object whose headers declare a type alias in a where clause, and two traits and an object whose extends clause has a where clause. *)
api ExportTraitWhereClause

trait Lab[\T\] where { type L = T }
    abstract lab(): L
end

object Tag[\T\](x: K) where { type K = T } end

trait Keyed[\T\] where { type K = T }
    abstract key(): K
end

trait Base end

trait Cond[\E\] extends Base where { E extends Base } end

object Leaf[\E\]() extends Base end

trait Same[\E\] extends Base where { E extends Base } end

end
