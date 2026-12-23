(* A generic gb bounded by Object, a generic gw that a where clause bounds by Object, and a plain gc. *)
api CrossDispGenBelow
gb[\X extends Object\](x: X): String
gw[\X\](x: X): String where { X extends Object }
gc(x: Any): String
end
