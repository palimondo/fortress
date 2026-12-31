(* The api that types the getters and setters of ExportAccessorTypes: by a field each, but for Explicit, by a getter and a setter. *)
api ExportAccessorTypes

object Read
    name: String
end

object Both
    settable name: String
end

trait Named
    settable name: String
end

object Explicit
    getter name(): String
    setter name(v: String): ()
end

end
