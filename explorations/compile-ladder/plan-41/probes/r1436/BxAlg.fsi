(* R-1436 across components, as C5 meets it: BxUseCap calls the generic object Bx's generic functional method of this api at e := r *)
api BxAlg
object Bx[\nat p, nat r\](v: ZZ32)
    opr juxtaposition[\nat e\](self, b: Bx[\r,e\]): Bx[\p,e\]
    glue[\nat e\](self, b: Bx[\r,e\]): Bx[\p,e\]
end
end
