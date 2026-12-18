(* An api that declares type aliases, of a number type, of a trait that it declares itself and of a tuple of aliases (types-vals-vars.tex, section "Type Aliases"). *)
api TypeAliasApi

trait Shape
    abstract area(): ZZ32
end
object Square(side: ZZ32) extends Shape
    area(): ZZ32
end

type Idx = ZZ32
type Figure = Shape
type Figures = (Figure, Figure)

inc(i: Idx): Idx
sumAreas(fs: Figures): Idx

end
