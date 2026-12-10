(* An api whose trait T declares the functional method f at ZZ32 and at Object; the component declares only the wider one. *)
api ProbeFunctionalMethodCoverBoth

trait T
  f(self, x: ZZ32): ZZ32
  f(self, x: Object): ZZ32
end
object O extends T end

end
