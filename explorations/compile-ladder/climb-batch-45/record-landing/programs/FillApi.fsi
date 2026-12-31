(* The api of FillFirst's imported component. The review of climb batch 45, section 1.2, describes it in words and does not print it. *)
api FillApi
object Cell(s: String)
  coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
end
object Boom extends UncheckedException end
made(): Cell
fills(): ZZ32
end
