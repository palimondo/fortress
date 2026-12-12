(* A trait Wide with a functional and a dotted method, and calls of both at Wide's type, for OverloadThroughLaterSupertrait. *)
api OverloadLaterWide

trait Wide
  pairKind(self, other: Wide): String
  dottedKind(other: Wide): String
end
trait Plain extends Wide end

pairKindAtWide(a: Wide, b: Wide): String
dottedKindAtWide(a: Wide, b: Wide): String

end
