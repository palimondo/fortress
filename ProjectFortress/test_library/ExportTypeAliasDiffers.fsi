(* The api of ExportTypeAliasDiffers: type aliases, of which its component declares one at another type, one with another static parameter's name, one by another text that stands for the same type and one without a parenthesis, and the rest by the same text: one the same, an array and a matrix type, one whose name T names FirstAPI's trait here and the component's own trait there, one in ASCII shorthand and one whose whitespace differs. *)
api ExportTypeAliasDiffers
import FirstAPI.{ T }

type Idx = ZZ32
type Holder[\X\] = (X, ZZ32)
type Same[\E\] = (E, String)
type Spelled = ZZ32
type Paren = (ZZ32)
type Vec3 = RR64[3]
type Mat23 = RR64[2, 3]
type OneText = T
type Arrow = ZZ32 -> ZZ32
type Spaced = (ZZ32,  ZZ32)

end
