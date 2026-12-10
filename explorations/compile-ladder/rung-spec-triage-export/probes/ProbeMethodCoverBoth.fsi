(* An api whose trait T declares m at ZZ32 and at Object; the component declares only the wider one. *)
api ProbeMethodCoverBoth

trait T
  m(x: ZZ32): ZZ32
  m(x: Object): ZZ32
end
object O extends T end

end
