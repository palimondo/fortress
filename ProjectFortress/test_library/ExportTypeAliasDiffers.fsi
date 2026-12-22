(* The api of ExportTypeAliasDiffers: type aliases, of which its component declares some otherwise and the rest by the same text, as the comment there says. *)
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
type Bracketed[\E\] = Same[\E\]
type NextLine =
    ZZ32
type NextLineDiffers =
    ZZ32
type ArgumentsNextLine = Same
    [\ZZ32\]
type AfterComment = (* one (*) two *) ZZ32
type BeforeSemicolon = ZZ32; type AfterSemicolon = ZZ64
(* a tab	*) type AfterTab = ZZ32
type Grouped = RR64[1'000]
type BeforeEnd = ZZ32 end
