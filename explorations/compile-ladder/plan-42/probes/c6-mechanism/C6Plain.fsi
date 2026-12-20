(* A plain declaration of pick and of two, beside a caller's own generic ones. *)
api C6Plain
pick(x: ZZ32): String
two[\T extends Object\](x: T, y: T): String
opr CIRCLEDAST[\T extends Object\](a: T, b: T): String
end
