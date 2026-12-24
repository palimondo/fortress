(* The api of ExportFieldAccessorsDiffer: objects with a field each. *)
api ExportFieldAccessorsDiffer

object NoSetter
    settable x: ZZ32
end

object NoGetter
    settable x: ZZ32
end

object HiddenNoSetter
    hidden settable x: ZZ32
end

object MoreSetter
    x: ZZ32
end

object MoreGetter
    hidden settable x: ZZ32
end

object NotPublic
    x: ZZ32
end

object OtherType
    settable x: ZZ32
end

object Match
    settable x: ZZ32
end

end
