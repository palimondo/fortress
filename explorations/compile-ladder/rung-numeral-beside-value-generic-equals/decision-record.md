<!-- The passages of the specification that the rule for a numeral beside a value and the generic = of the library change, each before and after, with the reason, the words that differ from the probe's proposal, and the way back. -->

# Decision record: a numeral beside a value, and the general `=`

The two entries of Appendix I are `revival-numeral-beside` and `revival-generic-equals`. The proposals are sections 8 and 14 of `explorations/perf-probes/generic-equals/REPORT.md`; "item" below is an item of its section 8.

## 1. The reason

- **A numeral beside a value.** The curator's rule, P-173: beside a value a numeral takes the value's type, in every call. A value counts only where the declaration takes both at one type: his answer of 23 December 2026 to item 715 of the review queue, the second of the two ways of `REPORT.md` section 14.
- **The general `=`.** His decision P-165: each type's own `=`, plus conversion, and one generic `=` beside them.

## 2. The passages, before and after

### 2.1 The effect of `revival-asfloat` (item 7)

`Specification/appendices/changes.tex:3130-3140`

Before (line 3130 of the base):

```tex
Two numbers of different types compare by \EXP{=} where a coercion carries one
into the other: for each of the library's forty-one coercions between number
types, the type converted to declares \EXP{=} at the type converted from, and
that type declares \EXP{=} at the first, each converting the narrower operand as
the coercion does.
The library's fifteen coercions from the two numeral types have no such pairs,
since no value of a numeral type exists when a program runs
(\secref{revival-numerals}).
Two numbers of different types that no coercion joins, as a \EXP{\mathbb{Q}}
and an \EXP{\mathbb{R}64}, compare by the library's fallback \EXP{=} over
\TYP{Any}, which answers \EXP{a \sequiv b}; a program that means their values
writes the conversion, \EXP{x.\VAR{asRR64} = y}.
```

After:

```tex
Two numbers of different types compare by \EXP{=} at the narrowest type into
which both are converted, by that type's own \EXP{=}: a \EXP{\mathbb{Z}8} and an
\EXP{\mathbb{N}8} at \EXP{\mathbb{Z}16} (\secref{revival-generic-equals}).
\Library\ declare no \EXP{=} between two number types, and their general
\EXP{=} is generic,
\EXP{\KWD{opr}\;=\llbracket{}T\rrbracket(a\COLON{}T, b\COLON{}T)}, with the
answer \EXP{a \sequiv b}.
Where no type takes both, as for a \EXP{\mathbb{Q}} and an \EXP{\mathbb{R}64}, or
for an \EXP{\mathbb{R}64} and a \EXP{\mathbb{Z}64}, \VAR{T} is its bound and the
answer is \VAR{false}; a program that means their values writes the conversion,
\EXP{x.\VAR{asRR64} = y}.
```

### 2.2 The same effect, its next sentence

`Specification/appendices/changes.tex:3142-3143`

Before (line 3143 of the base):

```tex
(\secref{equivalence}), so that fallback answers \VAR{false} for them, on the
interpreter as in the compiled code's helper.
```

After:

```tex
(\secref{equivalence}), so the general \EXP{=} answers \VAR{false} for them, on
the interpreter as in the compiled code's helper.
```

### 2.3 The same effect, its last sentence, with the callout

`Specification/appendices/changes.tex:3145-3149`

Before (line 3146 of the base):

```tex
the fallback.
```

After:

```tex
the general \EXP{=}.
\revision{revival-generic-equals}{The passage said that \library\ declare an
\EXP{=} at both types of each of their forty-one coercions between number types,
and that two numbers of other types compare by a fallback \EXP{=} over
\TYP{Any}.}
```

### 2.4 The effect of `revival-numeral-type`: beside an integer value (section 14)

`Specification/appendices/changes.tex:4208-4210`

Before (line 4205 of the base):

```tex
A numeral beside a value of an integer type is converted to that type where no
declaration of the operator is applicable to the two without coercion, or where
the one that is applicable is less specific than that type's own
(\secref{revival-numerals}), and that
type's own declaration of the operator is then the most specific
```

After:

```tex
A numeral beside a value of an integer type has that type where the operator
takes both at one type (\secref{coercion}), and that type's own declaration of
the operator is then the most specific
```

### 2.5 The same effect: a numeral exponent (section 14), with the callout

`Specification/appendices/changes.tex:4218-4223`

Before (line 4217 of the base):

```tex
declarations over \EXP{\mathbb{Z}32} and \TYP{AnyIntegral}.
```

After:

```tex
declarations over \EXP{\mathbb{Z}32} and \TYP{AnyIntegral}, and beside a base of
type \EXP{\mathbb{R}64} or \EXP{\mathbb{R}32} it has the base's type.
\revision{revival-numeral-beside}{The passage said that a numeral beside a value
of an integer type is converted to that type only where no declaration fits the
two without coercion or where the one that does is less specific than that
type's own, and said nothing of an exponent beside a floating-point base.}
```

### 2.6 The same effect: the general `=/=` (item 8)

`Specification/appendices/changes.tex:4233-4234`

Before (line 4227 of the base):

```tex
not to the top-level declaration of \EXP{\neq}, whose parameters are of type
\TYP{Any} and which the numeral fits at its default; so \EXP{u \neq 0} is
```

After:

```tex
not to the top-level declaration of \EXP{\neq}, which is generic; so
\EXP{u \neq 0} is
```

### 2.7 The same effect: the callout of item 8

`Specification/appendices/changes.tex:4238-4239`, new text

After:

```tex
\revision{revival-generic-equals}{The passage named a top-level declaration
of \EXP{\neq} whose parameters are of type \TYP{Any}.}
```

### 2.8 The rationale of `revival-numerals` (section 14)

`Specification/appendices/changes.tex:5728-5730`, new text

After:

```tex
It decided on 22~December 2026 that beside a value which the declaration takes
at the same type a numeral has the value's type, so that this rule holds only
where no such value stands beside it (\secref{revival-numeral-beside}).
```

### 2.9 The effect of `revival-numerals`: the general `=` (item 9)

`Specification/appendices/changes.tex:5906-5911`

Before (line 5895 of the base):

```tex
parameter type the numeral's own coercion converts it, and not to the top-level
\EXP{=} of \library, whose parameters are of type \TYP{Any} and which the
numeral fits at its default: at a call a numeral goes to the most specific
declaration that takes it (\secref{coercion}).
```

After:

```tex
parameter type the numeral's own coercion converts it, and not to the general
\EXP{=} of \library, which is generic: beside a value a numeral has the value's
type (\secref{coercion}).
\revision{revival-numeral-beside}{The passage named a top-level \EXP{=} whose
parameters are of type \TYP{Any}, and the rule that a numeral goes to the most
specific declaration that takes it.}
```

### 2.10 The same effect: `c = 0` at `RR32` (item 10)

`Specification/appendices/changes.tex:5926-5927`

Before (line 5913 of the base):

```tex
\EXP{c \neq 0}, and refuses \EXP{c = 0} too, since the \EXP{=} of
\TYP{Equality} and the one at \EXP{\mathbb{R}64} each apply to it only by
coercion and neither is more specific, while \EXP{c = c} compiles and
overflows the stack when it runs
```

After:

```tex
\EXP{c \neq 0}, while \EXP{c = 0} and \EXP{c = c} compile and overflow the stack
when they run
```

### 2.11 The same effect: a value typed `Any`, and a type parameter without a bound (items 11 and 12)

`Specification/appendices/changes.tex:5940-5950`

Before (line 5929 of the base):

```tex
Both implementations leave a numeral at a declaration whose parameter is a type
parameter declared without a bound, which they instantiate at the numeral's
default, where another declaration, more specific, is reached by the numeral's
own coercion: of \EXP{g\llbracket{}T\rrbracket(x\COLON{}T)} and
\EXP{g(x\COLON\mathbb{N}32)}, the call \EXP{g(5)} invokes the first, where the
text gives the second (row~1017 of the revival's gap ledger; the expected
failure \nolinkurl{ProjectFortress/tests/XXXNumeralBesideTypeParameterWalk.fss}
asserts the second).
```

After:

```tex
The compiled path converts no number typed \TYP{Any}, \TYP{Number} or a type
parameter: for an \VAR{a} of such a type that holds a \EXP{\mathbb{Z}64},
\EXP{a = i} for an \VAR{i} of type \EXP{\mathbb{Z}32} and of its value is
\VAR{false}, and the interpreter answers \VAR{true}.
\revision{revival-generic-equals}{Until this change the compiled path answered
\VAR{true} for \EXP{a = i} too, by one of the declarations of \EXP{=} between
two number types that \library\ no longer have.}
\revision{revival-numeral-beside}{Two departures are gone: the compiled type
checker refused \EXP{c = 0} above, and both implementations left \EXP{g(5)} at
\EXP{g\llbracket{}T\rrbracket(x\COLON{}T)} beside
\EXP{g(x\COLON\mathbb{N}32)}, where the text gives the second.}
```

### 2.12 A numeral at a call, before the paragraph on its default (section 8, item 1, with section 14)

`Specification/basic/conversions-coercions.tex:123-152`, new text

After:

```tex
A numeral that stands beside a value in a call has the value's type, where that
type takes the numeral: the type of the nearest argument on the numeral's left
that is no numeral, and only where none on its left takes it, of the nearest on
its right.
A type takes a numeral that its coercion from the numeral's type converts, so
\EXP{\mathbb{Z}8} takes no 300; a type that declares no such coercion takes one
at the narrowest type above it that takes it.
The value counts only where the declaration that the call so invokes takes it
and the numeral at one type: at two parameters of one type, or at \KWD{self}
and at a parameter of the type that declares the method or of a type below it;
where it does not count, the next nearest such value is tried.
So the 10 of \EXP{10^{n}} has its default for an \VAR{n} of any integer type,
since a power takes such an exponent at \TYP{AnyIntegral}; and the 1 of
\EXP{1 \OPR{LSHIFT} n} for an \VAR{n} of type \EXP{\mathbb{Z}64} is a
\EXP{\mathbb{Z}64}, since that type takes a shift's count at itself.
An argument whose static type is \TYP{Any}, \TYP{Object}, \TYP{Number} or a type
parameter fixes no type.
The call invokes the declaration that it would invoke with a value of that type
in the numeral's place, and the numeral is converted once, from its exact value,
into the type of its parameter there.
So of \EXP{f(a\COLON\mathbb{Z}64, b\COLON\mathbb{Z}64)} and
\EXP{f(a\COLON\mathbb{Z}64, b\COLON\mathbb{Z}32)}, the call \EXP{f(n, 7)} for an
\VAR{n} of type \EXP{\mathbb{Z}64} invokes the first.
Where no such value stands beside the numeral, or where the parameter type of
both is wider than the value's type, as \TYP{Any} is, the numeral is read as
follows.
\revision{revival-numeral-beside}{Until 22~December 2026 this section read a
numeral at a call alike whether or not a value stood beside it: the most
specific declaration that takes it, by its default or its own coercion.}

```

### 2.13 The order of the declarations (item 2)

`Specification/basic/conversions-coercions.tex:577-580`, new text

After:

```tex
A numeral beside a value stands at that value's type before this order applies
(\secref{coercion}), so that no coercion is counted for it.
\revision{revival-numeral-beside}{This sentence is new: beside a value a numeral
has the value's type, where the declaration takes both at one type.}
```

### 2.14 The two sets of the resolution (item 3)

`Specification/basic/conversions-coercions.tex:659-661`, new text

After:

```tex
In $\Sigma$ and $\Sigma'$, a numeral that stands beside a value counts as an
argument of the value's type (\secref{coercion}).
\revision{revival-numeral-beside}{This sentence is new.}
```

### 2.15 The places that fix a type (item 6)

`Specification/basic/expressions/literals.tex:232-236`, new text

After:

```tex
A value beside the numeral in a call fixes its own type for the numeral too,
where that type holds the numeral and the declaration that the call invokes
takes the two at one type (\secref{coercion}): \EXP{f = 0.1} compares an
\VAR{f} of type \EXP{\mathbb{R}32} with the \EXP{\mathbb{R}32} nearest to 0.1.
\revision{revival-numeral-beside}{This sentence is new.}
```

### 2.16 The choice of the declaration (item 4)

`Specification/basic/inference.tex:62-67`

Before (line 62 of the base):

```tex
The one exception is a numeral's own coercion, by which a numeral reaches a
declaration more specific than the one that fits it at its default
(\secref{coercion}).
```

After:

```tex
Two rules concern a numeral.
Beside a value it has the value's type before the choice is made.
Elsewhere its own coercion can reach a declaration more specific than the one
that fits it at its default (\secref{coercion}).
\revision{revival-numeral-beside}{The passage named the second rule alone, as
the one exception.}
```

### 2.17 A numeral whose conversions tie (item 5)

`Specification/basic/inference.tex:402-408`

Before (line 399 of the base):

```tex
whether they differ at the numeral alone or at another argument too,
and in the instantiation of a type parameter that only numerals fix.
```

After:

```tex
whether they differ at the numeral alone or at another argument too, where no
value beside the numeral decides (\secref{coercion}), and in the instantiation
of a type parameter that numerals fix, alone or together with a value:
\EXP{\VAR{pick}(k, 2.5)} for a \VAR{k} of type \EXP{\mathbb{Z}32} is
instantiated at \EXP{\mathbb{R}64}, though \EXP{\mathbb{Q}} takes both too.
\revision{revival-numeral-beside}{The passage named only a type parameter that
numerals alone fix, and no value beside the numeral.}
```

## 3. The two entries

`Specification/appendices/changes.tex:7808-8009`. Each has the affected sections, the change, its rationale, its effect with the departures and their ledger rows, and the original text. The passages changed are the revival's own text, so the original text is the revival's; the Working Draft says nothing of either question.

## 4. Where the words differ from the proposal

- **2.12, the types that take a numeral.** A sentence is added: a type that declares no numeral coercion takes a numeral at the narrowest type above it that does. The code does so (`besideValues`, `Functionals.scala`; `Numerals.taking`), and the proposal did not say it.
- **2.12, one type.** "At a parameter of the method's own type" became "at a parameter of the type that declares the method or of a type below it", which is the test of both implementations (`atOneType`), as at `=(self, other: T)` of `Equality[\T\]`. "The next nearest such value is tried" is added, which the code does.
- **2.12, the power.** "For an `n` of any type" became "of any integer type": `10^x` for an `RR64` `x` is an `RR64`, since that type takes the exponent at itself (`REPORT.md`, "The answers").
- **2.15, the literals.** The sentence stands after the one on a static error, not before it: a numeral outside the range of a neighbour's type is no error, as `b = 300` for a `ZZ8`. Its condition, one type, is added.
- **2.17, the tie.** The clause "whether they differ at the numeral alone or at another argument too" stays: it still holds where no value decides.
- **Appendix I.** Its passages have a callout each, as the rung's section asks; the entries before these two changed such passages in place without one.

## 5. The way back

- To the first way (a value beside a numeral counts at any parameter type): drop the sentence on one type and its two examples from 2.12, the clause in 2.15 and the sentence in the entry, and revert the commit of `6-one-type.patch`. `Library/Format.fss:95` and `:97` then need `10.0^(...)`.
- To the numeral read alike everywhere: revert the commits of patches 2, 3 and 6 and restore the texts under "Before".
- To an `=` over `Any`: revert the commit of patch 4 and restore 2.1 to 2.3, 2.6 and the first sentence of 2.9. The 15 pairs that meet at a third type need 30 more declarations, else they are `false` again.
