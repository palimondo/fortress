(* The api of ExportTypeAliasDiffers: four type aliases, of which its component declares the first at another type, the second with another static parameter's name, the third the same, and the fourth by another text that stands for the same type. *)
api ExportTypeAliasDiffers

type Idx = ZZ32
type Holder[\T\] = (T, ZZ32)
type Same[\T\] = (T, String)
type Spelled = ZZ32

end
