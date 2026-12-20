<!-- Climb batch 42c, rung Q2: the full reasoning of the specification's revision of a dotted method declaration's specificity, Appendix I's entry "The specificity of a dotted method declaration" (revival-dotted-specificity). -->

# Decision record: a dotted method declaration's specificity, read as one tuple

## 1. The passage

Original: `Specification/basic/overloading.tex:364-367` at the base `47ec9dd496`; the Working Draft of February 2011, `Specification-1.0-frozen/basic/overloading.tex:282-285` (the same words):

```latex
Formally, a declaration $\f(\Ps)$ is \emph{more specific} than a declaration
$\f(\Qs)$ if $\Ps \strictsubtype \Qs$.  Similarly, a declaration
$\Ps_0.\f(\Ps)$ is more specific than a declaration $\Qs_0.\f(\Qs)$
if $\Ps_0 \strictsubtype \Qs_0$ and $\Ps \strictsubtype \Qs$.
```

New text: `Specification/basic/overloading.tex:366-375` (the sentence at `:366-369`, the callout at `:370-375`):

```latex
$\Ps_0.\f(\Ps)$ is more specific than a declaration $\Qs_0.\f(\Qs)$
if $(\Ps_0, \Ps) \strictsubtype (\Qs_0, \Qs)$, that is, if
$\Ps_0 \Ovrsubtype \Qs_0$ and $\Ps \Ovrsubtype \Qs$ and the receiver type or the
parameter type differs.
```

with the callout `\revision{revival-dotted-specificity}{...}`, and the entry of the same label in Appendix I (`Specification/appendices/changes.tex`, "The specificity of a dotted method declaration").

## 2. The reason

- The sentence read with both relations strict orders no two dotted methods of one trait, whose receivers are the same: `T`'s `m(x: ZZ32)` beside `m(x: Object)` would be unordered, and a call that both take would be ambiguous. The text whole orders them:
  - the Meet Rule for Dotted Methods applies "such that neither $(\Ps_0, \Ps)$ nor $(\Qs_0, \Qs)$ is a subtype of the other" (`Specification/advanced/overloading.tex:418-420`), the receiver and the parameters as one tuple;
  - "Restrictions on the definition of overloaded functionals ... guarantee that among all applicable declarations, one is more specific than all the others" (`Specification/basic/overloading.tex:378-381` after the change);
  - Appendix I's entry `revival-self-comprises` reads "its declared parameter types, a dotted method's receiver among them, are strict subtypes of the other's" (`Specification/appendices/changes.tex:4646-4649`, unchanged), one tuple, since for a function the parameter types are compared as one tuple (`$\Ps \strictsubtype \Qs$`).
- Both implementations compare the pair as one tuple:
  - the compiled type checker: `CoercionOracle.moreSpecificDeclared` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:87-90`) calls `OverloadingOracle.lteq` (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:68-72`), which compares `makeDomainWithSelfFromArrow` (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:55-59`), the receiver first in one tuple with the domain;
  - walk at a call: `OverloadedFunction.java:3525-3556`, two plain dotted methods compared by `moreSpecificDeclaration` over `atCall`'s domains, and with coercion `:3205-3216`, by `Coercions.moreSpecific`, each over `Overload.MethodOverload.withReceiver` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Overload.java:50-52`), the receiver prepended.
- A run that shows it, on this rung's build (`850ad7ce2a`), of a program written for this check, `DottedSameReceiver.fss`, with `trait T` declaring `m(x: ZZ32): String = "ZZ32"` and `m(x: Object): String = "Object"`, `object O extends T`, and `println(O.m(n))` and `println(O.m("s"))` for `n: ZZ32 = 3` in `run()` (its whole text in `REPORT.md`, section 6):

      $ bin/fortress DottedSameReceiver.fss
      ZZ32
      Object
      $ bin/fortress compile DottedSameReceiver.fss && bin/fortress run DottedSameReceiver
      ZZ32
      Object

- The settled fix that this follows: climb batch 42b's rung W2 (`explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, section 7 and its forCurator line), settled by the text whole, `advanced/overloading.tex:418-420`. No decision of the curator states the sentence; P-181 (an ambiguous call is a static error) and P-60 (the comprises tie stands only where coverage justifies it) are the decisions that the rung's change of the checker builds, and the Appendix I entry states the consequence for a dotted call.

## 3. What the revision does not change

- The Subtype Rule for Dotted Methods (`Specification/advanced/overloading.tex:203-208`) still reads "If $\Ps_0 \strictsubtype \Qs_0$, $\Ps \strictsubtype \Qs$, and $\Us \Ovrsubtype \Vs$": a sufficient condition, which stays true, and is narrower than the pair. Its wording as the pair is a settled fix for a later specification rung; this rung edits one sentence.
- The coverage case of the Meet Rule (`Specification/advanced/overloading.tex:310-322`, `:505-510`) is the Meet Rules' for functions and for functional methods, not the Meet Rule for Dotted Methods (`:417-430`); so no dotted call has several most specific declarations, which the entry states.

## 4. The way back

A reversal to the Working Draft's wording would order no two dotted methods of one trait; it would need the compiled checker's `OverloadingOracle.lteq` and walk's `withReceiver` comparisons to compare the receiver and the parameter types apart, each strictly, and the Meet Rule for Dotted Methods to be worded to match.

Route C: the same under route C.
