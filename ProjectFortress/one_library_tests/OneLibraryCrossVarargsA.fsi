(* The declarations of f, g and e with a varargs parameter, beside OneLibraryCrossVarargsB's plain ones. *)
api OneLibraryCrossVarargsA
f(xs: Object...): String
g(xs: ZZ32...): String
e[\T extends Object\](xs: T...): String
end
