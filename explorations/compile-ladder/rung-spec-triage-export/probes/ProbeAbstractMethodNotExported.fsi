(* An api whose trait T declares n only; the component's T adds an abstract k that the api does not declare. *)
api ProbeAbstractMethodNotExported

trait T
  n(): ZZ32
end
object O extends T end

end
