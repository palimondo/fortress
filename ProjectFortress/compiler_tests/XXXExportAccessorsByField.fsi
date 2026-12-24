(* The api of XXXExportAccessorsByField: an object with a getter and a setter, and one with a getter. *)
api XXXExportAccessorsByField

object O
    getter x(): ZZ32
    setter x(v: ZZ32): ()
end

object G
    getter x(): ZZ32
end

end
