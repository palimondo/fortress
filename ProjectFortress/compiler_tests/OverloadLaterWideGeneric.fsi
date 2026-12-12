(* A generic trait WideG with a functional and a dotted method, and calls of both at WideG's type, for XXXOverloadThroughLaterSupertraitGeneric. *)
api OverloadLaterWideGeneric

trait WideG[\I\]
  pairKind(self, other: WideG[\I\]): String
  dottedKind(other: WideG[\I\]): String
end
trait PlainG[\I\] extends WideG[\I\] end

pairKindAtWideG[\I\](a: WideG[\I\], b: WideG[\I\]): String
dottedKindAtWideG[\I\](a: WideG[\I\], b: WideG[\I\]): String

end
