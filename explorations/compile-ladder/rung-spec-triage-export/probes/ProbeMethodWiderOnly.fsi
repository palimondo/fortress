(* An api whose trait T declares m at ZZ32 only. *)
api ProbeMethodWiderOnly

trait T
  m(x: ZZ32): ZZ32
end
object O extends T end

end
