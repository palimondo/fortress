(*******************************************************************************
    Copyright 2008,2010, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************)

api FortressLibrary

import Stream.{WriteStream}
import FlatString.{FlatString}
import String.{StringStats}

(************************************************************
* \subsection*{Simple Combinators}
*************************************************************)

(** Casting *)

cast[\T extends Any\](x:Any):T

instanceOf[\T extends Any\](x:Any):Boolean

(** Useful functions *)

ignore(_:Any):()

identity[\T extends Any\](x:T):T

(* Function composition *)
opr COMPOSE[\A,B,C\](f: B->C, g: A->B): A->C

fail[\T\](s:String):T

(************************************************************
* \subsection*{Control over locality and location}
************************************************************

At the moment, all Fortress objects are immediately shared by default. *)

shared[\T extends Any\](x:T): T

isShared(x:Any): Boolean

localize[\T extends Any\](x:T): T

(* copy is presently unimplemented.
copy[\T extends Any\](x:T): T
*)

trait Region extends Equality[\Region\]
    isLocalTo(r: Region): Boolean
end

object Global extends Region end

region(a:Any): Region

here(): Region

(************************************************************
* \subsection*{Equality and ordering}
************************************************************)

opr =(a:Any, b:Any):Boolean

opr =/=(a:Any, b:Any):Boolean

trait Equality[\T extends Equality[\T\]\]
    abstract opr =(self, other:T): Boolean
    opr =/=(self, other:T): Boolean
end

(** Total ordering *)
object LexicographicPartialReduction
        extends { MonoidReduction[\Comparison\],
                  ReductionWithZeroes[\Comparison, Comparison\] }
    empty(): Comparison
    join(a:Comparison, b:Comparison):Comparison
    isZero(_:Unordered): Boolean
    isZero(_:Comparison): Boolean
end

object LexicographicReduction
        extends { MonoidReduction[\TotalComparison\],
                  ReductionWithZeroes[\TotalComparison, TotalComparison\] }
    empty(): TotalComparison
    join(a:TotalComparison, b:TotalComparison):TotalComparison
    isLeftZero(_:EqualTo): Boolean
    isLeftZero(_:TotalComparison): Boolean
end

opr BIG LEXICO(): BigReduction[\TotalComparison, TotalComparison\]

opr BIG LEXICO(g: Generator[\TotalComparison\]): TotalComparison

trait Comparison
        extends { StandardPartialOrder[\Comparison\] }
        comprises { Unordered, TotalComparison }
    abstract getter asString(): String
    getter asExprString(): String
    opr =(self, other:Comparison): Boolean
    opr LEXICO(self, other:Comparison): Comparison
    opr LEXICO(self, other:()->Comparison): Comparison
    opr SQCAP(self, other:Comparison): Comparison
    opr SQCAP(self, other:()->Comparison): Comparison
    abstract opr CONVERSE(self): Comparison
end

(** Unordered is the outcome of %a CMP b% when %a% and %b% are partially
    ordered and no ordering relationship exists between them. **)
object Unordered extends Comparison
    opr =(self, other:Unordered): Boolean
    opr <(self, other:Comparison): Boolean
    opr CONVERSE(self): Comparison
end

(** %TotalComparison% is both a partial order (including %Unordered%)
    and a total order (%TotalComparison% alone).  Its method
    definitions avoid ambiguities between these orderings. *)
trait TotalComparison
        extends { Comparison, StandardMinMax[\TotalComparison\] }
        comprises { LessThan, EqualTo, GreaterThan }
    opr =(self, other:TotalComparison): Boolean
    opr =(self, other:Unordered): Boolean
    opr CMP(self, other:Unordered): Comparison
    opr >=(self, other:Unordered): Boolean
    opr >=(self, other:Comparison): Boolean
    opr >=(self, other:TotalComparison): Boolean
    opr <=(self, other:TotalComparison): Boolean
    opr MIN(self, other:TotalComparison): TotalComparison
    opr MAX(self, other:TotalComparison): TotalComparison
    opr MINMAX(self, other:TotalComparison): (TotalComparison,TotalComparison)
    opr LEXICO(self, other:TotalComparison): TotalComparison
    opr LEXICO(self, other:Unordered): Comparison
    opr LEXICO(self, other:()->TotalComparison): TotalComparison
    opr LEXICO(self, other:()->Comparison): Comparison
    abstract opr CONVERSE(self): TotalComparison
end

object LessThan extends TotalComparison
    opr =(self, other:LessThan): Boolean
    opr CMP(self, other:LessThan): TotalComparison
    opr CMP(self, other:TotalComparison): TotalComparison
    opr <(self, other:LessThan): Boolean
    opr <(self, other:TotalComparison): Boolean
    opr SQCAP(self, other:LessThan): LessThan
    opr SQCAP(self, other:EqualTo): LessThan
    opr CONVERSE(self): TotalComparison
end

object GreaterThan extends TotalComparison
    opr =(self, other:GreaterThan): Boolean
    opr CMP(self, other:GreaterThan): TotalComparison
    opr CMP(self, other:TotalComparison): TotalComparison
    opr <(self, other:TotalComparison): Boolean
    opr SQCAP(self, other:GreaterThan): GreaterThan
    opr SQCAP(self, other:EqualTo): GreaterThan
    opr CONVERSE(self): TotalComparison
end

object EqualTo extends TotalComparison
    opr =(self, other:EqualTo): Boolean
    opr CMP(self, other:TotalComparison): TotalComparison
    opr <(self, other:GreaterThan): Boolean
    opr <(self, other:TotalComparison): Boolean
    opr LEXICO(self, other:TotalComparison): TotalComparison
    opr LEXICO(self, other:Unordered): Comparison
    opr LEXICO(self, other:()->TotalComparison): TotalComparison
    opr LEXICO(self, other:()->Comparison): Comparison
    opr SQCAP(self, other: Comparison): Comparison
    opr CONVERSE(self): TotalComparison
end

(** StandardPartialOrder is partial ordering using %<%,%>%,%<=%,%>=%,%=%, and %CMP%.
    This is primarily for floating-point values.  Minimal complete
    definition: %CMP% or %{ <, = }%. **)
trait StandardPartialOrder[\T extends StandardPartialOrder[\T\]\]
        extends { Equality[\T\] }
    opr CMP(self, other:T): Comparison
    opr <(self, other:T): Boolean
    opr >(self, other:T): Boolean
    opr =(self, other:T): Boolean
    opr <=(self, other:T): Boolean
    opr >=(self, other:T): Boolean
end

(** %StandardMin% is the %MIN% operator; most types that implement %MIN%
    will implement a corresponding total order.  It's a separate type
    to account for the existence of floating point numbers, for which
    NaN counts as a bottom that is less than anything else but doesn't
    actually participate in the standard total ordering.  It is
    otherwise the case that %a MIN b = a% when %a <= b% and that
    %a MIN b = b MIN a%. **)
trait StandardMin[\T extends StandardMin[\T\]\]
        excludes { HasRank }
    abstract opr MIN(self, other:T): T
end

(** %StandardMax% is the %MAX% operator; most types that implement %MAX%
    will implement a corresponding total order.  It's a separate type
    to account for the existence of floating point numbers, for which
    NaN counts as a bottom that is less than anything else but doesn't
    actually participate in the standard total ordering.  It is
    otherwise the case that %a MAX b = a% when %a <= b% and that
    %a MAX b = b MAX a%. **)
trait StandardMax[\T extends StandardMax[\T\]\]
        excludes { HasRank }
    abstract opr MAX(self, other:T): T
end

(** %StandardMinMax% combines MIN and MAX operators, and provides a
    combined MINMAX operator.  This operator returns both its
    arguments; if equality is possible, self should be the leftmost
    result.  This effectively means that %(a MINMAX b)% stably sorts
    %a% and %b%.  In addition, %a MINMAX b = (a MIN b, a MAX b)% must
    always hold. **)

trait StandardMinMax[\T extends StandardMinMax[\T\]\]
        extends { StandardMin[\T\], StandardMax[\T\] }
    abstract opr MINMAX(self, other:T): (T,T)
    opr MIN(self, other:T): T
    opr MAX(self, other:T): T
end

(** StandardTotalOrder is the usual total order using %<%,%>%,%<=%,%>=%,%=%, and %CMP%.
    Most values that define a comparison should do so using this.
    Minimal complete definition: either %CMP% or %<% (it is advisable to
    define %=% in the latter case).  As noted above, %MIN%
    and %MAX% respect the total order and are defined in the obvious
    way. **)
trait StandardTotalOrder[\T extends StandardTotalOrder[\T\]\]
        extends { StandardPartialOrder[\T\], StandardMinMax[\T\] }
    opr MINMAX(self, other:T): (T,T)
    opr CMP(self, other:T): TotalComparison
end

(************************************************************
 * \subsection*{Assertions}
 *)
assert(flag:Boolean): ()

assert(flag: Boolean, failMsg: String): ()

(** This version of %assert% checks the equality of its first two arguments;
    if unequal it includes the remaining arguments in its error indication. *)
assert(x:Any, y:Any, failMsg: Any...): ()

deny(flag:Boolean): ()

deny(flag: Boolean, failMsg: String): ()

(** This version of %deny% checks the inequality of its first two arguments;
    if equal it includes the remaining arguments in its error indication. *)
deny(x:Any, y:Any, failMsg: Any...): ()

shouldRaise[\Ex extends Exception\] (expr: ()->()): ()

(************************************************************
* \subsection*{Numeric hierarchy}
************************************************************)

(** Place holder for exclusions of AdditiveGroup **)
trait AnyAdditiveGroup end

(** Additive group making use of %+%.  Must define %+% and
    either unary or binary %-%. **)
trait AdditiveGroup[\T extends AdditiveGroup[\T\]\] extends AnyAdditiveGroup
    getter zero(): T
    abstract opr +(self, other: T): T
    opr -(self, other: T): T
    opr -(self) : T
end

(** Place holder for exclusions of MultiplicativeRing **)
trait AnyMultiplicativeRing end

(** Multiplicative ring using TIMES and juxtaposition.
    Define opr TIMES; juxtaposition is defined in terms of TIMES. **)
trait MultiplicativeRing[\T extends MultiplicativeRing[\T\]\]
        extends { AdditiveGroup[\T\], AnyMultiplicativeRing }
    abstract getter one(): T
    abstract opr TIMES(self, other:T): T
    opr juxtaposition(self, other:T): T
    (** Exponentiation need only deal with natural exponents. **)
    abstract opr ^(self, other:AnyIntegral): T
end

trait Number extends { AnyAdditiveGroup, AnyMultiplicativeRing }
end

value object RR64 extends { Number, StandardPartialOrder[\RR64\], StandardMinMax[\RR64\],
                            AdditiveGroup[\RR64\], MultiplicativeRing[\RR64\] }
    coerce(x: ZZ32)
    coerce(x: ZZ8)
    coerce(x: ZZ16)
    coerce(x: NN8)
    coerce(x: NN16)
    coerce(x: RR32)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])
    getter zero(): RR64
    getter one(): RR64
    (** returns true if the value is an IEEE NaN **)
    getter isNaN(): Boolean
    (** returns true if the value is an IEEE infinity **)
    getter isInfinite(): Boolean
    (** returns true if the value is a valid number (not NaN) **)
    getter isNumber(): Boolean
    (** returns true if the value is finite **)
    getter isFinite(): Boolean
    (** %check% returns %Just(its argument)% if it is finite, otherwise %Nothing%. **)
    getter check(): Maybe[\RR64\]
    (** %check_star% returns %Just(its argument)% if it is non-NaN, otherwise %Nothing%. **)
    getter check_star(): Maybe[\RR64\]
    (** obtain the raw bits of the IEEE floating-point representation of this value. **)
    getter rawBits():ZZ64
    (** obtain the sign bit of the IEEE floating-point representation of this value. **)
    getter signBit():ZZ32
    (** next higher IEEE float **)
    getter nextUp():RR64
    (** next lower IEEE float **)
    getter nextDown():RR64
    (** The value as a float, the explicit conversion into %RR64%. **)
    getter asRR64(): RR64
    opr =(self, b:RR64):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:ZZ8):Boolean
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr =(self, b:RR32):Boolean
    opr <(self, b:RR64):Boolean
    opr <=(self, b:RR64):Boolean
    opr >(self, b:RR64):Boolean
    opr >=(self, b:RR64):Boolean
    opr CMP(self, b:RR64):Comparison
    (** In case of NaN, %MIN% and %MAX% return a NaN, otherwise it respects the
        total order. **)
    opr MIN(self, b:RR64):RR64
    opr MAX(self, b:RR64):RR64
    opr MINMAX(self, b:RR64):(RR64,RR64)

    opr -(self):RR64
    opr +(self,b:RR64):RR64
    opr -(self,b:RR64):RR64
    opr DOT(self,b:RR64):RR64
    opr TIMES(self,b:RR64):RR64
    opr juxtaposition
         (self,b:RR64):RR64
    opr /(self,b:RR64):RR64
    opr SQRT(self):RR64
    opr PLUS_UP(self,b:RR64):RR64
    opr MINUS_UP(self,b:RR64):RR64
    opr DOT_UP(self,b:RR64):RR64
    opr SLASH_UP(self,b:RR64):RR64
    opr SQRT_UP(self):RR64
    opr PLUS_DOWN(self,b:RR64):RR64
    opr MINUS_DOWN(self,b:RR64):RR64
    opr DOT_DOWN(self,b:RR64):RR64
    opr SLASH_DOWN(self,b:RR64):RR64
    opr SQRT_DOWN(self):RR64
    opr IEEE_PLUS_UP(self,b:RR64):RR64
    opr IEEE_MINUS_UP(self,b:RR64):RR64
    opr IEEE_DOT_UP(self,b:RR64):RR64
    opr IEEE_PLUS_DOWN(self,b:RR64):RR64
    opr IEEE_MINUS_DOWN(self,b:RR64):RR64
    opr IEEE_DOT_DOWN(self,b:RR64):RR64
    opr IEEE_SLASH_DOWN(self,b:RR64):RR64
    opr IEEE_SLASH_UP(self,b:RR64):RR64
    opr |self| : RR64
    opr ^(self, b:RR64):RR64
    opr ^(self, b:AnyIntegral):RR64
    sin(self):RR64
    cos(self):RR64
    tan(self):RR64
    asin(self):RR64
    acos(self):RR64
    atan(self):RR64
    atan2(self, x:RR64):RR64
    log(self):RR64
    exp(self):RR64
    floor(self):RR64
    opr |\self/| : ZZ64
    ceiling(self):RR64
    opr |/self\| : ZZ64
    truncate(self):ZZ64
    (** %MINNUM% and %MAXNUM% return a numeric result where possible (avoiding NaN).
        Note that %MINNUM% and %MAX% form a lattice with NaN at the top, and
        that %MAXNUM% and %MIN% form a lattice with NaN at the bottom.  **)
    opr MINNUM(self, b:RR64):RR64
    opr MAXNUM(self, b:RR64):RR64
    (** %MINNUMMAX% pairs %MINNUM% with %MAX%, a NaN last, and %MINMAXNUM% pairs
        %MIN% with %MAXNUM%, a NaN first: the ordered pair of each lattice. **)
    opr MINNUMMAX(self, b:RR64):(RR64,RR64)
    opr MINMAXNUM(self, b:RR64):(RR64,RR64)
    (** returns a value of type RR32 **)
    narrow(self): RR32
end

(** Returns the rational p/q such that a <= p/q <= b such that
    q is minimized, and for this minimal q, p is nearest 0.
*)
simplestRationalBetween(a:QQ, b:QQ): QQ

trait QQ extends { Number, StandardPartialOrder[\QQ\], StandardMinMax[\QQ\],
                   AdditiveGroup[\QQ\], MultiplicativeRing[\QQ\] }
        excludes { RR64, AnyIntegral }
        comprises { ... }
    coerce(x: ZZ32)
    coerce(x: ZZ64)
    coerce(x: NN32)
    coerce(x: NN64)
    coerce(x: ZZ)
    coerce(x: ZZ8)
    coerce(x: ZZ16)
    coerce(x: NN8)
    coerce(x: NN16)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])
    getter zero(): QQ
    getter one(): QQ
    abstract getter isNaN(): Boolean
    abstract getter isInfinite(): Boolean
    getter isNumber(): Boolean
    getter isFinite(): Boolean
    (** The value as a float, the explicit conversion into %RR64%. **)
    abstract getter asRR64(): RR64
    abstract numerator(self): ZZ
    abstract denominator(self): ZZ  (* Ideally would be NN *)
    opr |self| : QQ
    opr =(self, b:ZZ8):Boolean
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr =(self, other:QQ):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:NN32):Boolean
    opr =(self, b:NN64):Boolean
    opr =(self, b:ZZ):Boolean
    opr =/=(self, other:QQ):Boolean
    opr <(self, other:QQ):Boolean
    opr <=(self, other:QQ):Boolean
    opr >(self, other:QQ):Boolean
    opr >=(self, other:QQ):Boolean
    (** In case of 0/0, %MIN% and %MAX% return 0/0, otherwise it respects the total order. **)
    opr MIN(self, other:QQ):QQ
    opr MAX(self, other:QQ):QQ
    opr MINMAX(self, other:QQ):(QQ,QQ)
    opr -(self):QQ
    opr +(self,other:QQ):QQ
    opr -(self,other:QQ):QQ
    opr DOT(self,other:QQ):QQ
    opr TIMES(self,other:QQ):QQ
    opr juxtaposition (self,other:QQ):QQ
    opr /(self,other:QQ):QQ
    opr ^(self, other:AnyIntegral):QQ
    floor(self):ZZ
    opr |\self/| : ZZ
    ceiling(self):ZZ
    opr |/self\| : ZZ
    truncate(self): ZZ
    round(self): ZZ
    opr MINNUM(self, other:QQ):QQ
    opr MAXNUM(self, other:QQ):QQ
end

(** A numeral's own type (\secref{literals}), which exists only at compile
    time: no numeral value exists when a program runs.  Its four numbers are
    static parameters: the digit count %n%, the digits after the radix point
    %m%, the radix %r%, and the digits read as one integer in that radix %v%.
    A number type takes a numeral by a coercion generic over them, which reads
    them as exact integers.  A numeral type is written only as the parameter
    type of a coercion or an operator. **)
trait Numeral extends Number end
trait AnyNaturalNumeral extends Numeral excludes { AnyRadixPointNumeral } end
trait AnyRadixPointNumeral extends Numeral end

(** A numeral without a radix point. **)
trait NaturalNumeral[\nat n, nat r, nat v\] extends AnyNaturalNumeral end

(** A numeral with a radix point. **)
trait RadixPointNumeral[\nat n, nat m, nat r, nat v\] extends AnyRadixPointNumeral end

trait AnyIntegral extends { Number } comprises { ZZ, ZZ64, ZZ32, NN64, NN32, ZZ16, ZZ8, NN16, NN8 }
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
end
        (** not yet: ``%comprises Integral[\I\] where [\I\]%'' *)

trait Integral[\I extends Integral[\I\]\] extends { StandardTotalOrder[\I\], MultiplicativeRing[\I\], AnyIntegral }
    abstract getter zero(): I
    abstract getter one(): I
    abstract opr -(self):I
    abstract opr DOTMINUS(self):I
    abstract opr BOXMINUS(self):I
    abstract opr =(self,b:I):Boolean
    abstract opr +(self,b:I):I
    abstract opr DOTPLUS(self,b:I):I
    abstract opr BOXPLUS(self,b:I):I
    abstract opr -(self,b:I):I
    abstract opr DOTMINUS(self,b:I):I
    abstract opr BOXMINUS(self,b:I):I
    abstract opr DOT(self,b:I):I
    abstract opr TIMES(self,b:I):I
    abstract opr juxtaposition(self,b:I):I
    abstract opr DOTTIMES(self,b:I):I
    abstract opr BOXDOT(self,b:I):I
    abstract opr BOXTIMES(self,b:I):I
    abstract opr DIV(self,b:I):I
    abstract opr REM(self,b:I):I
    abstract opr MOD(self,b:I):I
    abstract opr GCD(self,b:I):I
    abstract opr LCM(self,b:I):I
    opr DIVIDES(self,b:I):Boolean
    opr DIVREM(self,b:I):(I,I)
    opr DIVMOD(self,b:I):(I,I)
    abstract opr CHOOSE(self,b:I):I
    abstract opr BITAND(self,b:I):I
    abstract opr BITOR(self,b:I):I
    abstract opr BITXOR(self,b:I):I
    abstract opr LSHIFT(self,b:AnyIntegral):I
    abstract opr RSHIFT(self,b:AnyIntegral):I
    abstract opr <<<(self,b:AnyIntegral):I
    abstract opr BITNOT(self):I
    abstract opr ^(self, b:AnyIntegral):I
    abstract opr /(self, other:I):QQ
    abstract numerator(self): ZZ
    denominator(self): ZZ
    floor(self): I
    ceiling(self): I
    truncate(self): I
    opr |\self/|: I
    opr |/self\|: I
    round(self): I
    opr MINNUM(self, other:I):I
    opr MAXNUM(self, other:I):I
    odd(self): Boolean
    even(self): Boolean
    (** %floorAverage% and %ceilingAverage% are the floor and the ceiling of the
        mean of their two arguments, computed without overflow. **)
    floorAverage(self, other:I): I
    ceilingAverage(self, other:I): I
end

value object NN64 extends { AnyIntegral, Integral[\NN64\] }
    coerce(x: NN32)
    coerce(x: NN8)
    coerce(x: NN16)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    getter bitsAsZZ64(): ZZ64
    (** The value as a float, the explicit conversion into %RR64%. **)
    getter asRR64(): RR64
    opr |self| : NN64
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr =(self, b:NN64):Boolean
    opr =(self, b:NN32):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:ZZ):Boolean
    opr <(self, b:NN64):Boolean
    opr >(self, b:NN64):Boolean
    opr >=(self, b:NN64):Boolean
    opr <=(self, b:NN64):Boolean
    opr CMP(self, b:NN64): TotalComparison
    opr MIN(self, other:NN64): NN64
    opr MAX(self, other:NN64): NN64
    opr MINMAX(self, other:NN64): (NN64, NN64)
    opr MINNUM(self, other:NN64): NN64
    opr MAXNUM(self, other:NN64): NN64
    floorAverage(self, other:NN64): NN64
    ceilingAverage(self, other:NN64): NN64
    opr -(self):NN64
    opr DOTMINUS(self):NN64
    opr BOXMINUS(self):NN64
    opr +(self,b:NN64):NN64
    opr DOTPLUS(self,b:NN64):NN64
    opr BOXPLUS(self,b:NN64):NN64
    opr -(self,b:NN64):NN64
    opr DOTMINUS(self,b:NN64):NN64
    opr BOXMINUS(self,b:NN64):NN64
    opr DOT(self,b:NN64):NN64
    opr TIMES(self,b:NN64):NN64
    opr juxtaposition(self,b:NN64):NN64
    opr DOTTIMES(self,b:NN64):NN64
    opr BOXDOT(self,b:NN64):NN64
    opr BOXTIMES(self,b:NN64):NN64
    opr DIV(self,b:NN64):NN64
    opr REM(self,b:NN64):NN64
    opr MOD(self,b:NN64):NN64
    opr GCD(self,b:NN64):NN64
    opr LCM(self,b:NN64):NN64
    opr CHOOSE(self,b:NN64):NN64
    opr BITAND(self,b:NN64):NN64
    opr BITOR(self,b:NN64):NN64
    opr BITXOR(self,b:NN64):NN64
    opr LSHIFT(self,b:ZZ64):NN64
    opr LSHIFT(self,b:AnyIntegral):NN64
    opr RSHIFT(self,b:ZZ64):NN64
    opr RSHIFT(self,b:AnyIntegral):NN64
    opr <<<(self,b:ZZ32):NN64
    opr <<<(self,b:AnyIntegral):NN64
    opr BITNOT(self):NN64
    opr ^(self, b:ZZ32):NN64
    opr ^(self, b:AnyIntegral):NN64
    opr /(self, other:NN64):QQ
    numerator(self): ZZ
    narrow(self):NN32
    signed(self):ZZ64
    widen(self):NN64
    unsigned(self):NN64
    big(self):ZZ
end

value object ZZ32 extends { AnyIntegral, Integral[\ZZ32\], Index }
    coerce(x: ZZ8)
    coerce(x: ZZ16)
    coerce(x: NN8)
    coerce(x: NN16)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter zero(): ZZ32
    getter one(): ZZ32
    getter minimum(): ZZ32
    getter maximum(): ZZ32
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    getter bitsAsNN32(): NN32
    (** The value as a float, the explicit conversion into %RR64%. **)
    getter asRR64(): RR64



    opr |self| : ZZ32
    opr =(self, b:ZZ8):Boolean
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:RR64):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:ZZ):Boolean
    opr =(self, b:ZZ64):Boolean
    opr <(self, b:ZZ32):Boolean
    opr >(self, b:ZZ32):Boolean
    opr >=(self, b:ZZ32):Boolean
    opr <=(self, b:ZZ32):Boolean
    opr CMP(self, b:ZZ32): TotalComparison
    opr MIN(self, other:ZZ32): ZZ32
    opr MAX(self, other:ZZ32): ZZ32
    opr MINMAX(self, other:ZZ32): (ZZ32, ZZ32)
    opr MINNUM(self, other:ZZ32): ZZ32
    opr MAXNUM(self, other:ZZ32): ZZ32
    floorAverage(self, other:ZZ32): ZZ32
    ceilingAverage(self, other:ZZ32): ZZ32

    opr -(self):ZZ32
    opr DOTMINUS(self):ZZ32
    opr BOXMINUS(self):ZZ32
    opr +(self,b:ZZ32):ZZ32
    opr DOTPLUS(self,b:ZZ32):ZZ32
    opr BOXPLUS(self,b:ZZ32):ZZ32
    opr -(self,b:ZZ32):ZZ32
    opr DOTMINUS(self,b:ZZ32):ZZ32
    opr BOXMINUS(self,b:ZZ32):ZZ32
    opr DOT(self,b:ZZ32):ZZ32
    opr TIMES(self,b:ZZ32):ZZ32
    opr juxtaposition(self,b:ZZ32):ZZ32
    opr DOTTIMES(self,b:ZZ32):ZZ32
    opr BOXDOT(self,b:ZZ32):ZZ32
    opr BOXTIMES(self,b:ZZ32):ZZ32
    opr DIV(self,b:ZZ32):ZZ32
    opr REM(self,b:ZZ32):ZZ32
    opr MOD(self,b:ZZ32):ZZ32
    opr GCD(self,b:ZZ32):ZZ32
    opr LCM(self,b:ZZ32):ZZ32
    opr CHOOSE(self,b:ZZ32):ZZ32
    opr BITAND(self,b:ZZ32):ZZ32
    opr BITOR(self,b:ZZ32):ZZ32
    opr BITXOR(self,b:ZZ32):ZZ32
    opr LSHIFT(self,b:ZZ32):ZZ32
    opr LSHIFT(self,b:AnyIntegral):ZZ32
    opr RSHIFT(self,b:ZZ32):ZZ32
    opr RSHIFT(self,b:AnyIntegral):ZZ32
    opr <<<(self,b:ZZ32):ZZ32
    opr <<<(self,b:AnyIntegral):ZZ32
    opr BITNOT(self):ZZ32
    opr ^(self, b:ZZ32):ZZ32
    opr ^(self, b:AnyIntegral):ZZ32
    opr /(self, other:ZZ32):QQ
    numerator(self): ZZ
    widen(self):ZZ64
    partitionL(self):ZZ32
    unsigned(self):NN32
    narrow(self):ZZ32
    big(self):ZZ
    signed(self):ZZ32
end

value object ZZ64 extends { AnyIntegral, Integral[\ZZ64\] }
    coerce(x: ZZ32)
    coerce(x: NN32)
    coerce(x: ZZ8)
    coerce(x: ZZ16)
    coerce(x: NN8)
    coerce(x: NN16)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter zero(): ZZ64
    getter one(): ZZ64
    getter minimum(): ZZ64
    getter maximum(): ZZ64
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    getter bitsAsNN64(): NN64
    (** The value as a float, the explicit conversion into %RR64%. **)
    getter asRR64(): RR64


    opr |self| : ZZ64

    opr =(self, b:ZZ8):Boolean
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:NN32):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:ZZ):Boolean
    opr <(self, b:ZZ64):Boolean
    opr >(self, b:ZZ64):Boolean
    opr >=(self, b:ZZ64):Boolean
    opr <=(self, b:ZZ64):Boolean
    opr CMP(self, b:ZZ64): TotalComparison
    opr MIN(self, other:ZZ64): ZZ64
    opr MAX(self, other:ZZ64): ZZ64
    opr MINMAX(self, other:ZZ64): (ZZ64, ZZ64)
    opr MINNUM(self, other:ZZ64): ZZ64
    opr MAXNUM(self, other:ZZ64): ZZ64
    floorAverage(self, other:ZZ64): ZZ64
    ceilingAverage(self, other:ZZ64): ZZ64

    opr -(self):ZZ64
    opr DOTMINUS(self):ZZ64
    opr BOXMINUS(self):ZZ64
    opr +(self,b:ZZ64):ZZ64
    opr DOTPLUS(self,b:ZZ64):ZZ64
    opr BOXPLUS(self,b:ZZ64):ZZ64
    opr -(self,b:ZZ64):ZZ64
    opr DOTMINUS(self,b:ZZ64):ZZ64
    opr BOXMINUS(self,b:ZZ64):ZZ64
    opr DOT(self,b:ZZ64):ZZ64
    opr TIMES(self,b:ZZ64):ZZ64
    opr juxtaposition(self,b:ZZ64):ZZ64
    opr DOTTIMES(self,b:ZZ64):ZZ64
    opr BOXDOT(self,b:ZZ64):ZZ64
    opr BOXTIMES(self,b:ZZ64):ZZ64
    opr DIV(self,b:ZZ64):ZZ64
    opr REM(self,b:ZZ64):ZZ64
    opr MOD(self,b:ZZ64):ZZ64
    opr GCD(self,b:ZZ64):ZZ64
    opr LCM(self,b:ZZ64):ZZ64
    opr CHOOSE(self,b:ZZ64):ZZ64
    opr BITAND(self,b:ZZ64):ZZ64
    opr BITOR(self,b:ZZ64):ZZ64
    opr BITXOR(self,b:ZZ64):ZZ64
    opr LSHIFT(self,b:ZZ64):ZZ64
    opr LSHIFT(self,b:AnyIntegral):ZZ64
    opr RSHIFT(self,b:ZZ64):ZZ64
    opr RSHIFT(self,b:AnyIntegral):ZZ64
    opr <<<(self,b:ZZ32):ZZ64
    opr <<<(self,b:AnyIntegral):ZZ64
    opr BITNOT(self):ZZ64
    opr ^(self, b:ZZ32):ZZ64
    opr ^(self, b:AnyIntegral):ZZ64
    opr /(self, other:ZZ64):QQ
    numerator(self): ZZ
    narrow(self):ZZ32
    widen(self):ZZ64
    unsigned(self):NN64
    big(self):ZZ
    signed(self):ZZ64
end

value object ZZ extends { AnyIntegral, Integral[\ZZ\] }
    coerce(x: ZZ32)
    coerce(x: ZZ64)
    coerce(x: NN32)
    coerce(x: NN64)
    coerce(x: ZZ8)
    coerce(x: ZZ16)
    coerce(x: NN8)
    coerce(x: NN16)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter zero(): ZZ
    getter one(): ZZ
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    (** The value as a float, the explicit conversion into %RR64%. **)
    getter asRR64(): RR64
    opr =(self, b:ZZ8):Boolean
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr =(self, b: ZZ):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:NN32):Boolean
    opr =(self, b:NN64):Boolean
    opr =(self, b:QQ):Boolean
    opr <(self, other:ZZ): Boolean
    opr <=(self, other:ZZ): Boolean
    opr >(self, other:ZZ): Boolean
    opr >=(self, other:ZZ): Boolean
    opr CMP(self, other:ZZ): TotalComparison
    opr MIN(self, other:ZZ): ZZ
    opr MAX(self, other:ZZ): ZZ
    opr MINMAX(self, other:ZZ): (ZZ, ZZ)
    opr MINNUM(self, other:ZZ): ZZ
    opr MAXNUM(self, other:ZZ): ZZ
    floorAverage(self, other:ZZ): ZZ
    ceilingAverage(self, other:ZZ): ZZ
    opr -(self): ZZ
    opr DOTMINUS(self): ZZ
    opr BOXMINUS(self): ZZ
    opr +(self, b: ZZ): ZZ
    opr DOTPLUS(self, b: ZZ): ZZ
    opr BOXPLUS(self, b: ZZ): ZZ
    opr -(self, b: ZZ): ZZ
    opr DOTMINUS(self, b: ZZ): ZZ
    opr BOXMINUS(self, b: ZZ): ZZ
    opr DOT(self, b: ZZ): ZZ
    opr juxtaposition(self, b: ZZ): ZZ
    opr TIMES(self, b: ZZ): ZZ
    opr DOTTIMES(self, b: ZZ): ZZ
    opr BOXDOT(self, b: ZZ): ZZ
    opr BOXTIMES(self, b: ZZ): ZZ
    opr /(self,other:ZZ):QQ
    opr DIV(self, b: ZZ): ZZ
    opr REM(self, b: ZZ): ZZ
    opr MOD(self, b: ZZ): ZZ
    opr GCD(self, b: ZZ): ZZ
    opr LCM(self, b: ZZ): ZZ
    opr CHOOSE(self, b: ZZ): ZZ
    opr BITAND(self, b: ZZ): ZZ
    opr BITOR(self, b: ZZ): ZZ
    opr BITXOR(self, b: ZZ): ZZ
    opr LSHIFT(self, b:ZZ32): ZZ
    opr LSHIFT(self, b:AnyIntegral): ZZ
    opr RSHIFT(self, b:ZZ32): ZZ
    opr RSHIFT(self, b:AnyIntegral): ZZ
    opr <<<(self, b:ZZ32): ZZ
    opr <<<(self, b:AnyIntegral): ZZ
    opr BITNOT(self): ZZ
    opr ^(self, b:ZZ32):ZZ
    opr ^(self, b:AnyIntegral):ZZ
    numerator(self): ZZ
    big(self): ZZ
    shift(self, k:ZZ32): ZZ
    shift(self, k:AnyIntegral): ZZ
end

(** The double-struck spelling of each number type, an alias of the type. **)
type ℤ32 = ZZ32
type ℤ64 = ZZ64
type ℤ = ZZ
type ℕ32 = NN32
type ℕ64 = NN64
type ℤ8 = ZZ8
type ℤ16 = ZZ16
type ℕ8 = NN8
type ℕ16 = NN16
type ℚ = QQ
type ℝ32 = RR32
type ℝ64 = RR64

(** The least and the greatest value of each fixed-width integer type. **)
ZZ8_MIN: ZZ8
ZZ8_MAX: ZZ8
ZZ16_MIN: ZZ16
ZZ16_MAX: ZZ16
ZZ32_MIN: ZZ32
ZZ32_MAX: ZZ32
ZZ64_MIN: ZZ64
ZZ64_MAX: ZZ64
NN8_MIN: NN8
NN8_MAX: NN8
NN16_MIN: NN16
NN16_MAX: NN16
NN32_MIN: NN32
NN32_MAX: NN32
NN64_MIN: NN64
NN64_MAX: NN64

(************************************************************
* \subsection*{Generator support}
************************************************************

**
 * The type %Contains[\T\]% "contains" objects of type %T%, in the sense
 * that we can check whether a %T% is a member of a %Contains[\T\]% using
 * %opr IN% and its ken, or using a %case% expression. *)
trait Contains[\T\]
    (** %opr IN% indicates whether %self% contains %elt% **)
    abstract opr IN(elt:T, self): Boolean
    (** The %MATCH% operator is used (as a temporary hack) by case when the
        match clause is a %Contains[\T\]%.  We must choose either %=%, %SEQV%, or
        %IN% as appropriate, depending on the type of the LHS. **)
    opr MATCH(x:Any, self): Boolean
end

(** %x NOTIN g% is simply %NOT (x IN g).% **)
opr NOTIN[\E\](x: E, this: Contains[\E\]): Boolean

(** %g NI x% is equivalent to %x IN g% **)
opr NI[\E\](this: Contains[\E\], x:E): Boolean

(** %g NOTNI x% is equivalent to %x NOTIN g% **)
opr NOTNI[\E\](this: Contains[\E\], x:E): Boolean

(**
 * We say an object which extends %Generator[\T\]% ``generates objects of
 * type %T%.''
 *
 * Generators are used to express iteration in Fortress.  Every generated
 * expression in Fortress (eg. for loop and comprehension) is desugared into
 * calls to methods of Generator, chiefly the %generate% method.
 *
 * Every generator has a notion of a ``natural order'' (which by default is
 * unspecified), which describes the ordering of reduction operations,
 * and also describes the order in which elements are produced by the
 * sequential version of the same generator (given by the
 * %seq(self)% method).  The default implementation of
 * %seq(self)% guarantees that these orders will match.
 *
 * Note in particular that the natural order of a Generator must be
 * consistent; that is, if %a SEQV b% then %a% and %b%
 * must yield %SEQV% elements in the same natural order.  However,
 * note that unless a type specifically documents otherwise, no
 * particular element ordering is guaranteed, nor is it necessary to
 * guarantee that %a=b% have the same natural order when equality is
 * defined.
 *
 * Note that more complex derived generators are specified further down
 * in the definition of Generator.  These have the same notions of
 * natural order and by default are defined in terms of the
 * %generate% method.
 *
 * Minimal complete definition of a %Generator% is the %generate%
 * method.  *)
trait Generator[\E\] extends { Contains[\E\] }
        excludes { Number }

    (** reverse returns a generator which generates the same objects
        in reverse order **)
    getter reverse(): Generator[\E\]

    (** %generate% is the core of %Generator%.  It generates elements of
        type %E% and passes them to the %body% function.  This generation
        can occur using any mixture of serial and parallel execution
        desired by the author of the generator; by default uses of a
        generator must assume every call to %body% occurs in
        parallel.

        The results of generation are combined using the reduction
        object %R%, which specifies a monoidal operation (associative
        and with an identity).  Body results must be combined together
        following the natural order of the generator.  The author of
        the generator is free to use the identity element anywhere
        desired in this computation, and to group reductions in any
        way desired; if no elements are generated, the identity must be
        returned. *)
    abstract generate[\R\](r: Reduction[\R\], body: E->R): R

    (** \textbf{Transforming generators into new generators} *)

    (** %map% applies a function %f% to each element generated and yields
        the result.  The resulting generator must have the same
        ordering and cross product properties as the generator from
        which it is derived. *)
    map[\G\](f: E->G): Generator[\G\]
    (** %seq% produces a sequential version of the same generator, in
        which elements are produced in the generator's natural order. *)
    seq(self): SequentialGenerator[\E\]

    (** Nesting of two generators; the innermost is data-dependent
        upon the outer one.  This is specifically designed to be
        overloaded so that the combined generators have properties
        appropriate to the pairing.  Because of the data dependency,
        the natural order of the nesting is the natural order of the
        inner generators, in the natural order the outer nesting
        produces them.  So, for example, if we write:
          %(0#3).nest[\ZZ32\](fn (n:ZZ32):Generator[\ZZ32\] => ((n 100)#4))
        then the natural order is 0,1,2,3,100,101,102,103,200,201,202,203.
     **)
    nest[\G\](f: E -> Generator[\G\]): Generator[\G\]

    (** Filtering data from a generator.  Only elements that satisfy
        the predicate p are retained.  Natural order and cross product
        properties are otherwise preserved. **)
    filter(f: E -> Condition[\()\]): Generator[\E\]

    (** Cross product of two generators.  This is specifically
        designed to be overloaded, such that pairs of independent
        generators can be combined to produce a generator which
        possibly interleaves the iteration spaces of the two
        generators.  For example, we might combine
        % (0#16).cross(0#32)
        such that it first splits the second range in half, then the
        first range in half, then the second, and so forth.

        Consider a grid for which the rows are labeled from top to
        bottom with the elements of %a% in natural order, and the
        columns are labeled from left to right with the elements of %g%
        in natural order.  Each point in the grid corresponds to a
        pair %(a,b)% that must be generated by
        %self.cross(g)%.  In the natural
        order of the cross product, an element must occur after those
        that lie above and to the left of it in the grid.  By default
        the natural order of the cross product is left-to-right, top
        to bottom.  Programmers must not rely on the default order,
        except that cross products involving one or more sequential
        generators are always performed in the default order.  Note
        that this means that the following have the same natural
        order:
          %seq(a).cross(b)
          %a.cross(seq(b))
          %seq(a).cross(seq(b))
        But %seq(a.cross(b))% may have a different natural order. *)
    cross[\G\](g: Generator[\G\]): Generator[\(E,G)\]

    (** \textbf{Derived generation operations} *)

    (** %mapReduce% is equivalent to %generate%, but takes an explicit %join%
        and %zero% which can have any type.  It still assumes %join% is
        associative and that %zero% is the identity of %join%. **)
    mapReduce[\R\](body: E->R, join:(R,R)->R, zero:R): R
    (** %reduce% works much like %generate% or %mapReduce%,
        but has no body expression. **)
    reduce(j:(E,E)->E, z:E):E
    reduce(r: Reduction[\E\]):E
    (** %loop% is a version of %generate% which discards the %()% results
        of the body computation.  It can be used to translate
        reduction-variable-free %for% loops. **)
    loop(f:E->()): ()
    (** %x IN self% holds if $x$ is generated by this generator.  By
        default this is implemented using the naive $O(n)$ algorithm. **)
    opr IN(x:E, self): Boolean
    (** %|self|% is the number of elements generated by this generator.
        By default this is implemented using the naive $O(n)$ algorithm,
        which runs the generator; a generator that knows its size
        overrides it. **)
    opr |self| : ZZ32
end

(** The following stubs exist as a temporary workaround to shortcomings
   in interpreter type inference, and are intended for use by
   reduction desugaring. *)
__generate[\E,R\](g:Generator[\E\], r: Reduction[\R\], b:E->R): R

__filter[\E\](g:Generator[\E\], p:E->Condition[\()\]): Generator[\E\]

__bigOperatorSugar[\I,O,R,L\](o:BigOperator[\I,O,R,L\],g:Generator[\I\]): O

__bigOperator[\I,O,R,L\](o:BigOperator[\I,O,R,L\],desugaredClauses:(Reduction[\L\],I->L)->L): O

(** Application of two nested BIG operators, possibly with fusion.  This covers only
    comprehensions of the form:
        %BIG OUTER [ xs <- expro ] (BIG INNER [x <- xs] expri)
    The desugarer extracts comprehensions of this form from more complex nests of
    comprehensions, using a combination of splitting:
        %BIG OP [ gs1, gs2 ] expr = BIG OP [ gs1 ] (BIG OP [ gs2 ] expr)
    and filter squeezing:
        %BIG OP [ xs <- g, p(xs) ] expr = BIG OP [ xs <- g.filter(p) ] expr
    There are some big caveats to this explanation in practice.  Most important is that
    we don't unlift and lift or do input/output conversion except where neccessary, so
    splitting skips these operations in between the inner and outer comprehension.
    **)

(*
__bigOperator2[\I0,O0,R0,L0,I1,O1 extends I0,R1,L1,E,F extends Generator[\E\]\]
              (outer:BigOperator[\I0,O0,R0,L0\],
               inner:BigOperator[\I1,O1,R1,L1\],
               gg: Generator[\F\],
               innerBody: E->I1):O0
*)

(*
__bigOperator2[\I0,O0,R0,L0,I1,O1 extends I0,R1,L1,E,F extends Generator[\E\]\]
              (outer:Comprehension[\I0,O0,R0,L0\],
               inner:Comprehension[\I1,O1,R1,L1\],
               gg: Generator[\F\],
               innerBody: E->I1):O0
*)

__bigOperator2[\I0,O0,R0,L0,I1,O1,R1,L1,E,F extends Generator[\E\]\]
              (outer:BigOperator[\I0,O0,R0,L0\],
               inner:BigOperator[\I1,O1,R1,L1\],
               gg: Generator[\F\],
               innerBody: E->I1):O0

(* Not currently used for desugaring, but will be used in future.
__nest[\E1,E2\](g:Generator[\E1\], f:E1->Generator[\E2\]):Generator[\E2\]

__map[\E,R\](g:Generator[\E\], f:E->R): Generator[\R\]
*)

(** Used in desugaring binding %if% **)
__cond[\E,R\](c:Condition[\E\], t:E->R, e:()->R): R
__cond[\E\](c:Condition[\E\], t:E->()): ()

(** Used in desugaring binding %while% **)
__whileCond[\E\](c:Condition[\E\], b:E->()): Boolean

trait SequentialGenerator[\E\] extends { Generator[\E\] }
        excludes { HasRank }
    seq(self): SequentialGenerator[\E\]
    map[\G\](f: E->G): SequentialGenerator[\G\]
    nest[\G\](f: E -> Generator[\G\]): Generator[\G\]
    cross[\F\](g:Generator[\F\]): Generator[\(E,F)\]
end

(** A Condition is a Generator that generates 0 or 1 element.
    Conditions can be used as nullary comprehension generators or
    as predicates in an if expression. **)
trait Condition[\E\] extends { ZeroIndexed[\E\], SequentialGenerator[\E\] }
    getter isEmpty(): Boolean
    getter nonEmpty(): Boolean
    getter holds(): Boolean
    getter size(): ZZ32
    getter get(): E throws NotFound
    getter bounds(): CompactFullRange[\ZZ32\]
    getter indices(): Generator[\ZZ32\]
    getter indexValuePairs(): Condition[\(ZZ32,E)\]
    getter reverse(): Condition[\E\]
    opr |self|: ZZ32
    opr [i:ZZ32]:E throws NotFound
    opr [r:Range[\ZZ32\]]: Condition[\E\]
    getDefault(e:E): E

    (** %cond% is the core of a %Condition%, in terms of which all other
        methods are written.  When %holds()%, %t% is invoked with the
        value of %get()%; otherwise %e% is called. **)
    abstract cond[\G\](t: E -> G, e: () -> G): G

    (** For a %Condition%, these methods run eagerly. **)
    generate[\G\](r:Reduction[\G\], body: E -> G): G
    map[\G\](f: E->G): Condition[\G\]
    ivmap[\G\](f: (ZZ32,E)->G): Condition[\G\]
    nest[\G\](f: E -> Generator[\G\]): Generator[\G\]
    cross[\G\](g: Generator[\G\]): Generator[\(E,G)\]
    mapReduce[\R\](body: E->R, _:(R,R)->R, zero:R): R
    reduce(_:(E,E)->E, z:E):E
    reduce(r: Reduction[\E\]):E
    loop(f:E->()): ()
    opr IN(x:E, self):Boolean
end

(** Conjunction and disjunction of condition functions **)
opr ANDCOND[\I\](p1:I->Condition[\()\], p2:I->Condition[\()\]): I->Condition[\()\]

(** Conjunction and disjunction of condition functions **)
opr ORCOND[\I\](p1:I->Condition[\()\], p2:I->Condition[\()\]): I->Condition[\()\]

sequential[\T\](g:Generator[\T\]):SequentialGenerator[\T\]


(************************************************************
* \subsection{The Maybe type}
* \seclabel{maybe-type}
************************************************************

** This trait makes excludes work without where clauses, and allows opr =
   to remain non-parametric. *)
value trait AnyMaybe extends { AnyUniqueItem } excludes Number
        (** not yet: ``%comprises Maybe[\T\] where [\T\]%'' *)
    abstract getter holds() : Boolean
    opr =(self, other:AnyMaybe): Boolean
end

just(t:Any):AnyMaybe

(** %Maybe% represents either %Nothing% or a single element of type
    %T% (%Just[\T\]%), which may be retrieved by calling %get%.  An
    object of type %Maybe[\T\]% can be used as a generator; it is either
    empty (%Nothing%) or generates the single element yielded by
    %get%, so there is no issue of canonical order or parallelism.

    Thus, %Just[\T\]% can be used as a single-element generator, and
    %Nothing% can be used as an empty generator. *)
value trait Maybe[\T\]
        extends { AnyMaybe, Condition[\T\], UniqueItem[\T\] }
        comprises { Nothing[\T\], Just[\T\] }
    abstract getter holds(): Boolean
    getter isNothing(): Boolean
    opr SQCAP(self, o: Maybe[\T\]): Maybe[\T\]
    opr |self| : ZZ32
    opr [i:ZZ32]:T throws NotFound
    map[\G\](f: T->G): Maybe[\G\]
    ivmap[\G\](f: (ZZ32,T)->G): Maybe[\G\]
end

value object Just[\T\](x:T) extends Maybe[\T\]
    getter size(): ZZ32
    getter holds(): Boolean
    getter get(): T
    opr |self| : ZZ32
    getDefault(_:T): T
    cond[\R\](t:T->R, _:()->R): R
    generate[\R\](_:Reduction[\R\],m:T->R): R
    opr[i:ZZ32]:T
    map[\G\](f: T->G): Just[\G\]
    cross[\G\](g: Generator[\G\]): Generator[\(T,G)\]
    mapReduce[\R\](m: T->R, _:(R,R)->R, _:R): R
    reduce(_:(T,T)->T, _:T):T
    reduce(_: Reduction[\T\]):T
    loop(f:T->()): ()
    opr =(self,o:Just[\T\]): Boolean
    opr SQCAP(self, o:Maybe[\T\]): Maybe[\T\]
    opr SQCAP(self, o:NotUnique[\T\]): Just[\T\]
    opr SQCAP(self, o:Just[\T\]): Maybe[\T\]
    opr SQCUP(self, o:Nothing[\T\]): Just[\T\]
    opr SQCUP(self, o:Just[\T\]): UniqueItem[\T\]
    unique(self): Maybe[\T\]
end

(** %Nothing% will become a non-parametric singleton when we get where
    clauses working. *)
value object Nothing[\T\] extends Maybe[\T\]
    getter size(): ZZ32
    getter holds(): Boolean
    getter get(): T
    opr |self| : ZZ32
    getDefault(t:T):T
    cond[\R\](t:T->R, _:()->R): R
    generate[\R\](r:Reduction[\R\],_:T->R): R
    opr[_:ZZ32]: T
    map[\G\](f: T->G): Nothing[\G\]
    cross[\G\](g: Generator[\G\]): Generator[\(T,G)\]

    mapReduce[\R\](_: T->R, _:(R,R)->R, z:R): R
    reduce(_:(T,T)->T, z:T):T
    reduce(r: Reduction[\T\]):T
    loop(f:T->()): ()
    opr =(self,_:Nothing[\T\]): Boolean
    opr SQCAP(self, o: Maybe[\T\]): Nothing[\T\]
    opr SQCAP(self, o: UniqueItem[\T\]): Nothing[\T\]
    opr SQCUP(self, o: UniqueItem[\T\]): UniqueItem[\T\]
end

value trait AnyUniqueItem extends Equality[\AnyUniqueItem\] excludes Number
    abstract getter holds() : Boolean
    opr =(self, other:AnyUniqueItem): Boolean
end

(** The type %UniqueItem[\T\]% extends %Maybe[\T\]% from a semilattice
    to a lattice by adjoining a top element %NotUnique[\T\]%.  An
    object of type %UniqueItem[\T\]% can be used as a generator; it is either
    empty (%Nothing% or %NotUnique%) or generates the single element yielded by
    %get%, so there is no issue of canonical order or parallelism. *)
value trait UniqueItem[\T\]
        extends { AnyUniqueItem, Condition[\T\] }
        comprises { NotUnique[\T\], Maybe[\T\] }
    abstract getter holds(): Boolean
    opr SQCAP(self, o: UniqueItem[\T\]): UniqueItem[\T\]
    opr SQCUP(self, o: UniqueItem[\T\]): UniqueItem[\T\]
    unique(self): Maybe[\T\]
end

value object NotUnique[\T\] extends UniqueItem[\T\]
    getter size():ZZ32
    getter holds():Boolean
    getter get():T
    getter asString():String
    opr |self| : ZZ32
    getDefault(t:T):T
    cond[\R\](_:T->R, e:()->R): R
    generate[\R\](r:Reduction[\R\],_:T->R): R
    opr[_:ZZ32]: T

    map[\G\](f: T->G): NotUnique[\G\]
    cross[\G\](g: Generator[\G\]): Generator[\(T,G)\]

    mapReduce[\R\](_: T->R, _:(R,R)->R, z:R): R
    reduce(_:(T,T)->T, z:T):T
    reduce(r: Reduction[\T\]):T
    loop(f:T->()): ()
    opr IN(x:T, self): Boolean
    opr =(self,_:NotUnique[\T\]): Boolean
    opr SQCAP(self, o:UniqueItem[\T\]): UniqueItem[\T\]
    opr SQCUP(self, o:UniqueItem[\T\]): NotUnique[\T\]
end

object UniqueItemMeetReduction[\T\]
        extends { CommutativeMonoidReduction[\UniqueItem[\T\]\],
                  ReductionWithZeroes[\UniqueItem[\T\],UniqueItem[\T\]\] }
    getter asString(): String
    empty(): UniqueItem[\T\]
    join(a: UniqueItem[\T\], b: UniqueItem[\T\]): UniqueItem[\T\]
    isZero(a: UniqueItem[\T\]): Boolean
end

opr BIG SQCAP[\T\](): BigReduction[\UniqueItem[\T\],UniqueItem[\T\]\]

opr BIG SQCAP[\T\](g: Generator[\UniqueItem[\T\]\]): UniqueItem[\T\]

object UniqueItemJoinReduction[\T\]
        extends { CommutativeMonoidReduction[\UniqueItem[\T\]\],
                  ReductionWithZeroes[\UniqueItem[\T\],UniqueItem[\T\]\] }
    getter asString(): String
    empty(): UniqueItem[\T\]
    join(a: UniqueItem[\T\], b: UniqueItem[\T\]): UniqueItem[\T\]
    isZero(a: UniqueItem[\T\]): Boolean
end

opr BIG SQCUP[\T\](): BigReduction[\UniqueItem[\T\],UniqueItem[\T\]\]

opr BIG SQCUP[\T\](g: Generator[\UniqueItem[\T\]\]): UniqueItem[\T\]

(************************************************************
* \subsection*{Exception hierarchy}
************************************************************)

trait Exception comprises { UncheckedException, CheckedException }
end

(* Exceptions which are not checked *)

trait UncheckedException extends Exception excludes CheckedException
end

object FailCalled(s:String) extends UncheckedException
end

object DivisionByZero extends UncheckedException
end

object UnpastingError extends UncheckedException
end

object CallerViolation extends UncheckedException
end

object CalleeViolation extends UncheckedException
end

object LabelException extends UncheckedException
end

object TestFailure extends UncheckedException
end

object ContractHierarchyViolation extends UncheckedException
end

object NoEqualityOnFunctions extends UncheckedException
end

object InvalidRange extends UncheckedException
end

object ForbiddenException(chain : Exception) extends UncheckedException
end

(* Should this be called ``IndexNotFound'' instead? *)
object NotFound extends UncheckedException
end

object IndexOutOfBounds[\I\](range:Range[\I\],index:I) extends UncheckedException
end

object EmptyReduction extends UncheckedException
end

object NegativeLength extends UncheckedException
end

object IntegerOverflow extends UncheckedException
end

object RationalComparisonError extends UncheckedException
end

object FloatingComparisonError extends UncheckedException
end

object MatchFailure extends UncheckedException
end

object CastError extends UncheckedException
end

(* Checked Exceptions *)

trait CheckedException extends Exception excludes UncheckedException
end

object IOFailure extends CheckedException
end

object FileNotFoundException extends CheckedException
end

(** A %JavaBufferedWriter% writes through a buffered Java writer, in UTF-8: of a file, of the standard
    output or of the standard error.  %makeJavaBufferedWriter% opens the file that it names, and raises
    %FileNotFoundException% where it cannot.  An I/O error raises %IOFailure%. **)
trait JavaBufferedWriter excludes { String, Number, Boolean, Char, JavaBufferedReader }
    write(s: FlatString): ()
    write(s: String): ()
    write(c: Char): ()
    flush(): ()
    close(): ()
end

(** A %JavaBufferedReader% reads through a buffered Java reader, in UTF-8: of a file or of the standard
    input.  %makeJavaBufferedReader% opens the file that it names, and raises %FileNotFoundException%
    where it cannot.  %read% answers %char(0)% at the end and sets %eof%; %readLine% and %readk% answer
    %""% there.  After %consume%, %whenUnconsumed% and %consume% raise %IOFailure%, as an I/O error
    does. **)
trait JavaBufferedReader excludes { String, Number, Boolean, Char, JavaBufferedWriter }
    read(): Char
    readLine(): String
    readk(k: ZZ32): String
    eof(): Boolean
    ready(): Boolean
    close(): ()
    whenUnconsumed(): ()
    consume(): ()
end

makeJavaBufferedWriter(name: FlatString): JavaBufferedWriter
makeJavaBufferedStdOut(): JavaBufferedWriter
makeJavaBufferedStdErr(): JavaBufferedWriter
makeJavaBufferedReader(name: FlatString): JavaBufferedReader
makeJavaBufferedStdIn(): JavaBufferedReader

(* SetsNotDisjoint? *)
object DisjointUnionError extends CheckedException
end

object APIMissing extends CheckedException
end

object APINameCollision extends CheckedException
end

object ExportedAPIMissing extends CheckedException
end

object HiddenAPIMissing extends CheckedException
end

object TryAtomicFailure extends CheckedException
end

(* Should take a spawned thread as an argument *)
object AtomicSpawnSynchronization extends {UncheckedException}
end

(************************************************************
* \subsection*{Array support}
************************************************************)

trait HasRank extends Equality[\HasRank\] excludes { Number, AnyMaybe }
  (** not yet: ``% comprises Array[\T,E,I\] where [\T,E,I\]{ T extends Array[\T,E,I\] }%'' *)
  abstract rank():ZZ32
  opr =(self, other:HasRank): Boolean
end

(* Declared Rank-n-ness *)
trait Rank[\ nat n \] extends HasRank
  rank():ZZ32
end

(** Potemkin exclusion traits.  Really we just want to say that
    ``%Rank[\n\] excludes Rank[\m\] where { m =/= n }%'', but we cannot yet. *)

trait Rank1 extends { Rank[\1\]} excludes { Rank2, Rank3, Number, String }
end

trait Rank2 extends { Rank[\2\]} excludes { Rank3, Number, String }
end

trait Rank3 extends { Rank[\3\]} excludes { Number, String }
end

(** The trait %Indexed_i[\n\]%
   indicates that something has an $i^{th}$ dimension of size $n$.  In
   general, anything which extends %Indexed_i% must also
   extend %Indexed_j% for $j < i$. *)

trait Indexed1[\ nat n \] extends HasRank end

trait Indexed2[\ nat n \] extends HasRank end

trait Indexed3[\ nat n \] extends HasRank end

(** %Index% is the type of what a subscript takes, apart from the ranges,
    which exclude it: %ZZ32%, and every tuple type whose element types are
    all %Index% types.  It extends %Any%, not %Object%, so a tuple of
    indices is an %Index% and no %Object%. **)
trait Index extends Any end

(** The indexed trait indicates that an object of type %T% can be
indexed using type %I% to obtain elements with type %E%.

An object %i% that is an instance of %Indexed% defines three basic things:

  The indexing operator %opr []%, which must be defined for every instance of
    the type.

  A suite of generators: %i.indices% generates the index space of the
    array.  %i% itself generates the values contained at those indices.
    %i.indexValuePairs% yields pairs of %(index,val)%.  All of these
    share the same natural order.  It is necessary to define one of
    %indices()% and %indexValuePairs()%, in addition to %generate()% (but
    the latter requirement can be dispensed by instead extending
    %DelegatedIndexed%).

  A set of utility functions, %assign%, %fill%, and %copy%.  Only %fill% and
    %copy% need to be defined.
**)
trait Indexed[\E, I extends Index\] extends Generator[\E\]
    (** %isEmpty()% indicates whether there are any valid indices.  It is
        defined as %|self| = 0%. *)
    getter isEmpty(): Boolean
    getter nonEmpty(): Boolean
    (** %size()% is deprecated; use %|self|% instead. *)
    abstract getter size(): ZZ32
    (** %bounds()% yields a range of indices that are valid for the
        indexed generator. *)
    abstract getter bounds(): CompactFullRange[\I\]
    (** %indexValuePairs()% generates the elements of the indexed object
        (exactly those elements that are generated by the object itself),
        but each element is paired with its index.  When we obtain
        %(i,v)% from %indexValuePairs()% we know that:
        \begin{itemize}
           \item %self[i] = v%
           \item the %i% are distinct and %i IN bounds()%
           \item stripping away the %i% yields exactly the results of %v <- self%
        \end{itemize}
        This generator attempts to follow the structure of the
        underlying object as closely as possible.  *)
    getter indexValuePairs(): Indexed[\(I,E),I\]
    (** reverse gives us an indexed object which is back-to-front:
        the reversed object from the lower bound to the upper bound is the
        original object from upper to lower *)
    getter reverse():Indexed[\E,I\]
    (** %indices()% yields the indices corresponding to the elements of
        the indexed object---it corresponds to the index component of
        %indexValuePairs()%.  This may in general be a subset of all the
        valid indices represented by %bounds()%.  This generator
        attempts to follow the structure of the underlying object as
        closely as possible. *)
    getter indices(): Generator[\I\]
    (** %|self|% indicates the number of distinct valid indices that may
        be passed to indexing operations. *)
    abstract opr |self| : ZZ32
    (** Indexing.  %i IN bounds()% must hold. *)
    abstract opr[i:I] : E

    (** Indexing by ranges.  The results are 0-based when the
        underlying index type has a notion of 0.  This ensures
        consistency of behavior between types such as vectors that
        ``only'' support 0-indexing and types such as arrays that permit
        other choices of lower bounds.  The easiest way to write the
        index by ranges operation for an instance of %Indexed% is to
        take advantage of indexing on the ranges themselves by writing
        %self.bounds.narrowToRange(r)% in order to narrow and bounds check the range %r%
        and obtain a closed range of indices on the underlying
        data. **)
    abstract opr[r:Range[\I\]] : Indexed[\E,I\]
    opr[_:TrivialOpenRange] : Indexed[\E,I\]

    (** Roughly speaking, %ivmap(f)% is equivalent to
        %indexValuePairs.map(f)%.  However %ivmap% is not
        merely a convenient shortcut.  It is actually intended to
        create a copy of the underlying indexed structure when that is
        appropriate.

        The usual %map% function in %Generator% should do the same (and
        does for the instances in this library).  Copying can be bad
        for space, but is complexity-preserving if the mapped
        generator is used more than once. **)
    ivmap[\R\](f:(I,E)->R): Indexed[\R, I\]
    map[\R\](f:E->R): Indexed[\R, I\]


    (** indexOf(e) returns an index at which e can be found,
        or Nothing if no such index exists. **)
    indexOf(e:E): Maybe[\I\]
end

trait ZeroIndexed[\E\] extends Indexed[\E,ZZ32\]
    getter bounds(): CompactFullRange[\ZZ32\]
    abstract opr[r:Range[\ZZ32\]] : ZeroIndexed[\E\]
    zip[\F\](g:ZeroIndexed[\F\]):ZeroIndexed[\(E,F)\]
end

object DefaultZip[\E,F\](e:ZeroIndexed[\E\],f:ZeroIndexed[\F\])
        extends { ZeroIndexed[\(E,F)\], DelegatedIndexed[\(E,F),ZZ32\] }
    getter size(): ZZ32
    getter indices(): Generator[\ZZ32\]
    opr |self| : ZZ32
    opr[i:ZZ32]:(E,F)
    opr[r:Range[\ZZ32\]] : ZeroIndexed[\(E,F)\]
end

trait LexicographicOrder[\T extends LexicographicOrder[\T,E\],E extends StandardTotalOrder[\E\]\]
        extends { StandardTotalOrder[\T\], ZeroIndexed[\E\] }
    opr CMP(self, other:T): TotalComparison
    (** We give a specialized version of %=% because it can fail faster
        than %CMP% by checking sizes early. **)
    opr =(self,other:T): Boolean
end

toArray[\E\](g:Indexed[\E,ZZ32\]): Array[\E,ZZ32\]

(** %DelegatedIndexed% is an indexed generator that has recourse to
    another indexed generator internally.  By default, this in turn
    is defined in terms of %indexValuePairs()%.  Thus, it is only
    necessary to define either %indexValuePairs()% or %indices()%.

    This class is designed for convenience; it should not be used as a
    type in running code, but only as a supertype in lieu of %Indexed%.
**)
trait DelegatedIndexed[\E,I extends Index\] extends Indexed[\E,I\]
    getter generator(): Generator[\E\]
    getter size(): ZZ32
    opr |self| : ZZ32
    generate[\R\](r: Reduction[\R\], body: E->R): R
    seq(self): SequentialGenerator[\E\]
    cross[\G\](g: Generator[\G\]): Generator[\(E,G)\]
    mapReduce[\R\](body: E->R, join:(R,R)->R, zero:R): R
    reduce(j:(E,E)->E, z:E):E
    reduce(r: Reduction[\E\]):E
    loop(f:E->()): ()
end

(** The %MutableIndexed% trait is an indexed trait whose elements can be
    mutated using indexed assignment.  Right now, we are using this type
    in a somewhat dangerous way, since, for example,
    %Array1[\E,b0,s0\]% extends both
    %Indexed[\Array1[\E,b0,s0\],E,ZZ32\]%
    and
    %Indexed[\Array[\E,ZZ32\],E,ZZ32\]%.
    We will need to find a solution to this at some point.  **)
trait MutableIndexed[\E, I extends Index\]
        extends { Indexed[\E,I\] }
    abstract opr[i:I]:=(v:E) : ()

    (** For %Ranged% assignment, the extents of %r% and %v.bounds()% must
        match, but the lower bounds need not. **)
    abstract opr[r:Range[\I\]]:=(v:Indexed[\E,I\]) : ()
    opr[_:TrivialOpenRange]:=(v:Indexed[\E,I\]) : ()
end

(** Array whose bounds are implicit rather than static, and which may
    be either mutable or immutable. *)
trait ReadableArray[\E,I extends Index\]
        extends { HasRank, Indexed[\E,I\], DelegatedIndexed[\E,I\] }
    (** CONCRETE GETTERS
        Default implementations of getters based on abstract methods
        below. **)
    getter indices(): Generator[\I\]
    getter indexValuePairs(): Indexed[\(I,E),I\]
    getter generator(): Indexed[\E,I\]

    (** CONCRETE METHODS
        Default implementations of most array stuff based on the above.
        The things we can't provide are anything involving replica. **)

    opr[i:I]:E

    (** Initialize element at index i with value v.  This should occur
        once, before any other access or assignment occurs to element
        i.  An error will be signaled if an uninitialized element is
        read or an initialized element is re-initialized. **)
    init(i:I, v:E): ()

    generate[\R\](r: Reduction[\R\], body: E->R): R
    seq(self): SequentialGenerator[\E\]

    (** 0-based non-bounds-checked indexing. **)
    abstract get(i:I): E
    abstract init0(i:I, e:E): ()
    abstract zeroIndices(): CompactFullRange[\I\]
    (** Convert from %base%-based indexing to 0-based indexing,
        performing bounds checking. **)
    abstract offset(i:I): I
    (** Convert from 0-based indexing to %base%-based indexing. **)
    abstract toIndex(i:I): I
    (** Indexed functionality with more specific type information. **)
    abstract opr[r:Range[\I\]] : ReadableArray[\E,I\]
    abstract opr[_:TrivialOpenRange] : ReadableArray[\E,I\]
    abstract ivmap[\R\](f:(I,E)->R): ReadableArray[\R, I\]
    abstract map[\R\](f:E->R): ReadableArray[\R, I\]

    (** Shift the origin of an array.  This should yield a new view of
        the same array; that is, initialization and/or update to either will
        be reflected in the other. **)
    abstract shift(newOrigin:I):ReadableArray[\E,I\]

    (** Bulk initialization of an array using a given function or
        value.  These are defined with more specific self types in
        StandardMutableArrayType and ImmutableArray1. **)
    abstract tabulate(f:I->E):ReadableArray[\E,I\]
    abstract fill(v:E):ReadableArray[\E,I\]

    abstract copy():ReadableArray[\E,I\]

    (** Create a fresh array structurally identical to the present
        one, but holding elements of type %U%. **)
    abstract replica[\U\]():ReadableArray[\U,I\]

    opr =(self, other:HasRank): Boolean
end

trait ImmutableArray[\E,I extends Index\] extends { ReadableArray[\E,I\] }
        excludes { Array[\E,I\] }
    abstract opr[r:Range[\I\]] : ImmutableArray[\E,I\]
    abstract opr[_:TrivialOpenRange] : ImmutableArray[\E,I\]
    abstract ivmap[\R\](f:(I,E)->R): ImmutableArray[\R, I\]
    abstract map[\R\](f:E->R): ImmutableArray[\R, I\]
    abstract shift(newOrigin:I):ImmutableArray[\E,I\]
    abstract tabulate(f:I->E):ImmutableArray[\E,I\]
    abstract fill(v:E):ImmutableArray[\E,I\]
    abstract copy():ImmutableArray[\E,I\]
    abstract replica[\U\]():ImmutableArray[\U,I\]

    (** Thaw array (return mutable copy). **)
    abstract thaw():Array[\E,I\]
end

trait Array[\E,I extends Index\] extends { ReadableArray[\E,I\], MutableIndexed[\E,I\] }
    abstract put(i:I, e:E): ()
    opr[i:I]:=(v:E):()

    opr[r:Range[\I\]]:=(a:Indexed[\E,I\]):()

    abstract opr[r:Range[\I\]] : Array[\E,I\]
    abstract opr[_:TrivialOpenRange] : Array[\E,I\]
    abstract ivmap[\R\](f:(I,E)->R): Array[\R, I\]
    abstract map[\R\](f:E->R): Array[\R, I\]
    abstract shift(newOrigin:I):Array[\E,I\]
    abstract tabulate(f:I->E):Array[\E,I\]
    abstract fill(v:E):Array[\E,I\]
    abstract assign(f:I->E):Array[\E,I\]
    abstract copy():Array[\E,I\]
    abstract replica[\U\]():Array[\U,I\]

    (** Freeze array (return mutable copy). **)
    abstract freeze(): ImmutableArray[\E,I\]
end

(** Factory for arrays that returns an empty 0-indexed array of a given
    run-time-determined size. **)
array[\E\](x:ZZ32):Array[\E,ZZ32\]
array[\E\](x:ZZ32,y:ZZ32):Array[\E,(ZZ32,ZZ32)\]
array[\E\](x:ZZ32,y:ZZ32,z:ZZ32):Array[\E,(ZZ32,ZZ32,ZZ32)\]

(** Factory for immutable arrays that returns an empty 0-indexed array
    of a given run-time-determined size. **)
immutableArray[\E\](x:ZZ32):ImmutableArray[\E,ZZ32\]
(*
immutableArray[\E\](x:ZZ32,y:ZZ32):ImmutableArray[\E,(ZZ32,ZZ32)\]
immutableArray[\E\](x:ZZ32,y:ZZ32,z:ZZ32):ImmutableArray[\E,(ZZ32,ZZ32,ZZ32)\]
*)

primitiveArray[\E\](x:ZZ32):Array[\E,ZZ32\]

primitiveImmutableArray[\E\](x:ZZ32):ImmutableArray[\E,ZZ32\]

(** A %JavaArrayStore% holds the elements of one of %NativeArray%'s arrays, each at %Any%, in a
    Java-backed value.  %init% stores an element that holds nothing yet and answers %true%; it leaves
    an element that holds a value as it is and answers %false%.  Inside an %atomic% block, a read and a
    write of an element are part of the transaction.  A %JavaRR64ArrayStore% holds %RR64% elements. **)
trait JavaArrayStore excludes { String, Number, Boolean, Char, JavaBufferedReader, JavaBufferedWriter }
    get(i: ZZ32): Any
    put(i: ZZ32, v: Any): ()
    init(i: ZZ32, v: Any): Boolean
end

trait JavaRR64ArrayStore excludes { String, Number, Boolean, Char, JavaBufferedReader, JavaBufferedWriter,
                                    JavaArrayStore }
    get(i: ZZ32): RR64
    init(i: ZZ32, v: RR64): Boolean
end

makeJavaArrayStore(n: ZZ32): JavaArrayStore
makeJavaRR64ArrayStore(n: ZZ32): JavaRR64ArrayStore

(** NOTE: %StandardImmutableArrayType% is a parent of
    %StandardMutableArrayType%.  It therefore does not extend
    %ImmutableArray% as you might expect.  Other types that extend
    it should also extend %ImmutableArray% explicitly. **)
trait StandardImmutableArrayType[\T extends StandardImmutableArrayType[\T,E,I\],E,I extends Index\]
        extends { ReadableArray[\E,I\] }
    abstract tabulate(f:I->E):T
    abstract fill(v:E):T
    abstract copy():T
end


trait StandardMutableArrayType[\T extends StandardMutableArrayType[\T,E,I\],E,I extends Index\]
        extends { StandardImmutableArrayType[\T,E,I\], Array[\E,I\] }
    assign(v:T):T
    assign(f:I->E):T
    tabulate(f:I->E):T
    fill(v:E):T
    abstract copy():T
end

(** Canonical partitioning of a positive number %x% into two pieces.  If
   %(a,b) = partition(n)%
   and $n > 0$ then $0 < a <= b$, $n = a + b$.
   As it turns out we choose $a$ to be the largest power of $2 < n$.
*)
partition(x:ZZ32):(ZZ32,ZZ32)

(** A %ReadableArray1[\T,b0,s0\]% is
    an arbitrary 1-dimensional array whose %s0% elements are of
    type %T%, and whose lowest index is %b0%.

    The natural order of all generators is from %b0% to
    %b0+s0-1%. **)
trait ReadableArray1[\T, nat b0, nat s0\]
        extends { Indexed1[\s0\], Rank1, ReadableArray[\T,ZZ32\] }
        comprises { ImmutableArray1[\T,b0,s0\], Array1[\T,b0,s0\] }
    getter size():ZZ32
    getter bounds():CompactFullRange[\ZZ32\]
    abstract getter mutability():String
    opr |self| : ZZ32

    abstract subarray[\nat b, nat s, nat o\](m: ZZ32): ReadableArray1[\T, b, s\]

    (** Offset converts from %b0%-indexing to 0-indexing,
        bounds checking en route. *)
    offset(i:ZZ32):ZZ32
    toIndex(i:ZZ32):ZZ32

    zeroIndices(): CompactFullRange[\ZZ32\]
end

trait ImmutableArray1[\T, nat b0, nat s0\]
    extends { StandardImmutableArrayType[\ImmutableArray1[\T,b0,s0\],T,ZZ32\],
              ImmutableArray[\T,ZZ32\], ReadableArray1[\T,b0,s0\] }
    getter mutability():String
    shift(o:ZZ32): ImmutableArray[\T,ZZ32\]
    opr[r: Range[\ZZ32\]] : ImmutableArray[\T,ZZ32\]
    opr[_:TrivialOpenRange] : ImmutableArray1[\T,0,s0\]

    (** %subarray% selects a subarray of this array based on static parameters.
        %b#s% are the new bounds of the array; %o% is
        the index of the subarray within the current array. **)
    subarray[\nat b, nat s, nat o\](m:ZZ32):ImmutableArray1[\T, b, s\]

    (** The %replica% method returns a replica of the array (similar layout
        etc.) but with a different element type. *)
    replica[\U\]():ImmutableArray1[\U,b0,s0\]

    copy():ImmutableArray1[\T,b0,s0\]
    fill(v:T):ImmutableArray1[\T,b0,s0\]
    tabulate(f:ZZ32->T):ImmutableArray1[\T,b0,s0\]

    thaw():Array1[\T,b0,s0\]
    map[\R\](f:T->R): ImmutableArray1[\R,b0,s0\]
    ivmap[\R\](f:(ZZ32,T)->R): ImmutableArray1[\R,b0,s0\]
end

(** %Array1[\T,b0,s0\]% is a 1-dimension array whose %s0% elements are of
    type %T%, and whose lowest index is %b0%. **)
trait Array1[\T, nat b0, nat s0\]
    extends { ReadableArray1[\T,b0,s0\],
              StandardMutableArrayType[\Array1[\T,b0,s0\],T,ZZ32\] }
    excludes {Number, String}

    getter mutability():String

    shift(o:ZZ32): Array[\T,ZZ32\]

    opr[r: Range[\ZZ32\]] : Array[\T,ZZ32\]
    opr[_:TrivialOpenRange] : Array1[\T,0,s0\]

    subarray[\nat b, nat s, nat o\](m:ZZ32):Array1[\T, b, s\]

    replica[\U\]():Array1[\U,b0,s0\]

    copy():Array1[\T,b0,s0\]
    freeze():ImmutableArray1[\T,b0,s0\]
    map[\R\](f:T->R): Array1[\R,b0,s0\]
    ivmap[\R\](f:(ZZ32,T)->R): Array1[\R,b0,s0\]
end

trait AnyVector end

trait Vector[\T extends { Number, MultiplicativeRing[\T\] }, nat s0\]
        extends { AnyVector, Array1[\T,0,s0\], AdditiveGroup[\Vector[\T,s0\]\] }
        excludes { AnyMultiplicativeRing }
    opr +(self, v:Vector[\T,s0\]): Vector[\T,s0\]
    opr -(self, v:Vector[\T,s0\]): Vector[\T,s0\]
    opr -(self): Vector[\T,s0\]
    opr +(self, other: T): Vector[\T,s0\]
    opr -(self, other: T): Vector[\T,s0\]
    scale(t: T): Vector[\T,s0\]
    pmul(v: Vector[\T,s0\]): Vector[\T,s0\]
    dot(v: Vector[\T,s0\]): T
    fill(v:T):Vector[\T,s0\]
    tabulate(f:ZZ32->T):Vector[\T,s0\]
end

(** %__builtinFactory1% must be a non-overloaded 0-parameter factory for
   1-D arrays.  The type parameters are enshrined in \texttt{LHSEvaluator.java}
   and \texttt{NonPrimitive.java}; the factory name is enshrined in
   \texttt{WellKnownNames.java}.  There must be some factory, named in this
   file, with this type signature.  A similar thing is true for
   $k$-dimensional array types. *)
__builtinFactory1[\T, nat b0, nat s0\]():Array1[\T,b0,s0\]

(** %__immutableFactory1% is a non-overloaded 0-parameter factory for
   0-indexed 1-D write-once arrays.  It is also mentioned in \texttt{WellKnownNames} as it
   is used to allocate storage for varargs. *)
__immutableFactory1[\T, nat b0, nat s0\]():ImmutableArray1[\T,b0,s0\]

array1[\T, nat s0\]():Array1[\T,0,s0\]
array1[\T, nat s0\](v:T):Array1[\T,0,s0\]
tabulatedArray1[\T, nat s0\](f:ZZ32->T):Array1[\T,0,s0\]

immutableArray1[\T, nat s0\](): ImmutableArray1[\T,0,s0\]

(** %vector% is the same as %array1%, but specialized to numeric type arguments. *)
vector[\T extends { Number, MultiplicativeRing[\T\] }, nat s0\]():Vector[\T,s0\]
vector[\T extends { Number, MultiplicativeRing[\T\] }, nat s0\](v:T):Vector[\T,s0\]
tabulatedVector[\T extends { Number, MultiplicativeRing[\T\] }, nat s0\](f:ZZ32->T):Vector[\T,s0\]


pmul[\ T extends { Number, MultiplicativeRing[\T\] }, nat k \]
    (a : Vector[\T,k\], b : Vector[\T,k\]):Vector[\T,k\]

opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n \]
       (me : Vector[\T,n\], other : Vector[\T,n\]):T

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n \]
     (me : Vector[\T,n\], other : Vector[\T,n\]):T

opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n \]
       (me : Vector[\T,n\], other : T) : Vector[\T,n\]

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n \]
     (me : Vector[\T,n\], other : T) : Vector[\T,n\]

opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n \]
        (other : T, me : Vector[\T,n\]) : Vector[\T,n\]

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n \]
     (other : T, me : Vector[\T,n\]) : Vector[\T,n\]

squaredNorm[\T extends { Number, MultiplicativeRing[\T\] }, nat s0\](a:Vector[\T,s0\]):T

opr ||[\nat k\] me: Vector[\ZZ32,k\]|| : RR64
opr ||[\nat k\] me: Vector[\ZZ64,k\]|| : RR64
opr ||[\nat k\] me: Vector[\NN32,k\]|| : RR64
opr ||[\nat k\] me: Vector[\NN64,k\]|| : RR64
opr ||[\nat k\] me: Vector[\ZZ,k\]|| : RR64
opr ||[\nat k\] me: Vector[\QQ,k\]|| : RR64
opr ||[\nat k\] me: Vector[\RR32,k\]|| : RR64
opr ||[\nat k\] me: Vector[\RR64,k\]|| : RR64
opr ||[\nat k\] me: Vector[\ZZ8,k\]|| : RR64
opr ||[\nat k\] me: Vector[\ZZ16,k\]|| : RR64
opr ||[\nat k\] me: Vector[\NN8,k\]|| : RR64
opr ||[\nat k\] me: Vector[\NN16,k\]|| : RR64

(** %Array2[\T,b0,s0,b1,s1\]%
    is the type of 2-dimensional arrays of element type %T%, with
    size %s0% in the first dimension and %s1% in the second
    dimension and lowest index %(b0,b1)%.  Natural order for
    all generators in each dimension is from $b$ to $b+s-1$; the
    overall order of elements need only be consistent with the cross
    product of these orderings (see %Generator.cross()%). **)
trait Array2[\T, nat b0, nat s0, nat b1, nat s1\]
    extends { Indexed1[\s0\], Indexed2[\s1\], Rank2,
              StandardMutableArrayType[\Array2[\T,b0,s0,b1,s1\],T,(ZZ32,ZZ32)\] }
    excludes { Number, String }
  getter size():ZZ32
  getter sizes():(ZZ32,ZZ32)
  getter bounds():CompactFullRange[\(ZZ32,ZZ32)\]
  opr |self| : ZZ32
  (** Translate from %b0%, %b1%-indexing to 0-indexing, checking bounds. **)
  offset(t1:(ZZ32,ZZ32)):(ZZ32,ZZ32)
  toIndex(t1:(ZZ32,ZZ32)):(ZZ32,ZZ32)
  opr[x:ZZ32,y:ZZ32]:=(v:T):()
  opr[r:Range[\(ZZ32,ZZ32)\]]: Array[\T,(ZZ32,ZZ32)\]
  opr[_:TrivialOpenRange] : Array2[\T,0,s0,0,s1\]
  opr[_:TrivialOpenRange, i1:ZZ32]: Array[\T,ZZ32\]
  opr[i0:ZZ32, _:TrivialOpenRange]: Array[\T,ZZ32\]
  shift(t1:(ZZ32,ZZ32)): Array[\T,(ZZ32,ZZ32)\]

  (** 2-D subarray given static subarray parameters.
      %(bo1,bo2)#(so1,so2)% are output bounds.
      The result is the subarray starting at %(o0,o1)% in the original array,
      striding by (m0,m1).
   **)
  subarray[\nat bo0, nat so0, nat bo1, nat so1, nat o0, nat o1\]
          (m0:ZZ32, m1:ZZ32): Array2[\T,bo0,so0,bo1,so1\]

  zeroIndices():CompactFullRange[\(ZZ32,ZZ32)\]

  replica[\U\]():Array2[\U,b0,s0,b1,s1\]
  copy():Array2[\T,b0,s0,b1,s1\]
  abstract put(t1:(ZZ32, ZZ32), v:T) : ()
  abstract get(t1:(ZZ32, ZZ32)):T
  t():Array2[\T,b1,s1,b0,s0\]
  (* Copied here for better return type information. *)
  map[\R\](f:T->R): Array2[\R,b0,s0,b1,s1\]
  ivmap[\R\](f:((ZZ32,ZZ32),T)->R): Array2[\R,b0,s0,b1,s1\]

  freeze():ImmutableArray[\T,(ZZ32,ZZ32)\]
end

trait AnyMatrix end

trait Matrix[\T extends { Number, MultiplicativeRing[\T\] }, nat s0, nat s1\]
        extends { AnyMatrix, Array2[\T, 0, s0, 0, s1\], AdditiveGroup[\Matrix[\T,s0,s1\]\] }
        excludes { AnyMultiplicativeRing }
    opr +(self, v:Matrix[\T,s0,s1\]): Matrix[\T,s0,s1\]
    opr -(self, v:Matrix[\T,s0,s1\]): Matrix[\T,s0,s1\]
    opr -(self): Matrix[\T,s0,s1\]
    scale(t1: T): Matrix[\T,s0,s1\]
    pmul(v: Matrix[\T,s0,s1\]): Matrix[\T,s0,s1\]
    mul[\ nat s2 \](other: Matrix[\T,s1,s2\]): Matrix[\T,s0,s2\]
    rmul(v: Vector[\T,s1\]): Vector[\T,s0\]
    lmul(v: Vector[\T,s0\]): Vector[\T,s1\]
    t(): Matrix[\T,s1,s0\]
    fill(v:T):Matrix[\T,s0,s1\]
    tabulate(f:(ZZ32,ZZ32)->T):Matrix[\T,s0,s1\]
end

__builtinFactory2[\T,nat b0,nat s0,nat b1,nat s1\]():Array2[\T,b0,s0,b1,s1\]

(** %array2% is a factory for 0-based 2-D arrays. **)
array2[\T, nat s0, nat s1\]():Array2[\T,0,s0,0,s1\]
array2[\T, nat s0, nat s1\](v:T):Array2[\T,0,s0,0,s1\]
tabulatedArray2[\T, nat s0, nat s1\](f:(ZZ32,ZZ32)->T):Array2[\T,0,s0,0,s1\]

(** %matrix% is the same as %array2%, but specialized to numeric type
   arguments, except that the default value (if given) is used to
   construct a multiple of the identity matrix. **)
matrix[\T extends { Number, MultiplicativeRing[\T\] }, nat s0, nat s1\]():Matrix[\T,s0,s1\]
matrix[\T extends { Number, MultiplicativeRing[\T\] }, nat s0, nat s1\](v:T):Matrix[\T,s0,s1\]

(** Matrix multiplication. *)
opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m, nat p\]
       (me:Matrix[\T,n,m\], other:Matrix[\T,m,p\]): Matrix[\T,n,p\]

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m, nat p\]
     (me:Matrix[\T,n,m\], other:Matrix[\T,m,p\]): Matrix[\T,n,p\]

(** Matrix-vector multiplication. *)
opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
       (me:Matrix[\T,n,m\], v:Vector[\T,m\]):Vector[\T,n\]

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
     (me:Matrix[\T,n,m\], v:Vector[\T,m\]):Vector[\T,n\]

(** Vector-matrix multiplication. *)
opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
       (v:Vector[\T,n\], me:Matrix[\T,n,m\]):Vector[\T,m\]

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
     (v:Vector[\T,n\], me:Matrix[\T,n,m\]):Vector[\T,m\]

opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
       (me : Matrix[\T,n,m\], other : T) : Matrix[\T,n,m\]

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
     (me : Matrix[\T,n,m\], other : T) : Matrix[\T,n,m\]

opr DOT[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
       (other : T, me : Matrix[\T,n,m\]) : Matrix[\T,n,m\]

opr juxtaposition[\ T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m \]
     (other : T, me : Matrix[\T,n,m\]) : Matrix[\T,n,m\]

(** %Array3[\T,b0,s0,b1,s1,b2,s2\]% is the type of 3-dimensional arrays
    of element type %T%, with size %s_i% in the $i^{th}$ dimension and lowest
    index %(b0,b1,b2)%.  Natural order for all generators in each
    dimension is from %b% to %b+s-1%; the overall order of elements need
    only be consistent with the cross product of these orderings (see
    %Generator.cross()%). **)
trait Array3[\T, nat b0, nat s0, nat b1, nat s1, nat b2, nat s2\]
    extends { Indexed1[\s0\], Indexed2[\s1\], Indexed3[\s2\], Rank3,
              StandardMutableArrayType[\Array3[\T,b0,s0,b1,s1,b2,s2\],T,
                                        (ZZ32,ZZ32,ZZ32)\] }
    excludes { Number, String, AnyAdditiveGroup, AnyMultiplicativeRing }
    (* Excluding AnyAdditiveGroup picks one of two uses of rank 3.  An operator
       between an Array3 and a lower-rank array, such as a matrix added to every
       plane, can be declared without colliding with AdditiveGroup's
       +(self, other: T); in exchange no Array3 can be an additive group, a rank-3
       counterpart of Vector and Matrix.  Array1 and Array2 cannot exclude it:
       Vector and Matrix extend them and are additive groups. *)

    getter size():ZZ32
    getter sizes():(ZZ32,ZZ32,ZZ32)
    getter bounds():CompactFullRange[\(ZZ32,ZZ32,ZZ32)\]


    opr |self| : ZZ32

    (** Again, %offset% performs bounds checking and shifts to 0-indexing. *)
    offset(t:(ZZ32,ZZ32,ZZ32)):(ZZ32,ZZ32,ZZ32)
    toIndex(t:(ZZ32,ZZ32,ZZ32)):(ZZ32,ZZ32,ZZ32)

    (** And %get% and %put% are 0-indexed without bounds checks. *)
    abstract put(t:(ZZ32,ZZ32,ZZ32), v:T) : ()
    abstract get(t:(ZZ32,ZZ32,ZZ32)):T

    opr[i:ZZ32, j:ZZ32, k:ZZ32] := (v:T): ()
    opr[r:Range[\(ZZ32,ZZ32,ZZ32)\]]: Array[\T,(ZZ32,ZZ32,ZZ32)\]
    opr[_:TrivialOpenRange] : Array3[\T,0,s0,0,s1,0,s2\]
    shift(t:(ZZ32,ZZ32,ZZ32)): Array[\T,(ZZ32,ZZ32,ZZ32)\]

    (** 3-D subarray given static subarray parameters.
        %(bo0,bo1,bo2)#(so0,so1,so2)% are output bounds.
        The result is the subarray starting at %(o0,o1,o2)% in the original array,
        striding by (m0,m1,m2).
     **)
    subarray[\nat bo0, nat so0, nat bo1, nat so1, nat bo2, nat so2,
              nat o0, nat o1, nat o2\]
            (m0:ZZ32,m1:ZZ32,m2:ZZ32): Array3[\T,bo0,so0,bo1,so1,bo2,so2\]

    zeroIndices():CompactFullRange[\(ZZ32,ZZ32,ZZ32)\]

    replica[\U\]():Array3[\U,b0,s0,b1,s1,b2,s2\]
    copy():Array3[\T,b0,s0,b1,s1,b2,s2\]
    map[\R\](f:T->R): Array3[\R,b0,s0,b1,s1,b2,s2\]
    ivmap[\R\](f:((ZZ32,ZZ32,ZZ32),T)->R): Array3[\R,b0,s0,b1,s1,b2,s2\]

    freeze():ImmutableArray[\T,(ZZ32,ZZ32,ZZ32)\]
end

__builtinFactory3[\T, nat b0, nat s0, nat b1, nat s1, nat b2, nat s2\]():
        Array3[\T,b0,s0,b1,s1,b2,s2\]

array3[\T,nat s0, nat s1, nat s2\]():Array3[\T,0,s0,0,s1,0,s2\]
array3[\T, nat s0, nat s1, nat s2\](v:T):Array3[\T,0,s0,0,s1,0,s2\]
tabulatedArray3[\T, nat s0, nat s1, nat s2\](f:(ZZ32,ZZ32,ZZ32)->T):Array3[\T,0,s0,0,s1,0,s2\]

(************************************************************
* \subsection*{Reductions}
************************************************************)

trait Reduction[\L\]
    getter reverse():Reduction[\L\]
    abstract empty(): L
    abstract join(a: L, b: L): L
end

(** Invariants:
    join must be associative with identity empty
    unlift(lift(x)) = x
 **)
trait ActualReduction[\R,L\] extends Reduction[\L\]
    abstract empty(): L
    abstract join(a: L, b: L): L
    abstract lift(r:R): L
    abstract unlift(l:L): R
    (** If this reduction left-distributes over r, return a pair of
        reductions with the same lift and unlift **)
    leftDistribute[\K\](r: ActualReduction[\R,K\]): PossibleReductionPair[\K\]
    (** If this reduction right-distributes over r, return a pair of
        reductions with the same lift and unlift **)
    rightDistribute[\K\](r: ActualReduction[\R,K\]): PossibleReductionPair[\K\]
    (** If this reduction distributes over r, return a pair of
        reductions with the same lift and unlift **)
    distribute[\K\](r: ActualReduction[\R,K\]): PossibleReductionPair[\K\]
end

trait PossibleReductionPair[\R\] extends Condition[\PossibleReductionPair[\R\]\]
    comprises { NoReductionPair[\R\], SomeReductionPair[\R\] }
end

object NoReductionPair[\R\] extends PossibleReductionPair[\R\]
    getter holds(): Boolean
    cond[\G\](t:PossibleReductionPair[\R\]->G, e:()->G): G
end

trait SomeReductionPair[\R\] extends PossibleReductionPair[\R\]
    getter holds(): Boolean
    abstract getter outer(): Reduction[\R\]
    abstract getter inner(): Reduction[\R\]
    cond[\G\](t:PossibleReductionPair[\R\]->G, e:()->G): G
end

trait ReductionPair[\R,L\] extends SomeReductionPair[\L\]
    abstract getter outer(): ActualReduction[\R,L\]
    abstract getter inner(): ActualReduction[\R,L\]
end

(** The usual lifting to Maybe for identity-less operators **)
trait AssociativeReduction[\R\] extends ActualReduction[\R,Maybe[\R\]\]
    empty(): Nothing[\R\]
    join(a: Maybe[\R\], b: Maybe[\R\]): Maybe[\R\]
    abstract simpleJoin(a:R, b:R): R
    lift(r:R): Maybe[\R\]
    unlift(r:Maybe[\R\]): R
end

trait SomeCommutativeReduction end (* mark for commutative *)

trait DistributesOver[\E\] end (* marking for distributivity *)

trait CommutativeReduction[\R\] extends {AssociativeReduction[\R\], SomeCommutativeReduction} end

(** Monoids don't require a special lift and unlift operation. **)
trait MonoidReduction[\R\] extends ActualReduction[\R,R\]
    lift(r:R): R
    unlift(r:R): R
end

trait CommutativeMonoidReduction[\R\] extends {MonoidReduction[\R\], SomeCommutativeReduction} end

trait ReductionWithZeroes[\R,L\] extends ActualReduction[\R,L\]
    isLeftZero(l:L): Boolean
    isRightZero(l:L): Boolean
    isZero(l:L): Boolean
end

trait BigOperator[\I,O,R,L\]
    abstract getter reduction(): ActualReduction[\R,L\]
    abstract getter body(): I->R
    abstract getter unwrap(): R->O
end

object BigReduction[\R,L\](reduction:ActualReduction[\R,L\]) extends BigOperator[\R,R,R,L\]
    getter body(): R->R
    getter unwrap(): R->R
end

object Comprehension[\I,O,R,L\](unwrap: R->O, reduction: ActualReduction[\R,L\], body:I->R)
        extends BigOperator[\I,O,R,L\]
end

(** VoidReduction is usually done for effect, so we pretend that
    the completion performs the effects.  This rules out things
    distributing over void (that would change the number of effects in
    our program) but not void distributing over other things. **)
object VoidReduction extends { CommutativeMonoidReduction[\()\] }
    empty(): ()
    join(a: (), b: ()): ()
end

object SumReduction[\T extends AdditiveGroup[\T\]\] extends CommutativeMonoidReduction[\T\]
    empty(): T
    join(a: T, b: T): T
end

opr SUM[\T extends AdditiveGroup[\T\]\](): BigReduction[\T,T\]

opr SUM[\T extends AdditiveGroup[\T\]\](g: Generator[\T\]): T

object ProdReduction[\T extends MultiplicativeRing[\T\]\] extends CommutativeMonoidReduction[\T\]
    empty(): T
    join(a: T, b: T): T
end

opr PROD[\T extends MultiplicativeRing[\T\]\](): BigReduction[\T,T\]

opr PROD[\T extends MultiplicativeRing[\T\]\](g: Generator[\T\]): T

object MinReduction[\T extends StandardMin[\T\]\] extends CommutativeReduction[\T\]
    simpleJoin(a:T, b:T): T
end

opr BIG MIN[\T extends StandardMin[\T\]\](): BigReduction[\T,Maybe[\T\]\]

opr BIG MIN[\T extends StandardMin[\T\]\](g: Generator[\T\]): T

object MaxReduction[\T extends StandardMax[\T\]\] extends CommutativeReduction[\T\]
    simpleJoin(a:T, b:T): T
end

opr BIG MAX[\T extends StandardMax[\T\]\](): BigReduction[\T,Maybe[\T\]\]

opr BIG MAX[\T extends StandardMax[\T\]\](g: Generator[\T\]): T

object MinMaxReduction[\T extends StandardMinMax[\T\]\] extends CommutativeReduction[\(T,T)\]
    getter asString(): String
    simpleJoin(a:(T,T),b:(T,T)): (T,T)
end
opr BIG MINMAX[\T extends StandardMinMax[\T\]\]():
        Comprehension[\T,(T,T),(T,T),Maybe[\(T,T)\]\]
opr BIG MINMAX[\T extends StandardMinMax[\T\]\](g:Generator[\T\]):(T,T)

opr BIG MINNUM(): BigReduction[\RR64,RR64\]

opr BIG MINNUM(g: Generator[\RR64\]): RR64

opr BIG MAXNUM(): BigReduction[\RR64,RR64\]

opr BIG MAXNUM(g: Generator[\RR64\]): RR64


(*) MIN/MAX combinations on tuples

opr BIG MIN_MIN[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\]():
        Comprehension[\(T,U),(T,U),(T,U),Maybe[\(T,U)\]\]
opr BIG MIN_MIN[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\](g:Generator[\(T,U)\]):(T,U)

opr BIG MIN_MAX[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\]():
        Comprehension[\(T,U),(T,U),(T,U),Maybe[\(T,U)\]\]
opr BIG MIN_MAX[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\](g:Generator[\(T,U)\]):(T,U)

opr BIG MAX_MIN[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\]():
        Comprehension[\(T,U),(T,U),(T,U),Maybe[\(T,U)\]\]
opr BIG MAX_MIN[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\](g:Generator[\(T,U)\]):(T,U)

opr BIG MAX_MAX[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\]():
        Comprehension[\(T,U),(T,U),(T,U),Maybe[\(T,U)\]\]
opr BIG MAX_MAX[\T extends StandardMinMax[\T\],U extends StandardMinMax[\U\]\](g:Generator[\(T,U)\]):(T,U)


(** AndReduction and OrReduction take advantage of natural zeroes for early exit. **)
object AndReduction
        extends { CommutativeMonoidReduction[\Boolean\],
                  ReductionWithZeroes[\Boolean,Boolean\] }
    empty(): Boolean
    join(a: Boolean, b: Boolean): Boolean
    isZero(a:Boolean): Boolean
end

opr BIG AND[\T\](): BigReduction[\Boolean,Boolean\]

opr BIG AND[\T\](g: Generator[\Boolean\]): Boolean

object OrReduction
        extends { CommutativeMonoidReduction[\Boolean\],
                  ReductionWithZeroes[\Boolean,Boolean\] }
    empty(): Boolean
    join(a: Boolean, b: Boolean): Boolean
    isZero(a:Boolean): Boolean
end

opr BIG OR[\T\](): BigReduction[\Boolean, Boolean\]

opr BIG OR[\T\](g: Generator[\Boolean\]): Boolean

(** Operator reductions on integers *)

(*
object BitXorReduction[\T extends Integral[\T\]\]
        extends { CommutativeMonoidReduction[\T\] }
    getter asString(): String
    empty(): T
    join(a: T, b: T): T
end

opr BIG BITXOR[\T extends Integral[\T\]\](): BigReduction[\T, T\]

opr BIG BITXOR[\T extends Integral[\T\]\](g: Generator[\T\]): T
*)

object BitXorReduction
        extends { CommutativeMonoidReduction[\ZZ32\] }
    getter asString(): String
    empty(): ZZ32
    join(a: ZZ32, b: ZZ32): ZZ32
end

opr BIG BITXOR(): BigReduction[\ZZ32, ZZ32\]

opr BIG BITXOR(g: Generator[\ZZ32\]): ZZ32

(** A reduction performing String concatenation **)
object StringReduction extends MonoidReduction[\String\]
    empty(): String
    join(a:String, b:String): String
end

(** A reduction performing String concatenation with a space **)
object SpaceReduction extends MonoidReduction[\String\]
    empty(): String
    join(a:String, b:String): String
end

(** A reduction performing String concatenation with newline separation **)
object NewlineReduction extends AssociativeReduction[\String\]
    simpleJoin(a:String, b:String): String
end

(** This operator performs string concatenation, first converting
    its inputs (of type Any) to String if necessary. **)
opr BIG ||(): Comprehension[\Any,String,String,String\]

opr BIG ||[\T\](g: Generator[\T\]): String

(** This operator performs string concatenation, first converting
    its inputs (of type Any) to String if necessary, and separating
    non-empty components by a space. **)
opr BIG |||(): Comprehension[\Any,String,String,String\]

opr BIG |||[\T\](g: Generator[\T\]): String

(** This operator performs string concatenation with newline
    separation, first converting its inputs (of type Any) to String if
    necessary. **)
opr BIG //(): Comprehension[\Any,String,String,Maybe[\String\]\]

opr BIG //[\T\](g: Generator[\T\]): String

(** A %MapReduceReduction% takes an associative binary function %j% on
    arguments of type %R%, and the identity of that function %z%, and
    returns the corresponding reduction. **)
object MapReduceReduction[\R\](j:(R,R)->R, z:R) extends MonoidReduction[\R\]
    empty(): R
    join(a:R, b:R): R
end

(** A %MIMapReduceReduction% takes an associative binary function %j% on
    arguments of type %R%, and the identity of that function %z%, and
    returns the corresponding reduction. **)
object MIMapReduceReduction[\R\](j:(Any,Any)->R, z:R) extends MonoidReduction[\Any\]
    empty(): R
    join(a:Any, b:Any): R
end

(** %embiggen% takes a type %T% and an operation (either an operator
    %OP% or binary function %f% on type %T%), along with the identity
    %z% of the operation, and returns a function suitable as the right-hand
    side of the definition of the corresponding BIG operator. **)
(*
embiggen[\T,opr OP\](z:T): ((Reduction[\T\],T->T) -> T) -> T
*)
embiggen[\T\](j:(T,T)->T, z:T) : BigReduction[\T,T\]

trait FilterGenerator[\E\] extends Generator[\E\]
        excludes { HasRank }
    abstract getter g(): Generator[\E\]
    abstract getter p(): E -> Condition[\()\]
    generate[\R\](r:Reduction[\R\], m: E->R): R
    reduce(r: Reduction[\E\]): E
    filter(p': E -> Condition[\()\]): FilterGenerator[\E\]  (* ' *)
    seq(self): SequentialGenerator[\E\]
end

(************************************************************
* \subsection*{Ranges}
************************************************************

** Ranges in general represent uses of the %#% and %:% operators.
    It is mostly subtypes of %Range% that are interesting.

    The partial order on ranges describes containment:
      %a < b% if and only if all points in %a% are strictly contained in %b%.
 **)
trait Range[\I\] extends { StandardPartialOrder[\Range[\I\]\], Contains[\I\] }
        excludes { Number, String, Index }
    abstract getter stride(): I
    abstract getter left(): Maybe[\I\]
    abstract getter right(): Maybe[\I\]
    abstract getter extent(): Maybe[\I\]
    abstract getter isEmpty(): Boolean
    getter isLeftBounded(): Boolean
    getter isAnyBounded(): Boolean
    abstract truncL(l: I): BoundedRange[\I\]
    truncR(r: I): BoundedRange[\I\]
    abstract flip(): Range[\I\]
    abstract forward(): Range[\I\]
    abstract every(s: I): Range[\I\]
    abstract imposeStride(s:I): Range[\I\]
    abstract atMost(n: I): Range[\I\]
    abstract opr INTERSECTION(self, other: Range[\I\]): Range[\I\]
    abstract narrowToRange(other:Range[\I\]): Range[\I\]
    narrowToRange(other:OpenRange[\I\]): Range[\I\]
    opr =(self, b: Range[\I\]): Boolean
    abstract opr IN(n: I, self): Boolean
    abstract opr CMP(self, other:Range[\I\]): Comparison
    abstract opr FORWARD_CMP(self, other:Range[\I\]): Comparison
    abstract check(): Range[\I\]
    abstract shiftLeft(amount: I): Range[\I\]
    abstract shiftRight(amount: I): Range[\I\]
    opr << (self, amount: I): Range[\I\]
    opr >> (self, amount: I): Range[\I\]
end

trait PartialRange[\I\] extends Range[\I\] end

trait OpenRange[\I\] extends PartialRange[\I\]
    getter left(): Nothing[\I\]
    getter right(): Nothing[\I\]
    getter extent(): Nothing[\I\]
    getter isEmpty(): Boolean
    abstract forward(): OpenRange[\I\]
    narrowToRange(other:OpenRange[\I\]): Range[\I\]
    opr FORWARD_CMP(self, other:OpenRange[\I\]): Comparison
    opr FORWARD_CMP(self, other:Range[\I\]): Comparison
    opr IN(n: I, self): Boolean
    shiftLeft(amount: I): OpenRange[\I\]
    shiftRight(amount: I): OpenRange[\I\]
end

object TrivialOpenRange extends OpenRange[\Any\]
    flip(): TrivialOpenRange
    forward(): TrivialOpenRange
    check(): TrivialOpenRange
    opr CMP(self, other: Range[\Any\]): Comparison
    narrowToRange(other: Range[\Any\]): Range[\Any\]
    narrowToRange(other: OpenRange[\Any\]): Range[\Any\]
end

trait RangeWithExtent[\I\] extends Range[\I\]
    abstract getter extent(): Just[\I\]
end

trait ExtentRange[\I\] extends { RangeWithExtent[\I\], PartialRange[\I\] }
    getter left(): Nothing[\I\]
    getter right(): Nothing[\I\]
    getter isEmpty(): Boolean
    opr IN(n: I, self): Boolean
    abstract opr FORWARD_CMP(self, other: Range[\I\]): Comparison
end

trait BoundedRange[\I\] extends Range[\I\]
    abstract getter leftOrRight(): I
    abstract flip(): BoundedRange[\I\]
    abstract every(s: I): BoundedRange[\I\]
    abstract atMost(n: I): FullRange[\I\] where { I extends Index }
    abstract opr INTERSECTION(self, other: Range[\I\]): BoundedRange[\I\]
    narrowToRange(other:OpenRange[\I\]): BoundedRange[\I\]
    abstract narrowToRange(other:Range[\I\]): BoundedRange[\I\]
end

trait RangeWithLeft[\I\] extends BoundedRange[\I\]
    abstract getter left(): Just[\I\]
    getter leftOrRight(): I
end

trait LeftRange[\I\] extends { RangeWithLeft[\I\], PartialRange[\I\] }
    getter right(): Nothing[\I\]
    getter extent(): Nothing[\I\]
    getter isEmpty(): Boolean
    abstract opr FORWARD_CMP(self, other: Range[\I\]): Comparison
end

trait RangeWithRight[\I\] extends BoundedRange[\I\]
    abstract getter right(): Just[\I\]
end

trait RightRange[\I\] extends { RangeWithRight[\I\], PartialRange[\I\] }
    getter left(): Nothing[\I\]
    getter leftOrRight(): I
    getter extent(): Nothing[\I\]
    getter isEmpty(): Boolean
    abstract opr FORWARD_CMP(self, other: Range[\I\]): Comparison
end

trait FullRange[\I extends Index\] extends { RangeWithLeft[\I\], RangeWithRight[\I\], RangeWithExtent[\I\], Indexed[\I, I\] }
    abstract getter extent(): Just[\I\]
    getter isEmpty(): Boolean
    narrowToRange(other:OpenRange[\I\]): FullRange[\I\]
    abstract narrowToRange(other:Range[\I\]): FullRange[\I\]
    abstract opr IN(n: I, self): Boolean
    opr FORWARD_CMP(self, other: Range[\I\]): Comparison
    abstract opr FORWARD_CMP(self, other: FullRange[\I\]): Comparison
end

trait CompactFullRange[\I extends Index\] extends FullRange[\I\]
    getter lower(): I
    getter upper(): I
    abstract opr |self| : ZZ32
    forward(): CompactFullRange[\I\]
end

trait StridedFullRange[\I extends Index\] extends FullRange[\I\] end

(** The %#% and %:% operators serve as factories for parallel ranges. **)
opr #(lo:ZZ32, ex:ZZ32): CompactFullRange[\ZZ32\]
opr #(lo:(ZZ32,ZZ32), ex:(ZZ32,ZZ32)): CompactFullRange[\(ZZ32,ZZ32)\]
opr #(lo:(ZZ32,ZZ32,ZZ32), ex:(ZZ32,ZZ32,ZZ32)): CompactFullRange[\(ZZ32,ZZ32,ZZ32)\]

opr :(lo:ZZ32, hi:ZZ32): CompactFullRange[\ZZ32\]
opr :(lo:(ZZ32,ZZ32), hi:(ZZ32,ZZ32)): CompactFullRange[\(ZZ32,ZZ32)\]
opr :(lo:(ZZ32,ZZ32,ZZ32), hi:(ZZ32,ZZ32,ZZ32)): CompactFullRange[\(ZZ32,ZZ32,ZZ32)\]

(** Factories for incomplete ranges. **)
opr (x:ZZ32)# : LeftRange[\ZZ32\]
opr (p:(ZZ32,ZZ32))# : LeftRange[\(ZZ32,ZZ32)\]
opr (t:(ZZ32,ZZ32,ZZ32))# :
         LeftRange[\(ZZ32,ZZ32,ZZ32)\]

opr (x:ZZ32): : LeftRange[\ZZ32\]
opr (x:(ZZ32,ZZ32)): : LeftRange[\(ZZ32,ZZ32)\]
opr (x:(ZZ32,ZZ32,ZZ32)): : LeftRange[\(ZZ32,ZZ32,ZZ32)\]

opr #(x:ZZ32) : RangeWithExtent[\ZZ32\]
opr #(xy:(ZZ32,ZZ32)) : RangeWithExtent[\(ZZ32,ZZ32)\]
opr #(xyz:(ZZ32,ZZ32,ZZ32)) :
         RangeWithExtent[\(ZZ32,ZZ32,ZZ32)\]

opr :(x:ZZ32) : RightRange[\ZZ32\]
opr :(xy:(ZZ32,ZZ32)) : RightRange[\(ZZ32,ZZ32)\]
opr :(xyz:(ZZ32,ZZ32,ZZ32)) :
         RightRange[\(ZZ32,ZZ32,ZZ32)\]

(* Actually want:
opr (x:T)#[\T\] : LeftRange[\T\]
opr (x:T):[\T\] : LeftRange[\T\]
opr #[\T\](x:T) : ExtentRange[\T\]
opr :[\T\](x:T) : RightRange[\T\]
*)

opr #(): TrivialOpenRange
opr :(): TrivialOpenRange
openRange[\I\](): OpenRange[\I\]

(** Factories for bare strided ranges.

    The %::% operator is used to construct strided ranges with information missing:
    %A::% is equivalent to %A:% or %A#%.
    %::S% takes every %S%'th element.
    %A::S% is a range open to the right, starting with %A% and striding by %S%.

*)

opr (l:ZZ32):: : LeftRange[\ZZ32\]
opr (l:(ZZ32,ZZ32)):: : LeftRange[\(ZZ32,ZZ32)\]
opr (l:(ZZ32,ZZ32,ZZ32)):: : LeftRange[\(ZZ32,ZZ32,ZZ32)\]

opr ::(s:ZZ32) : OpenRange[\ZZ32\]
opr ::(ij:(ZZ32,ZZ32)) : OpenRange[\(ZZ32,ZZ32)\]
opr ::(ijk:(ZZ32,ZZ32,ZZ32)) : OpenRange[\(ZZ32,ZZ32,ZZ32)\]

opr ::(l:ZZ32,s:ZZ32): LeftRange[\ZZ32\]
opr ::(l:(ZZ32,ZZ32),s:(ZZ32,ZZ32)): LeftRange[\(ZZ32,ZZ32)\]
opr ::(l:(ZZ32,ZZ32,ZZ32),s:(ZZ32,ZZ32,ZZ32)): LeftRange[\(ZZ32,ZZ32,ZZ32)\]

(** Operators on ranges.

    Most of these build on an existing range; however, due to operator
    associativity we can't always handle every case gracefully.  Here
    are fully-parenthesized versions of tight uses of the range
    construction operators.  We indicate which ones are handled:

%((A:B):C)%
%((A#B):C)%
%((:A):B)%
%((#A):B)%
%((::A):B)%

   All impose striding on the left-hand range.  Note that in the case of %A#B% this will
   in general *decrease* the size of the range.  You might want to actually write %(A::B)#C%,
   with the parentheses, if that's not what you want.

%(A:(B#C))%  For now we reject this.
%(A:(B:))%   Don't use these, just write %A:B% instead.
%(A:(B#))%
%(A:(B::))%

%((A#B)#C)%  Reject for now.
%((:A)#B)%   The remaining 3 are sized ranges specifying an upper bound.
%((#A)#B)%
%((::A)#B)%

%(A#(B:))%   Use %A#B% instead.
%(A#(B#))%
%(A#(B::))%

The following are rejected at present:

%((A::B)::C)%
%((A#B)::C)%
%((A:B)::C)%
%((:A)::B)%
%((#A)::B)%
%((::A)::B)%

%(A::(B#C))%
    Note that you probably wanted %(A::B)#C% (%C% elements, starting
    from %A% and striding by %B%).  For the moment, parenthesize this.
    In this form we can't distinguish it from the next line, and
    the two should behave differently when written %A::B#C% and %A::B:C%.
%(A::(B:C))%
%(A::(B:))%
%(A::(B#))%
%(A::(B::))%

*)

opr :[\I\](r: Range[\I\], stride:I): Range[\I\]
(* This doesn't obey the subtyping rule due to the genericity involved!
opr :[\I extends Index\](r: FullRange[\I\], stride:I): FullRange[\I\] = r.imposeStride(stride)
*)

opr #[\I\](r: PartialRange[\I\], size:I): Range[\I\]

object SimpleMappedSeqIndexed[\E,F,I extends Index\](g0: Indexed[\E,I\], f0: E->F)
        extends { SequentialGenerator[\F\], Indexed[\F,I\] }
    getter size(): ZZ32
    getter bounds(): CompactFullRange[\I\]
    getter indexValuePairs(): Indexed[\(I,F),I\]
    getter indices(): Generator[\I\]
    getter reverse(): Indexed[\F,I\]
    opr |self| : ZZ32
    opr[i:I] : F
    opr[r:Range[\I\]] : Indexed[\F,I\]
    generate[\R\](r: Reduction[\R\], m: F->R): R
    seq(self): SimpleMappedSeqIndexed[\E,F,I\]
    ivmap[\R\](ff:(I,F)->R): Indexed[\R,I\]
    map[\G\](f': F->G): SimpleMappedSeqIndexed[\E,G,I\]
end

(************************************************************
* STRINGS
************************************************************)

trait String extends { StandardTotalOrder[\String\], ZeroIndexed[\Char\], DelegatedIndexed[\Char,ZZ32\] }
        excludes { Number, Char, AnyMultiplicativeRing }
    abstract getter size() : ZZ32
    getter indices() : CompactFullRange[\ZZ32\]
    getter left(): Maybe[\Char\]
    getter right(): Maybe[\Char\]
    abstract getter depth() : ZZ32
    abstract getter asFlatString(): String
    abstract getter isBalanced(): Boolean
    getter generator(): Generator[\Char\]


    abstract verify() : ()       (* Verify the data structure invaraints of self *)
    abstract asDebugStringIndented(indent: ZZ32): String
    opr |self| : ZZ32
    opr CASE_INSENSITIVE_CMP(self, other:String): TotalComparison

    opr [i:ZZ32]: Char
    (** As a convenience, we permit LeftRange indexing to go 1 past the bounds
        of the string, returning the empty string, in order to permit some convenient
        string-trimming idioms. **)
    opr[r0:Range[\ZZ32\]] : String

    abstract get(i:ZZ32): Char

    (** This version is like [ ] above, but does not do the bounds checking.  Really, this
         should be in a "friends" interface.  It is the responsibility of uncheckedSubstring to do
         whatever optimizationms for empty ranges and trivial (whole string) ranges may be
         appropriate for the representation.*)
    abstract uncheckedSubstring(r0: Range[\ZZ32\]) : String
    allButLast(): String
    allButFirst(): String

    abstract rangeContains(r: Range[\ZZ32\], c: Char) : Boolean

    (** Answers a subdivision of self into substrings.  This method must take time
        proportional to the number of pairs generated.   If there is no such subdivision,
        it's fine to answer the empty generator Nothing, but in this case the
        implementation of the subtrait must offer linear time indexing.
        The pairs (start, str) that are generated by this method must be such that
            start[0] = 0,      and
            start[i] = | str[0] || ... || str[i-1] |,       and
            str[0] || str [1] || ... || str[n] = self
    **)

    abstract splitWithOffsets(): ZeroIndexed[\(ZZ32, String)\]
    abstract split(): Generator[\String\]

    (**  A balanced version of the receiver  **)
    abstract balanced(): String (*  ensures {outcome.isAlmostBalanced AND outcome = self} *)

    opr ^(self, n: ZZ32): String

    upto(c: Char): String
    beyond(c: Char): String
    backto(c: Char): String
    before(c: Char): String
    lastIndexOf(c: Char): Maybe[\ZZ32\]

    (** The operator %||% with at least one String argument converts to string and
        appends **)
    opr ||(self, b:Number):String
    abstract opr ||(self, c:Char):String
    opr ||(self, b:()):String
    opr ||(self, b:(Any,Any)):String
    opr ||(self, b:(Any,Any,Any)):String
    opr ||(self, b:(Any,Any,Any,Any)):String
    opr ||(self, b:(Any,Any,Any,Any,Any)):String
    opr ||(self, b:(Any,Any,Any,Any,Any,Any)):String

    (** opr // concatenates with a single newline separator. **)
    opr //(self) : String

    (** opr /// concatenates with a double newline separator **)
    opr ///(self) : String

   abstract writeOn(s: WriteStream): ()
   stats(): StringStats

   join[\E\](g:Generator[\E\]):String

end String

(** The operator %||% with at least one String argument converts to string and
    appends **)
opr ||(a:Any, b:String):String
opr ||(a:String, b:String):String
opr ||(a:String, b:Any):String

(** The operator %|||% with at least one String argument converts to string,
    then concatenates with a whitespace separator unless one of the two arguments is
    empty.  If there is an empty argument, the other argument is returned. **)
opr |||(a:Any, b:String):String
opr |||(a:String, b:String):String
opr |||(a:String, b:Any):String

(** opr // concatenates with a single newline separator. **)
opr //(a:Any, b:String):String
opr //(a:String, b:String):String
opr //(a:String, b:Any):String

(** opr /// concatenates with a double newline separator **)
opr ///(a:Any, b:String):String
opr ///(a:String, b:String):String
opr ///(a:String, b:Any):String

(** Right now for backward compatibility juxtaposition works like %||% **)
opr juxtaposition(a:Any, b:String):String
opr juxtaposition(a:String, b:String):String
opr juxtaposition(a:String, b:Any):String

object StringJoinReduction(s:String) extends Reduction[\Maybe[\String\]\] end

reverse(sequence: String): String

(***********************************************************
* \subsection{Top-level primitives}
************************************************************)

(** %nanoTime% returns the current time in nanoseconds.  Currently,
    this only supports taking differences of results of %nanoTime%
    to produce an elapsed time interval. **)
nanoTime():ZZ64

(** %printTaskTrace% dumps some internal error state. *)
printTaskTrace():()

recordTime(dummy: Any): ()
printTime(dummy: Any): ()

fromRawBits(a:ZZ64):RR64

random(a:RR64):RR64
randomZZ32(x:ZZ32): ZZ32

(** %drandom(i)% draws a number at least 0 and less than %i%, and
    %drandomZZ32(x)% one at least 0 and less than %x%.  A draw depends only
    on the place in the tree of tasks of the task that draws and on how many
    draws that task made before it, so a program draws the same numbers at
    every schedule. **)
drandom(i: RR64): RR64
drandomZZ32(x: ZZ32): ZZ32

match(regex:FlatString,some:FlatString):Boolean
match(regex:String, some:String):Boolean

(** %char% converts an integer unicode code point into the
    corresponding %Char%, and raises %IntegerOverflow% for a code
    point outside 0 to 1114111. **)
char(a:ZZ32):Char

print(a: String):()
println(a: String): ()
errorPrint(a: String):()
errorPrintln(a: String): ()

print(a:Any):()
println(a:Any):()
errorPrint(a:Any):()
errorPrintln(a:Any):()
(** 0-argument versions handle passing of () to single-argument versions. **)
print():()
println():()
errorPrint():()
errorPrintln():()

forDigit(x:ZZ32, radix:ZZ32): Maybe[\Char\]
forDigit(x:ZZ32, radixString:String): Maybe[\Char\]

(** Convert string to arbitrary integral type.  String may contain
    leading - or +.  Valid radixes are 2,8,10,12, and 16.  No spaces
    may occur in the string, and it must have at least one digit.

    Right now we're oblivious to overflow!  This ought to be fixed.

    This ought to support arbitrary integer types, but right now
    there's no clean way to convert all the arithmetic to use a
    provided type without having an instance of that type in hand.
    Unsigned types in particular are a bit sticky.
 **)
strToInt(s: String, radix: ZZ32): ZZ32

(** Radix-10 digit conversion.  All caveats of the flexible-radix conversion above apply. *)
strToInt(s: String): ZZ32

strToFloat(s: String): RR64

(** opr // appends a single newline separator. **)
opr (x:Any)// : String

(** opr /// appends a double newline separator **)
opr (x:Any)/// : String

(** The following three functions are useful temporary hacks for
    debugging multi-threaded programs. **)
printThreadInfo(a:FlatString):()
printThreadInfo(a:String):()
printThreadInfo(a:RR64):()
printWithThread(a:FlatString):()
printWithThread(a:String):()
printlnWithThread(a:FlatString):()
printlnWithThread(a:String):()

(* time to get rid of this:
throwError(a:String):()
*)

opr SEQV(a:Any, b:Any):Boolean

opr XOR(a:Boolean, b:Boolean):Boolean
opr  OR(a:Boolean, b:Boolean):Boolean
opr AND(a:Boolean, b:Boolean):Boolean
opr  OR(a:Boolean, b:()->Boolean):Boolean
opr AND(a:Boolean, b:()->Boolean):Boolean
opr NOT(a:Boolean):Boolean
opr ->(a: Boolean, b:Boolean):Boolean
opr ->(a: Boolean, b:()->Boolean):Boolean
opr <->(a: Boolean, b:Boolean):Boolean
opr EQV(a: Boolean, b:Boolean):Boolean
opr NEQV(a: Boolean, b:Boolean):Boolean
opr OPLUS(a: Boolean, b:Boolean):Boolean
opr NAND(a: Boolean, b:Boolean):Boolean
opr NOR(a: Boolean, b:Boolean):Boolean
majority(a: Boolean, b: Boolean, c: Boolean):Boolean

(*)true : Boolean
(*)false : Boolean

opr +[\T extends Number\](x:T):T

opr =[\A,B\](t1:(A,B), t2:(A,B)): Boolean
opr <[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\]\](t1:(A,B), t2:(A,B)): Boolean
opr <=[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\]\](t1:(A,B), t2:(A,B)): Boolean
opr >[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\]\](t1:(A,B), t2:(A,B)): Boolean
opr >=[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\]\](t1:(A,B), t2:(A,B)): Boolean
opr CMP[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\]\](t1:(A,B), t2:(A,B)): Comparison
opr =[\A,B,C\](t1:(A,B,C), t2:(A,B,C)): Boolean
opr <[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\], C extends StandardPartialOrder[\C\]\](t1:(A,B,C), t2:(A,B,C)): Boolean
opr <=[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\], C extends StandardPartialOrder[\C\]\](t1:(A,B,C), t2:(A,B,C)): Boolean
opr >[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\], C extends StandardPartialOrder[\C\]\](t1:(A,B,C), t2:(A,B,C)): Boolean
opr >=[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\], C extends StandardPartialOrder[\C\]\](t1:(A,B,C), t2:(A,B,C)): Boolean
opr CMP[\A extends StandardPartialOrder[\A\], B extends StandardPartialOrder[\B\], C extends StandardPartialOrder[\C\]\](t1:(A,B,C), t2:(A,B,C)): Comparison


(*---------------------------- for Generators-of-Generators ---------------*)
switchDispatching(r : Boolean) : ()
dispatchingEnabled() : Boolean

trait SomeGenerator2 end  (* marking for GG *)

(* non-filtered GG *)
trait Generator2[\ E \]
  extends {Generator[\ Generator[\ E \] \], SomeGenerator2}
  abstract getter seed() : Generator[\ E \]

  generate2[\ R, L1, L2 \](q : ActualReduction[\ R, L1 \], r : ActualReduction[\ R, L2 \], f : E -> R) : R

  theorems[\R, L1, L2\]() : ZeroIndexed[\((ActualReduction[\ R, L1 \], ActualReduction[\ R, L2 \], E -> R)->Boolean, (ActualReduction[\ R, L1 \], ActualReduction[\ R, L2 \], E -> R)->R)\]

  (* this is just for internal use *)
  __generate2filtered[\ R, L1, L2 \](q : ActualReduction[\ R, L1 \], r : ActualReduction[\ R, L2 \], p : Generator[\E\] -> Condition[\()\], f : E -> R) : R

  theoremsFiltered[\R, L1, L2\]() : ZeroIndexed[\((ActualReduction[\ R, L1 \], ActualReduction[\ R, L2 \], Generator[\E\] -> Condition[\()\], E -> R)->Boolean, (ActualReduction[\ R, L1 \], ActualReduction[\ R, L2 \], Generator[\E\] -> Condition[\()\], E -> R)->R)\]

  filter(p: Generator[\ E \] -> Condition[\()\]): Generator2[\E\]
end

(*---------------------------Relational Predicates -------------------------*)
(* base of relational predicates condition *)
trait RelationalPredicateCondition[\E\] extends { Condition[\()\] }
  abstract relation() : (E, E) -> Boolean
  abstract target() : Generator[\ E \]
  cond[\G\](t: () -> G, e: () -> G) : G
end

(* Shortcut to create a relational predicate *)
relationalPredicate[\E\](relation : (E, E) -> Boolean) : Generator[\ E \] -> RelationalPredicateCondition[\ E \]


(*) Some random stuff related to arrays and the MCKPE benchmark

opr PREFIX_SUM(x: Array[\ZZ32,ZZ32\]): Array[\ZZ32,ZZ32\]
opr SUFFIX_SUM(x: Array[\ZZ32,ZZ32\]): Array[\ZZ32,ZZ32\]
(*) Scalar extension: an array of numbers and one number, either way round.
(*) The eight on an Array return the unsized Array[\T,I\]; the eight on a Matrix, after
(*) them, return the sized Matrix[\T,n,m\], as Matrix's scalar DOT and juxtaposition do, so
(*) a static checker keeps a matrix's rank and size.  A Vector's own functional + and -
(*) with a number return the sized Vector[\T,n\]; a Vector MIN or MAX a number still answers
(*) the unsized Array[\T,ZZ32\] to it.
opr +[\T extends { Number, AdditiveGroup[\T\] }, I extends Index\](x: Array[\T,I\], y: T): Array[\T,I\]
opr +[\T extends { Number, AdditiveGroup[\T\] }, I extends Index\](y: T, x: Array[\T,I\]): Array[\T,I\]
opr -[\T extends { Number, AdditiveGroup[\T\] }, I extends Index\](x: Array[\T,I\], y: T): Array[\T,I\]
(*) Scalar on the left: y - x is y - e for each element e of x, so 3 - [1 2] is [2 1].
(*) - is the only operator here whose two orders differ: +, MIN and MAX commute, and so do
(*) the scalar DOT and juxtaposition pairs of Vector and Matrix that this block follows.
opr -[\T extends { Number, AdditiveGroup[\T\] }, I extends Index\](y: T, x: Array[\T,I\]): Array[\T,I\]
opr MIN[\T extends { Number, StandardMin[\T\] }, I extends Index\](x: Array[\T,I\], y: T): Array[\T,I\]
opr MIN[\T extends { Number, StandardMin[\T\] }, I extends Index\](y: T, x: Array[\T,I\]): Array[\T,I\]
opr MAX[\T extends { Number, StandardMax[\T\] }, I extends Index\](x: Array[\T,I\], y: T): Array[\T,I\]
opr MAX[\T extends { Number, StandardMax[\T\] }, I extends Index\](y: T, x: Array[\T,I\]): Array[\T,I\]
opr +[\T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m\](me: Matrix[\T,n,m\], other: T): Matrix[\T,n,m\]
opr +[\T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m\](other: T, me: Matrix[\T,n,m\]): Matrix[\T,n,m\]
opr -[\T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m\](me: Matrix[\T,n,m\], other: T): Matrix[\T,n,m\]
opr -[\T extends { Number, MultiplicativeRing[\T\] }, nat n, nat m\](other: T, me: Matrix[\T,n,m\]): Matrix[\T,n,m\]
opr MIN[\T extends { Number, MultiplicativeRing[\T\], StandardMin[\T\] }, nat n, nat m\](me: Matrix[\T,n,m\], other: T): Matrix[\T,n,m\]
opr MIN[\T extends { Number, MultiplicativeRing[\T\], StandardMin[\T\] }, nat n, nat m\](other: T, me: Matrix[\T,n,m\]): Matrix[\T,n,m\]
opr MAX[\T extends { Number, MultiplicativeRing[\T\], StandardMax[\T\] }, nat n, nat m\](me: Matrix[\T,n,m\], other: T): Matrix[\T,n,m\]
opr MAX[\T extends { Number, MultiplicativeRing[\T\], StandardMax[\T\] }, nat n, nat m\](other: T, me: Matrix[\T,n,m\]): Matrix[\T,n,m\]


end
