(* ArraysC5 -- the array vocabulary of C5's hybrid variant: what microGPT
   needs that the library lacks, each result at the size that its arguments fix. *)
api ArraysC5
import NatReflect.{...}

(* the matrix of f *)
mat[\nat r, nat c\](f: (ZZ32,ZZ32) -> RR64): Matrix[\RR64,r,c\]

(* the elementwise algebra beyond the library's, at the ranks the model uses *)
opr ×[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\]): Vector[\RR64,s\]
opr ×[\nat r, nat c\](a: Matrix[\RR64,r,c\], b: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
opr /[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\]): Vector[\RR64,s\]
opr /[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]
opr /[\nat a, nat b, nat c\](t: Array3[\RR64,0,a,0,b,0,c\], x: RR64): Array3[\RR64,0,a,0,b,0,c\]
opr +[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]
opr -[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]
opr >[\nat r, nat c\](a: Matrix[\RR64,r,c\], x: RR64): Matrix[\RR64,r,c\]
opr MAX[\nat r, nat c\](x: RR64, a: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
opr SQRT[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
exp[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
log[\nat s\](a: Vector[\RR64,s\]): Vector[\RR64,s\]
diag[\nat s\](v: Vector[\RR64,s\]): Matrix[\RR64,s,s\]

(* transposes: of a matrix, and of every plane of a rank-3 array *)
opr (m: Matrix[\RR64,r,c\])^T[\nat r, nat c\]: Matrix[\RR64,c,r\]
opr (t: Array3[\RR64,0,a,0,b,0,c\])^T[\nat a, nat b, nat c\]: Array3[\RR64,0,a,0,c,0,b\]

(* the views of one flat vector: the r x c matrix at its start, and the one after a view *)
trait Cut
    abstract getter base(): Array[\RR64,ZZ32\]
    abstract getter stop(): ZZ32
end
object PView[\nat r, nat c\](base: Array[\RR64,ZZ32\], off: ZZ32) extends { Matrix[\RR64,r,c\], Cut } end
view[\nat r, nat c\](p: Array[\RR64,ZZ32\]): PView[\r,c\]
after[\nat r, nat c\](w: Cut): PView[\r,c\]

(* the heads: a matrix's planes of a x b x c, and back *)
heads[\nat a, nat b, nat c\](m: Array[\RR64,(ZZ32,ZZ32)\]): Array3[\RR64,0,a,0,b,0,c\]
unheads[\nat r, nat w\](t: Array[\RR64,(ZZ32,ZZ32,ZZ32)\]): Matrix[\RR64,r,w\]

(* the batched product and the plane-wise sum *)
opr juxtaposition[\nat a, nat b, nat c, nat e\](x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a,0,c,0,e\]): Array3[\RR64,0,a,0,b,0,e\]
opr +[\nat a, nat b, nat c\](m: Matrix[\RR64,b,c\], t: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,b,0,c\]

(* the row lift, monadic and dyadic, over a matrix and over a rank-3 array *)
rows[\nat r, nat c\](f: Vector[\RR64,c\] -> Vector[\RR64,c\], m: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
rows[\nat r, nat c\](f: (Vector[\RR64,c\], Vector[\RR64,c\]) -> Vector[\RR64,c\], x: Matrix[\RR64,r,c\], y: Matrix[\RR64,r,c\]): Matrix[\RR64,r,c\]
rows[\nat a, nat b, nat c\](f: Vector[\RR64,c\] -> Vector[\RR64,c\], t: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,b,0,c\]
rows[\nat a, nat b, nat c\](f: (Vector[\RR64,c\], Vector[\RR64,c\]) -> Vector[\RR64,c\], x: Array3[\RR64,0,a,0,b,0,c\], y: Array3[\RR64,0,a,0,b,0,c\]): Array3[\RR64,0,a,0,b,0,c\]

(* keys *)
gather[\nat r, nat c, nat k\](m: Matrix[\RR64,r,c\], ks: Vector[\ZZ32,k\]): Matrix[\RR64,k,c\]
onehot[\nat k, nat w\](ks: Vector[\ZZ32,k\], _: N[\w\]): Matrix[\RR64,k,w\]
pick[\nat k, nat c\](m: Matrix[\RR64,k,c\], ks: Vector[\ZZ32,k\]): Vector[\RR64,k\]
flat[\nat s\](p: Vector[\RR64,s\], ms: Array[\RR64,(ZZ32,ZZ32)\]...): Vector[\RR64,s\]
end
