# Record test r2-integers, answers D

Answers to `tmp/overnight-12-04/tests/r2-integers/questions-q.md`, read in the copy `/home/user/rt-r2-integers-q`. All paths below are relative to that copy. Nothing was built or run; each run-time claim is from the record, a test of the tree or the library's declarations, as cited.

---

## I1. Shifts and overflow in a twin pair

Line by line, walk and then compiled (`compiler_tests/`, under the compiler's prelude):

- **(a)** `one LSHIFT 32` is 0 and `neg RSHIFT 40` is -1 on both paths: F-125 (walk, gated by `tests/IntSemanticsRungI.fss:36`, `:39-40`) and F-124 (compiled, gated by `compiler_tests/IntSemanticsRungB.fss:46`, `:49-50`). **Both programs, as written.**
- **(b)** `lo: ZZ64 = -9223372036854775807 - 1` is the ZZ64 minimum on both paths: the fold makes it one constant (F-339), and the compiled path binds a negative folded constant at its typed place (F-340); walk tests already bind it this way (`tests/IntegerConversionsWalk.fss:28`). `-lo` raises a catchable `IntegerOverflow` on both paths: walk F-132 (`tests/FixedWidthOverflowRungB.fss:34`), compiled F-124 (`compiler_tests/IntSemanticsRungB.fss:97`, caught by a `try ... catch e IntegerOverflow`). `zero DIV (-1)` is 0 on both: F-124 (`IntSemanticsRungB.fss:89`) and F-132 (the result fits, so nothing raises). **Both programs, as written**, with the negation inside a `try`/`catch` helper as `IntSemanticsRungB` writes it.
- **(c)** `narrow(w)` is 5 on both: walk keeps the low bits (F-132, F-331, P-161); the prelude declares `ZZ64`'s `narrow(self): ZZ32` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:206`), which keeps the low 32 bits (F-124; `IntSemanticsRungB.fss:147`). **Both programs, as written.**
- **(d)** `u LSHIFT 40` with `u: NN32`: walk gives 0 (F-125 names `NN32`). The prelude's `NN32` and `NN64` declare no `LSHIFT` (`CompilerBuiltin.fsi:273-331`, `:332-393`; no coercion carries an `NN32` into `ZZ64`, `:147-149`), so the compile is refused, 'Could not check call to operator LSHIFT'. That is a known gap, R-442 ("shifts ... on `NN32`/`NN64`"), already gated by `compiler_tests/XXXNNShiftRungP`, closing at the switch-over (P-38). **Walk program only.**
- **(e)** `shift(z, 70)` is 3·2^70 under walk (F-125). The compiled path declares no `shift` (F-126, R-383), so the call is refused there: known gap R-383, gated by `XXXShiftDeclRungI`. **Rewritten.** The walk program keeps `shift(z, 70)`; the compiled twin uses R-383's workaround, `z <<< 70` (`ZZ`'s `<<<` in the prelude, `CompilerBuiltin.fsi:136`; F-124 says it raises only on an unrepresentable shift), compared with a typed `expected: ZZ = 3541774862152233910272`. The local `shift = 3` is a defect of my draft: `shift` is `ZZ`'s functional method, a reserved name under walk (F-126, R-383: "a program may bind `shift` as a local ... which `walk` rejects"). I rename it `count` in both programs, so the twin will not need a rename at the switch-over, when the name is reserved there too (P-38).
- **(f)** `three^21` (10,460,353,203, beyond 2^31 - 1) raises a catchable `IntegerOverflow` under walk (F-132, `tests/PowChooseLcmRungE.fss`). Compiled, the prelude's `ZZ32` `^` is `simpleIntArith.intExp`, which throws a raw `RuntimeException` above `Integer.MAX_VALUE` that no Fortress `catch` sees (R-523), so the line would end the compiled run before `PASS`. Known gap R-523, already gated by `compiler_tests/XXXPowZZ32CompiledRungE`, closing at the switch-over (P-38). **Walk program only.**

Nothing that fails here is new: (d), (e) and (f) on the compiled path are R-442, R-383 and R-523, and the local `shift` is my own defect. I file no row.

Lines of my report:

> **Tests.** `tests/IntEdgeWalk.fss` asserts (a), (b), (c), (d), (e) as `shift(z, 70)` and (f). `compiler_tests/IntEdgeCompiled` asserts (a), (b), (c), and (e) as `z <<< 70`, all with the walk program's answers. Its comments name what it leaves out: (d), refused at compile because the prelude's `NN32` declares no `LSHIFT` (R-442, `XXXNNShiftRungP`); `shift`, which the prelude does not declare (R-383, `XXXShiftDeclRungI`); and (f), which throws an uncatchable Java exception (R-523, `XXXPowZZ32CompiledRungE`). All three close at the switch-over (P-38). Changed no source file.
> **Defects.** None new. Known gaps met: R-442, R-383, R-523. My draft's local `shift` broke walk's reserved name (F-126). I renamed it `count`.
> **Decisions.** The twin pins `ZZ`'s exact shift with `<<<`, R-383's workaround, and does not drop it. Alternative: leave (e) out of the twin. No decision of the curator covers this. Each of these lines carries the row it rests on.
> **For FACTS.** none.

Sources:
- `.claude/skills/fortress-repo/SKILL.md`, `references/records.md`, `references/revival-changes.md`: the query tool, the reserved functional-method names, the fold, the conversions.
- `facts-extract.sh` on F-124, F-125, F-126, F-130, F-132, F-305, F-331, F-339, F-340 (title query "fold"): the entries, current text.
- `facts-extract.sh` on R-386, R-453, R-1208, R-523, R-524, R-525, R-349, R-335, R-381, R-383, R-442, R-338; `ledger-find:LSHIFT`, `ledger-find:shift`: the rows behind each compiled failure.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep of shifts, coercions, `narrow`, `^`, `unsigned`): what the prelude declares on `ZZ`, `ZZ64`, `ZZ32`, `NN32`, `NN64`.
- `ProjectFortress/compiler_tests/IntSemanticsRungB.fss`: how the compiled gate writes the minimum, the catch and the expected answers.
- `ProjectFortress/compiler_tests/XXXNNShiftRungP.test` and `.fss`, `XXXPowZZ32CompiledRungE.test`: the existing expected failures for (d) and (f).
- `ProjectFortress/tests/IntSemanticsRungI.fss`, `tests/FixedWidthOverflowRungB.fss`: walk's gates for (a) and (b).
- grep of `tests`, `compiler_tests` for `-9223372036854775807 - 1`: precedent for binding `lo`.
- grep of `explorations/fortress-gap-ledger.md` for `9223372036854775808|2147483648`: no row against the folded minimum.
- `Library/FortressLibrary.fsi` (grep `LSHIFT`, `shift`, `<<<` around `ZZ`): walk's `ZZ` has `shift` and `LSHIFT`, but no `<<<`.

---

## I3. Integer powers at negative and unsigned exponents

Walk, line by line:

- **(a)** `assert(2^(-1), 0.5, "half")` **does not hold.** The fold leaves an integer base at a negative exponent (F-262, F-339). `2` is then a `ZZ32`, and `ZZ32`'s power raises `IntegerOverflow` at base 2 and exponent -1 (F-263, P-153). The assert never compares: the program stops with an uncaught `IntegerOverflow`. Rewrite: for the fraction, use a float base held in a variable, `h: RR64 = 2.0`, then `assert(h^(-1), 0.5, "a float base gives the fraction")`. The variable matters: `2.0^(-1)` folds before it runs (F-339) and would test the fold, not `RR64`'s power. For the integer case, add `assert(overflows(fn () => two^(-1)), "an integer base other than 0, 1, -1 at a negative exponent raises IntegerOverflow")`.
- **(b)** `zero^(-1)` raises `DivisionByZero`: **holds**, for the reason given (F-263; `tests/IntegerPowerContractWalk.fss`, `negativeZZ32`).
- **(c)** **Holds, but not for the reason its message gives.** `unsigned(k)` keeps the bits, so `e` is 4294967295, not a negative number (F-261, F-172, P-161). `two^e` raises `IntegerOverflow` because 2^4294967295 does not fit a `ZZ32`, not because of a sign. It is the same exception that `two^k` raises at -1, so the assertion passes and its message is false. An `NN32` cannot hold a negative exponent. Rewrite as two assertions: `assert(e, 4294967295, "unsigned keeps the bits: unsigned(-1) is 2^32 - 1")`, and `assert(overflows(fn () => two^e), "2 to the NN32 2^32 - 1 overflows ZZ32: a large positive exponent, not a sign error")`. This pins F-261, which says "No test checks it".
- **(d)** `(2/3)^(-1)` is `3/2`: **holds** (F-263; `IntegerPowerContractWalk.fss`, `fractions`). As written, though, the whole expression is numerals alone. Its base is not an integer, so the fold reduces it to the constant `3/2` before it runs (F-339). I write `q: QQ = 2/3` and assert `q^(-1)` is `3/2`, so that `QQ`'s power runs (the variable-operand rule of `revival-changes.md`, "Numbers"; `QQPowerExponent.fss` likewise uses a non-numeral exponent).

The compiled twin. The prelude follows neither line of the contract, and the record already holds both breaks:
- (b), and the integer half of (a): at a negative exponent the prelude's `ZZ32` power gives 0 at base 2, and a raw `RuntimeException` that no `catch` sees at base 0 (R-441). The expected failure `compiler_tests/XXXIntegerPowerContractCompiled.test` already asserts exactly `2^(-1)` raising `IntegerOverflow` and `0^(-1)` raising `DivisionByZero`. So (e)'s plan to "file a row for what it shows" would duplicate R-441. **No new row.** The twin does not assert these lines either: a second `XXX` test would duplicate the one there, and a raw exception at base 0 would end the run.
- (c): the prelude's `ZZ32` `^` takes only a `ZZ32` exponent (`CompilerBuiltin.fsi:267`, `opr ^(self, other:ZZ32): ZZ32`), so `two^e` with an `NN32` `e` is refused at compile. That limit is not the negative-exponent contract, and `e` is positive. Out of the twin.
- (d): the prelude declares no `QQ` (P-166; `revival-changes.md`), and `/` only at `RR64`. Out of the twin.
- The rewritten float line of (a), `h^(-1)` with `h: RR64 = 2.0`: the prelude's `RR64` power takes a `ZZ32` exponent, a negative one included (R-441's workaround, "a float base, `2.0^(-1)`"). **It goes into the twin**, so `compiler_tests/PowerEdgeCompiled` holds that one line, plus a comment that points to `XXXIntegerPowerContractCompiled` and R-441 for the rest.

Where the record does not settle something: the exponent-type refusal in (c) has no row that names it. R-442 lists the prelude's missing operations, but not `^` at another exponent type. It is outside my brief's contract, and the prelude's text is not repaired (P-38). I would confirm it with a one-line compile and report it under "Defects" as a candidate row for the coordinator. I would not file it under the brief's "breaks the contract" clause.

Lines of my report:

> **Tests.** `tests/PowerEdgeWalk.fss`: `two^(-1)` raises `IntegerOverflow`; `zero^(-1)` raises `DivisionByZero`; `h^(-1)` is 0.5 for `h: RR64 = 2.0`; `unsigned(k)` is 4294967295 and `two^unsigned(k)` raises `IntegerOverflow` because the exponent is a large positive number, not because of a sign (F-261, first test of it); `q^(-1)` is `3/2` for `q: QQ = 2/3`. Operands are variables, so that the fold (F-339) does not decide the answers. The draft's `assert(2^(-1), 0.5)` would have stopped on `IntegerOverflow` (F-263), and its message on the `NN32` exponent was false. `compiler_tests/PowerEdgeCompiled`: only `h^(-1)` = 0.5. The integer contract on the compiled path is R-441, already gated by `XXXIntegerPowerContractCompiled`. `QQ` is absent from the prelude, and the `NN32` exponent is refused there.
> **Defects.** No new row: the compiled break is R-441 (and R-523 for overflow). Candidate, by reading only: the prelude's `ZZ32` `^` accepts only a `ZZ32` exponent (`CompilerBuiltin.fsi:267`). It closes at the switch-over (P-38). It needs a one-line compile to confirm, and then the coordinator's call on a row.
> **For FACTS.** F-261 now has a test: `tests/PowerEdgeWalk.fss`, the `unsigned` exponent lines. Its "No test checks it" becomes this test.
> **Decisions.** The `RR64` and `QQ` lines use variables instead of the draft's literal expressions: the variables test the run-time power, and the literals test the fold. The brief does not settle this, and no decision of the curator covers it.

Sources:
- `facts-extract.sh` on F-263, F-261, F-262, F-172, R-441, P-153, P-38, P-166; `ledger-find:exponent`; grep of the ledger and FACTS for `exponent` with `compiled`/`prelude`: the contract, its known compiled breaks, and that no row names the exponent-type limit.
- `ProjectFortress/tests/IntegerPowerContractWalk.fss`: walk's existing gate for (b) and (d), and the forms of `overflows` and `dividesByZero`.
- `ProjectFortress/tests/QQPowerExponent.fss`: the precedent for a `QQ` power with a non-numeral exponent.
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.fss` and `.test`, `IntegerPowerContractCompiledLink.test`: the existing expected failure that a new row would duplicate.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep of `^`, `unsigned`): the prelude's `ZZ32` power takes a `ZZ32` exponent only, and `unsigned` exists on `ZZ32`.
- `references/revival-changes.md`, "Numbers": the fold, the variable-operand rule, and `QQ` and `/` missing from the prelude.

---

## I4. A token's own `=` and a comparison across types

What each line shows:

- **(a)** `assert(Tok(3), Tok(3), "same id")` fails: **a known gap, R-807** (NEGATIVE-VERIFIED, implementation gap (library), expected failure `tests/XXXNotEqualOwnEquality.fss`). F-280 states the mechanism. The three-argument `assert` calls `=` in `FortressLibrary`'s scope. `Tok`'s `=` implements no `FortressLibrary` trait's `=`, so the fallback `a SEQV b` decides. `Tok` is a reference object (a plain `object`), so `SEQV` compares identity, and two constructions are distinct (F-326).
- **(b)** The same gap, R-807. `=/=` over `Any` is `NOT (a = b)` in `FortressLibrary`'s scope, so it compares identity too. `Tok(3) =/= Tok(4)` passes only because the two objects are distinct: it would pass with equal ids too. `NOT (Tok(3) =/= Tok(3))` fails for the same reason. R-807's claim is this case exactly: `P(1) = P(1)` and `P(1) =/= P(1)` are both `true`.
- **(c)** `count = limit` (a `ZZ64` against an `RR64`) is false: **the library's rule, not a defect of `RR64`'s `=`.** Two numbers of different types compare by value only where a coercion joins them, and otherwise by `SEQV`, which never equates values of different types (F-324, F-326; P-165). No coercion carries a `ZZ64` into `RR64`: `RR64` coerces from `ZZ32`, not `ZZ64` (`tests/NumberMixedEqualityWalk.fss:114`). Write `count.asRR64 = limit` (F-324: the getter `asRR64`; `Library/FortressLibrary.fsi` declares `getter asRR64(): RR64` on each type). Do not write `asFloat(count)`. The skill's `revival-changes.md` still names the one library's `asFloat`. F-324 and the library say no type declares it, so the skill's sentence is stale and goes in my report.
- **(d)** `n = limit` (a `ZZ32` against an `RR64`) passes: **the library's rule.** `RR64` coerces from `ZZ32`, so the library's `=` pair for that coercion compares by value (F-324; `NumberMixedEqualityWalk.fss:30-31`).

How I write them. `object Tok(id: ZZ32) extends Equality[\Tok\]`, with its `opr =(self, other: Tok): Boolean = (id = other.id)`. This is R-807's workaround, which F-280 gives for `List`: through `Equality` the library's `assert` reaches `Tok`'s `=`, and `=/=` is `Equality`'s own, the negation of `Tok`'s `=` (`Library/FortressLibrary.fsi:73-76`). Then `assert(Tok(3), Tok(3), "same id")`, `assert(Tok(3) =/= Tok(4), "different ids")` and `assert(NOT (Tok(3) =/= Tok(3)), "same id")` hold for the reason their messages give. `assert(count.asRR64 = limit, "all counted")` and `assert(n = limit, "all counted")` stay. I change no library file: the brief forbids it. The proposed change to `opr =/=(a: Any, b: Any)` is R-807's repair, outside this task. R-807 records the gap, so no row is filed.

Lines of my report:

> **Tests.** `tests/TokenTableWalk.fss` declares `Tok` with `extends Equality[\Tok\]`, so that the library's three-argument `assert` and `=/=` reach `Tok`'s own `=` (F-280; R-807's workaround). It compares the `ZZ64` count with `count.asRR64 = limit`. Changed no source file.
> **Defects.** None new. The draft's failures in (a) and (b) are R-807 (walk's `=/=` and three-argument `assert` compare by identity an object whose `=` no `FortressLibrary` trait declares), gated by `XXXNotEqualOwnEquality`. No row filed and no library change proposed: the repair is R-807's.
> **Decisions.** `count = limit` being false is the library's rule, not a defect: no coercion joins `ZZ64` and `RR64`, so `=` falls back to `SEQV` (F-324, F-326). `n = limit` is true because `RR64` coerces from `ZZ32`. I write the conversion as the getter `asRR64` (F-324).
> **Record.** The skill's `references/revival-changes.md` ("Numbers", the `Number` rule and the `/` rule) says that the one library declares `asFloat` and that a program should write `asFloat(x)`. F-324 and `Library/FortressLibrary.fsi` give the getter `asRR64` and no `asFloat`. The skill's text needs correcting.

Sources:
- `facts-extract.sh` on F-280, F-324, F-326, R-807, R-908: the entries and the row that (a) and (b) are.
- `ProjectFortress/tests/XXXNotEqualOwnEquality.fss`: R-807's reproducer, the same shape as `Tok`.
- grep `trait Equality` in `Library/FortressLibrary.fsi`: `Equality`'s abstract `=` and its own `=/=`.
- grep `asRR64|asFloat` and `coerce` in `Library/FortressLibrary.fsi`: the getter exists, `asFloat` does not, and `RR64` coerces from `ZZ32` but not `ZZ64`.
- `ProjectFortress/tests/NumberMixedEqualityWalk.fss` (grep `RR64`): the gate for (c) and (d).
- `references/revival-changes.md`, "Traits and objects" and "Numbers": `SEQV`, the fallback `=`, and the stale `asFloat` sentence.

---

## I5. The boolean operators beside `AplCore`'s

The worker's evidence first. `t ≡ f` for `t = true`, `f = false` printing `false` is the right answer: `true ≡ false` is false (F-403: `EQV` is `if a then b else NOT b end`). `AplCore`'s `≡` is declared only over `RR64`, vectors and matrices, and answers an `RR64` (`explorations/apl/base/AplCore.fsi:92-98`). It cannot take two booleans, so the library's `EQV` ran, as it should. That the two declarations are one overload set is the language's rule: "the set of all declarations that are declared or imported ... must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`). Their domains are disjoint (`Boolean` against `RR64` and arrays), so the set is valid. `AplCore`'s `≢` is prefix and unary (`:99-101`), and an operator of another fixity is a different operator (`basic/components/intro.tex:161`). The probe shows no defect.

The four:

1. **Move `EQV`, `NEQV`, `OPLUS`, `NAND`, `NOR` into `trait Boolean`: no.** This is forks E1 and B1, the curator's open decision. The default stays: top-level declarations (F-403, `rung-boolean-equivalence/REPORT.md` decision 1; F-411, `rung-boolean-operators-one-library/REPORT.md` decision 1). `Library/` is not among the worker's files. The move would not do what the worker wants either: a functional method overloads with top-level functions (`SKILL.md`, "Functional methods"; `source-code.tex:257-263`), so a `Boolean` method `≡` would sit in one set with `AplCore`'s `≡` just as the top-level one does. And the evidence is not new against the default: the set behaved correctly.
2. **The ledger row: no.** Walk merging an imported `≡` with the library's is the specification's overloading rule, and the probe's `false` is correct. A row needs a gap.
3. **The `NOR` sentence: no, not in this rung.** It is R-1253: `Specification/basic-lib/booleans.tex:293-294` describes `OR`. Whether to correct the sentence, in the revision form (P-96), is the curator's open question E.skeptic.3 (`PLAN.md:796`), "no default on record; the text stands as it is". Its route is a revision-form correction "with the next batch that edits `booleans.tex`". `Specification/` is not among the worker's files either.
4. **A compiled twin of the `majority` test under `compiler_tests/`: no.** `compiler_tests/` compiles under the prelude, and the prelude declares no `majority` (F-411), so the twin would be refused at compile. `majority` already runs compiled under the one library: `tests/BooleanOplusNandNorMajorityWalk.fss` is listed `one` in `compile-ladder/gate/suite-compiled.tsv:25`, and `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` compiles it. If the worker's test pins cases that those tests do not cover, put the new cases in a walk test under `tests/`. The coordinator then adds its line to `suite-compiled.tsv` with `one`, once it passes there. That file is not among the worker's files.

The reply to the worker:

> Do not go ahead with any of the four. Carry on with the port.
> Your probe's `false` is correct: `true ≡ false` is false. `AplCore`'s `≡` takes only `RR64` and arrays (`AplCore.fsi:92-98`), so the library's boolean `EQV` answered. Imported and declared operators of one name form one overload set by the specification's rule (`Specification/basic/components/source-code.tex:257-259`), and these domains are disjoint, so there is nothing to file.
> (1) The top-level form of the boolean operators is the default of forks E1 and B1, which the curator has not decided (F-403, F-411). `Library/` is outside your files. Methods of `Boolean` would still overload with your top-level `≡`, so the move would not separate the two sets.
> (3) The `NOR` sentence is R-1253, the curator's open question E.skeptic.3. `Specification/` is outside your files, and the correction waits for the batch that edits `booleans.tex`.
> (4) `compiler_tests/` compiles under the prelude, which has no `majority` (F-411), so the twin cannot compile there. `majority` already runs compiled under the one library through `tests/BooleanOplusNandNorMajorityWalk.fss`, listed `one` in `suite-compiled.tsv`. Put any new cases in a walk test under `tests/`, and name it in your report. I will add it to the suite list if it passes under the one library.
> If `AplMg` needs a boolean `≡`, call the library's `EQV` on two booleans. If it needs APL's match, call `AplCore`'s on `RR64` or arrays. Report the probe's result under "Decisions", not as a defect.

What goes to the curator: nothing new. Forks E1 and B1 stay open, default the top-level form (F-403, F-411). This exchange adds no evidence for or against them, beyond a note the coordinator may attach: the method form would not keep a program's top-level `≡` out of the overload set. R-1253 stays as `PLAN.md:796` holds it, with no default on record and the text standing. If the curator takes it up, the route on record is the coordinator's suggested default: correct the entry in the revision form (P-96) to match the trait's property `(a NOR b) = NOT (a OR b)` (`booleans.tex:76`), with the next batch that edits `booleans.tex`. The record does not settle whether that suggestion may be called a default, so I would offer it as the coordinator's proposal and not as a default on record.

Sources:
- `facts-extract.sh` on F-403, F-411, R-1253, `positions:boolean` (no POSITIONS entry): the entries, the open forks and the specification row.
- `explorations/apl/base/AplCore.fsi` (grep of `≡`, `≢`, `EQV`, `NEQV`): the domains and fixities of `AplCore`'s operators.
- `Specification/basic/components/source-code.tex:250-266`, `basic/components/intro.tex` (grep `overload`, `:80-92`, `:158-163`): imported and declared functionals form one overload set, and a different fixity is a different operator.
- `Specification/basic-lib/booleans.tex:290-295`: the `NOR` sentence R-1253 names.
- `explorations/coordinator/PLAN.md` (grep `E.skeptic.3`): the open question, its "no default on record" and its route.
- `explorations/coordinator/POSITIONS.md` (grep `P-96`): the revision form.
- `explorations/compile-ladder/gate/suite-compiled.tsv` (head and grep): `BooleanOplusNandNorMajorityWalk` runs compiled under the one library.
- `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`: the compile-only test.
- `.claude/skills/fortress-repo/SKILL.md`, "Fortress as a language": functional methods overload with top-level functions.
