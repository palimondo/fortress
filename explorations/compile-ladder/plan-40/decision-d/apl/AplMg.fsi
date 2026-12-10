(* AplMg -- the glue of the focused base: the typed host entries the glyph
   patterns of AplMgSyntax expand to that FlatArrays2, C4's sized vocabulary,
   does not already spell.  Each result has the size that its arguments'
   types fix: a size that the APL text reads as a name (Blk, Vs) is a witness
   N[\n\], the library's NatReflect device, and ≢ answers one.  See DESIGN.md
   and AplMgSyntax.fsi beside this file. *)
api AplMg
import NatReflect.{...}

(* the witness of a size, for a size name that APL text reads (Blk, Vs); the
   program does not import NatReflect, since APL text binds the name N (L13) *)
witness[\nat n\](): N[\n\]
(* ≢v on the batch key vector -- Dyalog L13: the witness of its length *)
tally[\nat s\](v: Vector[\ZZ32,s\]): N[\s\]
(* B×Blk on two witnesses -- L13: the witness of the product *)
opr juxtaposition[\nat a, nat b\](x: N[\a\], y: N[\b\]): N[\a b\]

(* ⍳n as a ZZ32 index vector of the witnessed length -- L7, L13, L20, L27 *)
iota[\nat n\](_: N[\n\]): Vector[\ZZ32,n\]

(* ,m over the corpus slice (ZZ32) and over the validity mask (RR64) -- L13 *)
ravel[\T extends { Number, MultiplicativeRing[\T\] }, nat r, nat c\](m: Matrix[\T,r,c\]): Vector[\T,r c\]

(* m[;ks] -- a column slice by a ZZ32 index vector -- L13 *)
cols[\nat r, nat c, nat k\](m: Matrix[\ZZ32,r,c\], ks: Vector[\ZZ32,k\]): Matrix[\ZZ32,r,k\]

(* the corpus matrix: its documents read at run time, its c columns static;
   m[ks;] on it is a matrix of one row per key -- L13 *)
object Rows[\nat c\](base: Array[\ZZ32,(ZZ32,ZZ32)\]) end
gather[\nat c, nat k\](m: Rows[\c\], ks: Vector[\ZZ32,k\]): Matrix[\ZZ32,k,c\]

(* v[ks] over the corpus lengths, whose count is read at run time -- L13 *)
gatherV[\nat k\](v: Array[\ZZ32,ZZ32\], ks: Vector[\ZZ32,k\]): Vector[\ZZ32,k\]

(* the outer comparisons of two ZZ32 vectors, as an RR64 0/1 matrix.
   outerGt is L13's validity mask; outerLt is L7's causal mask with the
   negation folded in; outerGe is the un-negated form *)
outerGt[\nat s, nat k\](l: Vector[\ZZ32,s\], r: Vector[\ZZ32,k\]): Matrix[\RR64,s,k\]
outerGe[\nat s, nat k\](l: Vector[\ZZ32,s\], r: Vector[\ZZ32,k\]): Matrix[\RR64,s,k\]
outerLt[\nat s, nat k\](l: Vector[\ZZ32,s\], r: Vector[\ZZ32,k\]): Matrix[\RR64,s,k\]

(* n⍴v -- the cyclic fill to the witnessed length, L13's position vector *)
cycle[\nat n, nat s\](_: N[\n\], v: Vector[\ZZ32,s\]): Vector[\ZZ32,n\]

(* a number added to a vector, the number on the left: 1+⍳n (L13) and Adam's
   Epsa+... (L29); the library has it with the number on the right only *)
opr +[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](y: T, x: Vector[\T,n\]): Vector[\T,n\]

(* s*t -- a real raised to an integer power, L7's mask constant and L29's two
   Adam corrections.  Written as a function because a TEMPLATE that writes the
   host caret SILENTLY DROPS its right operand (checks/model_run.out.1,
   diagnosed in NOTES-worker.md) *)
pow(b: RR64, e: ZZ32): RR64

end
