<!-- What = should answer for two values whose types no type can hold, as the ZZ64 3 beside the RR64 3.0 (review-queue item 714): the judgement, a refusal, as < and + already give, reached by giving the library's general = an api of its own that a program does not see; the team's word on equality in order of time with commits, Guy Steele's half-day trial of a general = in the compiler's library on 5 January 2011 and his Equality trait of 14 January among them; who relies on =, and which laws each way keeps; the peers; the cases that embarrass each way; what the refusal costs, checked on a copy of the library. 2026-12-23. -->

# `=` between two types that no type can hold

Written for review-queue item 714, on `main` at `28bcf32b31`, whose code is `54323c51ee`'s. It is the ground for a decision that is the curator's. No file of the original tree is changed.

**What the coordinator chose, on 23 December, and the curator opened again at 23:00 UTC that day:** the comparison by exact value, `perf-probes/generic-equals/8-equals-by-value.patch`, not the refusal that this study recommends. The coordinator chose it, by the curator's rule that the default stands after a study and a Fable review; it is rung B's fourth step of climb batch 44's run 2, and lands only at the curator's word (review-queue item 714). The review, `equality-across-types-2026-12-23/evidence/fable-review.md`, finds the team's word for a refusal weaker than this study does, and the exact value stronger. The refusal stays possible later; section 5 holds what it would still cost.

## The judgement, in plain words

Fortress has twelve built-in number types, and none is a kind of another. Where a conversion loses nothing, Fortress makes it for you: a `ZZ32` (Swift's `Int32`, Java's `int`) beside a `ZZ64` (`Int64`, `long`) becomes a `ZZ64`, and the two compare. A `ZZ64` and an `RR64` (`Double`) have no such meeting place, because neither can hold every value of the other. For those two, `n + x` and `n < x` are errors today. `n = x` is not: it says `false`, with no warning.

**`n = x` should be an error too, like `n + x` and `n < x`.** That is Swift's answer. In Swift, `==` works on a type that says it is `Equatable`; the identity test has its own sign, `===`; and `Int64 == Double` does not compile. Fortress has the same two parts already: the trait `Equality`, and the operator `SEQV`, also written `===`. What stands in the way is one extra declaration in the library, a general `=` that takes any two values whatever.

**Example 1. The same number, three answers.**

    i: ZZ32 = 3
    n: ZZ64 = 3
    x: RR64 = 3.0

    i = n          (* true,  today and after *)
    i = x          (* true,  today and after *)
    n = x          (* today: false.   After: an error; write n.asRR64 = x, which is true *)

Today `i` equals both others, and they do not equal each other. Change the declaration of `i` from `ZZ32` to `ZZ64`, and a comparison in another part of the program flips from `true` to `false` without a word.

**Example 2. The slip that you want to be told of.**

    s: String = "3"
    m: Maybe[\ZZ32\] = Just(3)

    s = i          (* today: false.   After: an error *)
    m = i          (* today: false.   After: an error; Swift accepts this one, by wrapping i *)

These have nothing to do with floats. The same extra declaration swallows them. An answer "by value" for numbers would leave them as they are.

**Example 3. Code written once for all integer types.**

    euclid[\I extends Integral[\I\]\](a: I, b: I): I =
        if b = 0 then a else euclid(b, a REM b) end

Here `b - 1` and `b < 1` are errors today, because the checker does not know that a `0` or a `1` can become an `I`. `b = 0` is accepted and is wrong: compiled, a zero `ZZ64` does not equal this 0, and the program divides by zero. After: an error at `b = 0`, and the program writes `b = b.zero`. That is how the team's own generic code asks the question (`DIVIDES`, section 1, row 9).

**If a refusal is not wanted, the second choice is the exact value** (patch 8 of the earlier probe). `false` is the one answer that I would not keep.

**How sure.** That the compiler's library, as its authors left it, refuses `n = x`: certain, it is a run. That a designer of this team would refuse in the one library too, with the numbers as they are: about four in five. That `false` is the worst of the three: nearly certain.

**What is lost.** `a = b` for two variables typed `Any` or `Number` is an error in a program's text; it writes `a SEQV b`, or finds the types first. An object that wants `=` says `extends Equality[\Pt\]`, one phrase, and then has today's answer. And the written conversion rounds: `n.asRR64 = x` is `true` for 2^53 + 1 and 2^53. Section 6 has the small addition that mends this.

**What it costs.** No new rule in the checker. The library's general `=` moves out of a program's sight, into an api of its own; the checker accepts the library so, and refuses the three examples. Walk, the interpreter, loads it too, and stops at `n = x` as it stops at `n < x`. Two things are open: `=/=` needs a form of its own, without which some valid comparisons are refused, and nothing of it has run as bytecode (section 5, "What a rung needs to know").

**Two ways for two places.** In a program's text, refuse. Inside a container of `Any`, where one list holds a string and two kinds of 3, nothing can be refused, and `k IN xs` has to say something. There the present answer stays: the elements' own `=` where they have one type, else strict equivalence.

---

## 1. The team's word, in order of time

`n = x` is always the `ZZ64` 3 beside the `RR64` 3.0. "Read" means that I read the code at that commit and did not run it.

| | When, who | What | `n = x` |
|---|---|---|---|
| 1 | 2007-01-04, committed by Maessen (`72ae6881b1`, the first commit) | the interpreter's library: `opr =(a:Any, b:Any) = false`, and `=` over two `Number`s by their floats (`ProjectFortress/FortressLibrary.fss:64`, `:962`) | `true`, read |
| 2 | undated and unsigned, in the tree from 2009-11-02 (`cec470a34b`); older than row 5's text, since it still has functions throw at a comparison | "Equality = is overridable and should be for apples-to-apples comparisons. By default equality is equivalence. It may be its own trait, with equivalence as the default definition." It leaves open whether unlike values give an exception or `false` (`Specification-1.0-frozen/appendices/future.tex:727-744`) | not said |
| 3 | 2007-12-06, Maessen (`91ab8926ab`) | the trait `Equality[\Self\]`, `opr =(self, other:Self)`, "excludes { Number } (** Until Number is an actual type. **)" | as row 1 |
| 4 | 2008-03-04 and 03-06, Maessen (`d56a402b4`, `21946c933`) | the general `=` becomes `a SEQUIV b`, called "preliminary (unsatisfactory)"; its test holds a `ZZ32` 45 and an `RR64` 45.0 to be `SEQV` | as row 1 |
| 5 | the specification's text, in the tree from October and November 2009, unchanged in the Working Draft of 2011 | `SEQV` is `false` for "different dynamic types" (`basic/objects.tex:431-433`). `=` belongs to a type and takes that type (`IdentityEquality`, `advanced-lib/algebraic-constraints.tex:138-142`; `ZZ`, `basic-lib/basic-integers.tex:144`; `QQ`, `basic-lib/numbers.tex:133`). No general `=` anywhere. `case` uses `=`, and "it is a static error if the specified operator is not defined for these types" (`basic/expressions/case.tex:52-53`) | an error, unless a coercion helps |
| 6 | the same text, the coercion chapter | "Fortress supports the automatic conversion of integer values to floating-point values" (`basic/conversions-coercions.tex:62-66`). A type parameter has no coercions: `:348` | by this sentence `true`, rounded |
| 7 | 2008-07-09, Ryu, "Implemented RR32 with Guy" (`9a842ffca9`); 2008-12-15, Maessen (`267a1c8daf`) | tests that compare the ten pairs: six lines of `testRR32.fss`, an integer beside an `RR32`, as `assert(truncate v, four)`; two of `expTest.fss`, an `RR64` beside `1/256` | they expect `true` |
| 8 | 2008-09-30, Maessen (`e109c98122`) | "We need to do the coercion explicitly on the Fortress side using `asFloat()`" | `true`, by `asFloat(self) = asFloat(b)` |
| 9 | 2009 to 2012, the interpreter's library as left (`a874948ac:Library/FortressLibrary.fss:96`, `:357`, `:628`) | both together: the general `=` by `SEQV`, `Number`'s by floats. Generic code asks for zero as `self =/= self.zero` | `true`, read. So is 2^53 + 1 beside 2.0^53 |
| 10 | 2009-06-09, Allen (`e7f37cb550`) | the compiler's library starts as a copy, with `opr =(a:Any, b:Any)` commented out | an error, read |
| 11 | 2009-11-17, Maessen with Allen, Hilburn and Kilpatrick (`128f313b5`); 2010-01-13, Allen (`d0cde7d178`) | "as we gradually migrate to a flat numeric hierarchy". `ZZ64` excludes `RR64`. `RR64` converts from `RR32` and a float numeral, from no integer | an error, read |
| 12 | 2011-01-05, Steele, 16:32 to 22:25 UTC (`4a3f153757`, `8f7e5410a3`) | he puts `opr =(a:Any, b:Any) = (a===b)` into the compiler's library, and takes it out the same day, "Not fully fixed, but better" | `false` for six hours, read |
| 13 | 2011-01-14, Steele (`96e8af4c7a`), after four small tests of the idea on 13 and 14 January | `CompilerAlgebra`: `trait Equality[\Self\] comprises Self`, with `=` by `SEQV`, and `opr =/=[\T extends Equality[\T\]\](a: T, b: T)`, for equal types only | an error, read |
| 14 | 2011-11-03, Steele, "Some tweaks to use of Equality trait" (`4a1ca19d84`); 2012-06-06 (`59fdeff622`) | `ZZ32`, `ZZ64`, `RR64`, `RR32` and `Character` each extend `Equality` of themselves, as `Boolean` did; later `ZZ`, `NN32`, `NN64`. `StandardTotalOrder` extends `Equality`. A container drafted for the same library, commented out, asks its elements for it: `trait Condition[\E extends Equality[\E\]\]` (2011-09-02, `b2f311d662`, `Library/CompilerLibrary.fsi:191` today) | an error. Run on today's tree: 'Could not check call to operator =' |
| 15 | 2012, the restart (`Documentation/Specification/`) | the overview of operators is the old text. The chapters on coercion, objects and `case` hold only their headings. The number types are "mutually exclusive" (`Prose/Language/types.tick:978`) | silent |

**Where the later word departs on purpose.**

- *The numbers became siblings.* A commit message says so (row 11), and P-43 rests on it.
- *`=` became a property that a type claims for itself.* Row 14 builds it alike for all the types, which is P-26's test for code that counts as a decision. It is the second half of the old note's sentence, "it may be its own trait, with equivalence as the default definition" (row 2). Row 2's first half, the general `=`, was tried and left.

**Where it is only unfinished.**

- *Why the general `=` went on 5 January is not written down.* The same commit repairs `OverloadSet.java`, so it may have gone as a workaround for the compiler. What counts for me is that it never came back in the next nineteen months, while its author reworked `Equality` again and again (`5732babb2d`, `9884fb7e9e`, `b2f311d662`, `4a1ca19d84`, `655e65d530`, `59fdeff622`).
- *`Some`'s `=` and `IN` are commented out* in the compiler's library (`CompilerBuiltin.fss:1320-1321`), and `BirdyLib/List` has no `=`: a container of any element had no way to say "if the element can". Members under a condition were not built. The checker has them now (P-151); walk's half is open (R-774, R-777).
- *`RR64` takes no integer*, against row 6. The curator settled that: exact conversions are implicit, lossy ones written (P-74).

**A mixed collection.** I found no search in one. The team's lists of `Any` carry format arguments and generated values (`Library/Format.fss:408-438`, `ReflectiveQuickCheck.fss:245`); its lists and sets of `Number` are built and printed (`demos/Generator2Demo.fss:67-79`). Two of its tests rest on a general `=` across types: `GS3.fss:22` wants a `G[\String\]` and a `G[\ZZ32\]` unequal, and `generatorTest.fss` compares values typed `Number`.

## 2. Who relies on `=`

| Use | Where | What it needs |
|---|---|---|
| A search in a list, an array, a `Maybe` | `Generator`'s `IN`, `x=y` (`Library/FortressLibrary.fss:1598`); `indexOf` (`:2435`); `Just` (`:2012`) | the element's own `=`; never an error halfway |
| A set, a map | ordered by `CMP` over one type, `E extends StandardTotalOrder[\E\]` (`Library/Set.fss:25`) | `=` agrees with `<` |
| `case` | `basic/expressions/case.tex:47-53` | the text wants an error where `=` is not defined |
| `assert(a, b)` | `FortressLibrary.fss:311-316` | a loud failure; it prints both types |
| Generic code over a number type | `Integral`'s `DIVIDES`; a program's Euclid | one answer at every type |
| Sorting | `CMP` and `<`, one type | trichotomy: one of `<`, `=`, `>` |
| A hash | not built (F-524). The text ties `hash` to `SEQV`, not to `=` (`basic-lib/objects.tex:46-48`) | equal keys, equal hashes |
| `=/=` | `NOT (a = b)`, by the text and the library | follows `=` in each way |
| A program's own number type | `Wide`, with one `=` and a coercion from `ZZ64` (`LawsOfEquals.fss`) | its own `=` reaches what converts into it |

**The laws**, from `LawsOfEquals.fss`, run under walk with each library and compiled with the library as landed:

| | `false`, as landed | By exact value | Refused |
|---|---|---|---|
| Reflexive | all but a NaN | the same | the same |
| Symmetric | yes | yes | yes |
| Transitive, the library's numbers | **no**: `i = n`, `i = x`, not `n = x`; also `i = q`, `i = x`, not `q = x` | yes, since every implicit conversion is exact | no false answer; the third is not a program |
| Transitive, with `Wide` | **no** | **no**: `Wide(3) = n`, `n = x`, not `Wide(3) = x` | no false answer |
| Agrees with `<` | `n = x` is `false` where `n < x` is refused | the same mismatch: an equality with no order beside it | yes, both refused |
| The same answer when `ZZ32` widens to `ZZ64` | **no**, silently | yes | no, but you are told |
| The same when a number is held at `Any` | compiled **no**: `i = n` turns `false` | yes for the library's numbers | refused in a program's text |
| Walk and compiled alike | not at `Any` or in generic code (P-209) | yes, but for the rest of the exception | both refuse, walk when the line runs, as for `<`; at `Any` walk goes on comparing two numbers that have a common type, until it runs the checker |
| Survives a new type that holds both | **no**: `false` would become `true` | yes | yes: an error would become an answer |

The last line matters for a library that grows. The day someone adds a 128-bit float, `n = x` has a meeting place. Under `false`, old programs change their answers.

## 3. The peers, as context

| | An integer beside a float | What it regrets or warns of |
|---|---|---|
| Swift, Rust, Haskell | refused; one type on both sides | nothing about this. Swift compares two integer types by value |
| Java | `==` on primitives rounds: 2^53 + 1 `==` 2.0^53 is `true` (run). `Long.equals(Double)` is `false`, and so is `List.of(3L).contains(3)` (run) | the second is the best-known trap of boxed numbers, and it is today's Fortress |
| Scala | as Java for `==`, by value also when boxed | "Universal equality is convenient. But it is also dangerous since it undermines type safety." Scala 3 adds an opt-in refusal ([multiversal equality](https://docs.scala-lang.org/scala3/reference/contextual/multiversal-equality.html)) |
| Python, Julia | by exact value: 2^53 + 1 is not 2.0^53, 3 is 3.0 (Python run) | equal numbers must hash alike ([Julia](https://docs.julialang.org/en/v1/base/math/)); in Python 3 and 3.0 are one key of a dictionary (run). `Fraction(1,10) == 0.1` is `False` (run) |
| Clojure | two operators: `(= 1 1.0)` is false, `(== 1 1.0)` is true | "It would be difficult (if it is even possible) to make `hash` consistent with `=` if it behaved like `==`" ([guide](https://clojure.org/guides/equality)) |
| Common Lisp | `eql` is strict by type, `=` compares numbers by exact value | the old rule rounded; the vote of January 1989 made it exact, since "this change prevents the breakdown of transitivity" ([CLtL2, 12.1](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/ai-repository/ai/html/cltl/clm/node122.html)) |

Languages that check types before they run refuse; languages that do not compare by exact value. Only boxed Java and Clojure's `=` say `false`, and Clojure gives you the other operator beside it. The Swift, Rust, Haskell and Scala entries but the quotation are from knowledge of the languages, not run here.

Common Lisp counts twice here. Guy Steele wrote the book that reports that vote. So the author of rows 12 to 14 knew the answer by exact value well, and for Fortress wrote the other.

## 4. The cases that could embarrass each way

Run under walk on the landed library, on the one with patch 8's library part, and on one without a general `=`; the landed one also compiled. "Refused" is the checker's answer (`RefusedEquals.fss`).

| Case | `false` | By exact value | Refused |
|---|---|---|---|
| 3 and 3.0 | `false`: **the embarrassment** | `true` | told |
| 2^53 + 1 and 2.0^53 | `false`, right | `false`, right | told; the written conversion says `true` |
| 1/10 (`QQ`) and the `RR64` 0.1 | `false` | `false`, though `tenth = 0.1` with the numeral is `true`: right, and hard to explain | told |
| 1/4 and the `RR64` 0.25 | `false`: wrong by value | `true` | told |
| A NaN | equals nothing, also held at `Any` | the same | the same |
| An infinity beside an integer | `false` | `false` | told |
| 0.0 and -0.0 | `true`, also at `Any`; `SEQV` says `false` | the same | the same |
| A size (a `nat` used as a value) | it is a `ZZ32`: no new case | the same | the same |
| `'a' = 97`, `"3" = 3`, `Just(3) = 3`, a list and its element | `false`, silently | **`false`, silently** | told |
| `Just` of a `ZZ32` 3 and of a `ZZ64` 3 | `false` | **`false`, beside `i = n` `true`** | still `false`: `Maybe`'s own `=` takes any other `Maybe` |
| A `List[\ZZ32\]` and a `List[\ZZ64\]` of 3 | `false` | **`false`**, the same | told |
| A list literal of mixed numbers, counted for 3 in a `List[\Any\]` of `ZZ64`, `RR64`, `ZZ32` 3s | walk: 3 for a `ZZ32` key, 2 for the others; compiled: 1 for each | 3 for each | as landed |
| Two values typed `Any` or `Number` | the types decide | by value | **refused**: the price |
| An object with no `=` | `SEQV` | `SEQV` | **refused until it extends `Equality`**: the price |
| Generic `b = 0` | compiled wrong | right | told |
| The speed of generic `=` in a hot loop | none lost: at one type the dispatch runs the type's own `=`, and the general body is never entered | the same for numbers; two type tests more for objects without `=` | none lost, and with a bound the checker knows the declaration. No timing was taken |

**What the exact value does not mend** is the third column's bold lines. It answers one family of comparisons, bare numbers of the library's own types. It stops at a program's number type, at any container and at every slip between a number and something else.

**One more point against the exact value.** P-43 says that `Number` has "no catch-all operators". Patch 8 is one, spelled as a type test inside the general `=`.

## 5. The judgement, with its costs

### Why a designer of this team would refuse

1. **It is their last word, and by the curator's rule it wins.** P-26: code counts as a decision "where the team built it alike for all its types". Rows 13 and 14 are that. The interpreter's `=` is the earlier word, and its answer rested on the tower that the same people took down.
2. **Their text agrees.** The Working Draft has no general `=`, gives `=` one type, and asks for a static error in `case`.
3. **It is what "`=` works like `+`" says** (P-165). With a general `=`, `=` is the only operator that never refuses.
4. **It adds no rule.** The checker refuses because no declaration fits, which is how every other call is refused. Nothing names `=`, so P-190 is kept.
5. **It can be taken back.** A program that is refused today can be given an answer tomorrow, and no other program changes. An answer given today cannot be refused tomorrow without breaking programs.
6. **It is what users of `fortress compile` have now.** The compiler's library refuses `n = x` today (`EqRefused`, in Commands). At the switch-over, `false` would be a step back.

### What the refusal costs, checked

*The small form.* The general `=` and `=/=` stay as they are, but in an api of their own, which the library's components import and a program does not see, unless it writes `import GeneralEquality.{...}`. Taking the two lines out of `FortressLibrary`'s api alone is not allowed: of a set of overloaded declarations "it is not permitted to export some of them and not others" (`basic/components/source-code.tex:424-425`), and the checker says so. On copies of the library:

- The checker finds no error in `FortressLibrary`, in the new component, or in the other twelve components that the gate compiles. What that leaves of `=/=` is point 4 below.
- `RefusedEquals.fss` has 21 comparisons by `=` and `SEQV`. All are accepted today. Ten are refused: `n = x`, `q = x`, `s = i`, `c = i`, `m = i`, a list of `ZZ32` with one of `ZZ64`, two objects that declare no `=`, two `Any`s, two `Number`s, and the generic `b = 0`. Accepted are `n = i`, `i = u`, `n = 7`, `n.asRR64 = x`, `x = y` for an `RR32` `y`, `b = b.zero`, `a SEQV b`, a pair with its elements' types the other way round, and two lists of one type.
- microGPT's C4 checks with no error. Of 100 of the team's tests, checked one by one, 60 pass and 34 stop with the messages that they give today. Three find no helper component, since my copy left `test_library` out. Three are refused at an `=`: `GS3.fss`, and `OverloadConstructor2.fss` and `OverloadConstructor3.fss`, whose generic object compares two values of an unbounded `T` and needs `T extends Equality[\T\]`.
- Walk loads the library in this form if `FortressLibrary` writes `import GeneralEquality.{...}`. Numbers with a common type compare as before, `n = x` stops, 'Failed to find any matching overload', and lists, sets, `Just`, `IN` and `assert` of a pair answer as before. A program that imports `GeneralEquality.{...}` has today's answers back: `n = x` is `false`, and an object with no `=` equals itself.
- Under walk, the same 200 team tests as below give the same result, 190 pass and the same three stop.
- `assert(n, x)` stays a call of a generic function, so it is not refused. It fails, loudly: 'FAIL: ZZ64: 3 =/= RR64: 3.0'.

*The whole form.* The two declarations leave the component too, and generic code that compares says so, `E extends Equality[\E\]`.

- The checker then reports 40 errors at **23 places** of `FortressLibrary.fss`. Each compares two values of a type parameter that no bound gives an `=`: four in `assert` and `deny`, one in `MATCH`, two `IN`, four in `Just`, one in `indexOf`, the array's `=`, eight in four reductions over pairs, two in the `=` of tuples. No comparison of two known types is among them.
- Walk loads the library, and all pairs of numbers that have a common type still compare, the ones that meet at a third type too: `i = u` for a `ZZ32` and an `NN32`. `n = x` stops: 'Failed to find any matching overload'.
- Of 200 team tests drawn at random from 325, 193 could run in my folder, and 190 pass under walk. The three that stop: `GS3.fss` (two unlike instances, which it wants unequal), `ReflectiveQuickCheckTest.fss` (two objects of `Library/Reflect.fss:138` that declare no `=`), and `Brackets.fss:35`, `=/=` between a `ZZ64` and a `ZZ32`, 'Ambiguous coercion': `=/=` needs Steele's bounded form of row 13. Walk sees no static types, so this count is a floor.

*What a rung needs to know.*

1. **Walk's loader never ends if the import is by name,** `import GeneralEquality.{opr =, opr =/=}`, my first form. The loop is the fixed point in `Driver.evalComponent` (`ProjectFortress/src/com/sun/fortress/interpreter/Driver.java:198-207`).
   - By reading, `DesugarerVisitor.injectAtTopLevel` (`interpreter/rewrite/DesugarerVisitor.java:438-458`) meets two sources for `=`, drops the name, notes it in `excludedImportNames`, and reports a change. The import by name (`Driver.java:301`) and `Driver.injectLibraryTraits` (`:339-353`) put it back in the next round without looking at that note. The import on demand looks (`:320`, `:325`), and so the loop ends there.
   - It is a defect of today's tree, with a five-line program: R-1692. The rung can write `{...}` and leave it, but a program that imports the general `=` by name would meet it, so its repair belongs there.
2. **None of the refusal has run as bytecode.** On the compiled path only the checker ran: on `FortressLibrary`, `GeneralEquality`, the other twelve components, `RefusedEquals.fss`, C4 and 100 team tests. Never compiled to class files, and so never run:
   - `GeneralEquality` itself, and the fourteen components beside it;
   - the general `=` called from another component, so whether its dispatch at run time still finds each type's own `=`, a program's own type among them, in `IN`, `Just`'s `=`, `assert` and a tuple's `=`;
   - a program that imports it;
   - microGPT's three programs, their answers and their speed; C5 and the APL program were not checked either.
   The whole form was not brought to zero errors, so there is nothing of it to compile yet.
3. **`b = b.zero` dies compiled today** (R-1602), and it is what a refused `b = 0` becomes.
4. **`=/=` is the harder half.** With nothing but the two declarations moved, both paths refuse a valid comparison: `n =/= i`, the wider type at the left, 'Ambiguous coercion', since most number types have no `=/=` of their own and inherit `Equality`'s. `i =/= n` passes. I tried two cures on the copy:
   - *Each integer type declares its own `=/=`,* 18 lines in the four files, as the compiler's library does. The numbers are right in both orders on both paths. A program's own number type is not: `n =/= w` is refused where `n = w` is `true`.
   - *Steele's form of 14 January 2011,* `opr =/=[\T extends Equality[\T\]\](a:T, b:T)`, in place of the four `=/=` of `Equality`, `RR64`, `RR32` and `QQ`, and one each for pairs and triples. Under walk every case is right, a program's own number type and tuples too, and `n =/= x` stops. The checker still refuses `Just(1) =/= Just(1)`, whose `Equality` is `AnyMaybe`'s and not its own type's. It also reports one error in the library, a Return Type Rule between this declaration and the general `=/=`, both of which answer `Boolean`; I did not trace it.
   The second is the team's and the shorter. It needs those two repairs. `small-form.patch`, in the folder beside this note, holds the small form with it; it applies on `main` at `e409f060b4` and is a probe's, not a rung's.
5. **The suites, the demos and the distance stage** have run on neither form.

**The order that I would take:** the small form first, before the switch-over, since the compiled path would otherwise begin to accept `n = x` there; the whole form when the library's generic code gets its bounds, or never. With either goes the repair of R-1602, without which `b = b.zero` dies compiled.

### The strongest argument against

The library that the revival builds on is the interpreter's, and it had a general `=` from its first commit to its last. Its authors' tests compared an integer with a float and a rational with a float, eight lines, and expected `true` (row 7). The specification's own coercion chapter promises that an integer stands in for a float (row 6). And the person who wrote the compiler's `Equality` first tried the general `=` and dropped it on a day of compiler trouble. One can read all this as a team that wanted `3 = 3.0` to be `true`, whose compiler was not ready. By that reading the finished design is the exact value.

I weigh it lower for three reasons. The `true` of rows 1 to 9 came from the tower, which is gone. It was a rounded `true`, which the curator's rule on conversions forbids. And in the nineteen months after January 2011 the same author returned to `Equality` again and again, each time towards one type on both sides.

### What would change my mind

- A text of the team after January 2011 that asks for the general `=` back. I searched the commit messages, the libraries, the tests, the papers' folders and the restart; mail and wiki are not in the tree.
- The bounds failing in practice: if a container of any element could not offer `IN` "where the element can", the whole form would cost users too much. The small form does not depend on it.
- Programs that keep numbers in variables typed `Number` and compare them. I found one, a test.

## 6. What to put beside the refusal

`n.asRR64 = x` rounds. The exact question, "is this float this integer?", has no short form, because no float converts into `QQ`, not even when written. A getter `asQQ` on `RR64` and `RR32`, exact, that raises at a NaN and at an infinity, gives it: `n = x.asQQ`. A `ZZ64` converts into `QQ` by itself, so this runs `QQ`'s own `=`. Its body is written: `exactRR64` in the probe's patch 8. This is a proposal of mine; the team's texts name no such getter.

## 7. The earlier report, corrected

On `perf-probes/generic-equals/REPORT.md`, section 15.2, and item 714.

1. **"No program in the tree is known to meet either case."** Eight lines of two team tests did. The revival rewrote them on 2026-11-07 (`a97d60dc60`), as `CLIMB-BATCH-27.md:599` records, so the marker of December could not see them.
2. **Way B's first objection falls.** It is said to refuse `<|"x", 1|>`. A list literal is a varargs parameter, and the same report's patch 7 has the rule that such a parameter relates no two of its arguments. B still needs a new rule, and G does not.
3. **Way G was put aside unbuilt, for its price.** The price is 23 places in the main component, not "at least 19", all of them in generic bodies; and it need not be paid at once, since the two declarations can move to an api of their own.
4. **Way E "none" under "a silent wrong answer".** `Wide(3) = n`, `n = x`, and `Wide(3) = x` is `false`; and the slips of example 2 stay silent.
5. **"None of the team's libraries met the question: no library had a mixed `=`"** (`reviews/numerals-beside-typed-values-2026-12-22.md`, section 2.1). The interpreter's had one, `Number`'s, and `RR32`'s over `Number`.
6. **P-165's reason, "the team's compiler prelude declares no general one"**, holds for the tree as left. It had one for six hours, which makes the reason stronger.

## 8. For the record

### Defects

Three, each with its row; none has a gated test yet.

- **R-1690.** Compiled against the one library, a `case` whose comparison runs the general `=` stops the code generator, 'Error trying to close method scope', also at two objects of one type that declares no `=`.
- **R-1691.** The checker accepts a `case` whose `=` takes no two values of those types, where the text asks for a static error; on the compiler's library the code generator then dies.

- **R-1692.** Under walk a program that imports by name an operator that the library declares too never starts (`ImportOperatorByName.fss`, with `PlusOf.fsi` and `.fss`). Compiled it runs.

### Decisions

None is the curator's. I read `Any` in a program's text as refused with the rest, because P-165 says that `Number` declares nothing and the Draft's `Any` has only `SEQV`. I did not run the suites on a changed library, by the skill's rule for a probe.

### The decision not taken

**Item 714.** The ways, with what each keeps: `false` keeps the tree as it is; the exact value changes the body of the general `=` (patch 8, 51 lines); the refusal moves two declarations to an api of their own and gives `=/=` Steele's form, and changes P-165's sentence on the general `=` and P-168's "where a type declares no `=`". Words for P-165, if the refusal is taken: "The library offers a program no general `=`. A type that can be compared extends `Equality` of itself, or declares its `=`. Two values of different types compare where one type takes both; elsewhere `=` is refused, as `+` and `<` are, and the program writes the conversion, or `SEQV`."

### Sentences of the specification that it would make false

`Specification/appendices/changes.tex`, the entry `revival-generic-equals`: "\Library\ declare opr =[T](a:T, b:T)", and "The ten pairs that no type takes both … compare as before: = is false, with no error."

### For FACTS

- The team's compiler library gives `=` only to a type that extends `Equality` of itself, from 2011-01-14, and to every number type, `Boolean` and `Character` from 2011-11-03 (`96e8af4c7a`, `4a1ca19d84`); it declared a general `=` for six hours on 2011-01-05. Read in the code. A later worker would take the interpreter's general `=` for the team's last word.
- Of the one library's fourteen gated components, only `FortressLibrary` uses the general `=`, at 23 places, all at a type parameter. Shown by a copy of the library, not by a test.

### Commands

- `FORTRESS_AUTOHOME=<tree>` beside `FORTRESS_HOME`: a tree whose `ProjectFortress/build` is a link into another tree reads that other tree's library without it. My first runs did, and gave three equal answers.
- `EqRefused`: `f(x: RR64, n: ZZ64): Boolean = x = n`, `fortress compile` without `FORTRESS_LIBRARY`: 'Could not check call to operator ='.
- The samples of team tests: `python3`, `random.seed(714)`, `random.sample` of 200 from the sorted list of `a874948ac:ProjectFortress/tests/*.fss` without the `XXX` files, run by `rung-inference-walk/harness-one.sh`; 100 of those 200, by `shuf --random-source=<(yes 714)`, checked by `FORTRESS_LIBRARY=one fortress typecheck`.

The programs are in `equality-across-types-2026-12-23/`: `LawsOfEquals.fss`, `RefusedEquals.fss`, `CaseOfTwoTypes.fss`, `ImportOperatorByName.fss` and its `PlusOf`. `small-form.patch` is there too.
