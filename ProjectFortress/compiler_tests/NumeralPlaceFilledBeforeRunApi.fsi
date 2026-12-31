(* A type whose coercion from a numeral prints, and a function whose body is a numeral's place at it. *)
api NumeralPlaceFilledBeforeRunApi

object Cell(s: String)
  coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
end

made(): Cell

end
