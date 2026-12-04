# Cold read: round 2, integers (`clean.txt`)

Read with only `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and, for terms, `references/records.md`, `compiler.md`, `library.md`, `interpreter.md`, `tests-writing.md` and `gate.md`. Nothing else was read. All nine entries are facts.

Terms looked up and resolved from the skill: "the compiler's prelude", "the one library", "switch-over" (SKILL.md, compiler.md); "helper", "glue class", "binding" (interpreter.md, "Natives"); "NN32 argument transfer" (compiler.md, the six transfer helpers); "wrapping operators" (library.md); "the numeral fold" (SKILL.md, phase 4); `XXX` test (tests-writing.md); "the gate's suite list" (gate.md, step 7); `===` as strict equivalence, that is `SEQV` (compiler.md, R-112 line); `R-`, `P-`, `F-` numbers (records.md). Terms never defined in the skill, read from context: "rung", "fork E1"/"fork B1", "skeptic", "guard" (as a kind of test), "slow path", "safe-bound table". A recurring verb, "It builds P-NN", I read as "this fact is the built state of decision P-NN".

---

## F-124 — shifts at or beyond the width

**Established:** On a fixed-width integer, `LSHIFT` by a count at or above the type's width (32 or 64) gives 0, and `RSHIFT` by such a count gives the sign (0 for a nonnegative value, -1 for a negative one). A negative count reverses direction (`LSHIFT` by -k is `RSHIFT` by k). Under walk, `ZZ`'s `shift(x, k)` is floor(x * 2^k): a nonzero x with a positive count above 2^31 - 1 raises a catchable `IntegerOverflow`, as does any result too large for `BigInteger`; zero shifted is zero. The compiler's prelude has no `shift` (R-383). The prelude also has the team's `<<`, `>>`, `<<<` on all four fixed widths: `<<` and `>>` reduce the count modulo the width (Java style); `<<<` takes a signed count and raises `IntegerOverflow` when a left shift loses a bit. `ZZ`'s `<<<` raises a catchable `IntegerOverflow` on a shift it cannot represent.

**Conditions:** Walk: `ZZ32`, `ZZ64`, `NN32`, `NN64`. Compiled under the prelude: `ZZ32` and `ZZ64` only, because the prelude declares no `LSHIFT`/`RSHIFT` on `NN32`/`NN64` (R-442). Nothing is said about the compiled path under the one library. Nothing is said about a `ZZ` shift with a large negative count (below -(2^31)). Below the width, the shifts are taken to be ordinary shifts that lose bits (stated in F-132 and F-172, not here).

**Consequence:** A worker may rely on the beyond-width and negative-count results under walk on all four widths, and compiled (prelude) on the signed two only; on compiled `NN32`/`NN64` there is no `LSHIFT`/`RSHIFT`, only the prelude's `<<`/`>>`/`<<<`, whose count semantics differ (modulo width). This is the built form of P-69.

**Evidence:** `tests/IntSemanticsRungI.fss` (walk), `compiler_tests/IntSemanticsRungB.fss` (compiled); detail in two `REPORT.md` files, sections named.

**Could not resolve:**
- "R-442" (unclear citation): the skill (`compiler.md`, "Until the switch-over, `RR64` converts only ...") cites R-442 for a different gap, the prelude's missing `ZZ32`-to-`RR64` conversion. I cannot tell whether R-442 is one broad row on the prelude's missing declarations or a wrong number here.
- "`ZZ`'s `<<<` raises ..." (unclear wording): no path is named. The prelude's `<<<` is said to be on the four fixed widths, so I guess this is walk or the one library, but the entry does not say. Nor does it say whether walk / the one library have `<<`, `>>` and `<<<` on the fixed widths at all.
- "`>>` take[s] the count modulo the width, as Java's shifts do" (two readings): on `NN32`/`NN64`, Java has both `>>` (sign-filling) and `>>>` (zero-filling); which one the prelude's `>>` behaves like on an unsigned value with its top bit set is not said.
- "`RSHIFT` the sign" on `NN32`/`NN64` (minor, two readings): by the entry's definition (by value), the sign of any unsigned value is 0; a reader thinking in bits could read -1 for a value with its top bit set. I take the value reading.
- `<<<` on the prelude "raises `IntegerOverflow`" is not said to be catchable, while every other raise in the entry is; I cannot tell whether the omission is meaningful.
- Which test covers the `ZZ` `shift` and the `<<<` claims is not said; the two tests are named per path only.
- The type of the count `k` (for the "beyond 2^31 - 1" claim, it must be wider than `ZZ32`) is not said. Language detail I lack.

## F-132 — fixed-width overflow raises `IntegerOverflow`

**Established:** Fixed-width integer arithmetic raises a catchable `IntegerOverflow` when the result does not fit. Under walk, on all four fixed widths, every operation whose result can leave its type does so, including `^`, `CHOOSE`, `LCM`, as the specification says. Walk's exceptions, which raise nothing: the wrapping operators (F-130), the bit-keeping conversions `narrow`, `widen`, `signed`, `unsigned`, `big` (F-331), and the shifts `LSHIFT`/`RSHIFT`, which drop bits (F-124). Compiled under the prelude: holds on the four widths for `+`, `-`, `DOT`, `DIV`, negation, absolute value. Compiled under the one library: also `^`, `CHOOSE`, `LCM`. Mechanism: add/subtract test sign bits; multiply computes the exact product (`Math.multiplyExact` on `ZZ64`, a range-checked 64-bit product on `ZZ32`), so a zero factor gives 0; negation, absolute value and division overflow only at the minimum value and test exactly for it, so `|0|`, `-0`, `0 DIV -1` give 0. Defects on the compiled prelude: its ranges raise `IntegerOverflow` though no element overflows, because generators split at `lo+hi` (R-453) and `#` computes `lo+sz-1` (R-1208); its powers break the rule (F-263); its `CHOOSE` raises as walk's does (F-305).

**Conditions:** The compiled claims are per library as above. Other compiled operations (`REM`, `MOD`, `GCD`, the getters) are not covered. Prelude ranges near the `ZZ32` limits are wrong.

**Consequence:** Under walk, catch `IntegerOverflow` for any non-wrapping, non-conversion, non-shift fixed-width operation; use the wrapping operators to wrap. Compiled, rely on the rule only for the listed operations under the listed library. Avoid prelude ranges whose `lo+hi` or `lo+sz-1` leaves `ZZ32`. This is the built form of P-73.

**Evidence:** Walk: `tests/FixedWidthOverflowRungB.fss` (six operations, four widths), `tests/PowChooseLcmRungE.fss` (`^`, `CHOOSE`, `LCM`). Compiled: the same two by the gate's suite list, the first under the prelude, the second under the one library; `compiler_tests/IntSemanticsRungB.fss`; the team's `library_tests/Integer3.fss` (`ZZ32` only). Detail in three reports, sections named.

**Could not resolve:**
- Negation, absolute value and the mechanism on `NN32`/`NN64` (unclear wording, possibly wrong as written): "overflow only at the minimum value" and "test the sign bits" describe signed types. For `NN32`, the minimum is 0 and the negation of any nonzero value leaves the type. The entry claims negation and absolute value on "the four fixed widths", but gives no mechanism for the unsigned two, and none for `NN32`/`NN64` multiplication either (only `ZZ64` and `ZZ32` are named).
- "There" in "There addition and subtraction test the sign bits" (two readings): the compiled path under the prelude, or the shared helpers that both paths run.
- "under the one library it holds for `^`, `CHOOSE` and `LCM` too" (two readings): the one library holds for all nine operations, or the entry claims only the three under it. The tests run the six-operation test compiled under the prelude only, so the first reading is untested if meant.
- Prelude `CHOOSE` (unclear): the opening list for the prelude omits `CHOOSE`, but the defect sentence says the prelude's `CHOOSE` "raises as walk's does" (F-305). So `CHOOSE` does hold under the prelude; `LCM` under the prelude is not stated either way.
- "P-73, walk's overflow rule" (unclear wording): the name says walk, but this entry, and F-305, cite it for compiled behaviour too. I cannot tell whether P-73 binds the compiled path.

## F-263 — integer power

**Established:** Under walk, an integer power returns its base's type. At a negative exponent it raises unless the base is 1 or -1 (exact result): base 0 raises `DivisionByZero`, any other base `IntegerOverflow`. Declared on `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ` bases, with an exponent of any integer type, including a `ZZ` exponent beyond 64 bits (e.g. 2^70). An untyped numeral is `ZZ32` (F-341) and the numeral fold does not fold an integer base at a negative exponent (F-262), so `2^(-1)` raises `IntegerOverflow`. `2^unsigned(-1)` raises `IntegerOverflow` too: `unsigned` keeps the bits and `powerCount32` reads a top-bit-set `NN32` exponent as a large exponent. `QQ`'s power takes any integer exponent. For fractions use a float or rational base: `2.0^(-1)` is 0.5 and `(2/3)^(-1)` is 3/2, both folded by `IntegerLiteralFoldingVisitor`. microGPT's only integer power (in `strToInt`) has a nonnegative exponent. The compiler's prelude breaks the rule: `ZZ32` power gives 0 or a raw Java exception at a negative exponent (R-441) and overflows with no catchable `IntegerOverflow` (R-523); `NN32` power saturates at 2147483647 (R-524); `NN64` power adds, so `3^2` is 5 (R-525).

**Conditions:** Walk only for the rule. The `2^unsigned(-1)` result is read in the code and was seen once before the rewrite; no test. Variable `RR64`/`QQ` bases at a negative exponent are read in the code, not tested; only the folded numeral cases are tested. Compiled under the one library: not stated. The prelude's `ZZ64` power: not stated.

**Consequence:** Under walk, do not write an integer base with a negative exponent expecting a fraction; write `2.0` or a rational. On the compiled prelude, do not trust integer powers at all (wrong results, uncatchable exceptions). This is the built form of P-153.

**Evidence:** `tests/IntegerPowerContractWalk.fss`, `tests/QQPowerExponent.fss`; compiled expected failure `compiler_tests/XXXIntegerPowerContractCompiled.test`. Detail: `compile-ladder/rung-integer-power/REPORT.md` sections 1 and 2; `perf-probes/integer-power/REPORT.md` section 1.6; `reviews/integer-power-fable-judgement.md` sections 8 and 9.

**Could not resolve:**
- "raises `IntegerOverflow`, not a sign error" (unclear wording): a negative exponent on base 2 also raises `IntegerOverflow`, so whichever way the exponent is read the observable exception is the same. I cannot tell what "a sign error" would be, or what a worker should take from the distinction.
- "the numeral fold leaves an integer base at a negative exponent" (minor, two readings): I read "leaves" as "does not fold"; it could be misread as "produces".
- "saturates at 2147483647 for results that fit `NN32`" (minor): I read it as "results between 2^31 and 2^32 - 1 come back as 2147483647", not every result.
- "`RR64`'s and `QQ`'s powers at a negative exponent are read in the code" (unclear): what they return for a variable base is not said, only how it is known.

## F-305 — `CHOOSE` helpers

**Established:** The one library and the compiler's prelude both bind `ZZ32`'s and `ZZ64`'s `CHOOSE` to the helpers `simpleIntArith.intOverflowingChoose` and `simpleLongArith.longOverflowingChoose`, and `NN32`'s to `simpleUnsignedIntArith.unsignedIntOverflowingChoose`, which calls the `ZZ64` helper; the one library passes the `NN32` arguments through the `NN32` argument transfer. Each helper replaces k by n - k when that is smaller. Any coefficient whose reduced k is past the end of the helper's safe-bound table overflows; the smallest such are `34 CHOOSE 17` (`ZZ32`) and `68 CHOOSE 34` (`ZZ64`); the helpers raise `IntegerOverflow` there. Each slow-path call has its own scratch array, so parallel calls share no state. Over 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs the helpers give the exact value, and walk's glue arithmetic agrees.

**Conditions:** Both paths, `ZZ32`, `ZZ64`, `NN32`. `NN64`'s `CHOOSE` is not mentioned.

**Consequence:** `CHOOSE` is exact or raises `IntegerOverflow` on both paths; it is safe in parallel code. This is part of the built form of P-73.

**Evidence:** `tests/ChooseHelperWalk.fss`, `tests/ChooseHelperZZ64Walk.fss`, `compiler_tests/ChooseHelperCompiled`, `compiler_tests/ChooseHelperZZ64Compiled`, `compiler_tests/ChooseTableCompiledRungE`; guards `tests/ChooseZZ32Walk.fss`, `tests/ChooseZZ64Walk.fss`; the pair counts. Detail: `compile-ladder/rung-natives-choose/REPORT.md`, sections 1, 2, 5.

**Could not resolve:**
- Coefficients inside the table's k range that do not fit (unclear wording): the entry says what happens past the table's end only. `34 CHOOSE 16` (2,203,961,430) and `67 CHOOSE 33` (about 1.4e19) also do not fit, with reduced k inside the table. The title ("exact helper") and F-132 imply they raise, but this entry does not say so, and "the smallest being" can be misread as the smallest overflowing coefficient overall.
- "safe-bound table", "slow path" (project terms, not in the skill): read from context as a per-k bound table and a fallback computation; not defined.
- "the one library passes its arguments through the `NN32` argument transfer" (unclear): `compiler.md` describes the transfer as automatic in any compile; the sentence implies the prelude's binding does not pass through it, and gives no consequence (for example at `NN32` values of 2^31 and above).
- "Over 64,649,240 ... pairs" (unclear): which (n, k) pairs, whether overflowing pairs are counted (raise = "exact"?), and whether this is a test or a one-off run are not said.
- "walk's glue arithmetic gives the same" (two readings): if walk binds `CHOOSE` to the same helper, I cannot tell what "glue arithmetic" computes here: a reference computation, or an older glue implementation.
- "the guards" (project term): read as regression tests; what they guard is not said.

## F-326 — `SEQV`

**Established:** Strict equivalence follows the specification's rule: values of different types are never equivalent; value objects of one type compare field by field; floats compare by bits; reference objects and strings only with themselves. Walk does this in its value classes and `FTypeObject`'s field list; the compiled path in `equality.sEquiv`, which spots a `value` object by the `ValueObjectMark` the code generator adds, and compares tuples element-wise. Until the switch-over, a compiled `===` first reaches the prelude's `===` overloads, which treat `ZZ32`/`ZZ64`/booleans per the rule but floats and strings by `=` (R-908; not repaired, per P-38). A float numeral bound to `RR64` under walk converts at the binding, so it is `SEQV` to a computed `RR64` of the same bits (F-341). Two string literals of the same text are one object on both paths (F-343). The library's `=` on a tuple of four or more elements falls back to `SEQV` (R-923).

**Conditions:** Compiled under the prelude, floats and strings deviate. The skill adds a limit this entry omits: on the compiled path, two `value` objects with a `var` field are not `SEQV` (`compiler.md`, R-112).

**Consequence:** A worker can rely on `SEQV` per the rule under walk; compiled, avoid `===` on floats and strings until the switch-over; `=` on 4+-tuples is identity-like, not element-wise.

**Evidence:** `tests/StrictEquivalenceRuleWalk.fss`, `tests/ValueObjectCC64Walk.fss`, `compiler_tests/StrictEquivalenceRuleCompiled.fss`; detail `compile-ladder/rung-seqv-meaning/REPORT.md`.

**Could not resolve:**
- Title against body (unclear wording): the title says both paths answer `SEQV` by the rule; the body says a compiled `===` under the prelude answers floats and strings by `=`. The skill treats `===` as strict equivalence, so either the title means "compiled under the one library" (not stated) or `SEQV` written as a word reaches `sEquiv` while `===` does not (also not stated).
- Compiled under the one library today (`FORTRESS_LIBRARY=one`): whether `===` goes straight to `sEquiv` is not said, only "until the switch-over".
- "The library's `=` on a tuple" (two readings): the one library, the prelude, or both.
- Walk's handling of tuples is not stated (only the compiled path's).

## F-331 — integer conversions

**Established:** On `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, the 25 getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ` keep the value or raise `IntegerOverflow`: 5 identities, 7 equal to coercions, 13 that can raise (8 Fortress bodies or compositions, 5 bare helper bindings). `bitsAsNN32` of `ZZ32` and `bitsAsNN64` of `ZZ64` equal `unsigned`; `bitsAsZZ32` of `NN32` and `bitsAsZZ64` of `NN64` equal `signed`. The low-bits names `narrow`, `widen`, `signed`, `unsigned`, `big` keep the bits on each type where they apply, and return the value unchanged when it already has the result type (e.g. `widen` of `ZZ64`). `ZZ` has only `big`; under walk it converts out only by its getters, so `narrow(z)` finds no declaration (write `z.asZZ32`); a low-bits call never goes through a coercion, since each type declares its own. Compiled prelude: 8 of the 25 getters and no `big` (R-349); its `narrow` of `ZZ64`/`NN64` keeps the low 32 bits (tested); its `asZZ32` of `ZZ64` raises out of range (seen once, no test).

**Conditions:** Walk for the full set. Compiled under the one library: not stated. Which 8 getters the prelude has: not stated.

**Consequence:** Use `asX` for checked conversion and the low-bits names (or `bitsAs…`) for bit reinterpretation; from `ZZ` use the getters only. Compiled, check the prelude has the getter you need. This builds P-161 and P-72.

**Evidence:** `tests/IntegerConversionsWalk`, `compiler_tests/IntegerConversionHelpersCompiled`, `compiler_tests/XXXZZNarrowRungP`; `compiler_tests/IntSemanticsRungB.fss` for `narrow`; the skeptic's note for `asZZ32`. Detail: `compile-ladder/rung-integer-conversions/REPORT.md`, "What changed and why".

**Could not resolve:**
- `compiler_tests/XXXZZNarrowRungP` (unclear): an `XXX` test records a defect, but the entry names none for it. Since `ZZ` has no `narrow` by this entry (and by F-172), I cannot tell what failure it gates or what its repair would be.
- "each on every type where it applies" (unclear): which types each low-bits name is declared on is left implicit; F-172 gives `narrow`'s, the others I inferred.
- `bitsAs…` (unclear): whether the four named are all the `bitsAs` getters.
- "the rung's skeptic" (project term): read as a reviewing agent; not defined in the skill.
- "F-32 counts the one library's live native bindings ..." (unclear purpose): a bare pointer; I cannot tell what a worker should take from it here.
- "the compiled prelude" here and "the compiler's prelude" elsewhere: I take them as the same thing.

## F-403 — `EQV` and `NEQV`

**Established:** The one library declares `EQV` (≡) and `NEQV` (≢) on two booleans as top-level operators; walk and the compiled path under the one library run them. On a program's own objects each is a type error: walk stops at the call ('Unification error: ...'), the compiler refuses it ('Could not check call to operator EQV'). `EQV` is `if a then b else NOT b end` (no `=`); `NEQV` is `NOT (a EQV b)`, the specification's definition. The specification and the prelude write both as methods of `Boolean`; the one library uses top-level operators beside `<->`, "within P-37". This top-level form is the rung's default (fork E1), which the curator has not decided.

**Conditions:** Booleans only; walk and compiled under the one library. The form is provisional.

**Consequence:** Use `≡`/`≢` only on booleans. The form may change once the curator decides.

**Evidence:** `tests/BooleanEquivalenceWalk.fss` (walk, and compiled under the one library via the gate's suite list); `one_library_tests/OneLibraryBooleanEquivalence.test` (compile only). Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, two sections named.

**Could not resolve:**
- "within P-37" (unclear citation): the skill cites P-37 (`compiler.md`, "Two exceptions (P-37)") for the prelude's numeral types and `value object` number types. I cannot tell what P-37 permits for the one library's operator form.
- "the rung's default (fork E1), which the curator has not decided" (project terms and missing instruction): "rung" and "fork" are not defined in the skill; I read them as a unit of work and a labelled choice point in its report. The entry does not say what a worker must do meanwhile: keep the top-level form, avoid depending on it, or treat the question as open for exploring.

## F-411 — `OPLUS`, `NAND`, `NOR`, `majority`

**Established:** The one library declares `OPLUS` (⊕), `NAND` (⊼), `NOR` (⊽) on two booleans and `majority` on three, as top-level declarations; walk and the compiled path under the one library run them. `OPLUS` has `XOR`'s body; `NAND`/`NOR` are `NOT` of `AND`/`OR`, as the specification's trait `Boolean` states as properties; `majority(a, b, c)` is true when at least two arguments are. The specification writes all four as methods of `Boolean`; the prelude has the three operators, as methods, and no `majority`, so a compiled program calling `majority` compiles only under the one library. The top-level form follows F-403's, the rung's default (fork B1, extending fork E1), not decided by the curator. The specification's method entry for `NOR` describes `OR`, a specification error (R-?1); the library follows the trait's property.

**Conditions:** Booleans; walk and compiled under the one library; `majority` absent from the prelude.

**Consequence:** Under the prelude, do not call `majority`. Follow the trait property for `NOR`, not the method entry.

**Evidence:** `tests/BooleanOplusNandNorMajorityWalk.fss` (walk, and compiled under the one library via the suite list); `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` (compile only). Detail: `compile-ladder/rung-boolean-operators-one-library/REPORT.md`, two sections named.

**Could not resolve:**
- "R-?1" (unclear wording, a placeholder): not a row number; cannot be looked up or cited. The specification defect it stands for has no row.
- "fork B1, which extends fork E1's", "the rung's default" (project terms, missing instruction): as for F-403.
- Whether the four are type errors on a program's own objects, as F-403 says of `EQV`/`NEQV`, is not said.

## F-172 — what the specification says about integers

**Established:** The specification's integer chapter (`basic-integers.tex`) and operator overview (`opr-overview.tex`) state: the getters keep the value or throw `IntegerOverflow`; `narrow`, `widen`, `signed`, `unsigned`, `big` keep the bits and never throw; `narrow` takes `ZZ64` to `ZZ32` and `NN64` to `NN32` by the low 32 bits, wrapping; `ZZ` has neither `narrow` nor `widen`; `LSHIFT`/`RSHIFT` work on all five integer types, and on `ZZ` are `shift`, floor(x * 2^k) at any count (walk's limit is in F-124); on a fixed-size type, `LSHIFT` drops bits and never throws; `GCD` and `LCM` are nonnegative and throw `IntegerOverflow` when the fixed-size type cannot hold them; at a negative power, 1 and -1 give exact results, 0 throws `DivisionByZero`, any other base `IntegerOverflow`. The library follows the power rule under walk; the compiled path's own library does not (F-263).

**Conditions:** A fact about the specification's text. `RSHIFT` on fixed-size types, and negative or beyond-width counts, are not stated for the specification here (F-124 gives the library's behaviour).

**Consequence:** A worker can cite these chapters for these rules.

**Evidence:** `compile-ladder/rung-spec-integer-rules/decision-record.md` section 2; the two `.tex` files, sections named.

**Could not resolve:**
- "state the library's integer rules" (two readings): the specification states rules the library implements, or the specification was edited to state the library's rules. The detail is a `decision-record.md`, which per `specification.md` records changed passages of the specification, so this may be revival text, not the team's; the entry does not say which sentences are the team's.
- "the library" (unclear): I take it as the interpreter's library (the one library). Whether the power rule holds compiled under the one library is not stated.
- "the compiled path's own library" here, "the compiler's prelude" elsewhere: I take them as the same thing.
