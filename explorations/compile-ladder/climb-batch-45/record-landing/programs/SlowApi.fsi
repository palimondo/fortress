(* The api of SlowPlace's imported component: from the review of climb batch 45, section 1.2. *)
api SlowApi
object Cell(s: ZZ32)
  coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
end
made(): Cell
end
