(* A program's own 128-bit integer, declared as the library declares ZZ64: a value object below Integral, its operators, its order, and its coercions from the narrower integers and from numerals. *)
api UserZZ128

value object ZZ128(hi: ZZ64, lo: NN64) extends { Integral[\ZZ128\] }
    coerce(x: ZZ8)
    coerce(x: ZZ16)
    coerce(x: NN8)
    coerce(x: NN16)
    coerce(x: ZZ32)
    coerce(x: NN32)
    coerce(x: ZZ64)
    coerce(x: NN64)
    coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 2^127 }
    getter zero(): ZZ128
    getter one(): ZZ128
    getter minimum(): ZZ128
    getter maximum(): ZZ128
    getter asString(): String
    getter asZZ(): ZZ
    getter asZZ32(): ZZ32
    getter asZZ64(): ZZ64
    getter asRR64(): RR64
    numerator(self): ZZ
    opr |self| : ZZ128
    opr =(self, b: ZZ128): Boolean
    opr <(self, b: ZZ128): Boolean
    opr >(self, b: ZZ128): Boolean
    opr >=(self, b: ZZ128): Boolean
    opr <=(self, b: ZZ128): Boolean
    opr CMP(self, b: ZZ128): TotalComparison
    opr MIN(self, b: ZZ128): ZZ128
    opr MAX(self, b: ZZ128): ZZ128
    opr MINMAX(self, b: ZZ128): (ZZ128, ZZ128)
    opr -(self): ZZ128
    opr DOTMINUS(self): ZZ128
    opr BOXMINUS(self): ZZ128
    opr +(self, b: ZZ128): ZZ128
    opr DOTPLUS(self, b: ZZ128): ZZ128
    opr BOXPLUS(self, b: ZZ128): ZZ128
    opr -(self, b: ZZ128): ZZ128
    opr DOTMINUS(self, b: ZZ128): ZZ128
    opr BOXMINUS(self, b: ZZ128): ZZ128
    opr DOT(self, b: ZZ128): ZZ128
    opr TIMES(self, b: ZZ128): ZZ128
    opr juxtaposition(self, b: ZZ128): ZZ128
    opr DOTTIMES(self, b: ZZ128): ZZ128
    opr BOXDOT(self, b: ZZ128): ZZ128
    opr BOXTIMES(self, b: ZZ128): ZZ128
    opr DIV(self, b: ZZ128): ZZ128
    opr REM(self, b: ZZ128): ZZ128
    opr MOD(self, b: ZZ128): ZZ128
    opr GCD(self, b: ZZ128): ZZ128
    opr LCM(self, b: ZZ128): ZZ128
    opr CHOOSE(self, b: ZZ128): ZZ128
    opr BITAND(self, b: ZZ128): ZZ128
    opr BITOR(self, b: ZZ128): ZZ128
    opr BITXOR(self, b: ZZ128): ZZ128
    opr LSHIFT(self, b: AnyIntegral): ZZ128
    opr RSHIFT(self, b: AnyIntegral): ZZ128
    opr BITNOT(self): ZZ128
    opr ^(self, b: AnyIntegral): ZZ128
    opr /(self, b: ZZ128): QQ
end

checked128(z: ZZ): ZZ128
end
