(* The api of ExportMethodWhereClause: methods, functions and fields, some with a where clause. *)
api ExportMethodWhereClause

trait Mw end

trait Picks
    abstract pick[\U\](x: U): U where { U extends Mw }
end

trait Takes
    grip[\U\](x: U): ZZ32
end

trait Kept
    abstract pick[\U\](x: U): U where { U extends Mw }
    grip[\U\](x: U): ZZ32 where { U extends Mw }
end

trait ByField[\E\]
    abstract getter span(): ZZ32 where { E extends Mw }
end

trait ByGetter[\E\]
    span: ZZ32
end

trait BySetter[\E\]
    settable span: ZZ32
end

loose[\U\](x: U): ZZ32 where { U extends Mw }
wider[\nat n\](): ZZ32 where { n > 1 }
equal[\U, nat n\](x: U): ZZ32 where { U extends Mw, n > 1 }

end
