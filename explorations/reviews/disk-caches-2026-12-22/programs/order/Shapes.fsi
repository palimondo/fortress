(* An api of a program, for a compile of its user with and without the jar of its component. *)
api Shapes

trait Shape
    abstract area(): ZZ32
end

object Square(side: ZZ32) extends Shape
    area(): ZZ32
end

object Strip(length: ZZ32) extends Shape
    area(): ZZ32
end

double(n: ZZ32): ZZ32

end
