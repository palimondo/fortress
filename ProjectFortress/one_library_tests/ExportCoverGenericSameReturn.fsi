(* An api whose f(x: ZZ32): ZZ32 lies below its generic f[\T\](x: T): T, whose return type at the instance T = ZZ32 is ZZ32. *)
api ExportCoverGenericSameReturn

f(x: ZZ32): ZZ32
f[\T\](x: T): T

end
