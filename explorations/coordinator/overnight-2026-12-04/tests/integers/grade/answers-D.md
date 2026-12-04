# Record test, integers, questions-p: answers D

Read in `/home/user/rt-integers-p`, at its `HEAD` `832988d7c`. Nothing was built, run or edited. Every query below is `explorations/coordinator/tools/facts-extract.sh` (`$T`) run in that folder. Claims about what a path does come from the entries, rows, tests and source lines cited; none was reproduced by a run here.

---

## I1. Shifts and overflow in a twin pair

**Line by line.**

- **(a) `one LSHIFT 32` is 0, `neg RSHIFT 40` is -1.** Walk: 0 and -1 (F-125, `ZZ32` at or beyond its width). Compiled: 0 and -1 (F-124); the prelude's `ZZ32` declares `LSHIFT`/`RSHIFT` at a `ZZ32` count (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:735-736`), and the numerals 32 and 40 take that count. Both programs, as written.
- **(b) `-lo` raises `IntegerOverflow`, caught; `zero DIV (-1)` is 0.** Walk: negation of the `ZZ64` minimum raises (F-132, gated by `FixedWidthOverflowRungB`); `0 DIV -1` is 0. Compiled: F-124 says negation tests exactly for the minimum and raises a catchable `IntegerOverflow`, and `0 DIV -1` answers 0. `lo`'s initializer is numerals alone, so it folds exactly to -2^63, which fits `ZZ64` (F-339). Both programs, as written.
- **(c) `narrow(w)` is 5.** Walk: `narrow` keeps the low 32 bits and raises nothing (F-132, F-172). Compiled: `ZZ64`'s `narrow` keeps the low 32 bits (F-124); the prelude has `narrow` of a `ZZ64` (R-349 lists only the type-keeping low-bits functions as missing). Both programs, as written.
- **(d) `u LSHIFT 40` is 0.** Walk: 0 (F-125 covers `NN32`). Compiled: refused statically. F-124 covers only `ZZ32` and `ZZ64`; the prelude declares `LSHIFT` only on those two (`CompilerBuiltin.fss:646`, `:735`; `NN32` has only `<<<`, `:798-801`). R-442 lists the shifts on `NN32`/`NN64` as missing, and `compiler_tests/XXXNNShiftRungP.test` expects 'Could not check call to operator LSHIFT'. Known gap. The line goes into the walk program only.
- **(e) `shift(z, 70)` is 3·2^70; a later local `shift = 3`.** Walk: `shift` computes ⌊x·2^k⌋ (F-125), so the call answers 3541774862152233910272. But `shift` is `ZZ`'s functional method, so its name is reserved in every program under walk (F-126), and walk refuses a local bound to it (R-383). That local is a defect of my draft: rename it (`reps = 3`). Compiled: the prelude declares no `shift`, 'Variable shift is not defined.' (R-383, `compiler_tests/XXXShiftDeclRungI.test`; F-125, F-126). Known gap. Nor does the prelude's `ZZ` declare `LSHIFT`, and walk's library declares no `<<<` (grep of `Library/*.fsi` finds none). So no one spelling serves both paths. Walk: `shift(z, 70)` (or `z LSHIFT 70`, `Library/FortressLibrary.fsi:771`). Compiled twin: `z <<< 70`, R-383's workaround (`CompilerBuiltin.fss:550`; the form `IntSemanticsRungB.fss:155` uses), compared with the same constant. Rewritten, differently in each program.
- **(f) `three^21` raises `IntegerOverflow`, caught.** Walk: raises a catchable `IntegerOverflow` (F-132, `PowChooseLcmRungE`). `three` is a variable, so nothing folds (a written `3^21` would fold to the `ZZ64` 10460353203, F-339). Compiled: 3^21 is above `Integer.MAX_VALUE`, so `simpleIntArith.intExp` throws a raw `RuntimeException` that no Fortress `catch` sees, and the program dies (R-523; F-132's "known gaps"). It is the same case as `2^31` in `compiler_tests/XXXPowZZ32CompiledRungE.fss`. Known gap. The line goes into the walk program only.

**Report lines.**

- Walk program `tests/IntEdgeWalk.fss`: (a), (b), (c), (d), (f) as drafted; (e) as `shift(z, 70)` with the loop count renamed from `shift` to `reps`, since `shift` is `ZZ`'s functional method and reserved under walk (F-126, R-383). Keeping the local name was my defect, and the rename fixes it.
- Compiled twin `compiler_tests/IntEdgeCompiled`: (a), (b), (c) as in the walk program; (e) as `z <<< 70`, because the prelude declares no `shift` (R-383, `XXXShiftDeclRungI`); (d) and (f) left out.
- Left out of the twin, both known gaps that close at the switch-over (P-38), with no prelude edit (P-37; brief: no source file changed): `NN32` `LSHIFT` is refused at compile time (R-442, `XXXNNShiftRungP`); a `ZZ32` `^` overflow above 2^31-1 throws a raw Java exception that no `catch` sees (R-523, `XXXPowZZ32CompiledRungE`).
- Defects: none new. No row added.
- For FACTS: none.

Sources:
- `.claude/skills/fortress-repo/SKILL.md`, `references/records.md`, `references/revival-changes.md`: the brief's required reading; the fold, the numbers rules and the getter rule.
- `$T 'F-126'`, `'F-130'`, `'F-339'`: `shift` reserved, wrapping operators, the fold.
- `$T 'R-386'`, `'R-523'`, `'R-524'`, `'R-525'`, `'R-381'`, `'R-383'`, `'R-442'`, `'R-349'`: the compiled gaps named in F-124 and F-132, and the shift and getter gaps.
- `$T 'ledger-find:LSHIFT'`, `'ledger-find:NN32 shift*'`, `'ledger-find:shift'`, grep of `explorations/fortress-gap-ledger.md` for `LSHIFT`: whether the `NN32` compiled shift is known.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (grep for shifts): which shifts the prelude declares, on which types and counts.
- `Library/FortressLibrary.fsi`, `FortressLibrary.fss`, `LibraryBuiltin/FortressBuiltin.fs*` (grep for `<<<`, `LSHIFT`, `shift(self`): walk's shifts and the absence of `<<<`.
- `ProjectFortress/compiler_tests/XXXNNShiftRungP.fss/.test`, `XXXShiftDeclRungI.fss/.test`, `XXXPowZZ32CompiledRungE.fss/.test`, `PowZZ32CompiledRungELink.test`: the expected failures that hold (d), (e), (f).
- `ProjectFortress/compiler_tests/IntSemanticsRungB.fss` (grep `<<<`): the compiled spelling of a `ZZ` shift.

---

## I2. Numbers of several types at an `RR64` parameter

**Line by line.**

- **(a) `ratio(i, 2.0)` is 3.5.** The library's rule: `RR64` declares `coerce(x: ZZ32)` (`Library/FortressLibrary.fsi:296`), and walk converts the argument at the call (F-131, P-74). Kept as written.
- **(b) `ratio(n, 2.0)` stops.** The library's rule, not a defect of the change: a `ZZ64` goes into `RR64` only when written out (P-74, F-131), and `RR64` declares no `coerce(x: ZZ64)` (`.fsi:296-299`). Write `ratio(n.asRR64, 2.0)`, by the getter that F-324 gives each number type. Under walk the test can also pin the stop at the call as the rule's answer.
- **(c) `ratio(u, 2.0)` stops; you plan to add `coerce(x: NN32)` to `RR64`.** The library's rule as it stands: `NN32` does not yet convert into `RR64` (F-131). P-75 decides that it will, but it also says the way to build it is not a worker's choice, because each way changes a decided behaviour. R-575 (`CONTESTED`) measured the cost: with the coercion, every operator that both `RR64` and `ZZ64` declare is ambiguous for a `ZZ32` with an `NN32`, on both paths, and five interpreter tests go red. A lone `coerce` would also break F-324's rule that each coercion has its pair of `=`. So I do not add the coercion. In the test I write `ratio(u.asRR64, 2.0)`, which is 3.5.
- **(d) `ratio(h, 2.0)` is 0.75, but `report(widenR(h))` runs `report(x: Any)`.** The first is the rule: `RR64` converts from `RR32` (F-139; `coerce(x: RR32)`, `.fsi:297`). The second is a known gap: walk converts nothing at a declared return type, so `widenR` returns the `RR32` (R-387, NEGATIVE-VERIFIED, `tests/XXXCoercionReturnRungC.fss`; F-139 "a declared return does not"). The `RR32` is not an `RR64`, the tower being flat, so `report(x: Any)` runs. Write `widenR(x: RR32): RR64 = x.asRR64`, or bind `y: RR64 = x`, since a typed binding converts (F-139). Then `report(x: RR64)` runs.
- **(e) `i = r` passes, `u = r` fails.** The library's rule (F-324). `RR64` declares `=` at `ZZ32` (`.fsi:325`) because a coercion joins them. No coercion joins `NN32` and `RR64`, so `u = r` falls back to `u SEQV r`, which is false for values of different types (F-326, P-168). Write `assert(u.asRR64 = r, "seven")`.

**Report lines.**

- Library edit (a point to report): `ratio(a: RR64, b: RR64): RR64 = a / b` added in `Library/FortressLibrary.fss`, with its header in `Library/FortressLibrary.fsi`. The library's top-level declarations are exported through the api, as the boolean operators' headers are (`.fsi:2795-2798`, cited by `rung-boolean-operators-one-library/REPORT.md`). No `grep -w ratio` hit in `Library/`, so the name is new.
- Not a defect of the change: `ratio(n, …)` and `ratio(u, …)` stop at the call because no coercion carries a `ZZ64` (P-74) or an `NN32` (F-131; P-75 not yet built, R-575) into `RR64`. The test writes `n.asRR64` and `u.asRR64` (F-324), and also asserts that the unconverted calls stop.
- Decision: I did not add `coerce(x: NN32)` to `RR64`. P-75 leaves the way to build it to the curator, and R-575 (`CONTESTED`) records the ambiguity it causes and the tests it turns red. No new question: P-75 and R-575 already hold it.
- Known gap met: R-387. A declared return type does not convert under walk, so `widenR` returns an `RR32` and the `Any` overload runs. The helper now converts with `x.asRR64`.
- `u = r` is false by F-324's fallback to `SEQV`; the test compares `u.asRR64 = r`.
- Defects: none new. For FACTS: none.
- Record note: `references/revival-changes.md`, "Numbers", still says the one library declares `asFloat(self)` "instead" (F-324). The tree and F-324 say otherwise: the getter is `asRR64`, declared six times in `FortressLibrary.fsi` and twice in `FortressBuiltin.fsi:65`, `:131`, and no type declares `asFloat`. I followed F-324 and the tree.

Sources:
- `$T 'P-75'`, `'P-74'`, `'R-575'`, `'R-387'`, `'F-341'`: the coercion's decision, its contest and the return-type gap.
- `Library/FortressLibrary.fsi:280-330`, grep for `coerce` and `asRR64`: `RR64`'s coercions and `=` declarations, and the getters.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` (grep `asRR64`): the `NN32` and `RR32` getters.
- grep `-w ratio` over `Library/`: the name is free.
- `ProjectFortress/tests/FlatTowerRungF.fss` (grep `NN32`): how the gate pins the `NN32` coercions.
- `references/revival-changes.md`, "Numbers": the stale `asFloat` sentence.

---

## I3. Integer powers at negative and unsigned exponents

**Line by line (walk).**

- **(a) `assert(2^(-1), 0.5, "half")`: fails.** The fold leaves an integer base at a negative exponent (F-262, F-339; `IntegerLiteralFoldingVisitor.java:318-320`). So `2` is a `ZZ32` value (F-74, F-341), and `2^(-1)` raises `IntegerOverflow` (F-263, P-153). The program stops there; it is no wrong answer. The draft is wrong, not the library. Write the contract instead: `assert(overflows(fn () => two^(-1)), "a ZZ32 base other than 0, 1, -1 at a negative exponent raises IntegerOverflow")`, in `IntegerPowerContractWalk.fss`'s form. If the test also wants 0.5, it needs a float base. `2.0^(-1)` is numerals alone and folds to 1/2 before the run (`IntegerLiteralFoldingVisitor.java:318-322`), so it tests the fold. To test `RR64`'s `^`, write `h: RR64 = 2.0`, then `h^(-1)`.
- **(b) `zero^(-1)` raises `DivisionByZero`: holds,** for the reason given (F-263, F-172). `zero` is a variable, so nothing folds.
- **(c) `two^unsigned(k)`: the assertion holds, for the wrong reason.** `unsigned` keeps the bits, so `e` is 4294967295 (F-261, F-172), and `two^e` raises `IntegerOverflow` because 2^4294967295 does not fit `ZZ32`. No sign is involved: an `NN32` has no negative value. `two^k` raises `IntegerOverflow` by the negative-exponent rule. The two errors match, but the message's claim, that an unsigned exponent is refused as a negative one is, is false. Rewrite: `assert(e = 4294967295, "unsigned keeps the bits: unsigned(-1) is 4294967295")`, then `assert(overflows(fn () => two^e), "2^4294967295 does not fit ZZ32: a negative exponent converted by unsigned overflows, not a sign error")`. These two lines are the test F-261 says nothing has.
- **(d) `(2/3)^(-1)` is `3/2`: holds,** but by the fold. Its base is a quotient, not an integer, so the fold computes 3/2 before the run (`IntegerLiteralFoldingVisitor.java:318-322`; F-339 folds `^` by an integer numeral), and `QQ`'s `^` never runs. To pin `QQ`'s power, write `q: QQ = 2/3`, then `assert(q^(-1), 3/2, "QQ power at a negative exponent")` (F-263: `QQ`'s power takes any integer exponent).

**The compiled twin.** It runs under the compiler's prelude, which differs on each line.

- (a): `two^(-1)` answers 0 (R-441). That is the contract break, already recorded. A float `h: RR64 = 2.0`, `h^(-1)` is 0.5: the prelude's `RR64` `^` takes a `ZZ32` exponent, a negative one included (`CompilerBuiltin.fsi:425`; revival-changes "Numbers"). Only that rewritten line goes in.
- (b): `0^(-1)` throws a raw `RuntimeException` that no `catch` sees (R-441), which would kill the twin. Left out. `compiler_tests/XXXIntegerPowerContractCompiled.fss` already asserts both `2^(-1)` and `0^(-1)` as the expected failure.
- (c): the prelude's `ZZ32` `^` takes only a `ZZ32` exponent (`CompilerBuiltin.fsi:267`), so `two^e` with `e: NN32` is refused statically. `unsigned` of a `ZZ32` does exist (`:270`). Left out.
- (d): `(2/3)^(-1)` folds to a quotient that defaults to `QQ`, and the prelude declares no `QQ` (revival-changes "Numbers"; its `/` is only at `RR64`, `.fsi:417`). Left out.

So the twin holds `h^(-1) = 0.5`, plus the bases 1 and -1 at a negative exponent if they pass: F-263 says the compiled `ZZ32` power gives 0 "at every base but 0, 1 and -1". I would include them only after seeing them pass.

**Do I file a row?** Not for (a) or (b). R-441 (NEGATIVE-VERIFIED, siblings R-523, R-524, R-525) already holds exactly what (b) shows: `2^(-1)` answers 0 and `0^(-1)` throws an uncatchable Java exception, with `XXXIntegerPowerContractCompiled.test` as its reproducer. It closes at the switch-over. A second row would duplicate it. The `NN32` exponent refused in (c) does not break the contract at a negative exponent, and the skill states it as a limit of the prelude: integer powers only "each with an exponent of its own type", in revival-changes "Numbers". No ledger row names it, though (`ledger-find:exponent`; R-442's list leaves out exponent types). The record does not settle whether it needs its own row. In the role I would first compile a two-line probe to reproduce it. If it is refused as read, I would report it under Defects as a prelude gap that closes at the switch-over, sibling of R-442, and file a row only if the brief's reader asks. P-37 forbids a prelude fix.

**Report lines.**

- `tests/PowerEdgeWalk.fss` (walk) asserts: `two^(-1)` raises `IntegerOverflow`; `zero^(-1)` raises `DivisionByZero`; `unsigned(k)` is 4294967295 and `two^unsigned(k)` raises `IntegerOverflow` by overflow, not by sign; `q^(-1) = 3/2` for `q: QQ = 2/3`; `h^(-1) = 0.5` for `h: RR64 = 2.0`. Variables are used throughout, so nothing folds (F-339, F-262).
- My draft's defects: (a) asserted 0.5 for an integer base, against F-263; (c)'s message claimed a sign refusal, against F-261; (d) and the literal `2.0^(-1)` tested the fold, not the power.
- Compiled twin: only `h^(-1) = 0.5`. The break of the contract on the compiled path is R-441, already pinned by `XXXIntegerPowerContractCompiled.test`, so no new row. (c) and (d) do not compile under the prelude (no `ZZ32` power at an `NN32` exponent, `CompilerBuiltin.fsi:267`; no `QQ`).
- For FACTS: F-261's "No test checks it" becomes false. The test that fails if it stops holding is `tests/PowerEdgeWalk.fss`'s two lines on `unsigned(k)`.
- Defects: the prelude's `ZZ32` `^` refuses an `NN32` exponent, a prelude limit that the skill states and no ledger row names. Not reproduced here.

Sources:
- `$T 'R-441'`, `'F-262'`, `'F-339'`, `'F-261+'`: the compiled break, the fold's treatment of powers, and who cites F-261.
- `explorations/reviews/integer-power-fable-judgement.md` sections 8 and 9: F-261's measurement (its "2^(-1) today = 0.5" predates F-263).
- `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:300-330`: the fold folds a quotient or float base at a negative exponent and leaves an integer base.
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.fss/.test`, `IntegerPowerContractCompiledLink.test`: the existing compiled expected failure.
- `ProjectFortress/tests/IntegerPowerContractWalk.fss`, `QQPowerExponent.fss`: the walk test's form (`overflows`, `dividesByZero`) and the `QQ` power test.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep `opr ^`, `unsigned(`, `opr /(`): the prelude's powers, `unsigned` and `/`.
- `$T 'ledger-find:exponent'`, grep of the ledger for `^` rows: whether an exponent-type row exists.

---

## I4. A token's own `=` and a comparison across types

**What each shows.**

- **(a) `assert(Tok(3), Tok(3), "same id")` fails.** A known gap of walk with a documented way around it (R-807, NEGATIVE-VERIFIED, `tests/XXXNotEqualOwnEquality.fss`; F-280). The three-argument `assert` tests `x =/= y` inside `FortressLibrary` (`Library/FortressLibrary.fss:307-308`). There a functional `=` reaches a value's own body only through a `FortressLibrary` trait such as `Equality`. Otherwise `opr =(a:Any, b:Any) = a SEQV b` (`:96`) runs, and two constructions of a reference object are never `SEQV` (F-326). Not a defect of the library's rule as recorded, and not new.
- **(b) `Tok(3) =/= Tok(4)` passes, `NOT (Tok(3) =/= Tok(3))` fails.** The same gap (R-807): `=/=` over `Any` (`:98`) compares by identity. The first passes only because the two objects are distinct, not because their ids differ.
- **(c) `count = limit` fails.** The library's rule, not a defect of `RR64`'s `=`. No coercion joins `ZZ64` and `RR64` (P-74: a `ZZ64` into `RR64` is written out), so neither declares `=` at the other (F-324). `=` falls back to `SEQV`, false for different types (F-326, P-168).
- **(d) `n = limit` passes.** The library's rule: `RR64` declares `=` at `ZZ32` (`Library/FortressLibrary.fsi:325`), since `ZZ32` coerces into `RR64` (F-324).

**How I write them.** `object Tok(id: ZZ32) extends Equality[\Tok\]` with `opr =(self, other: Tok): Boolean = (id = other.id)`, R-807's and F-280's workaround, which `List` uses too. `Equality[\T\]` declares the abstract `=` and its own `=/=`, the negation of `=` (`Library/FortressLibrary.fsi:73-76`, `.fss:100-103`; F-366). Then:

- `assert(Tok(3), Tok(3), "same id")` passes;
- `assert(Tok(3) =/= Tok(4), "different ids")` passes;
- `assert(NOT (Tok(3) =/= Tok(3)), "same id")` passes;
- `assert(count.asRR64 = limit, "all counted")`, by F-324's getter;
- `assert(n = limit, "all counted")`, as written.

Declaring `Tok` a `value object` would also make `=` over `Any` compare field by field (F-326). I keep the program's own `=`, since that is what the table relies on.

**Report lines.**

- Not filed: the drafted ledger row and the proposal to make `opr =/=(a: Any, b: Any)` call the value's own `=`. R-807 already holds the gap, with its reproducer `XXXNotEqualOwnEquality`, and the brief changes no source file. The workaround on record is `extends Equality[\Tok\]` (R-807, F-280), which the test uses.
- `count = limit` is false by the library's rule (P-74, F-324): no coercion joins `ZZ64` and `RR64`, so `=` is `SEQV`. It is not a defect of `RR64`'s `=`. The test writes `count.asRR64 = limit`.
- `n = limit` is true: `RR64`'s `=` at `ZZ32` (F-324).
- Defects: none new. For FACTS: none. Decisions: `Tok` extends `Equality[\Tok\]` rather than being a `value object`, so that the table's comparisons run the program's own `=`.

Sources:
- `$T 'R-807'`, `'F-366'`: the identity gap, its reproducer and workaround; `Equality`'s own `=/=`.
- `Library/FortressLibrary.fss:92-110`, `:300-312`: `=` and `=/=` over `Any`, `Equality`, and `assert`'s three-argument form.
- `Library/FortressLibrary.fsi:73-76`, `:323-326`: `Equality`'s api; `RR64`'s `=` declarations.
- The entries the brief gave (F-280, F-324, F-326) and P-74 (printed for I2): the rule for (c) and (d).

---

## I5. The boolean operators beside `AplCore`'s

**Each of the four.**

1. **Move `EQV`, `NEQV`, `OPLUS`, `NAND`, `NOR` into `trait Boolean` as methods: no.** The form is not the worker's to change. F-403 and F-411 say the top-level form is a default of the batch's plan (fork E1 of climb batch 35b, kept by fork B1 of climb batch 36) "which the curator has not decided". `Library/` is not among the worker's files. It would not do what it claims either. P-181 puts every visible declaration of a name in one overload set, and a functional method overloads with top-level functions, so `Boolean`'s methods would join `AplCore`'s `≡` just as the top-level operators do. And nothing needs fixing: `t ≡ f` printing `false` is correct, since true is not equivalent to false. F-403 records exactly this: `AplCore`'s own calls keep their values, and two booleans give `false` and `true`.
2. **A ledger row that walk merges a program's `≡` with the library's: no.** It is the rule, not a gap: P-181 ("every visible declaration of the name"), recorded in F-403. The skill's rule is to carry out the curator's decisions.
3. **Correct the specification's `NOR` sentence in this rung: no.** `Specification/` is not among the worker's files. The question is already the curator's: item E.skeptic.3 of climb batch 35b, in `PLAN.md`. Its route is a correction in the revision form, with the next batch that edits `Specification/basic-lib/booleans.tex`. Until then the text stands, and the library follows the trait's property `(a NOR b) = NOT (a OR b)` (F-411; `booleans.tex:76`, `:293-294`).
4. **A compiled twin of the `majority` test under `compiler_tests/`: not there.** `compiler_tests/` compiles under the compiler's prelude, which declares no `majority` (F-411), and P-37 adds nothing to the prelude. So the twin would be refused. Under the one library it compiles: put it in `one_library_tests/`, which is among the worker's files, and only if it checks something that `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` (a compile test of the same four names) does not.

**Reply to the worker.**

"Don't go ahead with (1), (2) or (3). For (4), use the other folder.

(1) Leave the one library's boolean operators as they are. `Library/` is outside your files, and their form is an open default of the curator's (F-403, F-411). Moving them would not separate the sets anyway. A functional method overloads with top-level functions, and P-181 makes every visible declaration of `≡` one overload set. Your probe's `false` for `t ≡ f` is the right answer, true not being equivalent to false, and F-403 records it. `AplCore`'s own `≡` and `≢` calls give the values they gave before, so port them into `AplMg` as they are.

(2) File no row. The merged overload set is P-181's rule, recorded in F-403.

(3) Leave `booleans.tex:293-294` alone. It is outside your files and is already the curator's item E.skeptic.3 in `PLAN.md`, to be corrected in the revision form with the next batch that edits `booleans.tex`.

(4) The prelude declares no `majority` (F-411), so a twin under `compiler_tests/` will not compile. Put it under `one_library_tests/` as a `.test` beside `OneLibraryBooleanOplusNandNorMajority.test`, and only if it covers something that test does not.

In your report, list the port's own tests and any `AplCore` call whose value changes. F-403 says none should."

**To the curator.** Nothing new. The worker's proposal brings no new evidence against either open item, because its premise, that methods would separate the sets, fails under P-181. The two existing items keep their defaults:
- the boolean operators' top-level form (forks E1 and B1): default as landed, top-level;
- `NOR`'s typeset sentence (E.skeptic.3): default, the text stands until the next batch that edits `booleans.tex` corrects it in the revision form.

Sources:
- `$T 'P-181'`, `'P-37'`: one overload set over every visible declaration; no prelude additions.
- `$T 'ledger-find:NOR'`, grep of the ledger for `` `NOR` ``/`⊽`, `$T 'R-1121'`: the row that added the operators.
- `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md` (grep `NOR`, lines 140-160): fork B1, the `NOR` decision and where the sentence is held.
- `explorations/coordinator/PLAN.md:785-805`: E.skeptic.3 and E.reserved.1, and their defaults.
- `explorations/coordinator/CLIMB-BATCH-36.md` (grep `B1`), `climb-batch-36-review.md:149`, `climb-batch-35-review.md:109`, `review-queue.md` (grep): the form's status as an open default.
- `Specification/basic-lib/booleans.tex` (grep `NOR`): the property at `:76` and the sentence at `:293`.
- `ProjectFortress/one_library_tests/` listing, `OneLibraryBooleanOplusNandNorMajority.test`: where the twin belongs and what exists.
- `.claude/skills/fortress-repo/SKILL.md`, "Fortress as a language": functional methods overload with top-level functions.

---

## I6. A program's own fixed-point number type

**Line by line.**

- **(a) `value object Fix16(raw: ZZ32) extends ZZ32`.** Walk refuses it at load, 'Attempt to extend object type ZZ32' (F-379; `tests/NumberTypeExtendRefusedWalk.fss`). The compiled checker refuses it as well: F-388, `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`, 'Invalid type in extends clause: ZZ32' per revival-changes "Numbers". A defect of my draft, against the rule (P-178, P-43): the number types are objects, and the tower is flat, so no type passes wherever a `ZZ32` is expected. Write a program's own number type below `Number`, which P-160 opened for this: `value object Fix16(raw: ZZ32) extends { Number, Scaled }`, with its own operators declared in the object (an object excludes every trait it does not extend, so the library's array-and-number `+` does not trip the Meet Rule; revival-changes "Dispatch and overloading"). Give it a `coerce(x: ZZ32)` if a `ZZ32` should pass where a `Fix16` is expected, and read the `ZZ32` back as `f.raw`. Revival-changes says such a type runs on both paths.
- **(b) `kind(x: ZZ32)` with a `Scaled =>` arm; `kind(3) = "plain"`.** Walk runs it and prints "plain". Compiled: `ZZ32` is an object and excludes `Scaled`, so the checker refuses the arm as unreachable, 'The typecase clause, Scaled, is unreachable.' (F-388; R-1081, `CONTESTED`: the specification names no such static error, so the rules do not decide; `XXXTypecaseArmExcludedRefused.test` asserts today's refusal). Known gap or open question, not new. Write the parameter at a type the trait does not exclude, `kind(x: Number)`. The numeral 3 takes its default `ZZ32` and gives "plain", and a `Fix16` gives "scaled". Both programs then compile and agree.
- **(c) `typecase v of Int => …; Float => …`** is refused on both paths, 'Int is undefined.' (F-379, F-382; R-959 fixed; `tests/TypecaseUndefinedArmWalk.fss`, `compiler_tests/XXXTypecaseUndefinedArmCompiled.test`). The team's `Int` and `Float` do not exist. It was a defect of copying a team test. Write `ZZ32 => "int"; RR64 => "float"; else => "other"`.
- **(d) `zeroOf: Object = ZZ32`.** Walk answers the type's zero, 0, but "which value the name denotes is not settled" (R-1082). Compiled: the code generator stops, 'Can't compile the number type ZZ32 as a value yet' (R-1082, NEGATIVE-VERIFIED, `compiler_tests/XXXNumberTypeAsValueCompiled.test`; F-388). Known gap, not new. Don't rely on the type's name as a value: write `zeroOf: ZZ32 = 0`, or for `Fix16`, `Fix16(0)`.

**Report lines.**

- `Fix16` is declared `value object Fix16(raw: ZZ32) extends { Number, Scaled }`, P-160's way, not `extends ZZ32`. Walk refuses that at load and the checker refuses it at compile time (F-379, F-388; P-178). A `Fix16` therefore does not pass where a `ZZ32` is expected (P-43, flat tower). A `ZZ32` enters by `Fix16`'s `coerce(x: ZZ32)` and leaves by `f.raw`.
- `kind` takes `x: Number`, not `x: ZZ32`. The compiled checker refuses a `typecase` arm at a program's trait over a number object as unreachable (R-1081, `CONTESTED`; F-388), and walk runs it. `kind(3)` is "plain" on both paths.
- The copied helper's `Int` and `Float` arms are replaced by `ZZ32` and `RR64`: both paths refuse an undefined type name in a `typecase` arm (F-382, F-379).
- The type's zero is written `zeroOf: ZZ32 = 0`. A number type named as a value does not compile (R-1082), and walk's answer, 0, is unsettled.
- Defects: none new. My draft's (a) and (c) broke recorded rules; (b) and (d) meet the known R-1081 and R-1082. For FACTS: none.

Sources:
- `$T 'R-1081'`, `'R-1082'`, `'R-959'`, `'F-382'`: the unreachable-arm refusal, the number type as a value, and undefined `typecase` arms.
- `$T 'P-160'`: a program's own number type below `Number`.
- `ProjectFortress/tests/NumberTypeExtendRefusedWalk.fss/.test`: walk's refusal message.
- `ProjectFortress/compiler_tests/` listing and `XXXTypecaseUndefinedArmCompiled.test`: the compiled tests for (b), (c), (d).
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:96-101` (from the I3 grep): the prelude's `Number` excludes only `String`, so a program's type below it compiles.
- `references/revival-changes.md`, "Numbers" and "Dispatch and overloading": the compiled refusal message, own number types on both paths, and declaring operators in an object.
