(* FlatArraysS -- the static-hyperparameter probe's copy of C4's vocabulary,
   explorations/run-c4/src/FlatArrays.fsi, sized: every result is a Vector, a
   Matrix or an Array3 whose sizes the arguments fix, shared where two shapes
   must agree, as the library declares its own products.  A size that no
   argument carries comes as a witness N[\n\], the library's NatReflect
   device, made at a size that is the caller's static parameter; nothing here
   calls reflect.  The signatures are decision D's (explorations/reviews/
   decision-d-diff.md, section 4), with a Vector plus a scalar added and the
   loaders' sized zeros. *)
api FlatArraysS
import NatReflect.{...}

(* constructors: a size known only at run time, so the unsized Array, as the library's array[\E\](n) *)
vec(n: ZZ32, f: ZZ32 -> RR64): Array[\RR64,ZZ32\]
zeros(n: ZZ32): Array[\RR64,ZZ32\]
keys(n: ZZ32, f: ZZ32 -> ZZ32): Array[\ZZ32,ZZ32\]
(* a static size: a matrix of the witnessed shape, a vector of zeros like another, a key vector of the size written *)
mat[\nat r, nat c\](_: N[\r\], _: N[\c\], f: (ZZ32,ZZ32) -> RR64): Matrix[\RR64,r,c\]
zerosOf[\nat s\](x: Vector[\RR64,s\]): Vector[\RR64,s\]
keysN[\nat s\](f: ZZ32 -> ZZ32): Vector[\ZZ32,s\]

(* the elementwise algebra beyond the library's, one declaration per rank the model uses *)
opr ×[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\]): Vector[\RR64,s\]
opr ×[\nat r, nat c\](a: Matrix[\RR64,r,c\], b: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
opr /[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\]): Vector[\RR64,s\]
opr /[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]
opr /[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], x: RR64): Array3[\RR64,0,a,0,b,0,c\]
opr >[\nat r, nat c\](a: Matrix[\RR64,r,c\], x: RR64): Matrix[\RR64,r,c\]
opr SQRT[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
exp[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
log[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
(* the library's scalar extension returns the unsized Array and asks for per-shape declarations
   beside it (FortressLibrary.fsi, its comment); these are the three shapes the model uses *)
opr +[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]
opr -[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]
opr MAX[\nat r, nat c\](x: RR64, a: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
(* diag(v) m scales the rows of m: a read-only Matrix view whose own mul, which the library's product forwards to, is the row scaling *)
object Diag[\nat s\](d: Vector[\RR64,s\]) extends Matrix[\RR64,s,s\] end
diag[\nat s\](v: Vector[\RR64,s\]): Diag[\s\]

(* transposes, as views: of a matrix, and of every plane of a rank-3 array,
   as functions and as ^T *)
transpose[\nat r, nat c\](m: Matrix[\RR64,r,c\]): Matrix[\RR64,c,r\]
transpose[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,c,0,b\]
opr (m: Matrix[\RR64,r,c\])^T[\nat r, nat c\]: Matrix[\RR64,c,r\]
opr (t: Array3[\RR64,0,a,0,b,0,c\])^T[\nat a, nat b, nat c\]: Array3[\RR64,0,a,0,c,0,b\]

(* views, all zero-copy, readable and writable *)
viewAt[\nat r, nat c\](p: Array[\RR64,ZZ32\], off: ZZ32, _: N[\r\], _: N[\c\]): Matrix[\RR64,r,c\]
viewS[\nat r, nat c, nat off\](p: Array[\RR64,ZZ32\]): Matrix[\RR64,r,c\]
row[\nat r, nat c\](m: Matrix[\RR64,r,c\], i: ZZ32): Vector[\RR64,c\]
row3[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], p: ZZ32, i: ZZ32): Vector[\RR64,c\]
heads[\nat br, nat bc, nat a, nat b, nat c\](base: Matrix[\RR64,br,bc\], _: N[\a\], p: N[\b\], k: N[\c\]): Array3[\RR64,0,a,0,b,0,c\]
unheads[\nat a, nat b, nat c, nat r, nat cc\](t: Array3[\RR64,0,a,0,b,0,c\], _: N[\r\], w: N[\cc\]): Matrix[\RR64,r,cc\]
plane[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], p: ZZ32): Matrix[\RR64,b,c\]

(* the batched product and the plane-wise sum: the same plane count, the inner size shared *)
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
(* the matrices ravelled and catenated into one vector of the size written, s *)
flat[\nat s\](ms: Array[\RR64,(ZZ32,ZZ32)\]...): Vector[\RR64,s\]

end
