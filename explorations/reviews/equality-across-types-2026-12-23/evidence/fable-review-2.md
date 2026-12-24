<!-- Second Fable review of the study equality-across-types-2026-12-23 (item 714), revised form, tested as if wrong: the exact value stands, about four in five; the sources checked; what Steele's Lisp shows and does not; the compiler library's silence found unfinished; what broke when, one omission; < must be exact, a third form for it; the 82 rightly removed; ten corrections. 2026-12-24. -->

# Review 2: `=` between two numbers that no type holds

On `wip/equality-2` at `6f305a6c10`. Each quotation was checked at its source. No program was run: this worktree has no build, and the earlier review ran the walk column.

## The answer

**The present judgement is right: `n = x` compares the exact values.** How sure: that `false` must go, near certain; that the exact value is the right body for this library as it stands, about four in five, less than the study's nine in ten; that the refusal is a separate design only the curator can take, since it removes P-165's general `=` from programs, certain. The study's evidence holds at its sources with the limits it states; what it leaves out (section 1) does not turn the answer. The exact value rewrites one clause of P-165, the body `a SEQV b`, which P-165 itself leaves "the curator's to decide". No other entry moves.

## 1. The sources

**Hold as quoted.** `numbers.tex:371-372`, `basic-integers.tex:590-591`: the five operators compare "any rational value" with any other, `other: QQ`, and in the tower every integer is a `QQ`. `conversions-coercions.tex:62-66`: an integer converts into a float by itself, so the Draft's own `n = x` is `true`, rounded. `objects.tex:431-433`, `case.tex:52-53`, `types-vals-vars.tex:501`, `future.tex:727-744`, Naden's passage: as cited. The library at `dc41d50003` (`gls`): the tower as the study draws it, `QQ`'s `=` and `<` exact, `Number`'s `=` by the Java float. The compiler's library: `Equality[\Self\] comprises Self` (`96e8af4c7a`), every number type below it from `4a1ca19d84`, `RR64` taking only `FloatLiteral` and `RR32`, "expect more coercions" (`128f313b5`).

**Read too widely.** The "numerically" sentences cover integers and rationals; the Draft has no float chapter, so "`=` always meant that to this team, whatever types the two sides had" rests, for a float, on the conversion chapter alone. Steele "wrote it for Fortress ... for the integers and rationals": true, by the tower's subtyping; his `RationalTest.fss` of that commit compares no rational with a float.

**Left out, speaking the other way.** `future.tex:729`: "Equality = ... should be for apples-to-apples comparisons. By default equality is equivalence": the one team sentence leaning to a one-type `=`, and the ground of `SEQV` as the default, which the landed `false` is. `opr-overview.tex:271-273` lists `<`, `≤`, `≥`, `>` as the numerical comparisons, not `=`. R-434: on 27 September the float half of `Number`'s `=` was recorded as not transitive, and the row says "the curator chose to keep the `asFloat` rule"; the strike of 7 November closed the row as FIXED while turning rounding into `false`, so it undid his answer unasked. None of this names a float beside an integer as an error.

## 2. Steele, and the compiler library's silence

**Shows:** he knew the exact comparison and its reason, transitivity (CLtL2 12.1, R5RS 6.2); in Java, Scheme and Common Lisp 3 equals 3.0 under the number comparison, with a stricter test beside it. **Does not show:** Common Lisp has two general equalities, `equal`, strict on numbers, and `equalp`, numeric; his knowledge does not say which Fortress's general `=` is. No text of his in the tree names a float beside an integer.

**The strongest case that January 2011 decided against comparing across types.** Steele had the general `=` in hand on 5 January and removed it within six hours; in nineteen months he never restored it, while he put every number type below `Equality` of itself, added `asRR64()`, which the 2012 programs write out (`BirdCount2c.fss:92`), and added integer coercions to June 2012 but never one into a float. The Draft calls the types "mutually exclusive". Read together: `=` is a type's property, a float is reached only by a written conversion, so `n = x` is a static error, chosen by a man who knew the other answer.

**Does it stand?** For `=` being per type, yes, and the one library has that (P-165). For the refusal of `n = x`, no. The same library refuses `3 = 3.0` and `x = 3` for an `RR64` `x` (CLIMB-BATCH-27, probe R2), which the Draft's `(x + 1)/2` promises: the refusal is the coercion table's, not `=`'s. The removal commit is a checker workaround by P-26's test: `Boolean`'s `=` went with it and came back; `assert(x: Any, y: Any)` stayed "incomplete" to the end. And P-165 was recorded with the prelude's lack of a general `=` before the curator. The case shows a direction, written conversions into floats, which P-74 takes, not a decision on `=`.

## 3. Right for this library now?

Yes. In the settled frame `n = x` is a valid call of the general `=` at `Number`; only its body is open. `SEQV` has no source for numbers and breaks P-209 in generic code today (the rung's `SKEPTIC.md`, section 3); rounding is what P-74 forbids and the strike removed; the exact value is the Draft's `true` without the rounding, and the one body alike on both paths at `Any`, `Number` and a type parameter. Comparing in `QQ` is an exact conversion, P-74's own kind. Costs: `n.asRR64 = x` rounds where `n = x` does not, so the written form means "as floats"; a program's own number type stays at `SEQV` across types, since the helper names the library's twelve; the general `=` gains a `typecase` that a loop over one type never enters, unmeasured. **I would change my answer** on a team text asking for the error, on the gate showing the body in microGPT's time, or on the curator taking section 8's refusal, under which the exact body still serves inside the library.

## 4. What broke when

Right and nearly complete. Verified: `Number`'s `=` before 7 November compared exact pairs as rationals and a float pair after `asFloat` (`a97d60dc60^:FortressLibrary.fss:386-395`); the strike left the ten pairs to the general `=`; the 82 were 41 exact pairs in both orders; the rung of 23 December lost them in generic code, found by its skeptic after the curator's yes. **One omission:** a program's own number type beside a float. Before 7 November it had to declare `asFloat`, and `Wide(3) = x` was `true`; today and with the patch it is `false`, by P-165's "add none". Decided, but a program right before and still wrong after. The other two stand: `1/0 = 1.0/0.0`, mended by the five lines, and the compiled `case` (R-1690). I found no third.

## 5. `<` and its kin

The same answer follows, and nothing goes wrong meanwhile: no wrong answer, one lopsided gap that the error reports. Two additions. A later `<` must be exact: beside an exact `=`, a rounded `<` gives neither `<`, `=` nor `>` for 2^53 + 1 beside 2.0^53. And a third form for the probe: `QQ` takes `RR64` and `RR32` by a coercion, exact for every value since the library's `QQ` has 1/0, -1/0 and 0/0. Then `n < x`, `CMP` and `MIN` resolve statically to `QQ`'s own, `i < f` stays `RR64`'s, and a program's type joins by coercing into `QQ`. Its price: `n + x` runs in rational arithmetic, slow and typed `QQ`, where it is refused today; and it does not mend generic code, where nothing converts, so patch 8's body is needed anyway.

## 6. The 82

Right. They covered only the 41 pairs with a coercion; the 15 pairs meeting at a third type were `false`; a program's type needed one per type; promotion reproduces each, all being exact. What the removal cost, the run-time dispatch that found them in generic code and at `Any`, the exact body gives back: the two belong together, and the rung should not have landed one without the other.

## Corrections to the study

1. Section 3: item 714 was opened 2026-12-22 21:42 UTC (`246b4285e9`), an hour after the yes and before the landing, not on 23 December.
2. Section 3, step 1, "no item put it to him": R-434's notes say he chose to keep the rounding; the strike closed the row as FIXED.
3. Row 9: `:628` is `Integral`'s `DIVIDES`; `QQ`'s `=` is at `:531`.
4. Section 3's table: add the program's own number type (section 4 above).
5. Row 2: weigh "apples-to-apples" and "by default equality is equivalence".
6. Section 2: add Lisp's `equal` beside `equalp`; `RationalTest.fss` has no float.
7. Section 1: `opr-overview.tex:271-273` names four numerical comparisons without `=`.
8. Section 4: a later `<` must be exact; add the `QQ` coercion as a third form.
9. "How sure": four in five, since no team sentence names a float.
10. Section 9's words for P-165: the written `x.asRR64 = y` rounds, the unwritten `=` does not.

## For the record

Defects: none new. For FACTS: none beyond the study's three. Decisions not taken, the curator's: P-165's body clause; section 8's refusal; the `QQ` coercion as the way to `<`.
