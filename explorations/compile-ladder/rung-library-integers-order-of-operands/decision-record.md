<!-- The passages of the specification that n SEQV 7 at the value's type and = by the exact value change, each before and after, with the reason and the way back. -->

# Decision record: a numeral beside a value at `Any`, and `=` by the exact value

Both changes revise entries of Appendix I that the revival wrote: `revival-numeral-beside` and `revival-generic-equals`, with the effects of `revival-asfloat` and `revival-numerals` that rest on them. The proposals are section 15.5 of `explorations/perf-probes/generic-equals/REPORT.md`.

## 1. The reasons

- **A numeral beside a value at `Any`.** P-173, in the curator's words: "when numerals are being operated in pairs with known types, they must always take the left side's type". The coordinator told them on 23 December at 02:51 UTC that it makes `n SEQV 7` `true`, with no exception. The one departure from the letter is the arguments of a varargs parameter, `REPORT.md` section 15.1 there.
- **`=` by the exact value.** The curator took the default of the second Fable review at about 00:30 UTC on 24 December (review-queue item 714). P-74 makes every implicit conversion exact, and P-209 asks one answer of both paths.

The Working Draft says nothing on either, so each quotation of an original text in the two entries stays as it is.

## 2. The passages, before and after

A line of "before" is the base's, `04d3f8648b`; a line of "after" is this branch's.

### 2.1 Where a declaration takes the numeral and the value at a wider type

`Specification/basic/conversions-coercions.tex`

Before, line 146:

```tex
Where no such value stands beside the numeral, or where the parameter type of
both is wider than the value's type, as \TYP{Any} is, the numeral is read as
follows.
```

After, line 146:

```tex
Where the declaration takes the two at a type wider than the value's, as
\TYP{Any}, the numeral has the value's type there too, unless its own coercion
reaches a more specific declaration, by the rule that follows.
So \EXP{n \sequiv 7}, whose one declaration takes two values of type
\TYP{Any}, compares two values of type \EXP{\mathbb{Z}64}; but of
\EXP{h(a\COLON\TYP{Any}, b\COLON\TYP{Any})} and
\EXP{h(a\COLON\mathbb{Z}64, b\COLON\mathbb{Z}32)}, the call \EXP{h(n, 7)}
invokes the second.
The arguments that a varargs parameter of such a wider type takes stand each by
itself: \EXP{\VAR{print}(x, 7)}, for
\EXP{\VAR{print}(\VAR{xs}\COLON\TYP{Any}\ldots)} and an \VAR{x} of type
\EXP{\mathbb{R}64}, prints the integer 7.
\revision{revival-numeral-beside}{Until 24~December 2026 a numeral that the
declaration takes at a wider type than the value's was read as with no value
beside it, so that \EXP{n \sequiv 7} compared a \EXP{\mathbb{Z}64} with a
\EXP{\mathbb{Z}32} and was \VAR{false}.}
Where no such value stands beside the numeral, the numeral is read as follows.
```

The words differ from section 15.5's first proposal: the example of the second limit and the one of the varargs parameter are new, and the general case comes last.

### 2.2 The default, beside a value

`Specification/basic/expressions/literals.tex`

Before, line 242:

```tex
narrower type, and a numeral with a radix point into \EXP{\mathbb{R}64}.
```

After, line 242:

```tex
narrower type, and a numeral with a radix point into \EXP{\mathbb{R}64}.
Beside a value that the declaration takes at the same type, as \TYP{Any}, the
value fixes the numeral's type there too (\secref{coercion}):
\EXP{n \sequiv 7} is \VAR{true} for an \EXP{n\COLON\mathbb{Z}64} of value 7.
\revision{revival-numeral-beside}{This sentence is new.}
```

Section 15.5's second proposal, shorter.

### 2.3 `revival-numeral-beside`, the change

`Specification/appendices/changes.tex`

Before, line 7825:

```tex
Where no value decides, and where the type of both parameters is wider than the
value's, as \TYP{Any} is, a numeral at a call is read as before.
```

After, line 7833:

```tex
Where the type of both parameters is wider than the value's, as \TYP{Any} is, the
numeral has the value's type too, unless its own coercion reaches a more specific
declaration; and the arguments of a varargs parameter of such a type stand each
by itself.
Where no value decides, a numeral at a call is read as before.
```

### 2.4 `revival-numeral-beside`, the rationale: new after its last sentence

`Specification/appendices/changes.tex`

After, line 7874:

```tex
Until 24~December 2026 the text left out a declaration that takes both at a type
wider than the value's, as \EXP{\sequiv} does: its numeral had its default, and
\EXP{n \sequiv 7} was \VAR{false} for an \VAR{n} of type \EXP{\mathbb{Z}64} and of
value 7.
The rule of 22~December has no such exception, so the revival took it out.
Two limits stay.
A numeral still goes to a more specific declaration that its own coercion
reaches, which that rule names.
And a varargs parameter of a wider type relates no two of its arguments: read to
the letter there, the rule makes the 7 of
\EXP{\VAR{format}(\hbox{\rm``\STR{loss~\%f~after~\%d~steps}''}, x, 7)} a 7.0
beside an \VAR{x} of type \EXP{\mathbb{R}64}, which that conversion refuses.
```

### 2.5 `revival-numeral-beside`, the effect

`Specification/appendices/changes.tex`

Before, line 7870:

```tex
\EXP{n \sequiv 7} is \VAR{false} for an \VAR{n} of type \EXP{\mathbb{Z}64} and
of value 7: its one declaration takes both at \TYP{Any}, so the 7 has its
default, and values of two types are never strictly equivalent
(\secref{equivalence}).
```

After, line 7893:

```tex
\EXP{n \sequiv 7} is \VAR{true} for an \VAR{n} of type \EXP{\mathbb{Z}64} and
of value 7: its one declaration takes both at \TYP{Any}, so the 7 is a
\EXP{\mathbb{Z}64} too.
So a program's own function of two parameters of type \TYP{Any} that prints the
numeral beside an \EXP{\mathbb{R}64} prints 7.0 for the 7.
```

The sentence that section 15.5 does not list.

### 2.6 `revival-asfloat`, the effect: the general `=`

`Specification/appendices/changes.tex`

Before, line 3133:

```tex
\Library\ declare no \EXP{=} between two number types, and their general
\EXP{=} is generic,
\EXP{\KWD{opr}\;=\llbracket{}T\rrbracket(a\COLON{}T, b\COLON{}T)}, with the
answer \EXP{a \sequiv b}.
Where no type takes both, as for a \EXP{\mathbb{Q}} and an \EXP{\mathbb{R}64}, or
for an \EXP{\mathbb{R}64} and a \EXP{\mathbb{Z}64}, \VAR{T} is its bound and the
answer is \VAR{false}; a program that means their values writes the conversion,
\EXP{x.\VAR{asRR64} = y}.
Two values of different types are never strictly equivalent
(\secref{equivalence}), so the general \EXP{=} answers \VAR{false} for them, on
the interpreter as in the compiled code's helper.
A number type of a program's own compares by the \EXP{=} it declares, or else by
the general \EXP{=}.
```

After, line 3133:

```tex
\Library\ declare no \EXP{=} between two number types, and their general
\EXP{=} is generic,
\EXP{\KWD{opr}\;=\llbracket{}T\rrbracket(a\COLON{}T, b\COLON{}T)}.
It compares two numbers of the libraries' types by their exact values, and any
other two values by \EXP{\sequiv}.
So where no type takes both, as for a \EXP{\mathbb{Q}} and an \EXP{\mathbb{R}64}, or
for an \EXP{\mathbb{R}64} and a \EXP{\mathbb{Z}64}, they are equal if their values
are: the \EXP{\mathbb{Z}64} 3 equals the \EXP{\mathbb{R}64} 3.0, and the
\EXP{\mathbb{Z}64} $2^{53}+1$ does not equal the \EXP{\mathbb{R}64} $2^{53}$.
An infinity of \EXP{\mathbb{Q}} equals the floating-point infinity of its sign and
no other number, and a floating-point NaN equals nothing.
The written conversion \EXP{x.\VAR{asRR64} = y} rounds first, and the unwritten
\EXP{=} does not.
A number type of a program's own compares by the \EXP{=} it declares, or else by
the general \EXP{=}, which compares its values by \EXP{\sequiv}, also beside a
number of the libraries.
```

Section 15.5's third proposal, with the infinities as `infinities.patch` gives them. The sentence that two values of different types answer `false` goes: it is true of any two values but two numbers, and the first sentence says so.

### 2.7 `revival-numerals`, the effect: a value typed `Any`

`Specification/appendices/changes.tex`

Before, line 5934:

```tex
The interpreter has no static types and reads the rule on the value: for a
variable \VAR{a} declared of type \TYP{Any} that holds a zero of
\EXP{\mathbb{N}32} it answers \EXP{a = 0} \VAR{true}, where the text gives the
numeral its default and the answer \VAR{false} (row~1016 of the revival's
gap ledger; the expected failure
\nolinkurl{ProjectFortress/tests/XXXNumeralBesideAnyWalk.fss} asserts
\VAR{false}).
The compiled path converts no number typed \TYP{Any}, \TYP{Number} or a type
parameter: for an \VAR{a} of such a type that holds a \EXP{\mathbb{Z}64},
\EXP{a = i} for an \VAR{i} of type \EXP{\mathbb{Z}32} and of its value is
\VAR{false}, and the interpreter answers \VAR{true}.
\revision{revival-generic-equals}{Until this change the compiled path answered
\VAR{true} for \EXP{a = i} too, by one of the declarations of \EXP{=} between
two number types that \library\ no longer have.}
```

After, line 5937:

```tex
The interpreter has no static types and reads the rule on the value: for a
variable \VAR{a} declared of type \TYP{Any} that holds the \EXP{\mathbb{R}32}
nearest to 0.1 it answers \EXP{a = 0.1} \VAR{true}, where the text gives the
numeral its default, the \EXP{\mathbb{R}64} nearest to 0.1, and the answer
\VAR{false}.
So the two paths differ where the numeral's default is another value than its
conversion, at a call that chooses among a program's declarations, at
\EXP{\sequiv}, and beside a number type of a program's own (row~1016 of the
revival's gap ledger; the expected failure
\nolinkurl{ProjectFortress/tests/XXXNumeralBesideAnyWalk.fss} asserts the
text's answer to each).
Otherwise they agree: the compiled path converts no number typed \TYP{Any},
\TYP{Number} or a type parameter, but the general \EXP{=} compares its value
(\secref{revival-asfloat}), so that for an \VAR{a} of such a type that holds a
zero of \EXP{\mathbb{N}32} both \EXP{a = 0}, and \EXP{a = i} for a zero \VAR{i} of
type \EXP{\mathbb{Z}64}, are \VAR{true} on either path.
\revision{revival-generic-equals}{The passage gave \EXP{a = 0} as the case in
which the paths differ, and said that \EXP{a = i} is \VAR{false} on the compiled
path: the general \EXP{=} then compared two numbers by \EXP{\sequiv}.}
```

Section 15.5's last proposal. The example `a = 0` goes too, since both paths now answer `true`; the `RR32` nearest 0.1 takes its place.

### 2.8 `revival-generic-equals`, the change

`Specification/appendices/changes.tex`

Before, line 7938:

```tex
two number types; and that their general \EXP{=} is generic, with both operands
of one type.
The effect of \secref{revival-numeral-type} says that the top-level declaration
of \EXP{\neq} is generic, and the effect of \secref{revival-numerals} that the
compiled path converts no number whose static type is \TYP{Any}, \TYP{Number}
or a type parameter.
```

After, line 7962:

```tex
two number types; and that their general \EXP{=} is generic, and compares two
numbers by their exact values and any other two values by \EXP{\sequiv}.
The effect of \secref{revival-numeral-type} says that the top-level declaration
of \EXP{\neq} is generic, and the effect of \secref{revival-numerals} that the
compiled path converts no number whose static type is \TYP{Any}, \TYP{Number}
or a type parameter, but compares it by its value.
```

### 2.9 `revival-generic-equals`, the rationale

`Specification/appendices/changes.tex`

Before, line 7959:

```tex
A reversal would declare the general \EXP{=} over \TYP{Any} again, and either the
82 declarations with it or 30 more, for the fifteen pairs left out.
```

After, line 7983:

```tex
On 24~December 2026 the revival gave the general \EXP{=} its comparison of two
numbers by value.
Until then its answer was \EXP{a \sequiv b}, and so \VAR{false} for two numbers
that no type takes both, as the \EXP{\mathbb{Z}64} 3 and the \EXP{\mathbb{R}64}
3.0, with no error, and in the compiled code for numbers whose static type hides
them: a generic Euclid's test \EXP{b = 0} was \VAR{false} for a zero of
\EXP{\mathbb{Z}64}, so that it divided by zero.
In the Working Draft \EXP{=} compares two numbers numerically
(\secref{basic-rationals}); every implicit conversion of \library\ is exact
(\secref{revival-int-float}), and so is this comparison, where one after a
conversion into \EXP{\mathbb{R}64} would find the \EXP{\mathbb{Z}64} $2^{53}+1$
equal to the \EXP{\mathbb{R}64} $2^{53}$.
The way not taken is to refuse such a comparison, as \EXP{n < x} is refused.
A reversal would give the general \EXP{=} the answer \EXP{a \sequiv b} again, or
declare it over \TYP{Any}, and either the 82 declarations with it or 30 more, for
the fifteen pairs left out.
```

### 2.10 `revival-generic-equals`, the effect: the ten pairs

`Specification/appendices/changes.tex`

Before, line 7974:

```tex
\EXP{\mathbb{N}64}, a \EXP{\mathbb{Z}} or a \EXP{\mathbb{Q}}, compare as before:
\EXP{=} is \VAR{false}, with no error.
```

After, line 8011:

```tex
\EXP{\mathbb{N}64}, a \EXP{\mathbb{Z}} or a \EXP{\mathbb{Q}}, compare by their exact
values, a \EXP{\mathbb{Q}}'s infinity equal to the floating-point infinity of its
sign; and so does a number of \library\ whose static type is \TYP{Any},
\TYP{Number} or a type parameter, beside another number of \library.
```

### 2.11 `revival-generic-equals`, the effect: a departure that is gone

`Specification/appendices/changes.tex`

Before, line 7979:

```tex
Departures: at an operand whose static type is \TYP{Any}, \TYP{Number} or a type
parameter the interpreter converts by the type of the value that it holds, where the compiled
path, as the text says, converts nothing (row~1016 of the revival's gap ledger);
and beside an operand of type \TYP{AnyIntegral}, or of a type parameter below
\TYP{Integral}, the compiled path makes the 7 of \EXP{a = 7} a \EXP{\mathbb{Z}},
where the coercion of \TYP{AnyIntegral} gives a \EXP{\mathbb{Z}32}, so that the
answer is \VAR{false} for a \EXP{\mathbb{Z}32} of value 7 (row~1541).
```

After, line 8025:

```tex
Departure: at an operand whose static type is \TYP{Any}, \TYP{Number} or a type
parameter the interpreter converts by the type of the value that it holds, where the compiled
path, as the text says, converts nothing (row~1016 of the revival's gap ledger).
```

The coercion of `AnyIntegral` from a numeral now writes the type of its blocks, so the 7 is a `ZZ32` compiled too.

### 2.12 `revival-numeral-beside`, the effect: two departures more

`Specification/appendices/changes.tex`

Before, line 7876, among the departures:

```tex
(row~1016 of the revival's gap ledger); the compiled type checker refuses as an ambiguous
coercion a call whose numeral stands beside a value that does not give it its
```

After, line 7900:

```tex
(row~1016 of the revival's gap ledger), and reads the numeral of a call of a
function value by the parameter types of the function that the value holds, not
by those of the arrow type that it is called at (the expected failure
\nolinkurl{ProjectFortress/tests/XXXNumeralAtFunctionValueWalk.fss}); the compiled
type checker refuses at an integer type a quotient of numerals whose value is
whole, as \EXP{14/2}, and reads it beside an integer at its default (the expected
failure \nolinkurl{XXXOneLibraryWholeQuotientAtInteger} of
\nolinkurl{ProjectFortress/one_library_tests}); it refuses as an ambiguous
coercion a call whose numeral stands beside a value that does not give it its
```

## 3. The way back

- **The first change** by the reversal of the commit that made it: the last clause of the older check at `Any` comes back on both paths, and passages 2.1 to 2.5 with it.
- **The second** by the reversal of its own commit, the library's body of the general `=` with its helpers and passages 2.6 to 2.11. To `false`, that is silent. To a refusal of such a comparison, the body stays and the general `=` loses its place for two numbers (`explorations/reviews/equality-across-types-2026-12-23.md`, sections 8 and 9).
