(* FlatArrays2 -- the array vocabulary of the APL program (the focused base):
   C4's sized vocabulary (explorations/run-c4/src/FlatArrays.fsi, decision D)
   under its own name, with the two transposes as functions, which the
   grammar's transpose rules write.  The rest of this header is C4's.
   FlatArrays -- the array vocabulary of Run C4: what the library's sized
   Vector and Matrix algebra lacks, at sized types: the matrix of a function,
   the elementwise algebra, the transposes, views (a matrix over a slice of a
   flat vector, the per-head planes of an activation and back), a batched
   product, the row lift, and the key operations.  Every result has the size
   that its arguments, or the static arguments of its call, fix.  See
   explorations/run-c4/design.md. *)
api FlatArrays2
import NatReflect.{...}

(* the matrix of f, as the library's tabulatedVector is the vector of f *)
tabulatedMatrix[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c\](f: (ZZ32,ZZ32) -> T): Matrix[\T,r,c\]

(* the elementwise algebra beyond the library's, one declaration per rank that the model uses *)
opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat s\](a: Vector[\T,s\], b: Vector[\T,s\]): Vector[\T,s\]
opr ×[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c\](a: Matrix[\T,r,c\], b: Matrix[\T,r,c\]): Matrix[\T,r,c\]
opr /[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\]): Vector[\RR64,s\]
opr /[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]
opr /[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], x: RR64): Array3[\RR64,0,a,0,b,0,c\]
opr >[\nat r, nat c\](a: Matrix[\RR64,r,c\], x: RR64): Matrix[\RR64,r,c\]
opr SQRT[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
exp[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
log[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
(* diag(v) m scales the rows of m: a read-only Matrix view whose own mul, which the library's product forwards to, is the row scaling *)
object Diag[\nat s\](d: Vector[\RR64,s\]) extends Matrix[\RR64,s,s\] end
diag[\nat s\](v: Vector[\RR64,s\]): Diag[\s\]

(* transposes, as views: of a matrix, and of every plane of a rank-3 array *)
transpose[\nat r, nat c\](m: Matrix[\RR64,r,c\]): Matrix[\RR64,c,r\]
transpose[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,c,0,b\]
opr (m: Matrix[\RR64,r,c\])^T[\nat r, nat c\]: Matrix[\RR64,c,r\]
opr (t: Array3[\RR64,0,a,0,b,0,c\])^T[\nat a, nat b, nat c\]: Array3[\RR64,0,a,0,c,0,b\]

(* views, all zero-copy, readable and writable: the r x c matrix at the start
   of a flat vector, and next, the matrix after it; an activation's heads as
   planes, and the planes as an activation *)
object PView[\nat r, nat c\](base: Array[\RR64,ZZ32\], off: ZZ32) extends Matrix[\RR64,r,c\]
    next[\nat r', nat c'\](): PView[\r',c'\]
end
view[\nat r, nat c\](p: Array[\RR64,ZZ32\]): PView[\r,c\]
heads[\nat a, nat b, nat c\](m: Array[\RR64,(ZZ32,ZZ32)\]): Array3[\RR64,0,a,0,b,0,c\]
unheads[\nat r, nat c\](t: Array[\RR64,(ZZ32,ZZ32,ZZ32)\]): Matrix[\RR64,r,c\]

(* the batched product and the plane-wise sum *)
opr juxtaposition[\nat a, nat b, nat c, nat e\](x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a,0,c,0,e\]): Array3[\RR64,0,a,0,b,0,e\]
opr +[\nat a, nat b, nat c\](m: Matrix[\RR64,b,c\], t: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,b,0,c\]

(* the row lift, monadic and dyadic, over a matrix and over a rank-3 array: f keeps a row's length *)
rows[\nat r, nat c\](f: Vector[\RR64,c\] -> Vector[\RR64,c\], m: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
rows[\nat r, nat c\](f: (Vector[\RR64,c\], Vector[\RR64,c\]) -> Vector[\RR64,c\], x: Matrix[\RR64,r,c\], y: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
rows[\nat a, nat b, nat c\](f: Vector[\RR64,c\] -> Vector[\RR64,c\], t: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,b,0,c\]
rows[\nat a, nat b, nat c\](f: (Vector[\RR64,c\], Vector[\RR64,c\]) -> Vector[\RR64,c\], x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,b,0,c\]

(* keys *)
gather[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c, nat k\](m: Matrix[\T,r,c\], ks: Vector[\ZZ32,k\]): Matrix[\T,k,c\]
onehot[\nat k, nat w\](ks: Vector[\ZZ32,k\], _: N[\w\]): Matrix[\RR64,k,w\]
pick[\nat k, nat c\](m: Matrix[\RR64,k,c\], ks: Vector[\ZZ32,k\]): Vector[\RR64,k\]
flat[\nat s\](ms: Array[\RR64,(ZZ32,ZZ32)\]...): Vector[\RR64,s\]

end
