(*******************************************************************************
    Copyright 2008,2009, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************)

api FortressBuiltin

(** The %builtinPrimitive% function is actually recognized as a special piece
    of built-in magic by the Fortress interpreter and, where its argument names a helper, by the compiler.  The %javaClass%
    argument names either a glue class, a Java Class which is a subclass of
    \texttt{com.sun.fortress.interpreter.glue.NativeApp}, which provides code
    for the closure which is used in place of the call to
    %builtinPrimitive% and which only the interpreter runs, or a helper, a public static method of a Java class of the package \texttt{com.sun.fortress.nativeHelpers}, written \texttt{com.sun.fortress.nativeHelpers.}\textit{Class}\texttt{.}\textit{method}, which both the interpreter and the compiled code call.  The interpreter loads a helper beside its glue classes: among the methods of that name it takes the one whose Java parameter and result types carry the declared types, %self% first, and it carries each value at its declared type.  The compiler, before type checking, rewrites the body into a call of the helper, which the type checker checks against the helper's Java signature.  A string under \texttt{com.sun.fortress.nativeHelpers} that names no such method is an error on both.  Meanwhile all the necessary type information,
    argument names, etc. must be declared here in Fortress-land.  For examples, see the end of this file.
    \revision{revival-native-helpers}{The argument names a glue class, which only the interpreter runs, or a static helper of \texttt{com.sun.fortress.nativeHelpers}, which both the interpreter and the compiled code call; and the package that defines the subclasses of the %NativeFn% classes is named as the implementation names it.}

    In practice, if you are extending the interpreter you will probably
    want to extend \texttt{com.sun.fortress.interpreter.glue.NativeFn0,1,2,3,4}
    or one of their subclasses defined in
    \texttt{com.sun.fortress.interpreter.glue.prim}.  These types are
    generally easier to work with, and the boilerplate packing and
    unpacking of values is done for you.
**)
builtinPrimitive[\T\](javaClass:String):T

trait Object extends Any
    getter ilkName(): String
    getter asString(): String                (* for normal use *)
    getter asDebugString(): String    (* for debugging; may contain more information *)
    getter asExprString(): String       (* when considered as Fortress expression, will equal self *)

    getter toString(): String                (* deprecated *)
end

value object RR32 extends { Number, StandardPartialOrder[\RR32\], StandardMinMax[\RR32\],
                            AdditiveGroup[\RR32\], MultiplicativeRing[\RR32\] }
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])
    (** returns true if the value is an IEEE NaN **)
    getter isNaN(): Boolean
    (** returns true if the value is an IEEE infinity **)
    getter isInfinite(): Boolean
    (** returns true if the value is a valid number (not NaN) **)
    getter isNumber(): Boolean
    (** returns true if the value is finite **)
    getter isFinite(): Boolean
    (** %check% returns %Just(its argument)% if it is finite, otherwise %Nothing%. **)
    getter check(): Maybe[\RR32\]
    (** %check_star% returns %Just(its argument)% if it is non-NaN, otherwise %Nothing%. **)
    getter check_star(): Maybe[\RR32\]
    (** obtain the raw bits of the IEEE floating-point representation of this value. **)
    getter rawBits():ZZ32
    (** obtain the sign bit of the IEEE floating-point representation of this value. **)
    getter signBit():ZZ32
    (** next higher IEEE float **)
    getter nextUp():RR32
    (** next lower IEEE float **)
    getter nextDown():RR32
    getter asRR64(): RR64
    opr |self| : RR32
    opr =(self, b:RR32):Boolean
    opr =(self, b:RR64):Boolean
    opr =/=(self, b:RR32):Boolean
    opr <(self, b:RR32):Boolean
    opr <=(self, b:RR32):Boolean
    opr >(self, b:RR32):Boolean
    opr >=(self, b:RR32):Boolean
    opr CMP(self, b:RR32):Comparison
    (** In case of NaN, %MIN% and %MAX% return a NaN, otherwise it respects the
        total order. **)
    opr MIN(self, b:RR32):RR32
    opr MAX(self, b:RR32):RR32
    opr MINMAX(self, b:RR32): (RR32,RR32)
    opr -(self):RR32
    opr +(self,b:RR32):RR32
    opr -(self,b:RR32):RR32
    opr DOT(self,b:RR32):RR32
    opr TIMES(self,b:RR32):RR32
    opr juxtaposition
         (self,b:RR32):RR32
    opr /(self,b:RR32):RR32
    opr SQRT(self):RR32
    opr PLUS_UP(self,b:RR32):RR32
    opr MINUS_UP(self,b:RR32):RR32
    opr DOT_UP(self,b:RR32):RR32
    opr SLASH_UP(self,b:RR32):RR32
    opr SQRT_UP(self):RR32
    opr PLUS_DOWN(self,b:RR32):RR32
    opr MINUS_DOWN(self,b:RR32):RR32
    opr DOT_DOWN(self,b:RR32):RR32
    opr SLASH_DOWN(self,b:RR32):RR32
    opr SQRT_DOWN(self):RR32
    opr IEEE_PLUS_UP(self,b:RR32):RR32
    opr IEEE_MINUS_UP(self,b:RR32):RR32
    opr IEEE_DOT_UP(self,b:RR32):RR32
    opr IEEE_SLASH_UP(self,b:RR32):RR32
    opr IEEE_PLUS_DOWN(self,b:RR32):RR32
    opr IEEE_MINUS_DOWN(self,b:RR32):RR32
    opr IEEE_DOT_DOWN(self,b:RR32):RR32
    opr IEEE_SLASH_DOWN(self,b:RR32):RR32
    opr ^(self, b:RR64):RR64
    opr ^(self, b:AnyIntegral):RR32
    floor(self):RR32
    opr |\self/| : ZZ64
    ceiling(self):RR32
    opr |/self\| : ZZ64
    truncate(self):ZZ64
    round(self):ZZ64
    opr ^(self, b:RR32):RR32
    (** %MINNUM% and %MAXNUM% return a numeric result where possible (avoiding NaN).
        Note that %MINNUM% and %MAX% form a lattice with NaN at the top, and
        that %MAXNUM% and %MIN% form a lattice with NaN at the bottom.  **)
    opr MINNUM(self, b:RR32):RR32
    opr MAXNUM(self, b:RR32):RR32
    (** %MINNUMMAX% pairs %MINNUM% with %MAX%, a NaN last, and %MINMAXNUM% pairs
        %MIN% with %MAXNUM%, a NaN first: the ordered pair of each lattice. **)
    opr MINNUMMAX(self, b:RR32):(RR32,RR32)
    opr MINMAXNUM(self, b:RR32):(RR32,RR32)
end

value object NN32 extends { AnyIntegral, Integral[\NN32\] }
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
    getter bitsAsZZ32(): ZZ32
    getter asRR64(): RR64
    opr |self| : NN32
    opr =(self, b:NN32):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:ZZ):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:NN64):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr <(self, b:NN32):Boolean
    opr >(self, b:NN32):Boolean
    opr >=(self, b:NN32):Boolean
    opr <=(self, b:NN32):Boolean
    opr CMP(self, b:NN32): TotalComparison
    opr MIN(self, other:NN32): NN32
    opr MAX(self, other:NN32): NN32
    opr MINMAX(self, other:NN32): (NN32, NN32)
    opr MINNUM(self, other:NN32): NN32
    opr MAXNUM(self, other:NN32): NN32
    floorAverage(self, other:NN32): NN32
    ceilingAverage(self, other:NN32): NN32
    opr -(self):NN32
    opr DOTMINUS(self):NN32
    opr BOXMINUS(self):NN32
    opr +(self,b:NN32):NN32
    opr DOTPLUS(self,b:NN32):NN32
    opr BOXPLUS(self,b:NN32):NN32
    opr -(self,b:NN32):NN32
    opr DOTMINUS(self,b:NN32):NN32
    opr BOXMINUS(self,b:NN32):NN32
    opr DOT(self,b:NN32):NN32
    opr TIMES(self,b:NN32):NN32
    opr juxtaposition(self,b:NN32):NN32
    opr DOTTIMES(self,b:NN32):NN32
    opr BOXDOT(self,b:NN32):NN32
    opr BOXTIMES(self,b:NN32):NN32
    opr DIV(self,b:NN32):NN32
    opr REM(self,b:NN32):NN32
    opr MOD(self,b:NN32):NN32
    opr GCD(self,b:NN32):NN32
    opr LCM(self,b:NN32):NN32
    opr CHOOSE(self,b:NN32):NN32
    opr BITAND(self,b:NN32):NN32
    opr BITOR(self,b:NN32):NN32
    opr BITXOR(self,b:NN32):NN32
    opr LSHIFT(self,b:ZZ32):NN32
    opr LSHIFT(self,b:AnyIntegral):NN32
    opr RSHIFT(self,b:ZZ32):NN32
    opr RSHIFT(self,b:AnyIntegral):NN32
    opr <<<(self,b:ZZ32):NN32
    opr <<<(self,b:AnyIntegral):NN32
    opr BITNOT(self):NN32
    opr ^(self, b:ZZ32):NN32
    opr ^(self, b:AnyIntegral):NN32
    opr /(self, other:NN32):QQ
    numerator(self): ZZ
    widen(self):NN64
    partitionL(self):NN32
    signed(self):ZZ32
    narrow(self):NN32
    unsigned(self):NN32
    big(self):ZZ
end

value object ZZ8 extends { AnyIntegral, Integral[\ZZ8\] }
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter bitsAsNN8(): NN8
    getter asRR64(): RR64
    opr |self| : ZZ8
    opr =(self, b:ZZ8):Boolean
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:ZZ):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:RR64):Boolean
    opr <(self, b:ZZ8):Boolean
    opr >(self, b:ZZ8):Boolean
    opr >=(self, b:ZZ8):Boolean
    opr <=(self, b:ZZ8):Boolean
    opr CMP(self, b:ZZ8): TotalComparison
    opr MIN(self, other:ZZ8): ZZ8
    opr MAX(self, other:ZZ8): ZZ8
    opr MINMAX(self, other:ZZ8): (ZZ8, ZZ8)
    opr MINNUM(self, other:ZZ8): ZZ8
    opr MAXNUM(self, other:ZZ8): ZZ8
    floorAverage(self, other:ZZ8): ZZ8
    ceilingAverage(self, other:ZZ8): ZZ8
    opr -(self):ZZ8
    opr DOTMINUS(self):ZZ8
    opr BOXMINUS(self):ZZ8
    opr +(self,b:ZZ8):ZZ8
    opr DOTPLUS(self,b:ZZ8):ZZ8
    opr BOXPLUS(self,b:ZZ8):ZZ8
    opr -(self,b:ZZ8):ZZ8
    opr DOTMINUS(self,b:ZZ8):ZZ8
    opr BOXMINUS(self,b:ZZ8):ZZ8
    opr DOT(self,b:ZZ8):ZZ8
    opr TIMES(self,b:ZZ8):ZZ8
    opr juxtaposition(self,b:ZZ8):ZZ8
    opr DOTTIMES(self,b:ZZ8):ZZ8
    opr BOXDOT(self,b:ZZ8):ZZ8
    opr BOXTIMES(self,b:ZZ8):ZZ8
    opr DIV(self,b:ZZ8):ZZ8
    opr REM(self,b:ZZ8):ZZ8
    opr MOD(self,b:ZZ8):ZZ8
    opr GCD(self,b:ZZ8):ZZ8
    opr LCM(self,b:ZZ8):ZZ8
    opr CHOOSE(self,b:ZZ8):ZZ8
    opr BITAND(self,b:ZZ8):ZZ8
    opr BITOR(self,b:ZZ8):ZZ8
    opr BITXOR(self,b:ZZ8):ZZ8
    opr LSHIFT(self,b:ZZ32):ZZ8
    opr LSHIFT(self,b:AnyIntegral):ZZ8
    opr RSHIFT(self,b:ZZ32):ZZ8
    opr RSHIFT(self,b:AnyIntegral):ZZ8
    opr <<<(self,b:ZZ32):ZZ8
    opr <<<(self,b:AnyIntegral):ZZ8
    opr BITNOT(self):ZZ8
    opr ^(self, b:ZZ32):ZZ8
    opr ^(self, b:AnyIntegral):ZZ8
    opr /(self, other:ZZ8):QQ
    numerator(self): ZZ
end

value object ZZ16 extends { AnyIntegral, Integral[\ZZ16\] }
    coerce(x: ZZ8)
    coerce(x: NN8)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter bitsAsNN16(): NN16
    getter asRR64(): RR64
    opr |self| : ZZ16
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:ZZ8):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:ZZ):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:RR64):Boolean
    opr <(self, b:ZZ16):Boolean
    opr >(self, b:ZZ16):Boolean
    opr >=(self, b:ZZ16):Boolean
    opr <=(self, b:ZZ16):Boolean
    opr CMP(self, b:ZZ16): TotalComparison
    opr MIN(self, other:ZZ16): ZZ16
    opr MAX(self, other:ZZ16): ZZ16
    opr MINMAX(self, other:ZZ16): (ZZ16, ZZ16)
    opr MINNUM(self, other:ZZ16): ZZ16
    opr MAXNUM(self, other:ZZ16): ZZ16
    floorAverage(self, other:ZZ16): ZZ16
    ceilingAverage(self, other:ZZ16): ZZ16
    opr -(self):ZZ16
    opr DOTMINUS(self):ZZ16
    opr BOXMINUS(self):ZZ16
    opr +(self,b:ZZ16):ZZ16
    opr DOTPLUS(self,b:ZZ16):ZZ16
    opr BOXPLUS(self,b:ZZ16):ZZ16
    opr -(self,b:ZZ16):ZZ16
    opr DOTMINUS(self,b:ZZ16):ZZ16
    opr BOXMINUS(self,b:ZZ16):ZZ16
    opr DOT(self,b:ZZ16):ZZ16
    opr TIMES(self,b:ZZ16):ZZ16
    opr juxtaposition(self,b:ZZ16):ZZ16
    opr DOTTIMES(self,b:ZZ16):ZZ16
    opr BOXDOT(self,b:ZZ16):ZZ16
    opr BOXTIMES(self,b:ZZ16):ZZ16
    opr DIV(self,b:ZZ16):ZZ16
    opr REM(self,b:ZZ16):ZZ16
    opr MOD(self,b:ZZ16):ZZ16
    opr GCD(self,b:ZZ16):ZZ16
    opr LCM(self,b:ZZ16):ZZ16
    opr CHOOSE(self,b:ZZ16):ZZ16
    opr BITAND(self,b:ZZ16):ZZ16
    opr BITOR(self,b:ZZ16):ZZ16
    opr BITXOR(self,b:ZZ16):ZZ16
    opr LSHIFT(self,b:ZZ32):ZZ16
    opr LSHIFT(self,b:AnyIntegral):ZZ16
    opr RSHIFT(self,b:ZZ32):ZZ16
    opr RSHIFT(self,b:AnyIntegral):ZZ16
    opr <<<(self,b:ZZ32):ZZ16
    opr <<<(self,b:AnyIntegral):ZZ16
    opr BITNOT(self):ZZ16
    opr ^(self, b:ZZ32):ZZ16
    opr ^(self, b:AnyIntegral):ZZ16
    opr /(self, other:ZZ16):QQ
    numerator(self): ZZ
end

value object NN8 extends { AnyIntegral, Integral[\NN8\] }
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter bitsAsZZ8(): ZZ8
    getter asRR64(): RR64
    opr |self| : NN8
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN16):Boolean
    opr =(self, b:NN32):Boolean
    opr =(self, b:NN64):Boolean
    opr =(self, b:ZZ16):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:ZZ):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:RR64):Boolean
    opr <(self, b:NN8):Boolean
    opr >(self, b:NN8):Boolean
    opr >=(self, b:NN8):Boolean
    opr <=(self, b:NN8):Boolean
    opr CMP(self, b:NN8): TotalComparison
    opr MIN(self, other:NN8): NN8
    opr MAX(self, other:NN8): NN8
    opr MINMAX(self, other:NN8): (NN8, NN8)
    opr MINNUM(self, other:NN8): NN8
    opr MAXNUM(self, other:NN8): NN8
    floorAverage(self, other:NN8): NN8
    ceilingAverage(self, other:NN8): NN8
    opr -(self):NN8
    opr DOTMINUS(self):NN8
    opr BOXMINUS(self):NN8
    opr +(self,b:NN8):NN8
    opr DOTPLUS(self,b:NN8):NN8
    opr BOXPLUS(self,b:NN8):NN8
    opr -(self,b:NN8):NN8
    opr DOTMINUS(self,b:NN8):NN8
    opr BOXMINUS(self,b:NN8):NN8
    opr DOT(self,b:NN8):NN8
    opr TIMES(self,b:NN8):NN8
    opr juxtaposition(self,b:NN8):NN8
    opr DOTTIMES(self,b:NN8):NN8
    opr BOXDOT(self,b:NN8):NN8
    opr BOXTIMES(self,b:NN8):NN8
    opr DIV(self,b:NN8):NN8
    opr REM(self,b:NN8):NN8
    opr MOD(self,b:NN8):NN8
    opr GCD(self,b:NN8):NN8
    opr LCM(self,b:NN8):NN8
    opr CHOOSE(self,b:NN8):NN8
    opr BITAND(self,b:NN8):NN8
    opr BITOR(self,b:NN8):NN8
    opr BITXOR(self,b:NN8):NN8
    opr LSHIFT(self,b:ZZ32):NN8
    opr LSHIFT(self,b:AnyIntegral):NN8
    opr RSHIFT(self,b:ZZ32):NN8
    opr RSHIFT(self,b:AnyIntegral):NN8
    opr <<<(self,b:ZZ32):NN8
    opr <<<(self,b:AnyIntegral):NN8
    opr BITNOT(self):NN8
    opr ^(self, b:ZZ32):NN8
    opr ^(self, b:AnyIntegral):NN8
    opr /(self, other:NN8):QQ
    numerator(self): ZZ
end

value object NN16 extends { AnyIntegral, Integral[\NN16\] }
    coerce(x: NN8)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    getter asZZ8(): ZZ8
    getter asZZ16(): ZZ16
    getter asNN8(): NN8
    getter asNN16(): NN16
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asNN32(): NN32
    getter asNN64(): NN64
    getter asZZ(): ZZ
    getter bitsAsZZ16(): ZZ16
    getter asRR64(): RR64
    opr |self| : NN16
    opr =(self, b:NN16):Boolean
    opr =(self, b:NN8):Boolean
    opr =(self, b:NN32):Boolean
    opr =(self, b:NN64):Boolean
    opr =(self, b:ZZ32):Boolean
    opr =(self, b:ZZ64):Boolean
    opr =(self, b:ZZ):Boolean
    opr =(self, b:QQ):Boolean
    opr =(self, b:RR64):Boolean
    opr <(self, b:NN16):Boolean
    opr >(self, b:NN16):Boolean
    opr >=(self, b:NN16):Boolean
    opr <=(self, b:NN16):Boolean
    opr CMP(self, b:NN16): TotalComparison
    opr MIN(self, other:NN16): NN16
    opr MAX(self, other:NN16): NN16
    opr MINMAX(self, other:NN16): (NN16, NN16)
    opr MINNUM(self, other:NN16): NN16
    opr MAXNUM(self, other:NN16): NN16
    floorAverage(self, other:NN16): NN16
    ceilingAverage(self, other:NN16): NN16
    opr -(self):NN16
    opr DOTMINUS(self):NN16
    opr BOXMINUS(self):NN16
    opr +(self,b:NN16):NN16
    opr DOTPLUS(self,b:NN16):NN16
    opr BOXPLUS(self,b:NN16):NN16
    opr -(self,b:NN16):NN16
    opr DOTMINUS(self,b:NN16):NN16
    opr BOXMINUS(self,b:NN16):NN16
    opr DOT(self,b:NN16):NN16
    opr TIMES(self,b:NN16):NN16
    opr juxtaposition(self,b:NN16):NN16
    opr DOTTIMES(self,b:NN16):NN16
    opr BOXDOT(self,b:NN16):NN16
    opr BOXTIMES(self,b:NN16):NN16
    opr DIV(self,b:NN16):NN16
    opr REM(self,b:NN16):NN16
    opr MOD(self,b:NN16):NN16
    opr GCD(self,b:NN16):NN16
    opr LCM(self,b:NN16):NN16
    opr CHOOSE(self,b:NN16):NN16
    opr BITAND(self,b:NN16):NN16
    opr BITOR(self,b:NN16):NN16
    opr BITXOR(self,b:NN16):NN16
    opr LSHIFT(self,b:ZZ32):NN16
    opr LSHIFT(self,b:AnyIntegral):NN16
    opr RSHIFT(self,b:ZZ32):NN16
    opr RSHIFT(self,b:AnyIntegral):NN16
    opr <<<(self,b:ZZ32):NN16
    opr <<<(self,b:AnyIntegral):NN16
    opr BITNOT(self):NN16
    opr ^(self, b:ZZ32):NN16
    opr ^(self, b:AnyIntegral):NN16
    opr /(self, other:NN16):QQ
    numerator(self): ZZ
end

value object Boolean
    extends { Condition[\()\], StandardTotalOrder[\Boolean\] }
end

value object Char extends { StandardTotalOrder[\Char\] }
    (** %char.codePoint% converts %char% to the equivalent integer code point.
        It is always the case that %c = char(c.codePoint())% for %c : Char%. **)
    getter codePoint(): ZZ32

    (** |c| means the same as %c.ord()%; it's unclear if this is
        actually a good idea, and we solicit feedback on the subject. **)
    opr |self| : ZZ32

    (** Ordering respects %codePoint%. **)
    opr =(self, other:Char): Boolean
    opr <(self, other:Char): Boolean
    opr SIMEQ(self, other:Char): Boolean
    opr NSIMEQ(self, other:Char): Boolean
    opr LNSIM(self, other:Char): Boolean
    opr LESSSIM(self, other:Char): Boolean
    opr GNSIM(self, other:Char): Boolean
    opr GTRSIM(self, other:Char): Boolean

    (* The following methods have the same behavior as the methods in Java
       Character class, except for methods digit and forDigit.  These two
       particular methods deviate from Java Character class when it gets
       argument radix = 12.  For radix 12, the digits are "0123456789xe"
       instead of "0123456789ab". *)
    (* javaDigit(self, radix:ZZ32): ZZ32 *)
    digit(self): Maybe[\ZZ32\] (* radix 10 *)
    digit(self, radix:ZZ32): Maybe[\ZZ32\]
    getDirectionality(self): ZZ32
    getNumericValue(self): ZZ32
    getType(self): ZZ32
    isDefined(self): Boolean
    isDigit(self): Boolean
    isFortressIdentifierPart(self): Boolean
    isFortressIdentifierStart(self): Boolean
    isHighSurrogate(self): Boolean
    isIdentifierIgnorable(self): Boolean
    isISOControl(self): Boolean
    isJavaIdentifierPart(self): Boolean
    isJavaIdentifierStart(self): Boolean
    isLetter(self): Boolean
    isLetterOrDigit(self): Boolean
    isLowerCase(self): Boolean
    isLowSurrogate(self): Boolean
    isMirrored(self): Boolean
    isSpaceChar(self): Boolean
    isSupplementaryCodePoint(self): Boolean
    isSurrogatePair(self, low: Char): Boolean
    isTitleCase(self): Boolean
    isUnicodeIdentifierPart(self): Boolean
    isUnicodeIdentifierStart(self): Boolean
    isUpperCase(self): Boolean
    isValidCodePoint(self): Boolean
    isWhitespace(self): Boolean
    toLowerCase(self): Char
    toTitleCase(self): Char
    toUpperCase(self): Char
end

(*) Character properties
characterMinSupplementaryCodePoint: ZZ32
characterMinRadix: ZZ32
characterMaxRadix: ZZ32

(*) Character categories, which getType answers
characterUnassigned: ZZ32
characterUppercaseLetter: ZZ32
characterLowercaseLetter: ZZ32
characterTitlecaseLetter: ZZ32
characterModifierLetter: ZZ32
characterOtherLetter: ZZ32
characterNonSpacingMark: ZZ32
characterEnclosingMark: ZZ32
characterCombiningSpacingMark: ZZ32
characterDecimalDigitNumber: ZZ32
characterLetterNumber: ZZ32
characterOtherNumber: ZZ32
characterSpaceSeparator: ZZ32
characterLineSeparator: ZZ32
characterParagraphSeparator: ZZ32
characterControl: ZZ32
characterFormat: ZZ32
characterPrivateUse: ZZ32
characterSurrogate: ZZ32
characterDashPunctuation: ZZ32
characterStartPunctuation: ZZ32
characterEndPunctuation: ZZ32
characterConnectorPunctuation: ZZ32
characterOtherPunctuation: ZZ32
characterMathSymbol: ZZ32
characterCurrencySymbol: ZZ32
characterModifierSymbol: ZZ32
characterOtherSymbol: ZZ32
characterInitialQuotePunctuation: ZZ32
characterFinalQuotePunctuation: ZZ32

(*) Character directionality, which getDirectionality answers
characterDirectionalityUndefined: ZZ32
characterDirectionalityLeftToRight: ZZ32
characterDirectionalityRightToLeft: ZZ32
characterDirectionalityRightToLeftArabic: ZZ32
characterDirectionalityEuropeanNumber: ZZ32
characterDirectionalityEuropeanNumberSeparator: ZZ32
characterDirectionalityEuropeanNumberTerminator: ZZ32
characterDirectionalityArabicNumber: ZZ32
characterDirectionalityCommonNumberSeparator: ZZ32
characterDirectionalityNonspacingMark: ZZ32
characterDirectionalityBoundaryNeutral: ZZ32
characterDirectionalityParagraphSeparator: ZZ32
characterDirectionalitySegmentSeparator: ZZ32
characterDirectionalityWhitespace: ZZ32
characterDirectionalityOtherNeutrals: ZZ32
characterDirectionalityLeftToRightEmbedding: ZZ32
characterDirectionalityLeftToRightOverride: ZZ32
characterDirectionalityRightToLeftEmbedding: ZZ32
characterDirectionalityRightToLeftOverride: ZZ32
characterDirectionalityPopDirectionalFormat: ZZ32
characterDirectionalityLeftToRightIsolate: ZZ32
characterDirectionalityRightToLeftIsolate: ZZ32
characterDirectionalityFirstStrongIsolate: ZZ32
characterDirectionalityPopDirectionalIsolate: ZZ32

object Thread[\T\](fcn:()->T)
    val():T
    ready():Boolean
    wait():()
    stop():()
end

abort():()

end
