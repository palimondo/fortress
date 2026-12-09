(* ArrayAlgebra -- a candidate for the library (explorations/run-c5/fable):
   the vector and matrix operations that the specification names and the
   library lacks, and the few more that microGPT is written in. *)
api ArrayAlgebra

(** What the specification names (basic/operators/opr-overview.tex): the
    matrix of f, as %tabulatedVector% is the vector of f; the transpose
    %m^T%; and a vector or a matrix divided by a scalar. **)
tabulatedMatrix⟦T extends { Number, MultiplicativeRing⟦T⟧ }, nat r, nat c⟧(f: (ZZ32,ZZ32) → T): Matrix⟦T,r,c⟧
opr (m: Matrix⟦T,r,c⟧)^T⟦T extends { Number, MultiplicativeRing⟦T⟧ }, nat r, nat c⟧: Matrix⟦T,c,r⟧
opr /⟦nat n⟧(a: Vector⟦RR64,n⟧, x: RR64): Vector⟦RR64,n⟧
opr /⟦nat r, nat c⟧(a: Matrix⟦RR64,r,c⟧, x: RR64): Matrix⟦RR64,r,c⟧

(** Element by element: %each(f, a)% is f of every element; %a ⊙ b% the
    products and %a / b% the quotients of the elements of two arrays of one
    shape; a scalar function of an array is the array of its values. **)
each⟦nat n⟧(f: RR64 → RR64, a: Vector⟦RR64,n⟧): Vector⟦RR64,n⟧
each⟦nat r, nat c⟧(f: RR64 → RR64, a: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧
opr ⊙⟦T extends { Number, MultiplicativeRing⟦T⟧ }, nat n⟧(a: Vector⟦T,n⟧, b: Vector⟦T,n⟧): Vector⟦T,n⟧
opr ⊙⟦T extends { Number, MultiplicativeRing⟦T⟧ }, nat r, nat c⟧(a: Matrix⟦T,r,c⟧, b: Matrix⟦T,r,c⟧): Matrix⟦T,r,c⟧
opr /⟦nat n⟧(a: Vector⟦RR64,n⟧, b: Vector⟦RR64,n⟧): Vector⟦RR64,n⟧
opr +⟦nat n⟧(a: Vector⟦RR64,n⟧, x: RR64): Vector⟦RR64,n⟧
opr -⟦nat n⟧(a: Vector⟦RR64,n⟧, x: RR64): Vector⟦RR64,n⟧
opr MAX⟦nat r, nat c⟧(x: RR64, a: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧
opr √⟦nat n⟧(a: Vector⟦RR64,n⟧): Vector⟦RR64,n⟧
exp⟦nat n⟧(a: Vector⟦RR64,n⟧): Vector⟦RR64,n⟧
log⟦nat n⟧(a: Vector⟦RR64,n⟧): Vector⟦RR64,n⟧
signum(x: RR64): RR64
signum⟦nat r, nat c⟧(a: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧

(** Matrices that are read, not stored.  A %ReadOnly% matrix gives its
    elements by %get%, and its own product %mul% where it has a faster one. **)
trait ReadOnly⟦nat r, nat c⟧ extends Matrix⟦RR64,r,c⟧ end
(** %diag(v) m% scales the rows of m. **)
object Diag⟦nat n⟧(d: Vector⟦RR64,n⟧) extends ReadOnly⟦n,n⟧ end
diag⟦nat n⟧(v: Vector⟦RR64,n⟧): Diag⟦n⟧
(** Row i of a %Select% is row %k[i]% of the identity, so %s m% takes the rows
    of m at k, and %s^T m% adds each row of m into row %k[i]%; %select% is
    the selection at the keys f gives, and %pick(m, s)% the element of each
    row of m that s selects. **)
object Select⟦nat r, nat c⟧(k: Vector⟦ZZ32,r⟧) extends ReadOnly⟦r,c⟧ end
select⟦nat r, nat c⟧(f: ZZ32 → ZZ32): Select⟦r,c⟧
pick⟦nat r, nat c⟧(m: Matrix⟦RR64,r,c⟧, s: Select⟦r,c⟧): Vector⟦RR64,r⟧
(** The r by c matrix at %off% in a vector, row by row; %next% is the window
    that starts where this one stops. **)
object Window⟦nat r, nat c⟧(base: Array⟦RR64,ZZ32⟧, off: ZZ32) extends ReadOnly⟦r,c⟧
    next⟦nat r', nat c'⟧(): Window⟦r',c'⟧
end
window⟦nat r, nat c⟧(v: Array⟦RR64,ZZ32⟧): Window⟦r,c⟧

(** Block-diagonal matrices.  A %Blocks% is p blocks of r by c, those down
    the diagonal of a p r by p c matrix that is zero elsewhere; %m% holds the
    blocks one under another.  Its sum with another, its quotient by a number,
    its product with another, its transpose and its row lift go block by
    block.  %blocks(a)% takes the blocks of r by c of a matrix, row of blocks
    by row of blocks, and %whole% lays them side by side again, as one matrix
    of a by w. **)
object Blocks⟦nat p, nat r, nat c⟧(m: Matrix⟦RR64,p r,c⟧)
    opr +(self, b: Blocks⟦p,r,c⟧): Blocks⟦p,r,c⟧
    opr /(self, x: RR64): Blocks⟦p,r,c⟧
    opr juxtaposition⟦nat e⟧(self, b: Blocks⟦p,c,e⟧): Blocks⟦p,r,e⟧
    opr (self)^T: Blocks⟦p,c,r⟧
    whole⟦nat a, nat w⟧(): Matrix⟦RR64,a,w⟧
end
blocks⟦nat p, nat r, nat c⟧(a: Array⟦RR64,(ZZ32,ZZ32)⟧): Blocks⟦p,r,c⟧
rows⟦nat p, nat r, nat c⟧(f: Vector⟦RR64,c⟧ → Vector⟦RR64,c⟧, a: Blocks⟦p,r,c⟧): Blocks⟦p,r,c⟧
rows⟦nat p, nat r, nat c⟧(f: (Vector⟦RR64,c⟧, Vector⟦RR64,c⟧) → Vector⟦RR64,c⟧, a: Blocks⟦p,r,c⟧, b: Blocks⟦p,r,c⟧): Blocks⟦p,r,c⟧

(** The elements of the matrices, row by row and in order, as one vector of
    size s. **)
flat⟦nat s⟧(ms: Array⟦RR64,(ZZ32,ZZ32)⟧...): Vector⟦RR64,s⟧

(** The row lift: row i of a matrix, f of every row, and f of every pair of
    rows of two matrices. **)
row⟦nat r, nat c⟧(m: Matrix⟦RR64,r,c⟧, i: ZZ32): Vector⟦RR64,c⟧
rows⟦nat r, nat c⟧(f: Vector⟦RR64,c⟧ → Vector⟦RR64,c⟧, m: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧
rows⟦nat r, nat c⟧(f: (Vector⟦RR64,c⟧, Vector⟦RR64,c⟧) → Vector⟦RR64,c⟧, a: Matrix⟦RR64,r,c⟧, b: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧
end
