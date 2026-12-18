(* The api of ExportTypeAliasDiffers: three type aliases, of which its component declares the first at another type, the second with another static parameter's name, and the third the same. *)
api ExportTypeAliasDiffers

type Idx = ZZ32
type Holder[\T\] = (T, ZZ32)
type Same[\T\] = (T, String)

end
