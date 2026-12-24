(* The api half of VarFieldApi.fss: a trait takes no `var` field, so no setter of one meets the variance check. *)
api VarFieldApi
trait Cell[\covariant T\]
  var x: T
end
end
