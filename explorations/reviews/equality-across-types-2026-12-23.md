<!-- What = should answer for two numbers whose types no type can hold, as the ZZ64 3 beside the RR64 3.0 (review-queue item 714): the exact value, taken on 2026-12-24 as the default of the second Fable review at the curator's word, for climb batch 44's run 2; what = meant from the original number tower to the flat library; what Guy Steele's Common Lisp and Scheme show and do not show; which of the team's sources are decisions and which unfinished work; what was right before 7 November and before 23 December, what broke when, what repairs it, run on both paths; what the curator was asked on 27 September, with no answer found, and what they answered on 6 November, when the ten pairs were put to them as errors; why < should follow, exactly, and three forms of it tried; the refusal kept as a separate question, with its costs. 2026-12-23, revised 2026-12-24. -->

# `=` between two types that no type can hold

Written for review-queue item 714, on `main` at `f68e9b764a`. No file of the original tree is changed.

**The outcome, 24 December 2026: the exact value.**

- *By whom.* The curator, going to sleep, on the second Fable review: "take its new default" (`coordinator/HELD.md`, 00:30). The coordinator carries it out. The curator reads the result in the morning, and can take it back.
- *On what ground.* This study, and the review, which comes to the same at about four in five (`equality-across-types-2026-12-23/evidence/fable-review-2.md`). The compiled runs of section 3 came after the review.
- *Where it lands.* Climb batch 44's run 2, rung B: patch 8, with `infinities.patch`, and the generic Euclid as a test.
- *What the curator should know before confirming it.* On 6 November they answered "Strike." to a message which said that these comparisons "become errors unless written out". That was never built, and the exact value is another answer (section 3).

The first form of this study, of 23 December, recommended a refusal. The curator asked for it to be judged again, through the original number tower, and the judgement changed. The first Fable review had come to the exact value too (`evidence/fable-review.md` there). Git keeps the first form.

## The judgement, in plain words

Fortress has twelve built-in number types, and none is a kind of another. Where a conversion loses nothing, Fortress makes it for you: a `ZZ32` (Swift's `Int32`, Java's `int`) beside a `ZZ64` (`Int64`, `long`) becomes a `ZZ64`, and the two compare. A `ZZ64` and an `RR64` (`Double`) have no such meeting place, because neither can hold every value of the other. There are ten such pairs, each with a float in it. For them `n < x` is an error today, and `n = x` says `false`, with no warning, even for 3 and 3.0.

**`n = x` should say whether the two are the same number, exactly.** Wherever this team wrote down or built `=` between numbers of different types, it asked that: the specification for integers and rationals, Guy Steele's code for them, and, for a float beside an integer, the interpreter's library from its first commit to its last and the specification's rule that the integer converts. Those last two round. When the number types became siblings, what changed was how two numbers meet. Nobody decided that `=` should mean something else. The answer `false` is a gap that our own change of 7 November left. Nobody chose it (section 3).

    i: ZZ32 = 3
    n: ZZ64 = 3
    x: RR64 = 3.0

    i = n          (* true,  today and after *)
    i = x          (* true,  today and after *)
    n = x          (* today: false.   After: true *)

    m: ZZ64 = 9007199254740993          (* 2^53 + 1: no RR64 holds it *)
    y: RR64 = 9007199254740992.0        (* 2^53 *)
    m = y          (* false, today and after: they are different numbers *)
    m.asRR64 = y   (* true: the written conversion rounds first *)

    euclid[\I extends Integral[\I\]\](a: I, b: I): I =
        if b = 0 then a else euclid(b, a REM b) end
                   (* compiled today, a zero ZZ64 or ZZ32 does not equal this 0, and the program
                      divides by zero. After: right for every integer type *)

**What changes against the first judgement, and why.**

| | 23 December | Now |
|---|---|---|
| `n = x` | an error in the program's text | the exact comparison |
| The compiler library's refusal of `n = x` | the team's last decision | a table of conversions that was still being filled. The same library refuses `3 = 3.0` too |
| Steele knew the exact comparison from Common Lisp | "and for Fortress wrote the other" | he wrote it for Fortress as well, for the integers and rationals, in July 2008. For a float beside an integer he left nothing in the compiler's library, neither a yes nor a no |
| The specification's sentences on comparing numbers | left out | taken in (section 1) |
| Whether objects with no `=` of their own may be compared at all | part of the same answer | a separate question, still open, and not about numbers (section 8) |

What stands: `false` is the worst of the three answers. The refusal can be built, at the cost that section 8 gives.

**How sure.** That `false` has to go: nearly certain. That the exact comparison is the finished form here, where lossy conversions are written out (P-74): about four in five. The doubt is that no sentence of the team says how an exact number and a float compare. The specification converts the integer, which rounds, and is silent on a rational beside a float.

**On `<`: it should answer in the same way,** `n < x` by exact value. The specification covers `<`, `≤`, `=`, `≥` and `>` in one sentence, and the tower treated them alike. It is later work: of three ways to declare it two fail, and the third has a price (section 4). Until then `n < x` stays an error, which tells the programmer, so nothing is wrong in silence.

**What patch 8 does not give back:** an infinity of `QQ` beside a float's, which `infinities.patch` adds; a compiled `case`; and a program's own number type beside a float, by decision (section 3).

---

## 1. What `=` on numbers meant, from the tower to the siblings

**The tower.** In mathematics every integer is a rational number, and every rational is a real. The specification's number chapters write that down as types: `ZZ` is a subtype of `QQ`, and `QQ` of `RR` (`Specification-1.0-frozen/basic-lib/basic-integers.tex:29`, `basic-lib/numbers.tex:37`), with the natural numbers and the positive, nonzero and other parts beside them. The aim is that a 3 can stand wherever a rational or a real is wanted, with no conversion, because it is one. In a tower the two sides of `n = x` are always both numbers of some common type, so the only sensible question for `=` is: is it the same number?

The specification says so, in one sentence for all five operators: `<`, `≤`, `=`, `≥` and `>` "allow any rational value to be compared numerically to any other rational value" (`basic-lib/numbers.tex:371-372`), and the same for integers (`basic-lib/basic-integers.tex:590-591`). Its advanced part has eighteen types of rational numbers, and declares each of the five so that the other side may be of another of the eighteen (`advanced-lib/numbers-advanced.tex`, `RationalQuantity`). Neither `ZZ` nor `QQ` takes its `=` from `IdentityEquality`, the trait for "equal means identical". The test for "same value and same type" is another operator, `SEQV` or `===`.

*Two limits of that text.* It is about integers and rationals. All of those have a common type in today's library too, since each integer type converts into `QQ`; so the sentence holds today, and says nothing of the ten pairs, which all have a float. And the Draft disagrees with itself: its types chapter calls the simple number types "mutually exclusive" (`basic/types-vals-vars.tex:501`). For a float beside an integer it has the conversion chapter: "Fortress supports the automatic conversion of integer values to floating-point values" (`basic/conversions-coercions.tex:62-66`). By that, `n = x` is `true` for 3 and 3.0. It is also `true` for 2^53 + 1 and 2^53, since the conversion rounds. The Draft has no chapter on floats that would say more, and nothing on a rational beside a float. Its overview of operators names `<`, `≤`, `≥` and `>` as the ones "used for numerical comparisons", for floats too, and leaves `=` to a section of its own (`basic/operators/opr-overview.tex:271-273`). So the sentence that puts `=` among the numerical comparisons is the number chapters' alone.

**The interpreter's library, 2007 to 2012, built the tower with machine types:** `ZZ32` below `ZZ64`, below `ZZ`, below `QQ`, below `RR64`, below `Number` (`a874948ac:Library/FortressLibrary.fss`). Each level has its own `=`, `<` and `+`, and two numbers met at the lowest level that holds both. Steele put `QQ` into it on 21 July 2008 (`dc41d50003`, by `gls`), with `=` by numerator and denominator and `<` by cross-multiplication. So for any two integers or rationals, `=` and `<` compared exactly, across types. Only a pair with a float went through `asFloat` and rounded. By reading, `n = x` and `n < x` were ordinary calls there, and both answered by value.

**Why the tower went.** A type rule. The algebra is written as traits that name the type itself, `Ring[\ZZ\]` for the integers and `Ring[\QQ\]` for the rationals. If `ZZ` is below `QQ`, an integer has both, and the rule that no type may extend two instances of one generic trait forbids it. Naden's note says that this rule "is problematic for expressing certain types of relationships such as the numeric hierarchy" (`Papers/Types/journal/justificationOfRTR.tex:568-580`). It is about what the checker can accept. It says nothing about what `=` answers.

**So the siblings changed how two numbers meet, not what `=` asks.** In place of "a 3 is a rational", a 3 now converts into one. Where the conversion is exact, the question and the answer are the same as in the tower. Where no exact conversion exists, there is no meeting place, and `+` cannot go on, because a sum must have a type and there is none to give it. A comparison needs none: its answer is a `Boolean` whatever the two sides are. That is why "`=` works like `+`" holds for every pair that meets, and is silent on the ten that do not.

The finished form follows from the revival's own rule. An implicit conversion may not lose anything (P-74), so the Draft's `true` for 3 and 3.0 stays, and its rounded `true` for 2^53 + 1 and 2^53 goes. That is the comparison by exact value.

One of the ten pairs shows that the gap is not about lost precision alone. Every `NN32` fits into an `RR64`, and the conversion is written out only because with it a `ZZ32` beside an `NN32` would have two types to meet at (P-74). An `=` that refuses there, or says `false`, does so for a reason that has nothing to do with the two numbers.

## 2. The team's word, in order of time

`n = x` is always the `ZZ64` 3 beside the `RR64` 3.0. "Read" means that I read the code at that commit and did not run it.

| | When, who | What | `n = x` |
|---|---|---|---|
| 1 | 2007-01-04, committed by Maessen (`72ae6881b1`, the first commit) | the interpreter's library: `opr =(a:Any, b:Any) = false`, and `=` over two `Number`s by their floats (`ProjectFortress/FortressLibrary.fss:64`, `:962`) | `true`, read |
| 2 | undated and unsigned, in the tree from 2009-11-02 (`cec470a34b`); older than row 7's text, since it still has functions throw at a comparison | "Equality = is overridable and should be for apples-to-apples comparisons. By default equality is equivalence. It may be its own trait, with equivalence as the default definition." It leaves open whether unlike values give an exception or `false` (`Specification-1.0-frozen/appendices/future.tex:727-744`) | not said |
| 3 | 2007-12-06, Maessen (`91ab8926ab`) | the trait `Equality[\Self\]`, `opr =(self, other:Self)`, "excludes { Number } (** Until Number is an actual type. **)" | as row 1 |
| 4 | 2008-03-04 and 03-06, Maessen (`d56a402b4`, `21946c933`) | the general `=` becomes `a SEQUIV b`, called "preliminary (unsatisfactory)" | as row 1 |
| 5 | 2008-07-09, Ryu, "Implemented RR32 with Guy" (`9a842ffca9`); 2008-12-15, Maessen (`267a1c8daf`) | tests that compare the ten pairs: six lines of `testRR32.fss`, an integer beside an `RR32`, as `assert(truncate v, four)`; two of `expTest.fss`, an `RR64` beside `1/256` | they expect `true` |
| 6 | **2008-07-21, Steele (`dc41d50003`)** | `QQ`, `NN32` and `NN64` join the tower: `=` and `<` exact for every pair of integers and rationals; a pair with a float still by floats, through `asFloat` from 2008-09-30 (`e109c98122`) | `true`, read |
| 7 | the specification's text, in the tree from October and November 2009, unchanged in the Working Draft of 2011 | the five comparisons between any two rational values, numerically (section 1). `SEQV` is `false` for "different dynamic types" (`basic/objects.tex:431-433`). No general `=` for any two values. `case` uses `=`, and "it is a static error if the specified operator is not defined for these types" (`basic/expressions/case.tex:52-53`) | `true`, by row 8 |
| 8 | the same text, the coercion chapter | an integer converts into a float by itself (`basic/conversions-coercions.tex:62-66`); a type parameter has no coercions (`:348`) | `true`, rounded |
| 9 | 2009 to 2012, the interpreter's library as left (`a874948ac:Library/FortressLibrary.fss:96`, `:357`, `:531`) | the general `=` by `SEQV`, `Number`'s by floats, `QQ`'s exact | `true`, read. So is 2^53 + 1 beside 2.0^53 |
| 10 | 2009-06-09, Allen (`e7f37cb550`) | the compiler's library starts as a copy, with `opr =(a:Any, b:Any)` commented out | an error, read |
| 11 | 2009-11-17, Maessen with Allen, Hilburn and Kilpatrick (`128f313b5`); 2010-01-13, Allen (`d0cde7d178`) | "expect more coercions to come on line as we gradually migrate to a flat numeric hierarchy". `ZZ64` excludes `RR64`. `RR64` converts from `RR32` and a float numeral, from no integer | an error, read |
| 12 | 2011-01-05, Steele, 16:32 to 22:25 UTC (`4a3f153757`, `8f7e5410a3`) | he puts `opr =(a:Any, b:Any) = (a===b)` into the compiler's library, and takes it out the same day, "Not fully fixed, but better" | `false` for six hours, read |
| 13 | 2011-01-14, Steele (`96e8af4c7a`) | `trait Equality[\Self\] comprises Self`, with `=` by `SEQV`, and `opr =/=[\T extends Equality[\T\]\](a: T, b: T)` | an error, read |
| 14 | 2011-11-03, Steele (`4a1ca19d84`); 2012-06-06 (`59fdeff622`) | each number type and `Character` extends `Equality` of itself, as `Boolean` did | an error. Run on today's tree: 'Could not check call to operator =' |
| 15 | 2011-09-19, `chmf` (`489d3c1bb3`) and 2011-11-23, Tristan (`25f7cf9132`) | `ZZ32` and `NN32` get a method `asRR64()`; the programs of 2012 write it out (`BirdyLib/BirdCount2c.fss:92`, `:99`) | – |
| 16 | 2012-05-22 and 2012-06-12, Steele (`e177c3e2c2`, `304f2743af`) | conversions between the integer types still arrive: `NN32` into `NN64`, and the four fixed widths into `ZZ` | an error, read |
| 17 | 2012, the restart (`Documentation/Specification/`) | the chapters on coercion, objects and `case` hold only their headings. The number types are "mutually exclusive" (`Prose/Language/types.tick:978`) | silent |

### Where the sources pull apart: which is a decision, which is unfinished

- **The siblings are a decision.** A commit message says so (row 11), it is built for all the types, and Naden gives the reason. P-43 rests on it. Its subject is the types, not the answer of `=`.
- **`Equality[\T\]` is a decision, about how a type says that its values compare with each other.** Row 14 builds it alike for all types, which is P-26's test. It has one type on both sides, so it is silent on two different types. The exact comparison does not touch it: each type keeps its own `=`.
- **The refusal of `n = x` in the compiler's library is unfinished work.** Four things show it. The commit that starts the flat numbers says "expect more coercions". They kept coming, integers first, until June 2012, less than three months before the last commit (row 16). The same library refuses `3 = 3.0`, and `i = x` for a `ZZ32`, which the Draft promises and which nobody would want (`coordinator/CLIMB-BATCH-27.md:1305`, a run). And no text of the team says that such a comparison ought to be an error. The first form of this study counted this refusal as their last word. That was the mistake.
- **"Apples-to-apples" (row 2) is the one sentence of the team that leans the other way.** "Equality = is overridable and should be for apples-to-apples comparisons. By default equality is equivalence." Read alone, it wants one type on both sides, and it is the ground for `SEQV` as the general answer, which today's `false` is. It is a note in a list of open points, unsigned, and its open points are about objects and functions, not numbers. The number chapters compare numbers across types. I take it as the ground for the general `=` of all other values, where the exact comparison leaves `SEQV` in place.
- **What `asRR64()` means is not known** (row 15). It may be the start of a rule "into a float, write it", or a way round the missing conversion.
- **The six hours of 5 January 2011 decide nothing.** The commit that takes the general `=` out also comments out `Boolean`'s `=` and removes a check from `OverloadSet.java`: a way round trouble in the compiler. `Boolean`'s came back; the general one did not, and neither did `assert` of two `Any`s, "This is incomplete" (`Library/CompilerLibrary.fss:62`), or `Some`'s `=` (`CompilerBuiltin.fss:1320-1321`).

### What Steele's knowledge shows, and what it does not

| Language | His part | The number comparison | The strict test beside it |
|---|---|---|---|
| Common Lisp | wrote the book, and reports the vote of January 1989 | `=` compares an integer and a float exactly, since "this change prevents the breakdown of transitivity" ([CLtL2, 12.1](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/ai-repository/ai/html/cltl/clm/node122.html)) | `eql`: `(eql 3 3.0)` is false. Its two general equalities differ in the same way: `(equal 3 3.0)` is false, `(equalp 3 3.0)` is true ([6.3](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/ai-repository/ai/html/cltl/clm/node74.html)) |
| Scheme | an author from the start, and of the R5RS report | "a tower of subtypes"; `=`, `<`, `>`, `<=`, `>=` together "are required to be transitive", with the note that the traditional ones in Lisp-like languages are not ([R5RS, 6.2](https://conservatory.scheme.org/schemers/Documents/Standards/R5RS/HTML/r5rs-Z-H-9.html)) | `eqv?` |
| Java | an author of the language specification | `long == double` converts and rounds: 2^53 + 1 `==` 2.0^53 is `true` (run) | `Long.equals(Double)` is `false` |
| Fortress | the interpreter's `QQ`, July 2008 | exact between any integer and rational, `=` and `<` alike | `SEQV` |

- **It shows** that he knew the exact comparison, that he wrote it for Fortress where he wrote numbers across types at all, and that in each of his languages 3 and 3.0 are equal under the number comparison, with a second, stricter test beside it for those who want the types to count. Fortress has the same two: `=` and `SEQV`.
- **It does not show** that he chose against it for Fortress. The first form of this study said that he "wrote the other". What he wrote in January 2011 is what one type offers for itself. Nothing in it speaks of two number types, and I found no word of his on the question in the commit messages, the library, the papers or the talks that the tree has.
- **Nor does it show** that he would have made `n = x` exact in Fortress. The pair with a float was rounded in his interpreter's tower too, his long test of that commit, `RationalTest.fss`, compares no rational with a float, and the Draft's conversion rounds. That step is ours, by P-74.
- **Nor which of Lisp's equalities Fortress's `=` is.** `=` there is for numbers only. Fortress has one sign for numbers and for all other values, and Lisp has both answers for that: `equal`, strict on numbers, and `equalp`, which compares them by value.
- What a general `=` over any two values should do is another matter. The team tried it more than once and was never content with it: "preliminary (unsatisfactory)" in 2008, six hours in 2011.

## 3. How the revival came to `false`, and what gives back what

### Three steps, and what each one said

1. **27 September 2026, the siblings** (`d846e3644c`). `Number` loses its operators over any two numbers, `<` and `+` among them. The rung's worker keeps one, `=`, because without it "`3 = 3.0` would be `false` with no error" (`compile-ladder/rung-flat-tower/REPORT.md`, decision D1). Exact numbers compare exactly by it, a float after rounding. D1 names the way not taken, "comparing a float by its exact rational value", as the curator's to decide. It was listed for them and never answered (below).
2. **7 November, `Number`'s `=` goes** (`a97d60dc60`). The curator had struck `asFloat`, "Strike.", and the `=` built on it with it, for a good reason: it forced every number type of a program to supply a float. The rule written with it was that two numbers compare "only where a coercion carries one into the other (P-74); otherwise the program writes the conversion" (P-165, that day). The tree did something else: whatever no conversion reached fell to the general `=`, which said `false`. So D1's warning came true. The batch's record says so in a list, "so `1/2 = 0.5` is `false`", under "not questions" (`coordinator/CLIMB-BATCH-27.md:599`). **The strike was decided. The answer `false` was not: it only followed.** The same day brought 42 declarations for the pairs that convert, 82 by December.
3. **23 December, the 82 go and the general `=` becomes generic** (`82a6177fb4`, climb batch 43).
   Item 714 had been opened between the curator's yes and the landing, on 22 December at 21:42 UTC (`246b4285e9`). It was the first to ask only this: is `n = x` silently `false`, or refused, as `<` is?

So this is no new wish. It is the unfinished end of the change of 7 November, seen because the change of 23 December went through the same place.

### What the curator was asked, and what they answered

**They never chose rounding.** The ledger's row R-434, on the rounding in `Number`'s `=`, says in its history that "the curator chose to keep the `asFloat` rule". The second Fable review concludes from it that the strike of 7 November undid an answer of theirs. The sentence is a mistake of the record:

- On 27 September the row said "Pavol's decision", for a choice that was open. A rewrite made of it "(the curator's choice)". On 6 November a check of the ledger could not tell whether that choice "is made or open", took it as made, and wrote the sentence, noting itself that "no POSITIONS entry holds it" (`coordinator/ledger-pass/evidence/c-run3/c5/check.md:8`; `b13ca2a5fe`).
- The question stood in PLAN from 27 September under "waiting for his answer" (`d5b5fa7865`), and as queue item 94, later 22. By then it asked how `z = 0` runs, with the default to keep `Number`'s `=`. A reader of the record wrote on 22 October that a batch kept that `=` "without the curator's word" (`coordinator/consolidation-2026-10-22/evidence/positions/p3/cold-read-2.md:18`). The item was still open on 5 November, and was closed as stale on 8 December.
- In the coordinating session's messages from 26 September to 6 November I found the matter named three times on 27 September, once as "flagged for you", and no answer. That is a search by words, not a reading of every message.

**What they did answer, on 6 November.** They had objected that not every number converts into a float. At 16:59 UTC the coordinator listed what striking `asFloat` would touch, `Number`'s `=` first: "Two numbers of different types then compare only where a coercion carries one into the other: `3 = 3.0` still holds, since `ZZ32` coerces into `RR64`. `(1/2) = 0.5` and `z = 2.5` for a `ZZ64` become errors unless written out, `asFloat(z) = 2.5`, which is the explicit-conversion rule you already set for mixed widths." The answer, at 17:28: "Strike."

So the one time that the ten pairs were put to them, they were put as errors, and the curator agreed. It speaks for the refusal, and more plainly than anything of the team's. Three things limit it. The question was `asFloat`; this was one consequence of four. Neither the exact comparison, which D1 had named, nor `false`, which the tree then gave, was laid beside it. And the promise could not be kept by the strike alone: a general `=` that takes any two values always fits, so nothing is refused. On 22 December P-165's sentence was replaced, and what `=` does there was left open for them. It does not bind, then. But the exact value is not what they agreed to in November, and they should confirm it knowing that.

### Was the change of 23 December right?

**Yes in its form; it was not complete.** With the 82, a pair answered rightly only if somebody had written it down. Fifteen pairs that meet at a third type were `false`, a `ZZ32` 7 beside an `NN32` 7 among them, and a program's own number type needed one declaration for each type that converts into it. One generic `=` lets the conversion do that work, as it does for `+`. Nothing in the team's work speaks for 82 pairs.

What was missed is that the 82 did a second job. A compiled call chooses its declaration by the run-time types of the values. So in generic code, and for a number held in a variable typed `Any` or `Number`, a zero `ZZ64` beside the numeral's `ZZ32` 0 still found the declaration for that pair. The generic `=` has no such declaration to find, and its body said `false`. The loss at `Any` and `Number` was seen, and the curator accepted it as the price. The loss in generic code was not: the rung's skeptic found it after their yes. Nor were they told of the ten pairs then. The two changes belong together, and the generic `=` should not have landed without the exact body. Going back to the 82 would bring the fifteen wrong pairs back, and leave the ten wrong as well. Putting the exact comparison into the body of the one `=` does the second job for every pair.

### What was right before, what broke when, what repairs it

"Exact" is patch 8, as fitted for climb batch 44's run 2.

| What a program asks | Was right | Broke | Today | With the exact comparison |
|---|---|---|---|---|
| **The ten pairs** at equal values, `n = x` | until 7 November | `a97d60dc60` | `false`, both paths | **right, both paths**, in both orders, at equal and other values (`TenPairsBothOrders.fss`; `NumberMixedEqualityWalk`) |
| The pairs that meet at a third type, as `ZZ32` and `NN32` | until 7 November for the four pairs of that time; eleven more came with the 8- and 16-bit types | the same | right, both paths, since 23 December | the same |
| `b = 0` in code over `I extends Integral[\I\]` | until 23 December, compiled; walk always | `82a6177fb4`, at `ZZ64`; at `ZZ32` together with R-1541 | compiled `false`, and Euclid divides by zero | **right, both paths**: Euclid gives 6 at `ZZ`, `ZZ64` and `ZZ32` (`EuclidAnyInteger.fss`) |
| `a = 7`, `a = i` for a number typed `Any`, `Number` or by a type parameter | until 23 December, compiled; walk always | `82a6177fb4` | compiled `false`, but for a `ZZ32`; under an `Integral` bound, by R-1541, a `ZZ32` beside the 7 is `false` too, and a `ZZ` beside it `true` | **right, both paths**, for nine of the number types (`HiddenNumbers.fss`) |
| Counting 3 in a `List[\Any\]` of a `ZZ64`, an `RR64` and a `ZZ32` 3 | under walk until 7 November, by reading; compiled in part until 23 December | both | walk 3, 2 and 2 by the key's type, compiled 1 | **3 for each key**, both paths |
| **An infinity of `QQ` beside an `RR64`'s,** `1/0 = 1.0/0.0` | until 7 November, by reading | `a97d60dc60` | `false` | **still `false`.** Patch 8 gives an infinity no exact value. `infinities.patch`, beside this note, adds it on top of patch 8, six lines in place of two. With it the answer is right on both paths (`Infinities.fss`) |
| **A compiled `case` that needs the general `=`:** `case x of n => …` for one of the ten pairs, or a `case` over an object with no `=` | not known: the code before 23 December was not run | perhaps `82a6177fb4`, which made that `=` generic | the code generator stops, 'Error trying to close method scope' (R-1690) | **the same**, run with patch 8. It is a defect of the code generator, with its own repair. An `if` in its place runs |
| **A program's own number type beside a float,** `Wide(3) = x` | until 7 November, by reading, under walk: `Number`'s `=` compared the `asFloat` that the type had to supply. By the same `=` it was not equal to the `ZZ64` 3, and any two of its values were equal unless it declared an `=` | `a97d60dc60` | `false` | **`false`.** Decided: the library adds nothing for a program's type (P-165), which can declare an `=` with `RR64` itself |
| `1/3 = (1/3).asRR64`, `2^53 + 1 = 2.0^53` | never: they answered `true` until 7 November by rounding | – | `false` | `false`, which is right |
| `n < x` | until 27 September, rounded | `d846e3644c` | refused | refused; section 4 |

**So: for every pair of finite numbers of the library's types, yes, it gives back what the two changes took, on both paths.** Three places remain, in bold: the infinities, which the small patch repairs; the compiled `case`; and a program's own number type, by decision.

The runs with patch 8 are on the tree of all of run 2's patches (`38df28f59d`), under walk and compiled against its one library. The compiled column "Today" is from the same programs on `5f8704a944`, which has none of them: there Euclid prints 6 at `ZZ` and stops at `ZZ64`, `DivisionByZero`.

*What differs between the paths and is no loss.* An `RR32` nearest 0.1, held at `Any` or a type parameter, beside `0.1`: walk says `true`, compiled `false` (`XXXNumeralBesideAnyWalk`), because compiled the numeral is an `RR64` there. Before 23 December the comparison was `false` even between known types. A program's own number type held at `Any` is the other case; both end when walk runs the checker.

## 4. `<` and its kin

**They should answer as `=` does.** The specification's sentence covers all five operators at once, and its trait for orders makes them one thing: `a = b` exactly where `a CMP b` is `EqualTo` (`advanced-lib/algebraic-constraints.tex:304`). The interpreter's library says the same of its own trait, "partial ordering using <,>,<=,>=,=, and CMP" (`Library/FortressLibrary.fss:223`). In the tower, `n < x` and `n = x` were both answered. In Common Lisp and Scheme they go together too.

**We parted them, and by an argument that does not hold for either.** On 27 September `<` left `Number` with the operators that "take any number and answer in floating point". Decision D1 kept `=` because "it answers a `Boolean`, not a float, so it is not what route A removes". The same is true of `<`. The line runs between `+`, `-`, `MIN` and `MAX`, which must give back a number of some type, and the comparisons, which do not.

**What a gap there does meanwhile.** An error tells the programmer, and `n.asRR64 < x` is what to write, rounded. So it is a missing answer, not a wrong one. The odd part is that `n = x` may be `false` and the program cannot ask which is larger.

**A later `<` has to be exact.** Beside an exact `=`, a rounded `<` would say of 2^53 + 1 and 2.0^53 that neither is smaller and that they are not equal.

**How it could be declared is open.** I tried three forms on a copy of the library with patch 8, under walk:

| Form | What happens |
|---|---|
| One declaration for any two numbers, `opr <[\T extends Number\](a: T, b: T)` | walk refuses the library as it loads: beside `StandardPartialOrder`'s own `<`, "neither is found to be more specific than the other". A third declaration for the types that are both does not help |
| Two declarations, `(RR64, QQ)` and `(QQ, RR64)`; the other exact types convert into `QQ` | `n < x`, `x < n` and `q < f` are right, 2^53 + 1 beside 2^53 too. But `i < f`, a `ZZ32` beside an `RR64`, valid today, stops: 'Ambiguous coercion', since the `ZZ32` converts into both |
| `QQ` takes `RR64` and `RR32` by a coercion, the second review's proposal | the library loads. `n < x`, `x < n`, `n <= x`, `q < f` and `q CMP f` are right, a NaN is less than nothing, and `i < f` and `i + f` stay `RR64`'s. `n CMP x`, where both sides must convert, still stops |

The third form is the best start. Every pair then meets, at `QQ`, by an ordinary conversion, and a program's own number type joins by converting into `QQ`. By the letter of P-74 it is even owed, since an exact conversion is implicit. Three things to weigh first:

- **`n + x` runs too,** as an exact rational, slow and typed `QQ`, where today it is an error (run: `n + x` is a `QQ`). A sum that turns into rationals unasked is a surprise that P-74 may not have meant.
- **It is exact but for one bit:** -0.0 becomes 0, and its sign is lost.
- **It does not replace patch 8.** In generic code and at `Any` nothing converts, so the general `=` still needs its exact body.

None of the three has been checked or compiled. `OrderBesideEquals.fss` holds the cases.

## 5. Who relies on `=`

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
| Agrees with `<` | `n = x` is `false` where `n < x` is refused | never against it; until `<` follows, an equality with no order beside it | yes, both refused |
| The same answer when `ZZ32` widens to `ZZ64` | **no**, silently | yes | no, but you are told |
| The same when a number is held at `Any` | compiled **no**: `i = n` turns `false` | yes for the library's numbers | refused in a program's text |
| Walk and compiled alike | not at `Any` or in generic code (P-209) | yes, but for the end of section 3 | both refuse, walk when the line runs |
| Survives a new type that holds both, as a 128-bit float | **no**: `false` would become `true` | yes | yes: an error would become an answer |

## 6. The peers, as context

| | An integer beside a float | What it regrets or warns of |
|---|---|---|
| Swift, Rust, Haskell | refused; one type on both sides | nothing about this. Swift compares two integer types by value |
| Java | `==` on primitives rounds: 2^53 + 1 `==` 2.0^53 is `true` (run). `Long.equals(Double)` is `false`, and so is `List.of(3L).contains(3)` (run) | the second is the best-known trap of boxed numbers, and it is today's Fortress |
| Scala | as Java for `==`, by value also when boxed | "Universal equality is convenient. But it is also dangerous since it undermines type safety." Scala 3 adds an opt-in refusal ([multiversal equality](https://docs.scala-lang.org/scala3/reference/contextual/multiversal-equality.html)) |
| Python, Julia | by exact value: 2^53 + 1 is not 2.0^53, 3 is 3.0 (Python run) | equal numbers must hash alike ([Julia](https://docs.julialang.org/en/v1/base/math/)); in Python 3 and 3.0 are one key of a dictionary (run). `Fraction(1,10) == 0.1` is `False` (run) |
| Clojure | two operators: `(= 1 1.0)` is false, `(== 1 1.0)` is true | "It would be difficult (if it is even possible) to make `hash` consistent with `=` if it behaved like `==`" ([guide](https://clojure.org/guides/equality)) |
| Common Lisp, Scheme | section 2 | the old rule rounded, and broke transitivity |

Swift's refusal is the peers' best case for the other answer. It fits a language in which no two number types meet by themselves: there `i = n` is refused for variables as `i + n` is. Fortress converts, and compares a `ZZ32` with an `RR64` today. The Swift, Rust, Haskell and Scala entries but the quotation are from knowledge of the languages, not run here.

## 7. The cases that could embarrass each way

Run under walk on the landed library, on the one with patch 8's library part, and on one without a general `=`; the landed one also compiled. "Refused" is the checker's answer (`RefusedEquals.fss`).

| Case | `false` | By exact value | Refused |
|---|---|---|---|
| 3 and 3.0 | `false`: **the embarrassment** | `true` | told |
| 2^53 + 1 and 2.0^53 | `false`, right | `false`, right | told; the written conversion says `true` |
| 1/10 (`QQ`) and the `RR64` 0.1 | `false` | `false`, though `tenth = 0.1` with the numeral is `true`: right, and hard to explain | told |
| 1/4 and the `RR64` 0.25 | `false`: wrong by value | `true` | told |
| A NaN | equals nothing, also held at `Any` | the same | the same |
| An infinity beside a finite number | `false` | `false` | told |
| 0.0 and -0.0 | `true`, also at `Any`; `SEQV` says `false` | the same | the same |
| A size (a `nat` used as a value) | it is a `ZZ32`: no new case | the same | the same |
| `'a' = 97`, `"3" = 3`, `Just(3) = 3`, a list and its element | `false`, silently | `false`, silently | told |
| `Just` of a `ZZ32` 3 and of a `ZZ64` 3; a `List[\ZZ32\]` and a `List[\ZZ64\]` of 3 | `false` | **`false`, beside `i = n` `true`** | `Maybe`: still `false`; the lists: told |
| Two values typed `Any` or `Number` | the types decide | by value | **refused** |
| An object with no `=` | `SEQV` | `SEQV` | **refused until it extends `Equality`** |
| Generic `b = 0` | compiled wrong | right | told |
| The speed of generic `=` in a hot loop | none lost: at one type the dispatch runs the type's own `=`, and the general body is never entered | the same for numbers; two type tests more for objects without `=` | none lost. No timing was taken |

The exact comparison is about numbers. It leaves a string beside a number, and one container beside another, as they are.

## 8. The refusal, a separate question

The first form of this study answered two questions with one step, a library whose general `=` a program does not see. For numbers that is now withdrawn. The other question stays: **may a program compare any two values at all, a string with a number, or two objects that declare no `=`?** Today it may, and gets `SEQV`. The team's `Equality[\T\]` points to "no, a type says that it can be compared", as Swift's `Equatable` does. It is the curator's to decide, since it changes P-165 and P-168. Nothing in the exact comparison prevents it later. Under the refusal, the exact comparison would stay inside the library, for the elements of containers, and it could stay in sight for numbers.

What was checked for it, so that nobody has to do it again:

- *The small form.* The general `=` and `=/=` move to an api of their own, `GeneralEquality`, which the library's components import and a program does not see. The checker finds no error in the main component, the new one, or the other twelve that the gate compiles. Of 21 comparisons in `RefusedEquals.fss` ten are refused. C4 checks with no error. Of 100 of the team's tests 60 pass, 34 stop as today, three lack a helper, and three are refused at an `=` (`GS3`, `OverloadConstructor2`, `OverloadConstructor3`). Under walk, 190 of 200 team tests pass, seven lack a helper and three stop.
- *The whole form.* The two declarations go, and generic code says `E extends Equality[\E\]`. The checker then reports 40 errors at 23 places of `FortressLibrary.fss`, each a comparison of two values of an unbounded type parameter.
- *Its price.* Every object without an `=`, every value typed `Any`, and every generic body without a bound is refused until the program says more.
- *What a rung would need to know.*
  1. Walk's loader never ends if a program imports the general `=` by name (R-1692); `import GeneralEquality.{...}` loads.
  2. Nothing of it has run as bytecode.
  3. `b = b.zero`, which a refused `b = 0` becomes, dies compiled (R-1602).
  4. `=/=` is the harder half. With only the two declarations moved, the valid `n =/= i` is refused, 'Ambiguous coercion'. Steele's form of 14 January 2011, `opr =/=[\T extends Equality[\T\]\](a:T, b:T)`, cures it under walk; the checker still refuses `Just(1) =/= Just(1)` and reports one Return Type Rule error. `small-form.patch` holds it; it applies on `main` at `e409f060b4` and is a probe's.

## 9. What is ready, what comes later, what a change of mind costs

**Going into climb batch 44's run 2,** rung B, by the outcome at the top:

- `coordinator/evidence/climb-batch-44-run-2-patches/B/8-equals-by-value.patch`: the body of the general `=` and three private helpers, 51 lines in `FortressLibrary.fss`, and its two tests. It has been on one tree with the run's other patches; both libraries compile, and its tests pass on both paths. It touches neither the checker nor walk. The whole suites, the count stage and microGPT have not run with it; the run's gate does that.
- `infinities.patch`, beside this note, on top of it: six lines in place of two, and three assertions. `NumberMixedEqualityWalk` fails at them on patch 8 alone, and passes with the patch, under walk and compiled. `FortressLibrary` compiles with it in 2 min 14 s, with no error; the other thirteen components were not compiled again.
- The generic Euclid as a test, at `ZZ64`, `ZZ32` and `ZZ`, on both paths, since that is what the change of 23 December broke. `EuclidAnyInteger.fss` has it, and `HiddenNumbers.fss` the numbers that a type hides; both print and assert nothing yet.
- The sentences: the general `=` in `Specification/appendices/changes.tex`, the entry `revival-generic-equals`, by the wording of `perf-probes/generic-equals/REPORT.md`, section 15.5; and P-165's clause. Words for it: "Two numbers of different types compare by `=` at the narrowest type that both convert into, and where no type takes both, by their exact values. Any other two values compare by `SEQV`, unless their type declares an `=`. The written `x.asRR64 = y` rounds first, and the unwritten `=` does not."

**Later:** `<` and its kin, after a probe of the form (section 4). The compiled `case` (R-1690). R-1541, which the exact comparison hides here and does not repair. A hash, if one is ever built on `=`, must give equal numbers one value (F-524). The question of section 8.

**What a later change of mind would cost.**

| From exact to | Cost |
|---|---|
| a refusal | the checker names each place, and `n.asRR64 = x` is what to write there. The library part is the small form of section 8, and patch 8's body stays in it |
| `false` | silent: programs would change their answers and nobody would be told. The one way that should not be taken back |
| rounding, as Java and the Draft | the body only; silent too, but only for numbers that a float cannot hold |

The step can be taken back by one commit. The cheapest time for the curator to choose the refusal instead is before programs rely on `n = x`.

## 10. The strongest argument against, and what would change my mind

**Against.** Swift's designers looked at the same question and refuse. An error at `n = x` teaches that `n` and `x` are different kinds of thing; `true` lets a program go on, compare for equality with a float, and be right for 3.0 and wrong for 0.1. The compiler's library, the team's later one, refused as well while it lasted. An `=` that answers where `<` does not is lopsided. The team's one general sentence on equality says "apples-to-apples". And the curator agreed to errors here on 6 November.

I weigh it lower. Fortress already compares a `ZZ32` with an `RR64` without a word, by the curator's rule and the Draft's, so an error at `ZZ64` would teach nothing but the width. The refusal in the compiler's library comes with the refusal of `3 = 3.0`. The lopsidedness has a cure, which is to finish `<`. And the message of 6 November did not name the exact comparison as a way.

**What would change it:** the curator's word that the errors of 6 November are what they want, which the small form of section 8 would build; a word of the team, from mail or a wiki that the tree does not have, that a float beside an integer ought to be an error; or a finding that `<` cannot be given the same answer without harm to the pairs that convert. Then refusing both would be the only even treatment.

## 11. Earlier reports corrected

*This study, first form.* Four things, each argued above: the compiler library's refusal is unfinished work and no decision (section 2); Steele did not "write the other"; the number chapters' sentences and his `QQ` of July 2008 were left out; and "about four in five" for a refusal is withdrawn. Its argument that P-43's "no catch-all operators" speaks against patch 8 is withdrawn too: P-43 is about operators on `Number` that force a method on every number type, and patch 8 declares nothing there. Its proposal of a getter `asQQ` falls, since `n = x` itself now asks the exact question.

*This study, by the second Fable review* (`evidence/fable-review-2.md`). Its ten corrections, each checked at its source. Eight are taken as they stand: when item 714 was opened; the line of `QQ`'s `=`; a program's own number type in the table of section 3; the weight of "apples-to-apples"; `equal` beside `equalp`, and `RationalTest.fss`; the overview's four comparisons; four in five; the words for P-165. Two are not:

- **Correction 2, that the curator had chosen to keep the rounding.** They had not. The review trusted a sentence of R-434's history that a check of the ledger wrote by mistake (section 3). What it corrects is right all the same: the question had been listed for them, where this study said that no item was found.
- **Correction 8, the third form for `<`,** is taken with two limits found by a run and by reading: `n CMP x` does not follow under walk, and the conversion of -0.0 loses its sign.

*`perf-probes/generic-equals/REPORT.md`, section 15.2, and item 714.*

1. **"No program in the tree is known to meet either case."** Eight lines of two team tests did. The revival rewrote them on 2026-11-07 (`a97d60dc60`), as `CLIMB-BATCH-27.md:599` records.
2. **Way G's price** is 23 places in the main component, not "at least 19", all in generic bodies.
3. **Way E "none" under "a silent wrong answer".** `Wide(3) = n`, `n = x`, and `Wide(3) = x` is `false`; and an infinity of `QQ` beside a float's.
4. **"None of the team's libraries met the question: no library had a mixed `=`"** (`reviews/numerals-beside-typed-values-2026-12-22.md`, section 2.1). The interpreter's had `Number`'s, and `QQ`'s for every integer and rational.
5. **P-165's reason, "The team's compiler prelude declares no `=` between two number types, and no general one"**, is true and carries less than it seems to: that library had not yet come to the question.

## 12. For the record

### Defects

Three rows of the first form, none with a gated test yet; no new one.

- **R-1690.** Compiled against the one library, a `case` whose comparison runs the general `=` stops the code generator, 'Error trying to close method scope', also at two objects of one type that declares no `=`. Open: whether the code before `82a6177fb4` compiled it. `CaseOfTwoTypes.fss` on that commit's parent would tell.
- **R-1691.** The checker accepts a `case` whose `=` takes no two values of those types, where the text asks for a static error; on the compiler's library the code generator then dies.
- **R-1692.** Under walk a program that imports by name an operator that the library declares too never starts (`ImportOperatorByName.fss`, with `PlusOf.fsi` and `.fss`). Compiled it runs.

- **The ledger, R-434.** "The curator chose to keep the `asFloat` rule", in its history, is false (section 3). The row is closed; the sentence wants a note.

### The decision

**Item 714: the exact value,** as the outcome at the top says. Still the curator's: to confirm it, with their answer of 6 November in front of them; whether a program may compare any two values at all (section 8); and the form for `<` (section 4).

### For FACTS

- The interpreter's tower compared any two integers or rationals exactly, by `=` and by `<`, from 2008-07-21 (`dc41d50003`, Steele), and a pair with a float by floats. Read in the code. A later worker would take `asFloat` for the tower's only comparison.
- The team's compiler library gives `=` only to a type that extends `Equality` of itself, from 2011-01-14, and to every number type, `Boolean` and `Character` from 2011-11-03 (`96e8af4c7a`, `4a1ca19d84`). Its refusal of an integer beside a float goes with a table of conversions that was still being filled in June 2012 (`304f2743af`), and is no sign of a rule on `=`.
- Of the one library's fourteen gated components, only `FortressLibrary` uses the general `=`, at 23 places, all at a type parameter. Shown by a copy of the library, not by a test.

### Commands

- `EuclidAnyInteger.fss`, `HiddenNumbers.fss`, `TenPairsBothOrders.fss`, `Infinities.fss`, `CaseOfTwoTypes.fss`: `old-fortress.sh <tree> <private caches> compile P.fss`, then `run P`, with `FORTRESS_LIBRARY=one`; and `old-fortress.sh <tree> <other private caches> P.fss` for walk. `<tree>` is a build of `38df28f59d` or of `5f8704a944`. For `infinities.patch`, a tree seeded from the first, with `FortressLibrary.fss` compiled again.
- The curator's answers: the coordinating session's transcript on the branch `transcripts-blinded`, `fe616d40-….until-2026-10-08T15-41.jsonl.parts/` and `….until-2026-11-07T23-09.jsonl.parts/`, searched for the words of `=`, `asFloat`, rounding and comparing from 26 September to 7 November, with the messages of 6 November from 16:40 to 17:40 UTC read whole.
- `BeforeAndAfter.fss` and `OrderBesideEquals.fss`: `bin/fortress <program>` in a worktree seeded from a build of `5f8704a944`, with patch 8's library part applied and taken out again.
- `FORTRESS_AUTOHOME=<tree>` beside `FORTRESS_HOME`: a tree whose `ProjectFortress/build` is a link into another tree reads that other tree's library without it.
- `EqRefused`: `f(x: RR64, n: ZZ64): Boolean = x = n`, `fortress compile` without `FORTRESS_LIBRARY`: 'Could not check call to operator ='.
- The samples of team tests: `python3`, `random.seed(714)`, `random.sample` of 200 from the sorted list of `a874948ac:ProjectFortress/tests/*.fss` without the `XXX` files, run by `rung-inference-walk/harness-one.sh`; 100 of those 200, by `shuf --random-source=<(yes 714)`, checked by `FORTRESS_LIBRARY=one fortress typecheck`.

The programs are in `equality-across-types-2026-12-23/`, with `small-form.patch` and `infinities.patch`.
