# Cold read 2: r2-integers

File read: `explorations/coordinator/overnight-2026-12-04/runs/round2/r2-integers/clean.txt` (nine FACTS entries).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and from its `references/`: `compiler.md` (prelude, natives, transfer helpers, SEQV, the code generator's limits), `interpreter.md` (natives, glue, helpers), `library.md` (wrapping operators, ranges), `gate.md` (step 7's suite list), `records.md` (entry and row numbering), `tests-writing.md` (`XXX` tests), `exploring.md`. Nothing else was read.

Terms I resolved from the skill, so they are not listed as blockers below: "the one library" and "switch-over" (SKILL.md); "the compiler's prelude" (compiler.md, "The compiler's prelude, until the switch-over"); "helper", "glue class", "bare `builtinPrimitive` binding" (interpreter.md, "Natives"); "the `NN32` argument transfer" (compiler.md, "Natives": the six transfer helpers); "the numeral fold" (SKILL.md phase 4, `INTEGERLITERALFOLDING` in compiler.md); "the gate's suite list" (gate.md, step 7, `suite-compiled.tsv`); "expected failure" / `XXX` (tests-writing.md); `===` as strict equivalence (compiler.md, R-112 line); "wrapping operators" (library.md); "F-/P-/R-" numbering (records.md). I read "It builds P-NN" in every entry as "this fact is the implementation of the curator's decision P-NN"; the skill does not define "builds", but the reading is consistent across entries.

---

## F-124 — LSHIFT/RSHIFT at or beyond the width

**Established:** On a fixed-width integer, shifting by a count at least the type's width gives a saturated answer: `LSHIFT` gives 0; `RSHIFT` gives 0 for a nonnegative value and -1 for a negative one. A negative count turns `LSHIFT` into `RSHIFT` and the reverse. Under walk, `ZZ`'s `shift(x, k)` is floor(x * 2^k); it raises a catchable `IntegerOverflow` when a nonzero value is shifted left by a count above 2^31 - 1, or when the result is too big for Java's `BigInteger`; 0 shifted is 0. Separately, the compiler's prelude has three operators the one library lacks: `<<` and `>>` (count taken modulo the width, as in Java) and `<<<` (signed count, raises `IntegerOverflow` when a left shift drops a bit), on all four fixed widths; it also has a `ZZ` `<<<` that raises `IntegerOverflow` on a shift it cannot represent.

**Conditions:** The saturation rule holds under walk on `ZZ32`, `ZZ64`, `NN32`, `NN64`; compiled against the prelude, only on `ZZ32` and `ZZ64`, because the prelude declares no `LSHIFT`/`RSHIFT` on `NN32`/`NN64` (R-442). The prelude declares no `shift` at all (R-383). The entry does not say what the compiled path does under the one library (`FORTRESS_LIBRARY=one`) for any of these operators.

**Consequence:** A worker can rely on the saturation and direction-reversal rules under walk on all four widths, and compiled only on `ZZ32`/`ZZ64` until the switch-over. A compiled program must not use `LSHIFT`/`RSHIFT` on `NN32`/`NN64` or `shift` on `ZZ` against the prelude. A program or test that uses `<<`, `>>` or `<<<` compiles only against the prelude and will lose them at the switch-over, since the one library declares none of the three (my inference; the entry does not say what to do about it). Walk's `ZZ` shift departs from the specification's "any count" (F-172) above a count of 2^31 - 1; the entry cites no ledger row for that limit, so I cannot tell whether it is a recorded defect or an accepted limit.

**Evidence:** `tests/IntSemanticsRungI.fss` (walk) and `compiler_tests/IntSemanticsRungB.fss` (compiled); detail in `compile-ladder/rung-int-semantics-walk/REPORT.md` sections 4.3, 4.4 and `compile-ladder/rung-int-semantics-compiled/REPORT.md` sections 1, 5. The entry does not say which of its claims those tests assert (in particular whether the `ZZ` shift limit and the prelude's `<<`, `>>`, `<<<` are tested or only read).

**Could not resolve:**
- "R-442" (unclear citation). The skill's `compiler.md` cites R-442 for a different gap: "`RR64` converts only an `RR32` and a numeral ... a `ZZ32` value where an `RR64` is expected is refused (ledger R-442)". `records.md` says a row holds one gap. So either this citation or the skill's is wrong, or R-442 is broader than either text suggests.
- "The prelude's `ZZ` `<<<` raises ... on a shift that it cannot represent" (unclear wording). The previous sentence says the three operators are declared on "all four fixed widths"; this sentence adds a `ZZ` `<<<` without saying whether `<<` and `>>` are on `ZZ` too, and "a shift that it cannot represent" does not say whether it means a result too large or a count too large.
- `>>` "as Java's shifts do" on `NN32`/`NN64` (unclear wording): Java's `>>` is arithmetic; for an unsigned value at 2^31 or above (held in a Java `int`) it is not stated whether `>>` fills with the sign bit or with zeros.
- `<<<` at a negative count (unclear wording): "shifts by a signed count and raises where a left shift loses a bit" leaves open what a right shift by `<<<` does with the bits it drops.
- "the sign" on `NN32`/`NN64` (minor): reads as always 0, since an unsigned value is never negative; I take it so.

## F-132 — fixed-width overflow raises `IntegerOverflow`

**Established:** When the result of fixed-width integer arithmetic does not fit its type, a catchable `IntegerOverflow` is raised. Under walk this covers every operation whose result can leave its type on `ZZ32`, `ZZ64`, `NN32`, `NN64`, including `^`, `CHOOSE`, `LCM`, as the specification says. Three groups never raise: the wrapping operators (F-130), the bit-keeping conversions `narrow`/`widen`/`signed`/`unsigned`/`big` (F-331), and the shifts `LSHIFT`/`RSHIFT` (F-124). Compiled: the prelude raises for `+`, `-`, `DOT` (`·`), `DIV`, negation and absolute value on the four widths; the one library raises for `^`, `CHOOSE`, `LCM`. On `ZZ32`/`ZZ64` addition and subtraction check sign bits; multiplication computes an exact product (`Math.multiplyExact` on `ZZ64`, a checked 64-bit product on `ZZ32`), so a zero factor gives 0; negation, absolute value and division overflow only at the type's minimum value and test for exactly that, so `|0|`, `-0` and `0 DIV -1` give 0.

**Conditions:** Two compiled exceptions under the prelude: its ranges raise `IntegerOverflow` though no element overflows, because its range generators split at `lo+hi` (R-453) and its range `#` computes `lo+sz-1` (R-1208), so a range near the top of `ZZ32` fails; its powers do not follow the rule (F-263). Its `CHOOSE` does follow it (F-305). Not stated: whether the compiled path under the one library raises for `+`, `-`, `DOT`, `DIV`, negation and absolute value; whether the prelude raises for `LCM`; how `NN32`/`NN64` detect overflow compiled.

**Consequence:** A worker can write tests that catch `IntegerOverflow` from fixed-width arithmetic under walk, and compiled for the listed operations under the listed library; must not expect overflow from wrapping operators, bit-keeping conversions or `LSHIFT`/`RSHIFT`; must avoid prelude ranges whose `lo+hi` or `lo+sz-1` overflows `ZZ32` in compiled programs.

**Evidence:** Walk: `tests/FixedWidthOverflowRungB.fss` (`+`, `-`, `DOT`, `DIV`, negation, absolute value, four widths) and `tests/PowChooseLcmRungE.fss` (`^`, `CHOOSE`, `LCM`). Compiled: the same two through the gate's suite list (first under the prelude, second under the one library), `compiler_tests/IntSemanticsRungB.fss`, and the team's `library_tests/Integer3.fss` (`ZZ32`). Detail in `compile-ladder/rung-overflow-natives/REPORT.md` section 13, `compile-ladder/rung-size-range/REPORT.md` section 12, `compile-ladder/rung-int-semantics-compiled/REPORT.md` section 1.

**Could not resolve:**
- "There, on `ZZ32` and `ZZ64`, addition and subtraction test the sign bits ..." (unclear wording): "There" can mean "on the compiled path under the prelude" (the last library named for these operators) or "on the compiled path under either library". The mechanism (`Math.multiplyExact`, etc.) is not tied to a library or a helper name.
- "P-73, walk's overflow rule" (unclear wording): the entry's subject spans both paths, but the decision is named as walk's. I cannot tell whether P-73 binds only walk, or is the rule both paths must meet with walk as the reference.
- "Their negation, absolute value and division overflow only at the minimum value": for division I read this as "minimum value `DIV` -1"; the entry does not name the divisor.

## F-263 — integer power under walk

**Established:** Under walk an integer `x^n` has the base's type. At a negative exponent it is an error unless the base is 1 or -1: base 0 raises `DivisionByZero`, any other base `IntegerOverflow`. The interpreter's library declares this power on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` bases, with any integer type as exponent, even a `ZZ` exponent beyond 64 bits such as 2^70. An untyped numeral `2` is a `ZZ32` (F-341) and the fold does not fold an integer base at a negative exponent (F-262), so `2^(-1)` raises `IntegerOverflow` at run time. `2^unsigned(-1)` raises `IntegerOverflow` (not a sign error), because `unsigned(-1)` keeps the bits and `powerCount32` reads that `NN32` as a huge positive exponent. `QQ`'s power takes any integer exponent. For a fraction, use a float or rational base: `2.0^(-1)` is 0.5 and `(2/3)^(-1)` is `3/2`, values computed by the fold. microGPT's only integer power is in the library's `strToInt`, always at a nonnegative exponent.

**Conditions:** Walk only, with the one/interpreter library. The compiler's prelude breaks the rule: its `ZZ32` power gives 0 or a raw Java exception at a negative exponent (R-441) and overflows without a catchable `IntegerOverflow` (R-523); its `NN32` power saturates at 2147483647 for results 2^31 to 2^32 - 1, which do fit `NN32` (R-524); its `NN64` power adds its operands, `3^2` = 5 (R-525). Weakly supported parts: the `2^unsigned(-1)` behaviour is from reading the code (one probe saw it before the power was rewritten; no test); a variable `RR64`/`QQ` base at a negative integer exponent giving a fraction is from reading the code, untested through those declarations. Not stated: the prelude's `ZZ64` and `ZZ` powers; the prelude's `NN32` power for results of 2^32 or more; whether the compiled path under the one library meets the whole rule (F-132 says only that its `^` raises `IntegerOverflow`).

**Consequence:** Under walk, a worker should not write an integer base at a negative exponent expecting a fraction; write a float or rational base. Against the prelude, compiled integer powers are unreliable: assert no compiled power result outside the `XXX` test. microGPT is not affected by the negative-exponent rule.

**Evidence:** `tests/IntegerPowerContractWalk.fss`, `tests/QQPowerExponent.fss`; compiled, the expected failure `compiler_tests/XXXIntegerPowerContractCompiled.test`. Detail: `compile-ladder/rung-integer-power/REPORT.md` sections 1, 2; `perf-probes/integer-power/REPORT.md` section 1.6 (microGPT's powers); `reviews/integer-power-fable-judgement.md` sections 8, 9 (for `unsigned`).

**Could not resolve:**
- "overflows without a catchable `IntegerOverflow` (R-523)" (unclear wording): it can mean the prelude's `ZZ32` power wraps silently, or that it raises some uncatchable Java exception; the sentence before it mentions "a raw Java exception", which makes both readings plausible.
- "`powerCount32`" (unclear wording, minor): not said whether this is a Java helper or a Fortress function, nor where it lives; the sentence is understandable without it.
- What the power answers for base 1 or -1 at a negative or huge (2^70) exponent is implied (1, or ±1 by parity) but not written in this entry; F-172 says "their exact power".

## F-305 — `CHOOSE` on `ZZ32`/`ZZ64` binds an exact helper on both paths

**Established:** Both libraries bind `CHOOSE` to Java helpers: `ZZ32` to `simpleIntArith.intOverflowingChoose`, `ZZ64` to `simpleLongArith.longOverflowingChoose`, and `NN32` to `simpleUnsignedIntArith.unsignedIntOverflowingChoose`, which calls the `ZZ64` helper. Compiled, the `NN32` arguments pass through the `NN32` transfer helper under both libraries. Each helper returns the exact binomial coefficient, or raises `IntegerOverflow` when it does not fit. It replaces `k` by `n - k` when that is smaller; for a (folded) `k` beyond the end of the helper's table of safe bounds, the result always overflows; the smallest such are `34 CHOOSE 17` (`ZZ32`) and `68 CHOOSE 34` (`ZZ64`). Calls that take the slow path each use their own scratch array, so parallel calls share no state.

**Conditions:** `ZZ32`, `ZZ64` and `NN32` on walk and on the compiled path under both libraries. Not stated: `NN64`'s `CHOOSE`; what happens at a negative `n` or `k`, or `k > n`; the bound at which the `NN32` helper overflows (I read it as "does not fit `NN32`").

**Consequence:** A worker can assert exact `CHOOSE` values and `IntegerOverflow` at the boundaries above on both paths and both libraries for these three types, and can call `CHOOSE` from parallel code.

**Evidence:** An exhaustive comparison over 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs found the exact value. Tests: `tests/ChooseHelperWalk.fss`, `tests/ChooseHelperZZ64Walk.fss`, `compiler_tests/ChooseHelperCompiled`, `compiler_tests/ChooseHelperZZ64Compiled`, `compiler_tests/ChooseTableCompiledRungE`, `tests/ChooseZZ32Walk.fss`, `tests/ChooseZZ64Walk.fss`. Detail: `compile-ladder/rung-natives-choose/REPORT.md` sections 1, 2, 5.

**Could not resolve:**
- "and walk's glue arithmetic gives the same" (unclear wording): walk binds `CHOOSE` to the helper, so it is not clear what "walk's glue arithmetic" computes here: an independent oracle built from walk's glue-class arithmetic, an older glue path, or walk's own run of the helper. It is also not stated which (n, k) ranges the pair counts cover, nor whether the sweep is a test or a one-off check.
- "the helper's safe-bound table" and "slow-path call" (unclear wording, minor): the table's content (I infer: for each folded `k`, the largest `n` that fits) and what the slow path is are not stated; the rule "exact or `IntegerOverflow`" does not depend on them.
- "names an exact helper" (title): I read "names" as "its `builtinPrimitive` binding names"; fine once read so.

## F-326 — both paths answer `SEQV` by the specification's rule

**Established:** `SEQV` follows the specification on both paths: values of different types are never equivalent; value objects of one type compare field by field; floats compare by their bits; reference objects and strings are equivalent only to themselves. Walk does this in its value classes and `FTypeObject`'s field list; the compiled path in `equality.sEquiv`, which recognises a value object by the `runtimeValues.ValueObjectMark` interface the code generator adds, and compares tuples element by element. A float numeral bound to `RR64` under walk is converted there, so it is `SEQV` a computed `RR64` with the same bits (F-341). Two string literals with the same text are one object on both paths (F-343).

**Conditions:** Until the switch-over, a compiled `===` dispatches first to the prelude's `===` overloads, which follow the rule for `ZZ32`, `ZZ64` and booleans, but compare floats and strings by `=` (R-908); the prelude is not repaired (P-38). So compiled against the prelude, `0.0 === -0.0` and two equal computed strings would be equivalent, against the rule (my inference from "by `=`"). Separately, "the library's" `=` on a tuple of four or more elements falls back to `SEQV` (R-923).

**Consequence:** A worker can test `SEQV` by the specification's rule on walk and on the compiled path under the one library; against the prelude, must not assert the rule's answer for floats or strings with `===`.

**Evidence:** `tests/StrictEquivalenceRuleWalk.fss`, `tests/ValueObjectCC64Walk.fss`, `compiler_tests/StrictEquivalenceRuleCompiled.fss`; detail in `compile-ladder/rung-seqv-meaning/REPORT.md`.

**Could not resolve:**
- "The library's `=` on a tuple of four or more elements" (unclear wording): "the library" can be the one library, the prelude, or both; nor does it say on which path.
- "Both paths" (limit not stated): the skill's `compiler.md` names two compiled cases where equivalence departs: `V(1) === V(1)` is `false` for a `value` object with a `var` field (R-112), and a helper-raised exception object is a second instance (R-1103). The entry does not mention them, so a reader of the entry alone would take "both paths" as without exception.

## F-331 — integer conversions: `as…`, `bitsAs…` and the low-bits names

**Established:** Among `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, the getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ` keep the value or raise `IntegerOverflow`. Of the 25 (5 source types x 5 targets), 5 are identities, 7 equal the implicit coercions (the always-fitting widenings), and 13 can raise; of those 13, 8 are Fortress bodies or compositions and 5 are direct `builtinPrimitive` bindings. `bitsAsNN32` of `ZZ32` and `bitsAsNN64` of `ZZ64` equal `unsigned`; `bitsAsZZ32` of `NN32` and `bitsAsZZ64` of `NN64` equal `signed`. `narrow`, `widen`, `signed`, `unsigned`, `big` keep the bits, and return the value unchanged when it already has the result type (e.g. `widen` of a `ZZ64`). `ZZ` has only `big`. Under walk `ZZ` converts out only through the getters: `narrow(z)` for a `ZZ` finds no declaration (write `z.asZZ32`).

**Conditions:** Until the switch-over, the compiled prelude has only 8 of the 25 getters and no `big` (R-349); its `narrow` of a `ZZ64`/`NN64` keeps the low 32 bits; its `asZZ32` of a `ZZ64` raises `IntegerOverflow` out of range, but that was observed once and no test gates it. The 5 bare helper bindings are counted by F-32 among the one library's native bindings.

**Consequence:** Use `asT` when the value must be preserved, the low-bits names or `bitsAs…` when the bits must be. On a `ZZ`, call a getter, not `narrow`. In a compiled program against the prelude, use only the 8 getters it has (which 8 is not stated) and no `big`.

**Evidence:** `tests/IntegerConversionsWalk`, `compiler_tests/IntegerConversionHelpersCompiled`, the expected failure `compiler_tests/XXXZZNarrowRungP` (R-349); `compiler_tests/IntSemanticsRungB.fss` and `compile-ladder/rung-int-semantics-compiled/REPORT.md` section 7 for the prelude's `narrow`; `compile-ladder/rung-int-semantics-compiled/SKEPTIC.md` for its `asZZ32`. Detail: `compile-ladder/rung-integer-conversions/REPORT.md`, "What changed and why". Builds P-161 and P-72.

**Could not resolve:**
- "no call of a low-bits name reaches its declaration through a coercion, since each type declares its own" (unclear wording): I cannot tell what case this rules in or out. It may mean that dispatch never coerces an argument to reach another type's low-bits declaration because the exact one always exists; but `ZZ` has no `narrow`, and the skill says a numeral can reach a more specific declaration through its coercion, so whether e.g. `narrow(5)` or `widen` of a numeral is covered is unclear.
- "each on every type where it applies" (unclear wording): the entry does not list the source types of `widen`, `signed`, `unsigned`, `big`; F-172 gives only `narrow`'s. In particular, what "keep the bits" means for `big` of an `NN64` at 2^63 or more (the unsigned value, or the signed reading of its bits) is not said.
- "`bitsAs…` getters" (unclear wording): it lists four; it does not say whether these four are all of them.
- "the rung's skeptic" (record jargon, not a language concept; not in the skill): I read it as a reviewing agent's check; it matters only as "not a gated test".
- "live native bindings that F-32 counts" (unclear wording, minor): "live" is not defined; I read it as "currently bound".
- `XXXZZNarrowRungP (R-349)` (unclear): an `XXX` test asserts the specification's answer and fails today; the name suggests `narrow` on `ZZ`, which the entry says has no `narrow` by design, while R-349 is the prelude's missing getters. I cannot tell which answer this test asserts.
- "8 of the 25 getters" (missing detail): which 8 is not given, so a worker cannot tell from the entry which getters a compiled program may use.

## F-403 — the one library declares `EQV` (`≡`) and `NEQV` (`≢`) as top-level boolean operators

**Established:** The one library declares `EQV` and `NEQV` over two `Boolean`s as top-level operators, not as methods of `Boolean`. `EQV` is `if a then b else NOT b end` (calls no `=`); `NEQV` is `NOT (a EQV b)`, the specification's definition. They run under walk and compiled under the one library. On a program's own objects, both are type errors: under walk the call stops with 'Unification error: Closure/Constructor for EQV param 1 (a:Boolean) got arg Pt of type Pt'; compiled, 'Could not check call to operator EQV'. The specification and the prelude declare both as methods of `Boolean`.

**Conditions:** The top-level form is the work's default choice (alternative "E1") and the curator has not decided it. Nothing is added to the compiler's prelude.

**Consequence:** Use `≡`/`≢` only on booleans. Do not treat the top-level form as settled: it awaits the curator's decision 1 in the cited report. A worker extending the boolean operators should keep the same form until the curator decides.

**Evidence:** `tests/BooleanEquivalenceWalk.fss` under walk and, through the gate's suite list, compiled under the one library; `one_library_tests/OneLibraryBooleanEquivalence.test` (compile only). Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why", "R-184's own program, and the other programs", and "Decisions" decision 1.

**Could not resolve:**
- "within P-37, which adds no declaration to the compiler's prelude" (unclear wording): "which" grammatically attaches to P-37, but a position does not add declarations. I read it as "the change stays within P-37 (no new prelude declarations)". The skill's `compiler.md` attaches "(P-37)" to the two exceptions to the no-new-declarations rule, so it is also unclear which rule P-37 is.
- "fork E1" (record jargon; collides with the skill): the skill defines "to fork" as running as parallel tasks (`compiler.md`). Here "fork" plainly means a design alternative in a decision; the skill does not define that sense. Likewise "the rung's default" and "rung" (a unit of the compile ladder, used only in names in the skill).
- Whether a compiled program against the prelude can use `≡`/`≢` on booleans (as `Boolean` methods there) is not stated.

## F-411 — the one library declares `OPLUS`, `NAND`, `NOR` and `majority` at top level

**Established:** The one library declares `OPLUS` (`⊕`), `NAND` (`⊼`), `NOR` (`⊽`) over two booleans and `majority` over three, as top-level declarations; walk and the compiled path under the one library run them. `OPLUS` has `XOR`'s body; `NAND` is `NOT` of `AND` and `NOR` is `NOT` of `OR`, as properties of the specification's trait `Boolean` state; `majority(a, b, c)` is true when at least two arguments are true. The specification writes all four as `Boolean` methods; the prelude has the three operators (as methods, I infer) and no `majority`.

**Conditions:** The top-level form follows F-403's default (alternative "B1", extending "E1"), undecided by the curator. `NOR` follows the trait's property `(a NOR b) = NOT (a OR b)`; the specification's method entry for `NOR` wrongly describes `OR`, and whether to correct it is an open question for the curator. A program that calls `majority` compiles only under the one library.

**Consequence:** Do not call `majority` in a program compiled against the prelude. Treat the top-level form as provisional. Take `NOR` as `NOT (a OR b)`, not as the specification's method entry reads.

**Evidence:** `tests/BooleanOplusNandNorMajorityWalk.fss` under walk and, through the gate's suite list, compiled under the one library; `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` (compile only). Detail: `compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "What changed and why", "What the specification settles", "Decisions" decision 1.

**Could not resolve:**
- "(R-?1)" (unresolvable citation): not a ledger row number; `records.md` gives rows permanent numbers. It looks like a placeholder for a row not yet created, so the open question about the specification's `NOR` entry has no row a worker can look up.
- "fork B1, which extends fork E1's" (record jargon, same as F-403): "fork" as a design alternative, not the skill's parallel sense.
- "the compiler's prelude the three operators" (elided verb): I read it as "the prelude writes the three operators as methods of `Boolean`".

## F-172 — the specification's integer chapter and operator overview state the library's integer rules

**Established:** The specification (integer chapter in `basic-integers.tex`, and the operator overview) states: the `as…` getters keep the value or throw `IntegerOverflow`; `narrow`, `widen`, `signed`, `unsigned`, `big` keep the bits and never throw; `narrow` takes `ZZ64` to `ZZ32` and `NN64` to `NN32` by keeping the low 32 bits, so an out-of-range value wraps; `ZZ` has no `narrow` or `widen`; `LSHIFT`/`RSHIFT` work on all five integer types; on `ZZ` they are `shift`, floor(x * 2^k) at any count; on a fixed-size type `LSHIFT` drops the bits shifted out and throws nothing; `GCD` and `LCM` are nonnegative and throw `IntegerOverflow` when the result does not fit a fixed-size type; at a negative exponent, bases 1 and -1 give their exact power, base 0 throws `DivisionByZero`, any other base `IntegerOverflow`.

**Conditions:** Walk's library follows the power rule; the compiled path's own library (the prelude) does not (F-263). Walk limits `ZZ`'s shift count (F-124).

**Consequence:** A worker can cite these specification sections as the rules the library implements, and should treat walk's `ZZ` shift limit and the prelude's power as departures from them.

**Evidence:** `compile-ladder/rung-spec-integer-rules/decision-record.md` section 2; `Specification/basic-lib/basic-integers.tex`, "Integers"; `Specification/basic/operators/opr-overview.tex`, "GCD, LCM, and CHOOSE Operators". No test (a specification fact, as tests-writing.md says).

**Could not resolve:**
- "state the library's integer rules" (unclear wording): it can mean the team's specification text already states these rules, or that the specification was edited (the detail is a "decision-record") to state them. A worker deciding whether a specification sentence is the team's or the revival's cannot tell.
- `RSHIFT` on a fixed-size type is not covered (only `LSHIFT` "loses the bits shifted out"); F-124 covers counts at or past the width but not whether the specification itself states those.
- `bitsAs…` getters (F-331) are not mentioned, so it is not clear whether the specification states them.
