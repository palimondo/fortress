(* The api of ExportSettableFieldByMutableField: objects and traits whose fields a client reads, assigns or both. *)
api ExportSettableFieldByMutableField

object O
    settable x: ZZ32
    settable y: ZZ32
end

object Kept
    hidden settable x: ZZ32
    seen(): ZZ32
end

object Read
    settable x: ZZ32
end

object Stored
    settable x: ZZ32
    seen(): ZZ32
end

trait Held
    settable x: ZZ32
end

object Wrap(h: Held)
    inner: Held
end

trait Sink
    hidden settable x: ZZ32
end

(* two names by one field declaration in the one, and by two in the other *)
trait Apart
    first: ZZ32
    last: ZZ32
end
trait Joined
    (first, last): (ZZ32, ZZ32)
end

mk(): Held

end
