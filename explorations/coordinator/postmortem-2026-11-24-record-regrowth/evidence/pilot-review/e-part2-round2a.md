<!-- Brief E, part 2, round 2's chunk on inference, first worker's share: fifteen entries reviewed one by one in the page's register, for the page "Pilot entries reviewed". -->

# Part 2, round 2: the chunk on inference (first share)

Fifteen entries: F-28, F-51, F-55, F-56, F-59, F-60, F-73, F-78, F-85, F-87, F-220, F-221, F-242, F-243 and F-285. Each section has the five points of the brief, then its references, outside the Select range. The old text is the entry as `FACTS.md` holds it now, which is the text that the pilot's round 2 quotes as "Old" (checked line for line). The character counts are of the entry's line without its leading "- ".

One finding covers six of these entries, and it comes first. The specification's inference chapter is the revival's own text. The team's chapter had 27 lines and no mention of an expected type. The revival's chapter has 531 lines. It states the rule of static-argument inference with coercion, the tie that is a static error, the numeral's tie, the instance at the bound, every context that carries an expected type, and the retry of a call written as another call's argument. The chapter itself says that the compiled checker was built with this text, and that its revision boxes list the departures. The entries on the compiled checker's inference (the coercion rule, the instance at the bound, the expected type, the retry) therefore say that the checker does what the specification says, and the revival wrote that specification from the same decisions.

References (this introduction)
1. `git show a874948ac:Specification/basic/inference.tex | wc -l` prints 27; `git show a874948ac:Specification/basic/inference.tex | grep -c 'expected type'` prints 0; `wc -l Specification/basic/inference.tex` prints 531.
2. `Specification/basic/inference.tex:30-34` (built with this text; departures in the revision boxes).

Totals for this share: old text 15,371 characters. One entry shrinks, F-78, to 337 characters. Fourteen leave FACTS. The verdicts leave 337 characters, 2% of the old text. For comparison, the hand rewrites of round 2 leave 11,902 characters for these fifteen entries and the workflow's 10,396: the sum of each rewritten or kept entry's new text, with a merged entry counted as 0 and its owner counted once. Both sums are slightly high as a measure of these fifteen, since some owners also took in text from entries of other shares.

---

## F-28, walk and a generic declaration that returns `Any`

**What it says.** Walk, the interpreter, picks the static arguments of a generic function at each call. A helper class, `MakeInferenceSpecific`, looks at the declared return type to narrow them. It once stopped with "Missing visitor for AnyType" when that return type was `Any`. That is fixed. The class still has no case for 11 of the 18 kinds of type in the syntax tree, but of those 11 only the dimension types can be written as a return type, and walk has no dimensions.

```
peekLone[\X\](t: Tag[\X\]): Any = Marker[\X\]
r: RedTag = RedTag
kindOf(peekLone(r))     (* "Marker[Red]": walk runs it at X = Red *)
```

**Is it news?** No. A generic function that returns `Any` works, as any programmer expects. The crash was a defect, and it is fixed. The 11 missing cases cannot be reached by a program today.

**Is it a defect carried as text?** It carries a fixed defect, row 157, `Any` as a return type stopping walk. The row is closed and its test gates the fix. No row holds the 11 missing cases, and none is needed until walk gets dimensions, which the specification has and the revival has not built.

**What a worker does differently with it.** Nothing found. A worker writes a generic that returns `Any` and it runs, with or without the entry.

**Verdict.** Leaves FACTS because its home holds it: row 157 (closed, with its test) and the report on walk's dispatch, section 3, which lists the 11 cases. It leaves 0 of 411 characters. The hand rewrite has 419 characters and the workflow's 622, which adds what the visitor does.

References
1. FACTS.md, F-28 (411 characters); round 2's F-28 section; the workflow's `final.apply`, F-28.
2. Ledger row 157: FIXED, reproducer `ProjectFortress/tests/GenericReturningAny.fss`.
3. `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/MakeInferenceSpecific.java:51-52` (`defaultCase`, "Missing visitor for"), `:73` (`forAnyType`).
4. `ProjectFortress/tests/GenericReturningAny.fss`, the `peekLone` and `peekBeside` asserts.
5. `explorations/compile-ladder/rung-walk-dispatch/REPORT.md` section 3.

---

## F-51, a narrower argument converted where another argument fixes the type

**What it says.** A generic function can have a parameter whose type is a type variable that another argument fixes. Then a narrower argument at that parameter is converted, on both paths. Under walk, this lets the library's array-and-number operators take a `ZZ32` number with an array of `RR64` elements. A conversion here is a declared `coerce`, such as `ZZ32` to `RR64`.

```
scaleK[\T\](b: BoxK[\T\], x: T): String = b.accept(x)
b: BoxK[\RR64\] = ...
z: ZZ32 = 3
scaleK(b, z)      (* T = RR64, fixed by b; z becomes 3.0 *)
```

**Is it news?** No. The specification's chapters on coercion and on inference give this result: the argument `b` fixes `T`, and the other argument converts into it. The defect that blocked it is fixed. The sentence on the array operators is a measurement under walk only. No compiled measurement is cited.

**Is it a defect carried as text?** It carries a fixed defect, row 388, a generic function's parameter not converted. The row is closed on both paths, with a test for each path.

**What a worker does differently with it.** Nothing found. The code that converts the argument is the rule a worker already expects from the specification.

**Verdict.** Leaves FACTS because its home holds it: row 388 and its two tests, and the inference chapter. The array sentence, if the record keeps it, belongs to the entry on arrays, as the sorting map says. It leaves 0 of 621 characters. Both rewrites merge it into F-73, the checker's coercion rule (the workflow keeps it whole in F-51, by its assessment "keep").

References
1. FACTS.md, F-51 (621 characters); round 2's F-51 section; the workflow's `assessment.md`, "F-51: keep".
2. Ledger row 388: FIXED; `ProjectFortress/tests/CoercionGenericFnRungC.fss`, `ProjectFortress/compiler_tests/CoercionGenericFnCompiledRungC.test`.
3. `ProjectFortress/tests/InferCoercionRungK.fss:19`, `:37-39` (the `scaleK` asserts).
4. `Specification/basic/inference.tex:76-89`.
5. `explorations/reviews/numeric-hierarchy-integration-review/row388-container-probe.md`.

---

## F-55, static arguments inferred with coercion on both paths

**What it says.** Both paths pick a generic call's static arguments with coercion. The compiled checker reads the arguments' static types, and walk reads their run-time types. A call with a `ZZ32` and a `ZZ64` takes `ZZ64`, the narrowest type that both convert into. Under walk, a declared type on the left of `=` does not fix the call's static arguments:

```
a: BoxK[\ZZ64\] = wrapK(3)    (* walk infers T = ZZ32 from 3, then refuses the binding *)
```

**Is it news?** Mostly no. The narrowest-type rule is the curator's decision on mixed integer widths and the inference chapter's text. The pointer sentences repeat F-73, the checker's coercion rule, F-137, walk's inference, and F-78, the instance at the bound. The one departure is the walk binding above, which is a defect.

**Is it a defect carried as text?** Yes, for the walk binding: row 510, walk ignores a typed binding when it infers a call's static arguments. The row names the repair: pass the declared type into the call's inference in two walk classes. That is not a one-line fix, and the row says that its timing is the curator's to decide. The row also gives the workaround, `wrapK[\ZZ64\](3)`.

**What a worker does differently with it.** Write the static argument at such a call under walk; row 510 says this already.

**Verdict.** Leaves FACTS because its homes hold it: the curator's decision on mixed widths, the inference chapter, F-137 for walk, and row 510 for the binding. It leaves 0 of 954 characters. Both rewrites merge it into F-73.

References
1. FACTS.md, F-55 (954 characters); round 2's F-55 section; the workflow's `final.apply`, "merge F-55 into F-73".
2. P-74 (mixed integer widths, the narrowest type on both paths).
3. Ledger row 510: NEGATIVE-VERIFIED, `ProjectFortress/tests/XXXInferExpectedTypeRungK.fss`; its repair names `LHSEvaluator` and `BuildEnvironments`.
4. `Specification/basic/inference.tex:76-104`.

---

## F-56, the expected type at a call written `f(x)`

**What it says.** The parser builds a call written `f(x)` as a tight juxtaposition: `f` and `(x)` with no space between them. The compiled checker keeps the expected type at such a call, and at a method call and an operator. The expected type is the type that the call's context requires, such as the declared type of the variable it is bound to. In the checker's code, one branch handles a juxtaposition marked as a function application, but only the desugaring reaches it, so an edit of that branch alone changes nothing for a call that the programmer wrote.

**Is it news?** The first half is not: the inference chapter lists these contexts. The second half is a note on how the checker's code is laid out. It is news only to a worker who edits that branch.

**Is it a defect carried as text?** No.

**What a worker does differently with it.** A worker who edits the checker's juxtaposition code looks past that one branch. That is a note for the code, beside the branch, or for the report, not a fact about the language.

**Verdict.** Leaves FACTS because its home holds it: the report of the numerics plan's measure D, section 1, which holds the code note, and the inference chapter for the contexts. It leaves 0 of 582 characters. The hand rewrite merges it into F-87, the expected type; the workflow keeps it whole.

References
1. FACTS.md, F-56 (582 characters); round 2's F-56 section; the workflow's `assessment.md`, "F-56: keep".
2. `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Operators.scala:88-90` (`case SJuxt(..., true, true)` rewritten to a function application).
3. `explorations/reviews/numerics-plan-coordinator/measure-D.md` section 1.
4. `ProjectFortress/compiler_tests/InferTightJuxtContext.test`.

---

## F-59, where `SUM` and `PROD` take their zero and one

**What it says.** `SUM` needs a zero to start from and `PROD` needs a one. Each takes it from its static argument, the element type written in `SUM[\ZZ32\]`. A library function, a `typecase` with one clause for each number type, picks the zero or the one of that type. Where no static argument is written, the compiled checker infers one from the expected type, else from the type of the sum's body, and walk takes the declared type, else the join of the elements' types. The model program's one sum writes none:

```
matOffset(i: ZZ32): ZZ32 = ∑[j <- 0#i] matCount(j)   (* both paths sum at ZZ32 *)
```

**Is it news?** No. The curator's decision on `SUM` and `PROD` states the rule, the checker's inference from the expected type, and the walk defect below. F-364 holds the checker's inference and F-228 walk's. The `typecase` is how the library carries out the decision.

**Is it a defect carried as text?** The hand rewrite adds row 436: under walk, an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError`, because the fallback clause casts the numeral `0` instead of using the group's `zero`. The row names the repair as the specification's `HasIdentity`, which is a design change, not a one-line fix. The old text does not carry it.

**What a worker does differently with it.** Nothing found beyond the curator's decision, which already tells a worker where to write the static argument.

**Verdict.** Leaves FACTS because its homes hold it: the curator's decision on `SUM` and `PROD`, F-364 for the checker's inference of an unwritten argument, F-228 for walk's, and row 436. It leaves 0 of 1,580 characters. The hand rewrite has 1,520 characters and the workflow's 802.

References
1. FACTS.md, F-59 (1,580 characters); round 2's F-59 section; the workflow's `final.apply`, F-59.
2. P-78 (`SUM` and `PROD`, their identity, the checker's inference, row 436).
3. `explorations/run-c4/src/MicroGptFlat.fss:38`.
4. Ledger row 436: NEGATIVE-VERIFIED, `ProjectFortress/tests/XXXEmptyGroupSumRungF.fss`; fallback at `Library/FortressLibrary.fss:3408`, `:3425` (by the row).
5. `explorations/reviews/sum-replacement-judgement.md` section 5.

---

## F-60, an empty `BIG MAX` has no identity

**What it says.** A sum's zero and a product's one convert into every wider number type: the `ZZ32` zero becomes the `RR64` zero. A maximum's identity would be the type's least value, and that does not carry over: `ZZ` and `QQ` have no least value. The library's `BIG MAX` and `BIG MIN` therefore have no identity, and an empty one raises `EmptyReduction`.

```
r = BIG MIN[x <- 0#10, x < 0] x^2 + 2 x + 3   (* the filter leaves no element: raises EmptyReduction *)
```

**Is it news?** No. Python's `max([])` and Haskell's `maximum []` fail the same way. The specification is silent on it: a search of it finds no `EmptyReduction`. The curator's decision on `SUM` and `PROD` states it in words: an empty `BIG MAX` or `BIG MIN` raises `EmptyReduction`.

**Is it a defect carried as text?** No.

**What a worker does differently with it.** Guard a maximum over a range that can be empty. The curator's decision already says so.

**Verdict.** Leaves FACTS because its home holds it: the curator's decision on `SUM` and `PROD`, the test `simpleSum`, and the report on the identities of maximum and minimum. The decision's pointer to F-60 then names that report. It leaves 0 of 695 characters. Both rewrites keep it as it is.

References
1. FACTS.md, F-60 (695 characters); round 2's F-60 section ("as it is"); the workflow's `assessment.md`, "F-60: keep".
2. P-78, its sentence on `MAX` and `MIN`; `grep -rln EmptyReduction Specification/` prints nothing.
3. `ProjectFortress/tests/simpleSum.fss:59` (`catch x EmptyReduction`).
4. `Library/FortressLibrary.fss:3734-3745` (`BIG MIN`, `BIG MAX`, bounded by `StandardMin`, `StandardMax`).
5. `explorations/reviews/max-min-identities-judgement.md` sections 1 and 2.

---

## F-73, the compiled checker's inference with coercion

**What it says.** At a call of a generic function, the compiled checker must choose each type parameter. Where the parameter is the whole type of some parameters, as `T` is in `pick[\T\](x: T, y: T)`, it takes the narrowest type into which every one of those arguments converts. A declaration reached only by coercion ranks below one that fits as it is. Two declarations tied by coercion are a static error, "Ambiguous coercion", except in three narrow cases and the numeral's tie. A numeral's tie reads the numeral as `ZZ32`, or `ZZ64` or `ZZ` when it does not fit. The checker refuses two kinds of call outright: one with an untyped function argument, and one with more than 64 combinations of candidate types.

```
pick[\T\](x: T, y: T): T = x
a: ZZ32 = 1;  b: ZZ64 = 2
pick(a, b)       (* T = ZZ64; a converts *)
```

**Is it news?** The rule is not. The inference chapter states it: the narrowest type (lines 76 to 89), the instance at the bound where there is none (90 to 104), and the tie as a static error (410 to 413). The chapter says that the checker was built with its text. The three narrow cases are the code's reading of the specification's "most specific element", and the report gives them. The two refusals are departures, and each is a ledger row.

**Is it a defect carried as text?** Yes, two. Row 507: the coercion attempt refuses any call with an untyped function argument, such as `fn x => x`. Row 506: it refuses a call beyond 64 combinations. Each row names its code line and its workaround: type the function's parameter, or write the static arguments. Neither fix is one line. Row 507 needs the argument-inference loop to run inside the coercion attempt, and row 506 needs a search that handles independent parameters one at a time.

**What a worker does differently with it.** Nothing found beyond the chapter and the two rows. A worker who meets "Ambiguous coercion" finds the rule in the chapter.

**Verdict.** Leaves FACTS because its homes hold it: the inference chapter, rows 506 and 507, the curator's decisions on mixed widths and on the order of the checker's attempts, and the report on the checker's inference, section 3.2. Each entry that points to F-73 then points to the chapter. It leaves 0 of 1,450 characters. The hand rewrite, with F-51, the converted narrower argument, and F-55, inference on both paths, merged in, has 1,987 characters and the workflow's 1,541.

References
1. FACTS.md, F-73 (1,450 characters); round 2's F-73 section; the workflow's `final.apply`, F-73.
2. `Specification/basic/inference.tex:28-36`, `:76-104`, `:410-413`.
3. Ledger rows 506 (`compiler_tests/XXXInferComboCap.fss`, `Functionals.scala:394`) and 507 (`compiler_tests/XXXInferLambdaArg.fss`, `Functionals.scala:296`, `:305`), both NEGATIVE-VERIFIED.
4. P-74, P-49.
5. `explorations/compile-ladder/rung-inference-checker/REPORT.md` section 3.2, lines 118-130 (the three cases); `compiler_tests/XXXInferAmbiguousCoercion.test`.

---

## F-78, the instance at the bound, and the order of the checker's attempts

**What it says.** A type parameter that nothing at a call fixes takes the intersection of its upper bounds: its declared bound, `Any` if it has none, narrowed by the expected type. It never takes `Bottom`, the empty type. Where the call has an expected type, the compiled checker tries it four ways, in this order: by subtyping without the expected type, kept if the result converts to it; by subtyping with it; by coercion with it; by coercion without it. An instance at an intersection type cannot run: the run time has no class for it, so it dies as it loads.

```
mk[\T\](): BoxT[\T\] = BoxT[\T\]()
b: BoxT[\ZZ64\] = mk()     (* T = ZZ64, from the expected type *)
m = mk()                   (* T = Any, the bound *)
```

**Is it news?** The instance at the bound is not: the curator's decision on unfixed type parameters and the inference chapter state it. The order of the four attempts is news. The curator decided the first and the third. A worker chose the second and the fourth, and the inference chapter does not state the order. The record's own rule says that a worker's choice without the curator's word is a fact, and that its entry says so.

**Is it a defect carried as text?** Yes, two, both ledger rows. Row 507, the untyped function argument, explains why the second attempt exists. Row 559: on the compiled path, an instance at an intersection type dies as its class loads, by four routes that the row lists. Walk runs all four. The fix is a run-time class for an intersection type, which is not small.

**What a worker does differently with it.** A worker who changes which declaration a call runs knows that two of the four attempts are a worker's choice, open to change, and two are the curator's.

**Verdict.** Shrinks to two sentences: "With an expected type, the compiled checker tries a call in four attempts, in this order: subtyping without the expected type, kept when the result converts to it; subtyping with it; coercion with it; coercion without it. The curator decided the first and the third; a worker chose the second and the fourth, and no decision covers them." It keeps 337 of 1,260 characters. The rest goes to the curator's decisions on unfixed parameters and on the order of attempts, rows 507 and 559, and the report. The hand rewrite has 1,522 characters and the workflow's 1,087.

References
1. FACTS.md, F-78 (1,260 characters); round 2's F-78 section; the workflow's `final.apply`, F-78.
2. P-48 (unfixed parameter at its bound), P-49 (the first and third attempts).
3. `explorations/compile-ladder/rung-instance-bound/decision-record.md`, D4; the list `attempts` in `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala` (lines 1027-1031 by the workflow's note).
4. `Specification/basic/inference.tex:90-104`; no statement of the attempt order (`grep -n 'attempt' Specification/basic/inference.tex` prints nothing).
5. Ledger rows 507, 541 (FIXED) and 559 (NEGATIVE-VERIFIED, `compiler_tests/XXXCoverageReturnInferred.test`).
6. `.claude/skills/coordinator/references/record.md`, "What an entry is", on a worker's choice.

---

## F-85, two repairs in the library's own forms

**What it says.** The interpreter's library had declarations of generators, conditions and reductions that the compiled checker refused. A rung, a unit of the revival's work, repaired them, each in a form that the library already used elsewhere. Two forms are named. The fused branch of `__bigOperator2`, which runs a nested big operator in one pass, casts its result to its declared type `O0`. Each method of `Condition` that calls `cond` writes the call's result type, such as `cond[\Maybe[\G\]\]`.

**Is it news?** No. It describes lines of library code that are in the tree and that pass the checker. That the repairs follow the library's precedents is how the rung worked, which is history. F-264, the library's cast device, holds the cast's reason: a `typecase` arm cannot show its type.

**Is it a defect carried as text?** It carries a fixed defect, row 632, the fused arm answering the wrong type. The row is closed.

**What a worker does differently with it.** Nothing found. A worker who reads the fused branch sees the cast and the team's comment above it.

**Verdict.** Leaves FACTS because its home holds it: the library's code, row 632, F-264 for the cast device, and the report on the generator slips, section 5, which gives each repair with its precedent. It leaves 0 of 1,351 characters. The hand rewrite has 1,149 characters; the workflow merges it into F-285.

References
1. FACTS.md, F-85 (1,351 characters); round 2's F-85 section; the workflow's `final.apply`, "merge F-85 into F-285".
2. `Library/FortressLibrary.fss:1666-1670` (the comment and `cast[\O0\]`).
3. Ledger row 632: FIXED.
4. `explorations/compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8.

---

## F-87, where a call has an expected type

**What it says.** The compiled checker gives a call an expected type in many contexts. Examples are the right side of a typed declaration, a clause of an `if` without `else` (where the type is `()`), a block's last expression, a `typecase` clause, a `label` body, and another call's argument, by a retry. The expected type helps fix a type parameter that only the result type mentions.

```
mk[\T\](): BoxT[\T\] = BoxT[\T\]()
b: BoxT[\ZZ64\] = if c then mk() else mk() end   (* each branch gets BoxT[ZZ64] *)
```

**Is it news?** No. The inference chapter's paragraph "The expected type" lists every one of these contexts, and its revision box says which ones the revival added and when. The workflow's check found the chapter's list and the checker's to be the same set. The `label` contexts are the curator's decision on `label`, which itself points to F-87.

**Is it a defect carried as text?** No.

**What a worker does differently with it.** Nothing found beyond the chapter.

**Verdict.** Leaves FACTS because its home holds it: the inference chapter, the curator's decisions on `label` and on the retry, and the report on the checker's contexts, section 1. The decision on `label` then points to the chapter. It leaves 0 of 1,226 characters. The hand rewrite has 1,277 characters and the workflow's 923.

References
1. FACTS.md, F-87 (1,226 characters); round 2's F-87 section; the workflow's `final.apply`, F-87 and its note on `rung-checker-contexts` sections 1 and 10.
2. `Specification/basic/inference.tex:129-150` (the list), the revision boxes `revival-expected-contexts` at `:159`, `:223`, `:253` and `:436`.
3. P-50 (`label`), P-51 (the retry).
4. `ProjectFortress/compiler_tests/Infer*Context.test`, `InferResultOnly*.test`.
5. `explorations/compile-ladder/rung-checker-contexts/REPORT.md` section 1.

---

## F-220, the parameter type of `__bigOperator`'s local `body`

**What it says.** `__bigOperator` is the library function that runs every reduction, such as `SUM`. Inside it, a local function `body` declares its parameter's type: `body(i: I): L`. The compiled checker accepts that line. Under walk, the line runs with the big operator instantiated as F-228 says.

**Is it news?** No. It says that one line of the library has a type and type-checks.

**Is it a defect carried as text?** No.

**What a worker does differently with it.** Nothing found. The line is in the code.

**Verdict.** Leaves FACTS because its home holds it: the library line itself, F-228 for walk, and the report on walk's elements, section 6. It leaves 0 of 491 characters. Both rewrites merge it into F-285.

References
1. FACTS.md, F-220 (491 characters); round 2's F-220 section; the workflow's `final.apply`, "merge F-220 into F-285".
2. `Library/FortressLibrary.fss:1511`.
3. `explorations/compile-ladder/rung-walk-elements/REPORT.md` section 6.

---

## F-221, the retry of a call written as another call's argument

**What it says.** Take `f(g(x))`. If the compiled checker accepts no form of the outer call, it checks `g(x)` again, once for each declaration of `f`, with that declaration's parameter type as the expected type. A call that the checker accepts as written is never changed by the retry. A chain `a OPLUS b OPLUS c`, which a three-operand declaration of `OPLUS` accepts only through the retry, runs that declaration, not the two-operand one. Walk gives no expected type to such an argument.

```
mk[\T\](): BoxT[\T\] = BoxT[\T\]()
takesBox64(b: BoxT[\ZZ64\]) = ...
takesBox64(mk())    (* compiled: T = ZZ64 by the retry; walk: T = Any, and the call fails *)
```

**Is it news?** No for the retry. The curator's decision on the retry states it, with this example, and the inference chapter states it in lines 196 to 210. The chain of three operands is a consequence that a test gates. The walk half is a departure, and it is a ledger row.

**Is it a defect carried as text?** Yes, row 705: under walk, a call written as another call's argument gets no expected type, so `takesBox64(mk())` fails at run time. Walk fixes no static argument by an expected type anywhere (row 510 is its sibling). The fix is the same change as row 510's, not one line. The workaround is `mk[\ZZ64\]()`.

**What a worker does differently with it.** Nothing found beyond the decision and row 705.

**Verdict.** Leaves FACTS because its homes hold it: the curator's decision on the retry, the inference chapter, row 705, and the report on the argument context. It leaves 0 of 858 characters. The hand rewrite has 786 characters and the workflow's 983.

References
1. FACTS.md, F-221 (858 characters); round 2's F-221 section; the workflow's `final.apply`, F-221.
2. P-51 (the retry).
3. `Specification/basic/inference.tex:196-210`.
4. Ledger row 705: NEGATIVE-VERIFIED, `ProjectFortress/tests/XXXInferCallArgumentWalk.fss`.
5. `ProjectFortress/compiler_tests/InferCallArgumentMultifix.test`, `InferCallArgument*.test`.
6. `explorations/compile-ladder/rung-argument-context/REPORT.md` sections 1, 5 and 8.

---

## F-242, `SUM` fused with `MAX` and `MIN`

**What it says.** The library can compute "the maximum of sums" in one pass, by fusing `SUM` with `MAX` or `MIN`. The compiled checker once refused the declarations that do this. Two changes made them pass. Each of `SumReduction`'s two `distribute` methods has a `where` condition, such as `where { T extends StandardMax[\T\] }`, which the checker reads as a bound. A `where` condition limits where a declaration applies. The inherited generic `distribute` now answers a pair over its own parameter `K`. The entry adds that the team's commented-out version, over `R`, would move the errors to the generic.

**Is it news?** No. It describes declarations that are in the tree and that pass the checker. The curator decided that the fusion stays. The team's commented-out version is no longer in the file: a search for `PossibleReductionPair[\R\]` in the library finds only the trait's own declarations, so a worker cannot restore it by mistake.

**Is it a defect carried as text?** It carries a fixed defect, row 433, the fusion pairs ill-formed to the checker. The row is closed, with its test `GeneratorDeclarations`. The hand rewrite adds row 744 from F-248, the generic `distribute` under walk: under walk, the team's explicit call `r.distribute[\L1\](q)` stops. That row names its code line, and its fix in walk's dispatch of generic methods is not one line.

**What a worker does differently with it.** Nothing found. The code compiles, and the distance stage, which counts the checker's errors in the library, shows none here.

**Verdict.** Leaves FACTS because its home holds it: the library's code, row 433, the curator's decision that the fusion stays, and the two probe reports on `where` clauses and the generic `distribute`. It leaves 0 of 1,054 characters. The hand rewrite, with F-243, the 13 cleared errors, and F-248, the generic `distribute` under walk, merged in, has 1,416 characters and the workflow's 969.

References
1. FACTS.md, F-242 (1,054 characters); round 2's F-242 section; the workflow's `final.apply`, F-242.
2. `Library/FortressLibrary.fss:3505-3520` (`ActualReduction`'s generic `distribute`), `:3704-3707` (the two `where` conditions); `grep -n 'PossibleReductionPair\[\\R\\\]' Library/FortressLibrary.fss` prints only `:3523`, `:3527`, `:3529`, `:3532`, `:3536`.
3. Ledger rows 433 (FIXED, `ProjectFortress/tests/GeneratorDeclarations.fss`) and 744 (NEGATIVE-VERIFIED, `DottedMethodApplication.java:157`).
4. P-151 (the fusion stays).
5. `explorations/perf-probes/where-clauses/REPORT.md` A.1, A.2.1; `explorations/perf-probes/generic-distribute/REPORT.md` sections 3 and 4.

---

## F-243, the 13 errors that waited on `where` clauses

**What it says.** At two past batches, 13 of the checker's errors in the library were filed as waiting on `where` clauses. All 13 are cleared: 6 by the fusion repair of F-242, 4 by a clause of `AnyList`, 2 by a cast in the identity functions, 1 by conditional extension. Plain library edits would also have cleared 12 of them.

**Is it news?** No. It is the history of a count. Each repair it names has its own entry.

**Is it a defect carried as text?** No. It names row 436, the fallback cast's walk defect, but carries no text of it.

**What a worker does differently with it.** Nothing found. A count of cleared errors at a past batch changes no decision.

**Verdict.** Leaves FACTS because its home holds it: FACTS' history file, and the probe report on `where` clauses, sections A.0 to B.3. It leaves 0 of 1,157 characters. Both rewrites merge it into F-242, the fusion pairs, and move it to the history.

References
1. FACTS.md, F-243 (1,157 characters); round 2's F-243 section; the workflow's `final.apply`, "merge F-243 into F-242".
2. `explorations/perf-probes/where-clauses/REPORT.md` A.0, A.1, A.4, B.0, B.3; `explorations/reviews/batch-17-review.md` section 2.

---

## F-285, the library writes its reductions' static arguments

**What it says.** The interpreter's library writes the element type at every reduction whose big operator's bound names its own parameter, such as `BIG MIN[\ZZ32\]`, and at every list comprehension, such as `<|[\E\] self[i] | i <- r |>`. That holds in the components that the distance stage checks. The compiled checker now infers such an argument itself, but the library's sites stay written. Under walk, one library file outside those components, `PureList`, writes none at its strided subscript, and gets the wrong type:

```
l = <|[\Shape\] Circle, Circle, Circle, Circle, Circle |>   (* a PureList *)
m: List[\Shape\] = l[0:4:2]    (* walk: a PureList[\Circle\], and the binding refuses it *)
```

**Is it news?** The library's convention is not: it is the curator's decision on `SUM` and `PROD`, and the checker's inference (F-364) makes the written arguments optional. The `PureList` sentence is news, and it is a defect.

**Is it a defect carried as text?** Yes. Row 824: `PureList`'s strided subscript, `<| self[i] | i <- r |>`, writes no static argument, and under walk it answers a list typed at its elements' run-time types. The fix looks like one line, the same as `List`'s: `<|[\E\] self[i] | i <- r |>`. The row itself gives that line as the workaround. This is the same kind of low-hanging fruit as the curator's shifted-array-view case, and the curator's decision on fixing defects as the work goes covers it. The coordinator did not run the change; the row's `XXX` test would show it.

**What a worker does differently with it.** Nothing found beyond the row. The rest of the entry describes code that a worker reads in the library.

**Verdict.** Leaves FACTS because its homes hold it: the library's code, row 824 for the defect, F-364 for the checker's inference, and the report on the body arguments, sections 3, 5, 7 and 9. Row 824 should be fixed rather than carried. It leaves 0 of 1,681 characters. The hand rewrite, with F-220, `body`'s parameter type, merged in, has 1,131 characters. The workflow's, with F-220 and F-85, the two library repairs, has 1,571.

References
1. FACTS.md, F-285 (1,681 characters); round 2's F-285 section; the workflow's `final.apply`, F-285.
2. `Library/PureList.fss:73` (`<| self[i] | i <- r |>`); `Library/List.fss:151` (`<|[\E\] self[i] | i <- r |>`).
3. Ledger row 824: NEGATIVE-VERIFIED, `ProjectFortress/tests/XXXPureListStridedSubscriptObjectsWalk.fss`; workaround "write `[\E\]` the same way".
4. P-78; P-180 (defects fixed as the work goes).
5. `explorations/compile-ladder/rung-body-arguments/REPORT.md` sections 3, 5, 7 and 9.

---

## The verdicts of this share, by count

- Stays as a fact: none.
- Shrinks to one or two sentences: one, F-78, the order of the checker's attempts, 337 of 1,260 characters kept.
- Leaves FACTS because its home holds it: fourteen, 14,111 characters.
- Leaves once the defect is fixed: none as a verdict, but the one live sentence of F-285, the library's written arguments, is row 824, a one-line fix.

What remains: 337 of 15,371 characters, 2%. The entries that leave share one trait: each restates a source that the tree already has. The inference chapter is the revival's own text and holds the rules. The curator's decisions hold the choices. A closed ledger row holds a repair. The library's code holds its own lines. The defects that these entries name and that stay open, rows 436, 506, 507, 510, 559, 705, 744 and 824, are each a ledger row with its workaround. Of them, only row 824 looks like a one-line fix.
