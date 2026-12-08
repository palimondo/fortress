(* An api whose f(x: ZZ32): ZZ32 lies below its generic f[\T\](x: T): Object, whose return type at the instance T = ZZ32 is wider. *)
api XXXExportCoverGenericWiderReturn

f(x: ZZ32): ZZ32
f[\T\](x: T): Object

end
