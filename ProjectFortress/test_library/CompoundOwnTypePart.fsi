(* The api that CompoundOwnType comprises: a trait, an object below it, and a function that names the trait. *)
api CompoundOwnTypePart

trait Held
    abstract num(): ZZ32
end
object Hold(x: ZZ32) extends Held
    num(): ZZ32
end
held(x: ZZ32): Held

end
