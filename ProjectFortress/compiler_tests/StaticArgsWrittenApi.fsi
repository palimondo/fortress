(* Generic declarations beside plain ones, for a component that writes their static arguments. *)
api StaticArgsWrittenApi

trait Shape end
object Circle extends Shape end

(* The component declares both. *)
f[\T\](x: T): String
f(x: ZZ32): String

(* The component's generic declaration implements both. *)
c[\T\](x: T): String
c(x: ZZ32): String

(* The component also has a plain declaration, which this api does not show. *)
u[\T\](x: T): String

(* Two generic declarations that take one static argument. *)
w[\T extends Object\](x: T): String
w[\T extends Shape\](x: T): String

trait Holder[\E\]
  k[\S\](self, x: S): String
  k(self, x: ZZ32): String
  m[\S\](x: S): String
  m(x: ZZ32): String
end
object Hold[\E\] extends Holder[\E\] end

end
