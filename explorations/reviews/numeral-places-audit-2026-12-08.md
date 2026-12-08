<!-- This note holds the audit of where a numeral stands: every form of the brief's matrix, with an expected type and without one, run under walk and through the compiled checker against the one library (and run compiled where the code generator builds the form), each cell set against P-173, with the ledger row or a draft row for each departure, why the departures exist in each path's code, and what one mechanism per path would touch and cost. Written on 2026-12-08 by a delegated worker for the coordinator, from `main` at `0c906b96d7` (its code is `bec5d583c4`'s), in a detached worktree seeded from `/home/user/fortress-base38c`; the 63 programs are in `explorations/reviews/numeral-places-audit/`. -->

# Where a numeral stands: every form, both paths, against the rule

## In short

- **Cells:** 215, in 19 forms (the brief's list, and the type ascription, the folded quotient, operators, constructors and reductions, which the specification's contexts add).
- **Departures, walk:** 44 cells.
- **Departures, compiled path:** 57 cells: 45 where the checker's verdict or static type departs, and 12 more where the checker accepts but the code generator stops or the run gives a wrong value.
- **With no ledger row:** 32 (walk 17, compiled path 15). They need 14 draft rows, below. Two more drafts hold what the audit met besides: `fortress typecheck` skips the numeral fold (R-1330), and a list display of a type parameter's value is refused (R-1331).
- **Open questions:** 2. A generic identity's numeral at a declared type that the numeral's default does not coerce into (`q: QQ = idg(0.5)`), and a numeral under a type ascription (`1 typed RR64`). Each is a cell where the specification's words and the rule's intent give two answers.
- **Why so many gaps.** Neither path has one rule for a numeral. Each converts it at a list of places that it enumerates.
  - Walk converts at the place that the value reaches: a typed binding, an assignment, a parameter or a return. It cannot see a branch that did not run, a varargs element beside the one it converts, or the declared type of a call's result. Three steps also strip the numeral before its place sees it.
  - The checker types every numeral by its own numeral type, whatever expected type reaches it. Afterwards it converts by matching the result against a fixed list of shapes: block, `do`, `atomic`, `if`, `case`, `try`, a local declaration, a tuple. Each shape came with its own commit, one form at a time (see "Why the departures exist").
  - Each construct that neither list names is a new gap.
- **One mechanism per path would close them together.**
  - In the checker: give each result position its expected type, convert a numeral where the expected type reaches it, and keep one meeting rule for the places that no expected type reaches. About one checker rung, two at most. It replaces about 200 lines of shape matching in `Functionals.scala` and the array literal's own copy in `Misc.scala`, and it costs the count stage and the checker's timing. With it go R-1151, R-1295, R-978, R-963 and drafts R-1324, R-1325, R-1326 and R-1327: 39 of the compiled path's 45 checker departures.
  - In walk: one walk rung passes a declared type down the evaluator and applies the same meeting rule to the values that are present. It builds an array literal at every place that types one, fixes a generic call's static arguments by a declared type, keeps the numeral in a varargs array, and groups the numerals at one type parameter. With it go R-49, R-1025, R-510, R-511, R-1249, R-977, R-1319, R-1320, R-1321, R-1322 and R-1323: 30 of walk's 44. The 9 cells whose answer depends on a branch that did not run (R-1296, R-1317) need static information: they close when walk takes the checker's conversions (P-12, P-59, Q-walk), or by a pre-pass over the tree.
  - The rest are small fixes, about one more rung: the tuple assignment's desugaring (R-1318), the fold's quotient (R-1316), the fold in `typecheck` (R-1330), and the varargs `CastError` once traced (R-1329). `QQ`'s lost sign (R-1328) goes with the checker's mechanism, which converts a negated numeral where it stands. The code generator's walls (R-340, R-322) stay with the code generator.

## How the cells were run

- Tree: `/home/user/fortress-numerals`, detached at `main` `0c906b96d7`, seeded from `/home/user/fortress-base38c` (`bec5d583c4`, the same code). The one library's fourteen jars were filled in its `caches-one` with `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`, which printed `OK (14 tests)`.
- Each program has two forms, made by `gen.sh` from `src/`. In `walk/X.fss` the probe lines are dropped. In `chk/XC.fss` they are kept: a line `p: String = y` after each binding that has no declared type. The checker then refuses each such line, and its message names the binding's static type.
- The commands, one JVM at a time under `nice -n 19` (`one.sh`):
  - walk: `bin/fortress walk walk/X.fss`;
  - the checker: `FORTRESS_LIBRARY=one bin/fortress compile chk/XC.fss`;
  - a compiled run: `FORTRESS_LIBRARY=one bin/fortress compile walk/X.fss`, then `bin/fortress run X`.
- Each program prints `cell: TYPE value`, with the type found by a `typecase` over the number types, as `if.3 y = if 4 else 5.5: ZZ32 4`.
- **The checker was run through `compile`, not `typecheck`, since `typecheck` skips the numeral fold.** `PhaseOrder.typecheckPhaseOrder` has no `INTEGERLITERALFOLDING` (`ProjectFortress/src/com/sun/fortress/compiler/phases/PhaseOrder.java:108-114`; `compilerPhaseOrder` has it, `:138-148`). So `typecheck` refuses `q: QQ = -0.5`, which `compile` accepts:

      $ FORTRESS_LIBRARY=one bin/fortress typecheck chk/NpNegC.fss
      chk/NpNegC.fss:20:13-14:
          Right-hand side has type RR64, but declared type is QQ.
      $ FORTRESS_LIBRARY=one bin/fortress compile chk/NpNegC.fss    (no error at :20; the probe line's error only)

  Every cell below gives the checker's result after the fold. I first ran `typecheck`, and its results differ only at negated numerals. R-1330 holds that.
- The code generator has no case for an array literal (R-1245), so the array cells have no compiled run. The checker's verdict stands alone there.

## Readings of the rule

These are the readings that the cells apply. Each is a decision. Where the rule's words or a decision of the curator settle it, the item says which.

1. **A place's type flows into every result position whose type it fixes.** The positions are the branches of `if`, `case` and `typecase`, a `try`'s block and catch clauses, a `label`'s body and exit values, a block's last expression, a tuple's elements at a tuple type, and an array literal's elements at its element type. This is the brief's intent, and the curator's word of 2026-12-08 for the array. `inference.tex`'s list of contexts gives the same positions for calls.
2. **Numerals meet where they fix one type and nothing else fixes it.** That is so for the results of a join bound without a type, and for the elements of an aggregate bound without one. They also meet at the arguments of one type parameter, varargs elements and a list display's elements among them. There the narrowest type takes every numeral and every typed value. This is `inference.tex`, "The Static Arguments of a Call", the item on a type parameter that is the whole type of parameters, and "A Numeral Whose Conversions Tie". Beside a typed value, as `if c then 1 else k` for `k: ZZ64`, the value fixes the type, and the numeral converts into `ZZ64` (P-173, "where no other argument and no expected type fixes it").
3. **A folded constant converts where it stands, as a numeral does.** `literals.tex`, "Literals", says so in its revision box: "the constant is rounded at most once where a floating-point type is declared, since at a number type of \library\ it is converted from its exact value". So `a: RR64 = 7/2` is 3.5.
4. **A negated numeral at a library type is that value**, the type's prefix `-` on the numeral's conversion (`literals.tex`, "Literals": "with the type's prefix `-` where the numeral is negated").
5. **A comprehension's element type where no declared type directs it is not a numeral question.** The checker types `<| 1 | j <- 0#2 |>` and `<| 2 j | j <- 0#2 |>` alike as `List[\Any\]`, and `inference.tex` leaves that element type undescribed ("This chapter does not yet describe"). So `lst.8`, and the checker's half of `lst.9`, are not counted.
6. **A cell departs where its path does not give the rule's answer, whatever the cause.** So the checker's refusal of an untyped field (R-837) counts. So do the code generator's crashes on a `label` or a `typecase` with numeral results (R-340) and on a `try` argument (R-322).

## The matrix

Each cell gives the program (in `walk/`, and in `chk/` with a `C` suffix), the rule's answer, walk's, and the compiled path's. "Accepts" is the checker's verdict. "Run" is the compiled run. A departure is in **bold**, with its row: `R-N` for a ledger row, among them the rows filed from the drafts below. An untyped binding's static type is what the probe line printed.

### 1. A lone numeral at a binding (NpBind, NpNeg, NpNegZZ, NpFold)

- bind.1 `a: RR64 = 1`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; run `RR64` 1.0.
- bind.2 `a: QQ = 0.5`. Rule `QQ` 1/2. Walk `QQ` 1/2. Compiled: accepts; run `QQ` 1/2.
- bind.3 `a: NN32 = 5`. Rule `NN32` 5. Both give it.
- bind.4 `a: ZZ64 = 1`. Rule `ZZ64` 1. Both give it.
- bind.5 `a = 1`. Rule `ZZ32` 1. Walk `ZZ32` 1. Compiled: typed `ZZ32`; run `ZZ32` 1.
- bind.6 `a = 3000000000`. Rule `ZZ64`. Walk `ZZ64`. Compiled: `ZZ64`; run `ZZ64`.
- bind.7 `a = 0.5`. Rule `RR64` 0.5. Both give it.
- bind.8 `var a: RR64 = 1`. Rule `RR64` 1.0. Both give it.
- bind.9 top-level `t1: RR64 = 1`. Rule `RR64` 1.0. Both give it.
- bind.10 top-level `t2: QQ = 0.5`. Rule `QQ` 1/2. Both give it.
- bind.11 top-level `t3 = 1`. Rule `ZZ32`. Both give it.
- bind.12 top-level `t4: NN32 = 5`. Rule `NN32` 5. Both give it.
- bind.13 top-level `var tv: RR64 = 2`. Rule `RR64` 2.0. Both give it.
- bind.15 `a = 7/2`. Rule `QQ` 7/2 (P-173). Walk `QQ` 7/2. Compiled: `QQ`; run `QQ` 7/2.
- bind.16 `a: RR64 = -3`. Rule `RR64` -3.0. Both give it.
- bind.17 `a: QQ = -0.5`. Rule `QQ` -1/2. Walk `QQ` -1/2. Compiled: accepts; **run `QQ` 1/2, the sign lost, R-1328**.
- negb.2 `q: QQ = -3`. Rule `QQ` -3. Walk `QQ` -3. Compiled: accepts; **run `QQ` 3, R-1328**.
- negb.3 `f: RR32 = -0.5`. Rule `RR32` -0.5. Walk `RR32` -0.5. Compiled: accepts (`typecheck` refuses, R-1330); run `RR32` -0.5.
- negb.4 `z: ZZ64 = -3`. Rule `ZZ64` -3. Both give it.
- negb.5 `r: RR64 = -0.5`. Rule `RR64` -0.5. Both give it.
- negb.7 `y = -0.5`. Rule `RR64` -0.5. Both give it; the checker types `RR64`.
- negb.8 `z: ZZ = -3`. Rule `ZZ` -3. Both give it.
- negb.9 `z: ZZ = 3`. Rule `ZZ` 3. Both give it.
- fold.1 `a: RR64 = 7/2`. Rule `RR64` 3.5 (reading 3). **Walk refuses**, 'RHS expression type Ratio is not assignable to LHS type RR64', **R-1316**. **Compiled: refused**, 'Right-hand side has type QQ, but declared type is RR64.', **R-1316**.

`negb.1` and `negb.6` in NpNeg repeat bind.17 and bind.2, and are not counted.

### 2. An assignment to a mutable variable or field (NpAssign)

- asg.1 `var x: RR64`; `x := 1`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; run `RR64` 1.0.
- asg.2 `var q: QQ`; `q := 0.5`. Rule `QQ` 1/2. Both give it.
- asg.3 `var u: NN32`; `u := 7`. Rule `NN32` 7. Both give it.
- asg.4 top-level `var tx: RR64`; `tx := 2`. Rule `RR64` 2.0. Both give it.
- asg.5 field `var f: RR64`; `Holder.f := 3`. Rule `RR64` 3.0. Both give it.
- asg.6 field `var g: QQ`; `Holder.g := 0.25`. Rule `QQ` 1/4. Both give it.
- asg.7 `var z: ZZ64`; `z := 3000000000`. Rule `ZZ64`. Both give it.
- asg.8 `var w: RR64`; `w := if c then 1 else 2 end`. Rule `RR64` 1.0. Both give it.

The tuple assignment is in form 12.

### 3. A field initializer and a constructor's argument (NpField, NpFieldUntyped, NpBoxExpected)

- fld.1 `object Fo f: RR64 = 1 end`. Rule `RR64` 1.0. Both give it.
- fld.3 `h: QQ = 0.5`. Rule `QQ` 1/2. Both give it.
- fld.4 `k: NN32 = 4`. Rule `NN32` 4. Both give it.
- fld.2 `object Fu g = 1 end`. Rule `ZZ32` 1. Walk `ZZ32` 1. **Compiled: refused**, 'Must provide type for initializer List(m)', **R-837** (a field without a type is refused whatever its value).
- fld.5 `m = 0.5` in the same object. Rule `RR64` 0.5. Walk `RR64` 0.5. **Compiled: refused, R-837.**
- fld.6 `P(1).x` for `object P(x: RR64)`. Rule `RR64` 1.0. Both give it.
- fld.7 `Box(1).x` for `object Box[\T\](x: T)`. Rule `ZZ32` 1. Both give it; the checker types `ZZ32`.
- fld.9 `Box(0.5).x`. Rule `RR64` 0.5. Both give it.
- fld.8 `bb: Box[\RR64\] = Box(1)`. Rule `RR64` 1.0: the expected type fixes `T`, which the result type mentions inside `Box`. **Walk refuses**, 'RHS expression type Box[\ZZ32\] is not assignable to LHS type Box[\RR64\]', **R-510**. Compiled: accepts; run `RR64` 1.0.

### 4. A declared return type (NpReturn, NpReturnQQ)

- ret.1 `r1(): RR64 = 1`. Rule `RR64` 1.0. Both give it.
- ret.2 `r2(): QQ = 0.5`. Rule `QQ` 1/2. Both give it.
- ret.3 `r3() = 1`. Rule `ZZ32` 1. Both give it; the checker types `ZZ32`.
- ret.4 `r4() = 0.5`. Rule `RR64` 0.5. Both give it.
- ret.5 `r5(): NN32 = 6`. Rule `NN32` 6. Both give it.
- ret.6 `r6(): ZZ64 = 3000000000`. Rule `ZZ64`. Both give it.
- ret.7 method `m(): RR64 = 2`. Rule `RR64` 2.0. Both give it.
- ret.8 method `n() = 2`. Rule `ZZ32` 2. Both give it.
- ret.9 local `loc(): RR64 = 3`. Rule `RR64` 3.0. Both give it.
- ret.10 `q: QQ = r4()`, with `r4() = 0.5`. Rule: refused, since the result is an `RR64` and `QQ` takes no `RR64` (P-173, "the default stays the value's type"). Walk refuses. Compiled: refused.

### 5. A block's last expression (NpBlock)

- blk.1 `y: RR64 = do z = 3; 1 end`. Rule `RR64` 1.0. Both give it.
- blk.2 `y = do z = 3; 1 end`. Rule `ZZ32`. Both give it.
- blk.3 `y: QQ = do 0.5 end`. Rule `QQ` 1/2. Both give it.
- blk.4 `y = do 0.5 end`. Rule `RR64`. Both give it.
- blk.5 `y: NN32 = do z = 3; 4 end`. Rule `NN32` 4. Both give it.
- blk.6 `f(): RR64 = do z = 3; 6 end`. Rule `RR64` 6.0. Both give it.
- par.1 `y: RR64 = (1)`. Rule `RR64` 1.0. Both give it.

### 6. An `atomic` expression (NpBlock)

- atm.1 `y: RR64 = atomic 1`. Rule `RR64` 1.0. Both give it.
- atm.2 `y = atomic 1`. Rule `ZZ32`. Both give it.
- atm.3 `y: QQ = atomic 0.5`. Rule `QQ` 1/2. Both give it.
- atm.4 `y: RR64 = atomic do 1 end`. Rule `RR64` 1.0. Both give it.
- atm.5 `y = atomic 0.5`. Rule `RR64`. Both give it.

### 7. A `label` with `exit ... with` (NpLabel, NpLabelUntyped, NpLabelReturn)

- lbl.1 `y: RR64 = label l (exit l with 1 taken; body ends 2) end l`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; **the code generator stops, 'Error trying to close method scope.', R-340**.
- lbl.2 the same, body taken. Rule `RR64` 2.0. Walk `RR64` 2.0. Compiled: accepts; **stops, R-340**.
- lbl.3 `y = label l (exit with 4 taken; body 5.5) end l`. Rule `RR64` 4.0. **Walk `ZZ32` 4, R-1317.** **Compiled: typed `OR(RadixPointNumeral[\2,1,10,55\],NaturalNumeral[\1,10,4\])`; run `ZZ32` 4, R-1324.**
- lbl.4 `y = label l (exit with 1; body 2) end l`, body taken. Rule `ZZ32` 2. Walk `ZZ32` 2. **Compiled: typed `OR(NaturalNumeral[\1,10,1\],NaturalNumeral[\1,10,2\])`, a numeral type for a variable, R-1324.**
- lbl.5 `fl(true)` for `fl(c): RR64 = label l ... 1 ... 2 end l`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; **stops, R-340** (alone in NpLabelReturn).
- lbl.6 `y: QQ = label l (exit with 0.5; 1.5) end l`. Rule `QQ` 1/2. Walk `QQ` 1/2. Compiled: accepts; **stops, R-340**.

lbl.1, lbl.2, lbl.4 and lbl.6 share one `run` body in NpLabel. The code generator stops on that body, so it shows R-340 for at least one of them. lbl.5, alone, shows it for itself.

### 8. The branches of an `if` (NpIf)

`c` is `pick(true)`, a Boolean that the fold cannot see.

- if.1 `y: RR64 = if c then 1 else 2 end`. Rule `RR64` 1.0. Both give it.
- if.2 `y: QQ = if c then 0.5 else 1 end`. Rule `QQ` 1/2. Both give it.
- if.3 `y = if c then 4 else 5.5 end`. Rule `RR64` 4.0. **Walk `ZZ32` 4, R-1296.** Compiled: `RR64`; run `RR64` 4.0.
- if.4 `y = if c then 1 else 3000000000 end`. Rule `ZZ64` 1. **Walk `ZZ32` 1, R-1296.** Compiled: `ZZ64`; run `ZZ64` 1.
- if.5 `fi(true)`, `fi(c): RR64 = if c then 1 else 2 end`. Rule `RR64` 1.0. Both give it.
- if.6 `takeR(if c then 1 else 2 end)`, `takeR(x: RR64)`. Rule `RR64` 1.0. Both give it.
- if.7 `idg(if c then 4 else 5.5 end)`, `idg[\T\](x: T): T`. Rule `RR64` 4.0: the `if`'s numerals fix `T`. **Walk `ZZ32` 4, R-1317.** **Compiled: typed `OR(RadixPointNumeral[\2,1,10,55\],NaturalNumeral[\1,10,4\])`; run `ZZ32` 4, R-1325.**
- if.8 `y: NN32 = if c then 1 else 2 end`. Rule `NN32` 1. Both give it.
- if.9 `y: RR64 = if c0 then 1 elif c then 2 else 3 end`. Rule `RR64` 2.0. Both give it.
- if.10 `y = if c then 1 else 2 end`. Rule `ZZ32` 1. Both give it.
- if.11 `y = if c then 1 else k end`, `k: ZZ64`. Rule `ZZ64` 1: `k` fixes the type. **Walk `ZZ32` 1, R-1317.** Compiled: `ZZ64`; run `ZZ64` 1.

### 9. The clauses of a `case` (NpCase)

`k: ZZ32 = 1` is the selector.

- case.1 `y: RR64 = case k of 1 => 10; 2 => 20 else => 30 end`. Rule `RR64` 10.0. Both give it.
- case.2 `y = case k of 1 => 4; 2 => 5.5 else => 6 end`. Rule `RR64` 4.0 (`inference.tex` names the `case`). **Walk `ZZ32` 4, R-1317.** Compiled: `RR64`; run `RR64` 4.0.
- case.3 `fc(k): RR64 = case k of 1 => 10 else => 30 end`. Rule `RR64` 10.0. Both give it.
- case.4 `takeR(case k of 1 => 10 else => 30 end)`. Rule `RR64` 10.0. Both give it.
- case.5 `y: QQ = case k of 1 => 0.5 else => 1 end`. Rule `QQ` 1/2. Both give it.
- case.6 `case r of 1 => "one" ...` for `r: RR64 = 1.0`. Rule `"one"`: the comparand converts at `RR64`'s `=`. Both give it.
- case.7 `case u of 3000000000 => "big" ...` for `u: NN32 = 3000000000`. Rule `"big"`: the numeral reaches `NN32`'s `=` (P-46). Both give it.
- case.8 `y = case k of 1 => 1 else => 2 end`. Rule `ZZ32` 1. Both give it.

### 10. The clauses of a `typecase` (NpTypecase, NpTypecaseReturn, NpTypecaseSelector)

`s: Any = "x"` is the selector.

- tc.1 `y: RR64 = typecase s of String => 1 else => 2 end`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; **the code generator stops, R-340**.
- tc.2 `y = typecase s of String => 4 else => 5.5 end`. Rule `RR64` 4.0. **Walk `ZZ32` 4, R-1317.** **Compiled: typed `OR(RadixPointNumeral[\2,1,10,55\],NaturalNumeral[\1,10,4\])`, R-1324**; no run (R-340 stops the body).
- tc.3 `ft(s): RR64 = typecase s of String => 1 else => 2 end`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; **stops, R-340** (alone in NpTypecaseReturn).
- tc.4 `takeR(typecase s of String => 1 else => 2 end)`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; **stops, R-340**.
- tc.5 `y: QQ = typecase s of String => 0.5 else => 1 end`. Rule `QQ` 1/2. Walk `QQ` 1/2. Compiled: accepts; **stops, R-340**.
- tc.6 `typecase 7 of ZZ32 => "ZZ32" else => "other" end`. Rule `"ZZ32"`: the selector takes its default. Walk `"ZZ32"`. **Compiled: refused, 'The typecase clause, ZZ32, is unreachable.', R-963.**
- tc.7 `y = typecase s of String => 1 else => 2 end`. Rule `ZZ32` 1. Walk `ZZ32` 1. **Compiled: typed `OR(NaturalNumeral[\1,10,1\],NaturalNumeral[\1,10,2\])`, R-1324.**

NpTypecase's `run` body, which holds tc.1, tc.2, tc.4, tc.5 and tc.7, stops the code generator at R-340, as tc.3 does alone.

### 11. A `try`'s block and catch clauses (NpTry, NpTryArgument)

`maybe(b)` throws `Boom` when `b` is true.

- try.1 `y: RR64 = try maybe(false); 1 catch e Boom => 2 end`. Rule `RR64` 1.0. Both give it.
- try.2 `y = try maybe(false); 4 catch e Boom => 5.5 end`. Rule `RR64` 4.0. **Walk `ZZ32` 4, R-1296.** Compiled: `RR64`; run `RR64` 4.0.
- try.3 the same with `maybe(true)`. Rule `RR64` 5.5. Both give it.
- try.4 `ftr(true): RR64 = try ... 1 catch ... 2 end`. Rule `RR64` 2.0. Both give it.
- try.5 `takeR(try maybe(false); 1 catch e Boom => 2 end)`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts; **run `VerifyError` 'Inconsistent stackmap frames', R-322** (the call is `show`'s second argument).
- try.6 `y: QQ = try ... 0.5 catch ... 1 end`. Rule `QQ` 1/2. Both give it.
- try.7 `y: RR64 = try maybe(true); 1 catch ... 2 finally () end`. Rule `RR64` 2.0. Both give it.
- try.8 `y = try ... 1 catch ... 2 end`. Rule `ZZ32` 1. Both give it.

### 12. A tuple, also with an array inside (NpTuple, NpTupleOv, NpTupleAssign, NpTupleAssignR; arr.14 in form 17)

- tup.1 `t: (RR64, ZZ32) = (1, 2)`. Rule (`RR64` 1.0, `ZZ32` 2). Both give it.
- tup.2 `t: (QQ, NN32) = (0.5, 3)`. Rule (`QQ` 1/2, `NN32` 3). Both give it.
- tup.3 `t = (1, 2.5)`. Rule (`ZZ32` 1, `RR64` 2.5): each element stands alone. Both give it; the checker types `(ZZ32, RR64)`.
- tup.4 `ftup((1, 2))`, `ftup(p: (RR64, ZZ32))`. Rule `RR64` 1.0. Both give it.
- tup.5 `ov((1, 2))`, `ov(p: (RR64, ZZ32))` beside `ov(s: String)`. Rule `RR64` 1.0. **Walk refuses, 'Failed to find any matching overload', R-395.** Compiled: accepts; run `RR64` 1.0.
- tup.6 `tupS((1, 2.5))`, `tupS[\T\](p: (T, T)): T`. Rule `RR64` 1.0. **Walk `ZZ32` 1, R-1249.** Compiled: `RR64`; run `RR64` 1.0.
- tup.7 `fr(): (RR64, QQ) = (1, 0.5)`. Rule (`RR64` 1.0, `QQ` 1/2). Both give it.
- tup.8 `(c, d) := (1, 0.5)`, `var c: RR64`, `var d: QQ`. Rule (`RR64` 1.0, `QQ` 1/2). **Walk refuses, 'Type mismatch assigning 0.5:RR64 (type RR64) to d (type QQ)', R-1318.** **Compiled: refused, 'Could not assign an expression of type RR64 to variable d of type QQ.', R-1318.**
- tup.9 `(e: RR64, f: QQ) = (1, 0.5)`. Rule (`RR64` 1.0, `QQ` 1/2). Both give it.
- tup.10 `t: (RR64, ZZ32) = if c then (1, 2) else (3, 4) end`. Rule `RR64` 1.0 first. Both give it.
- tup.11 `(c, d) := (1, 2)`, `var d: NN32`. Rule `NN32` 2 for `d`. **Walk refuses, 'Type mismatch assigning 2: ZZ32 (type ZZ32) to d (type NN32)', R-1318.** **Compiled: refused, R-1318.**

### 13. An argument of a plain function, a method, an operator (NpArgs)

- arg.1 `takeR(1)`, `x: RR64`. Rule `RR64` 1.0. Both give it.
- arg.2 `takeQ(0.5)`, `x: QQ`. Rule `QQ` 1/2. Both give it.
- arg.3 `takeN(5)`, `x: NN32`. Rule `NN32` 5. Both give it.
- arg.4 `takeAny(1)`, `x: Any`. Rule `ZZ32` 1. Both give it.
- arg.5 `takeAny(0.5)`. Rule `RR64` 0.5. Both give it.
- arg.6 `takeNum(1)`, `x: Number`. Rule `ZZ32` 1. Both give it.
- arg.7 `ov2(1)`, `ov2(x: RR64)` beside `ov2(x: String)`. Rule `RR64` 1.0. Both give it.
- arg.8 `kk(5)`, `kk(x: Any)` beside `kk(x: NN32)`. Rule the `NN32` declaration (P-46). Both give it.
- arg.9 `Mo.m(1)`, `m(x: RR64)`. Rule `RR64` 1.0. Both give it.
- arg.10 `r + 1`, `r: RR64`. Rule `RR64` 3.0. Both give it.
- arg.11 `u + 1`, `u: NN32`. Rule `NN32` 3. Both give it.
- arg.12 `q + 1`, `q: QQ`. Rule `QQ` 3/2. Both give it.
- arg.13 `q + 0.5`. Rule `QQ` 1. Both give it.
- arg.14 `z + 1`, `z: ZZ64`. Rule `ZZ64` 3. Both give it.
- arg.15 `1 + r`. Rule `RR64` 3.0. Both give it.
- arg.16 `takeR(-1)`. Rule `RR64` -1.0. Both give it.

### 14. An argument of a generic function, with and without an expected type (NpGeneric, NpGenericList, NpGenericQQ, NpGenericNN)

`idg[\T\](x: T): T`, `pickb[\T\](a: T, b: T): T = b`, `wrapB[\T\](x: T): Box[\T\]`, `gg[\T\](x: T)` beside `gg(x: NN32)`.

- gen.1 `idg(1)`. Rule `ZZ32` 1. Both give it; the checker types `ZZ32`.
- gen.2 `idg(0.5)`. Rule `RR64` 0.5. Both give it.
- gen.3 `idg(3000000000)`. Rule `ZZ64`. Both give it.
- gen.4 `pickb(1, 2.5)`. Rule `RR64` 2.5. Both give it.
- gen.5 `pickb(3000000000, 1)`. Rule `ZZ64` 1. Both give it.
- gen.6 `pickb(z, 1)`, `z: ZZ64`. Rule `ZZ64` 1. Walk `ZZ64` 1. **Compiled: typed `OR(ZZ64,NaturalNumeral[\1,10,1\])`; run `ZZ32` 1, R-978.**
- gen.7 `pickb(r, 1)`, `r: RR64`. Rule `RR64` 1.0. Both give it.
- gen.8 `pickb(q, 1)`, `q: QQ`. Rule `QQ` 1. Both give it.
- gen.9 `pickb(q, 0.5)`. Rule `QQ` 1/2. **Walk `RR64` 0.5, R-977.** Compiled: `QQ`; run `QQ` 1/2.
- gen.10 `pickb(u, 1)`, `u: NN32`. Rule `NN32` 1. **Walk `ZZ64` 1, R-1319.** **Compiled: typed `OR(NN32,NaturalNumeral[\1,10,1\])`; run `ZZ32` 1, R-978.**
- gen.11 `b: ZZ64 = idg(3)`. Rule `ZZ64` 3 (`inference.tex`'s own example). Both give it.
- gen.12 `w: Box[\ZZ64\] = wrapB(3)`. Rule `ZZ64` 3: the expected type fixes `T`. **Walk refuses, 'RHS expression type Box[\ZZ32\] is not assignable to LHS type Box[\ZZ64\]', R-510.** Compiled: accepts; run `ZZ64` 3.
- gen.13 `r: RR64 = idg(3)`. Rule `RR64` 3.0. Both give it.
- gen.14 `gg(5)`. Rule the `NN32` declaration (P-46; R-1017). **Walk runs the generic one, R-1017.** **Compiled: runs the generic one, R-1017.**
- gen.15 `wrapB(0.5).x`. Rule `RR64` 0.5. Both give it.
- gen.16 `q: QQ = idg(0.5)`. **Open question 1.** Walk refuses, 'RHS expression type RR64 is not assignable to LHS type QQ'. Compiled: accepts; run `QQ` 1/2.
- gen.17 `u: NN32 = idg(5)`. **Open question 1.** Walk refuses, 'RHS expression type ZZ32 is not assignable to LHS type NN32'. Compiled: accepts; run `NN32` 5.

### 15. A varargs argument (NpVarargs, NpVarargsQQ, NpVarargsNN, NpVarargsWide, NpVarargsBeside)

- va.1 `vr(1, 2)`, `vr(xs: RR64...)`. Rule `RR64` 1.0 and 2.0. Both give it.
- va.2 `vq(0.5, 1)`, `vq(xs: QQ...)`. Rule `QQ` 1/2 and 1. **Walk refuses, 'Unification error: Closure/Constructor for init param 2 (v:QQ) got arg 0.5:RR64 of type RR64', R-1320.** Compiled: accepts; run `QQ` 1/2, `QQ` 1.
- va.7 `vn(5, 6)`, `vn(xs: NN32...)`. Rule `NN32` 5. **Walk refuses, '... (v:NN32) got arg 5: ZZ32 of type ZZ32', R-1320.** Compiled: accepts; run `NN32` 5.
- va.3 `vg("c", 1, 2.5)`, `vg[\T\](c: String, xs: T...)`. Rule `RR64` 1.0 and 2.5. **Walk `ZZ32` 1 and `RR64` 2.5, R-511.** Compiled: `vgr(1, 2.5)` typed `RR64`; run `RR64` 1.0 and 2.5.
- va.4 `vg("c", 1, 2)`. Rule `ZZ32` 1 and 2. Both give it.
- va.5 `vg("c", 1, 3000000000)`. Rule `ZZ64` 1 and 3000000000. **Walk `ZZ32` 1 and `ZZ64`, R-511.** Compiled: `vgr(1, 3000000000)` typed `ZZ64`; **run raises `CastError`, R-1329**.
- va.6 `vg("c", z, 1)`, `z: ZZ64`. Rule `ZZ64` 7 and 1. **Walk `ZZ64` 7 and `ZZ32` 1, R-511.** **Compiled: `vgr(z, 1)` typed `OR(ZZ64,NaturalNumeral[\1,10,1\])`; run raises `CastError`, R-978.**

### 16. A list display, a comprehension and a reduction (NpList, NpListR, NpListQ, NpListN, NpListComp, NpListUntypedComp, NpReduce, NpReduceMixed)

A list display is a call of the library's generic varargs operator `opr <|[\E\] xs: E... |>` (`Library/List.fsi:114`).

- lst.1 `l: List[\RR64\] = <|1, 2|>`. Rule `RR64` 1.0: the expected type fixes `E`. **Walk refuses, 'RHS expression type ArrayList[\ZZ32\] is not assignable to LHS type List[\RR64\]', R-1321.** Compiled: accepts; run `RR64` 1.0.
- lst.2 `l: List[\QQ\] = <|0.5, 1|>`. Rule `QQ` 1/2 and 1. **Walk refuses, 'ArrayList[\Number\] ... List[\QQ\]', R-1321.** Compiled: accepts; run `QQ` 1/2, `QQ` 1.
- lst.11 `l: List[\NN32\] = <|1, 2|>`. Rule `NN32` 1. **Walk refuses, R-1321.** Compiled: accepts; run `NN32` 1.
- lst.3 `l = <|1, 2.5|>`. Rule `List[\RR64\]`, its first element `RR64` 1.0 (`inference.tex`: `<|3000000000, 0.5|>` is a `List[\RR64\]`). **Walk `ZZ32` 1, R-511.** Compiled: `List[\RR64\]`; run `RR64` 1.0.
- lst.4 `l = <|1, 3000000000|>`. Rule `ZZ64` 1. **Walk `ZZ32` 1, R-511.** Compiled: `List[\ZZ64\]`; run `ZZ64` 1.
- lst.5 `l = <|1, 2|>`. Rule `ZZ32` 1. Both give it.
- lst.10 `l = <|k, 1|>`, `k: ZZ64`. Rule `ZZ64` 1. **Walk `ZZ32` 1, R-511.** **Compiled: typed `List[\OR(ZZ64,NaturalNumeral[\1,10,1\])\]`; run raises `CastError`, R-978.**
- comp.2 `l: List[\ZZ32\] = <| 1 \| j <- 0#2 \|>`. Rule `ZZ32` 1. Walk `ZZ32` 1. Compiled: accepts (no run; its program holds lst.6).
- lst.6 `l: List[\RR64\] = <| 1 \| j <- 0#2 \|>`. Rule `RR64` 1.0. Walk `RR64` 1.0. **Compiled: refused, 'Right-hand side has type List.List[\Any\], but declared type is List.List[\RR64\].', R-1326.**
- lst.7 `l: List[\QQ\] = <| 0.5 \| j <- 0#2 \|>`. Rule `QQ` 1/2. Walk `QQ` 1/2. **Compiled: refused, R-1326.**
- lst.8 `l = <| 1 \| j <- 0#2 \|>`. Rule: the numeral is a `ZZ32`; the list's element type is the comprehension rule's (reading 5). Walk `ZZ32` 1. Compiled: typed `List[\Any\]`, as for `<| 2 j \| j <- 0#2 \|>`; the run stops on reading an element, `ClassCastException` ("Met in passing"). Not counted.
- lst.9 `l = <| (if j = 0 then 1 else 2.5 end) \| j <- 0#2 \|>`. Rule: each element `RR64`, the first 1.0. **Walk `ZZ32` 1, R-1317.** Compiled: typed `List[\Any\]`, as lst.8, not counted.
- red.1 `s: RR64 = SUM[j <- 0#3] 1`. Rule `RR64` 3.0. Both give it.
- red.2 `s = SUM[j <- 0#3] 1`. Rule `ZZ32` 3. Both give it.
- red.3 `s: QQ = SUM[j <- 0#2] 0.5`. Rule `QQ` 1. Both give it.
- red.4 `s = SUM <|1, 2.5|>`. Rule `RR64` 3.5. **Walk refuses, 'Failed to find any matching overload, args = (ArrayList[\Number\])', R-511** (the display's elements are not promoted). Compiled: typed `RR64`; the run raises `IncompatibleClassChangeError` in the bare `SUM` over a display ("Met in passing"; not a numeral's).
- lst.12 `l: List[\RR64\] = <| 0.5 j \| j <- 0#2 \|>`. Rule `RR64` 0.5 second. Walk `RR64` 0.5. Compiled: accepts; the run stops with `ClassCastException` as lst.8 ("Met in passing"; not a numeral's, its body an `RR64` product).

`comp.1`, `l: List[\ZZ32\] = <| j \| j <- 0#2 \|>`, is a control without a numeral and is not counted.

### 17. A one-dimensional array literal (NpArr1, NpArr1Mixed, NpArrArg, NpArrAssign, NpArrNeg, NpArrReturn, NpArrReturnZ, NpArr1Untyped, NpArrU3 to NpArrU6, NpArrSingle, NpArrUntyped2)

No compiled run: the code generator has no case for an array literal (R-1245). "Compiled" is the checker's verdict.

- arr.1 `a: ZZ32[3] = [1 2 3]`. Rule `ZZ32` 1. Walk `ZZ32` 1. Compiled: accepts.
- arr.2 `a: RR64[3] = [0 1 3]`. Rule `RR64` 1.0 (P-173). Walk `RR64` 1.0. **Compiled: refused, 'Right-hand side has type Array1[\ZZ32,0,3\], but declared type is Array1[\RR64,0,3\].', R-1151.**
- arr.3 `a: QQ[2] = [0.5 1.5]`. Rule `QQ` 1/2. Walk `QQ` 1/2. **Compiled: refused, `Array1[\RR64,0,2\]`, R-1151.**
- arr.4 `a: NN32[3] = [1 2 3]`. Rule `NN32` 1. Walk `NN32` 1. **Compiled: refused, R-1151.**
- arr.5 `a: RR64[3] = [0.5 1 2]`. Rule `RR64` 1.0. Walk `RR64` 1.0. Compiled: accepts (the numerals' own default is `RR64`).
- arr.6 `a: QQ[2] = [1 2]`. Rule `QQ` 1. Walk `QQ` 1. **Compiled: refused, R-1151.**
- arr.7 `a: ZZ64[2] = [1 2]`. Rule `ZZ64` 1. Walk `ZZ64` 1. **Compiled: refused, R-1151.**
- arr.8 `a: RR64[1] = [5]`. Rule `RR64` 5.0. Walk `RR64` 5.0. **Compiled: refused, `Array1[\ZZ32,0,1\]`, R-1151.**
- arr.9 top-level `ta: RR64[3] = [1 2 3]`. Rule `RR64` 1.0. Walk `RR64` 1.0. **Compiled: refused, R-1151.**
- arr.10 `f = fa()`, `fa(): RR64[3] = [1 2 3]`. Rule `RR64` 1.0. **Walk stops, 'Can't infer element type for array construction', R-1322.** **Compiled: refused, 'Function body has type Array1[\ZZ32,0,3\], but declared return type is Array1[\RR64,0,3\].', R-1151.**
- arr.16 `g: ZZ32[3] = fz()`, `fz(): ZZ32[3] = [1 2 3]`. Rule `ZZ32` 1. Walk `ZZ32` 1. Compiled: accepts.
- arr.11 `sumA([1 2 3])`, `sumA(a: RR64[3])`. Rule `RR64` 1.0. **Walk refuses, 'Unification error: ... (a:Array1[\RR64,0,3\]) got arg (1,2,3)', R-49.** **Compiled: refused, 'Array1[\RR64,0,3\]->RR64 is not applicable to an argument of type Array1[\ZZ32,0,3\].', R-1151.**
- arr.12 field `f: RR64[2] = [1 2]`. Rule `RR64` 1.0. Walk `RR64` 1.0. **Compiled: refused, R-1151.**
- arr.13 `a: RR64[2] = if c then [1 2] else [3 4] end`. Rule `RR64` 1.0. Walk `RR64` 1.0. **Compiled: refused, R-1151.**
- arr.14 `t: (RR64[2], ZZ32) = ([1 2], 3)`. Rule `RR64` 1.0. **Walk refuses, 'RHS expression type ((ZZ32,ZZ32),ZZ32) is not assignable to LHS type (Array1[\RR64,0,2\],ZZ32)', R-1323.** **Compiled: refused, '(Array1[\ZZ32,0,2\], NaturalNumeral[\1,10,3\])', R-1151.**
- arr.15 `var t: RR64[2] = [0 0]`; `t := [1 2]`. Rule `RR64` 1.0. **Walk refuses, 'Type mismatch assigning (1,2)', R-1025.** **Compiled: refused at both lines, R-1151.**
- mix.1 `a: ZZ32[3] = [k 2 3]`, `k: ZZ32`. Rule `ZZ32` 2. Walk `ZZ32` 2. **Compiled: refused, `Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],NaturalNumeral[\1,10,3\]),0,3\]`, R-1295.**
- mix.2 `a: RR64[3] = [r 2 3]`, `r: RR64`. Rule `RR64` 2.0. Walk `RR64` 2.0. **Compiled: refused, `OR(RR64,...)`, R-1295.**
- mix.3 `a: RR64[3] = [k 2 3]`, `k: ZZ32`. Rule `RR64` 1.0, 2.0. Walk `RR64` 1.0, 2.0. **Compiled: refused, R-1295.**
- mix.4 `a: NN32[2] = [u 2]`, `u: NN32`. Rule `NN32` 2. Walk `NN32` 2. **Compiled: refused, `OR(NN32,...)`, R-1295.**
- neg.1 `a: ZZ32[3] = [-1 2 3]`. Rule `ZZ32` -1. Walk `ZZ32` -1. Compiled: accepts (`typecheck`, without the fold, refuses it: R-1330).
- neg.2 `a: RR64[3] = [-1 2 3]`. Rule `RR64` -1.0. Walk `RR64` -1.0. **Compiled: refused, `Array1[\ZZ32,0,3\]`, R-1151.**
- neg.3 `a: QQ[2] = [-0.5 1]`. Rule `QQ` -1/2. Walk `QQ` -1/2. **Compiled: refused, `Array1[\RR64,0,2\]`, R-1151.**
- neg.4 `a: NN32[2] = [1 -1]`. Rule: refused, -1 is outside `NN32`. Walk refuses, 'Unification error: ... (v:NN32) got arg -1'. Compiled: refused, 'Array1[\ZZ32,0,2\] ... Array1[\NN32,0,2\]': the right verdict, not by the range.
- unt.1 `a = [1 2 3]`. Rule `Array1[\ZZ32,0,3\]`. **Walk stops, 'Can't infer element type for array construction', R-49.** Compiled: typed `Array1[\ZZ32,0,3\]`.
- unt.2 `a = [1 2.5]`. Rule `RR64` elements. **Walk stops, R-49.** Compiled: `Array1[\RR64,0,2\]`.
- unt.3 `a = [1 3000000000]`. Rule `ZZ64` elements. **Walk stops, R-49.** Compiled: `Array1[\ZZ64,0,2\]`.
- unt.4 `a = [k 2 3]`, `k: ZZ32`. Rule `ZZ32` elements. **Walk stops, R-49.** **Compiled: typed `Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],NaturalNumeral[\1,10,3\]),0,3\]`, R-1327.**
- unt.5 `a = [r 2 3]`, `r: RR64`. Rule `RR64` elements. **Walk stops, R-49.** **Compiled: typed `Array1[\OR(RR64,...),0,3\]`, R-1327.**
- unt.6 `a = [-1 2 3]`. Rule `ZZ32` elements. **Walk stops, R-49.** Compiled: `Array1[\ZZ32,0,3\]`.
- unt.7 `a = [5]`. Rule `Array1[\ZZ32,0,1\]`. **Walk stops, R-49.** Compiled: `Array1[\ZZ32,0,1\]`.

### 18. A two-dimensional array literal (NpArr2, NpArr2Untyped, NpArr2U6)

- mat.1 `m: ZZ32[2,2] = [1 2; 3 4]`. Rule `ZZ32` 3 at `[1,0]`. Walk `ZZ32` 3. Compiled: accepts.
- mat.2 `m: RR64[2,2] = [1 2; 3 4]`. Rule `RR64` 3.0. Walk `RR64` 3.0. **Compiled: refused, `Array2[\ZZ32,0,2,0,2\]`, R-1151.**
- mat.3 `m: QQ[2,2] = [0.5 1; 2 3]`. Rule `QQ` 1/2. Walk `QQ` 1/2. **Compiled: refused, `Array2[\RR64,...\]`, R-1151.**
- mat.4 `m: NN32[2,2] = [1 2; 3 4]`. Rule `NN32` 3. Walk `NN32` 3. **Compiled: refused, R-1151.**
- mat.7 `m: ZZ32[2,2] = [k 2; 3 4]`. Rule `ZZ32` 3. Walk `ZZ32` 3. **Compiled: refused, `Array2[\OR(ZZ32,...),...\]`, R-1295.**
- mat.8 `m: RR64[2,2] = [-1 2; 3 4]`. Rule `RR64` -1.0. Walk `RR64` -1.0. **Compiled: refused, `Array2[\ZZ32,...\]`, R-1151.**
- mat.9 `m: RR64[2,2] = [r 2; 3 4]`. Rule `RR64` 3.0. Walk `RR64` 3.0. **Compiled: refused, `OR(RR64,...)`, R-1295.**
- mat.10 `m: ZZ32[2,2] = [-1 2; 3 4]`. Rule `ZZ32` -1. Walk `ZZ32` -1. Compiled: accepts.
- mat.5 `m = [1 2; 3 4.5]`. Rule `RR64` elements. **Walk stops, R-49.** Compiled: `Array2[\RR64,0,2,0,2\]`.
- mat.6 `m = [1 2; 3 4]`. Rule `ZZ32` elements. **Walk stops, R-49.** Compiled: `Array2[\ZZ32,0,2,0,2\]`.

### 19. A type ascription (NpAscribe, NpAscribeQ)

The specification's expected-type list does not name it, but the type ascription is the one other construct of `type-annotation.tex` that declares a type for an expression.

- asc.1 `y = 1 typed ZZ32`. Rule `ZZ32` 1. Both give it.
- asc.2 `y = 1 typed RR64`. **Open question 2.** Walk refuses, 'The type of expression ZZ32 is not a subtype of RR64.' Compiled: `RR64`; run `RR64` 1.0.
- asc.3 `y = 0.5 typed QQ`. **Open question 2.** Walk refuses, 'The type of expression RR64 is not a subtype of QQ.' Compiled: `QQ`; run `QQ` 1/2.

### The count

215 cells. The open questions take 4 of them (gen.16, gen.17, asc.2, asc.3), and the readings set lst.8 and the checker's half of lst.9 aside.

- Walk departs in 44 cells:
  - R-49: 10 (arr.11, unt.1 to unt.7, mat.5, mat.6);
  - R-511: 7 (va.3, va.5, va.6, lst.3, lst.4, lst.10, red.4);
  - R-1296: 3 (if.3, if.4, try.2);
  - R-510: 2 (fld.8, gen.12);
  - R-395, R-1249, R-977, R-1017, R-1025: 1 each;
  - R-1317: 6 (lbl.3, if.7, if.11, case.2, tc.2, lst.9);
  - R-1321: 3; R-1318: 2; R-1320: 2; R-1316, R-1319, R-1322, R-1323: 1 each.
- The compiled path departs in 57 cells. The checker's verdict or static type departs in 45 of them:
  - R-1151: 19 (arr.2, arr.3, arr.4, arr.6 to arr.15, neg.2, neg.3, mat.2, mat.3, mat.4, mat.8);
  - R-1295: 6 (mix.1 to mix.4, mat.7, mat.9);
  - R-978: 4 (gen.6, gen.10, va.6, lst.10);
  - R-837: 2; R-963: 1; R-1017: 1;
  - R-1324: 4 (lbl.3, lbl.4, tc.2, tc.7); R-1318: 2; R-1326: 2; R-1327: 2; R-1316: 1; R-1325: 1.
- In the other 12 the checker accepts and the run fails:
  - R-340: 8 (lbl.1, lbl.2, lbl.5, lbl.6, tc.1, tc.3, tc.4, tc.5);
  - R-1328: 2 (bind.17, negb.2); R-322: 1 (try.5); R-1329: 1 (va.5).
- With no row: walk 17 (R-1316, R-1317, R-1318, R-1319, R-1320, R-1321, R-1322 and R-1323), compiled path 15 (R-1316, R-1318, R-1324, R-1325, R-1326, R-1327, R-1328 and R-1329).

## Departures by row

- **R-49** (walk, an array literal not built where no declaration types it): unt.1 to unt.7, mat.5, mat.6, arr.11. Its claim covers them. The two-dimensional and the one-element literals are new instances.
- **R-1025** (walk, an array literal assigned): arr.15.
- **R-1151** (checker, a numerals' array literal at a declared element type): 19 cells. The claim names a typed binding at `RR64` and `QQ`. The cells add `NN32`, `ZZ64`, one element, two dimensions, a top-level binding, a field, a return type, an argument, an assignment, an `if` around the literal, a tuple around it, and a negated numeral at `RR64` and `QQ`. They are one gap: the literal is typed without its expected type.
- **R-1295** (checker, a literal beside a typed value): mix.1 to mix.4, mat.7, mat.9. The claim names `ZZ32`; `RR64` and `NN32` beside a value of their own type show the same refusal. **Its negated half does not hold after the fold.** `[-1 2 3]` at `ZZ32[3]` (neg.1) and `[-1 2; 3 4]` at `ZZ32[2,2]` (mat.10) compile. It is refused only by `typecheck`, which its `XXX` test uses (`one_library_tests/XXXNumeralArrayLiteralMixedElement.test`, key `typecheck`): R-1330.
- **R-1296** (walk, an untyped `if` or `try` of two numerals): if.3, try.2. Its words "where the numerals take the narrowest default that holds them all" cover if.4, two integer numerals of different defaults.
- **R-395** (walk, an overloaded function's tuple parameter): tup.5. It is the same gap with numerals in the tuple.
- **R-1249** (walk, a tuple parameter `(T, T)`): tup.6.
- **R-511** (walk, a varargs `T...` not promoted): va.3, va.5, va.6, and the list displays lst.3, lst.4, lst.10, red.4. A display is the library's varargs operator. The claim names a `ZZ32` and a `ZZ64` value. Numerals of two defaults are the same gap.
- **R-977** (walk, a radix-point numeral beside a `QQ`): gen.9.
- **R-510** (walk, no static argument fixed by a declared type): fld.8 (a generic object's constructor), gen.12.
- **R-1017** (both paths, `g(5)` beside `g(x: NN32)`): gen.14, both paths.
- **R-978** (checker, a generic call at the union of a value's type and a numeral's): gen.6 (`ZZ64`), gen.10 (`NN32`), va.6, lst.10. The claim names `NN32` and reads no run. **The compiled runs give the numeral's default:** `pickb(z, 1)` and `pickb(u, 1)` answer the `ZZ32` 1. Through a varargs array and a list display, the run raises `CastError`.
- **R-963** (checker, a numeral as a `typecase` selector): tc.6.
- **R-837** (checker, a field without a type): fld.2, fld.5.
- **R-340** (code generator, a `typecase` or `label` whose results are numerals): lbl.1, lbl.2, lbl.5, lbl.6, tc.1, tc.3, tc.4, tc.5. The row names a `typecase` as a body and a `label` joined with a `ZZ32`. The cells show the crash also for a typed binding of either, and for a `label` of numerals alone.
- **R-322** (code generator, a `try` as a later argument): try.5.

## Draft rows

Each is one line in the ledger's template, with `?` for its number. The audit added none, since its brief said not to run `ledger.py add`; each was filed after it as the row that heads it, and the ledger holds the filed line. The reproducers are the programs of this review, under `explorations/reviews/numeral-places-audit/`.

- **R-1316**
  | ? | on both paths a folded quotient of integer numerals is refused at a binding of `RR64`, where it converts from its exact value: `a: RR64 = 7/2` gives 'RHS expression type Ratio is not assignable to LHS type RR64' under walk, and 'Right-hand side has type QQ, ...' compiled; the text gives 3.5 | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/literals.tex`, "Literals" | `explorations/reviews/numeral-places-audit/walk/NpFold.fss` | numeral places audit | The fold leaves `7 / 2` as written (F-339), a call of `/` on two numerals, which both paths type as `QQ`; `RR64` takes a `QQ` by no coercion. The revision box of "Literals" says the constant "is rounded at most once where a floating-point type is declared, since at a number type of \library\ it is converted from its exact value". Not traced further. Workaround: `3.5`. |
- **R-1317**
  | ? | under walk a `case`, `typecase` or `label` bound without a type, an `if` with a wider typed branch, and an `if` passed to a type parameter take the taken result at its own default: `y = case k of 1 => 4; 2 => 5.5 else => 6 end` prints `4`, and `y = if c then 1 else k end` for `k: ZZ64` is a `ZZ32` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/inference.tex`, "A Numeral Whose Conversions Tie" | `explorations/reviews/numeral-places-audit/walk/NpCase.fss` | numeral places audit | siblings: 1296. Walk evaluates one result; its numeral reaches the place marked, and `LHSEvaluator.forLValue` keeps its default (`Numerals.plain`, `interpreter/evaluator/LHSEvaluator.java:270`, at 0c906b96d7). A generic infers from it alone. No pass gathers the other results. Cells case.2, tc.2, lbl.3, if.11, if.7 and lst.9 of `explorations/reviews/numeral-places-audit-2026-12-08.md`. R-1296 holds `if` and `try` of numerals. Workaround: `4.0`, or a declared type. |
- **R-1318**
  | ? | on both paths a tuple assignment converts no numeral at its variables' types: `(c, d) := (1, 0.5)` for `var d: QQ` is refused, 'Type mismatch assigning 0.5:RR64 ...' under walk and 'Could not assign an expression of type RR64 to variable d of type QQ.' compiled; also at `NN32` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/bindings.tex`, "Assignments" | `explorations/reviews/numeral-places-audit/walk/NpTupleAssign.fss` | numeral places audit | The desugaring before name binding, which both paths run, rewrites `(c, d) := e` as an untyped tuple binding of `e` to temporaries and one assignment each (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:531-546`, at 0c906b96d7), so each numeral takes its default at the binding. A single assignment converts: `q := 0.5`. Workaround: one assignment for each variable. |
- **R-1319**
  | ? | under walk a generic call whose type parameter a numeral and an `NN32` value fix runs at `ZZ64`, where the numeral converts into `NN32`: `pickb(u, 1)` for `pickb[\T\](a: T, b: T): T = b` and `u: NN32` answers the `ZZ64` 1 | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/inference.tex`, "The Static Arguments of a Call" | `explorations/reviews/numeral-places-audit/walk/NpGeneric.fss` | numeral places audit | siblings: 977, 978. `Numerals.forInference` gives inference each numeral at its default (`interpreter/evaluator/values/Numerals.java:643-650`, at 0c906b96d7), and promotion meets an `NN32` and a `ZZ32` at `ZZ64`, P-74's own example. Compiled, the checker types the call at a union (R-978) and the run answers the `ZZ32` 1. Workaround: `n: NN32 = 1`, then `pickb(u, n)`. |
- **R-1320**
  | ? | under walk a numeral passed to a varargs parameter converts by its default's run-time type, not from its value: `vq(0.5, 1)` for `vq(xs: QQ...)` stops, 'Unification error: ... (v:QQ) got arg 0.5:RR64 of type RR64', and so does `vn(5, 6)` at `NN32...`; compiled, both convert | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/conversions-coercions.tex`, "Principles of Coercion" | `explorations/reviews/numeral-places-audit/walk/NpVarargsQQ.fss` | numeral places audit | `NonPrimitive` puts `Numerals.plain(arg)` into the varargs array (`interpreter/evaluator/values/NonPrimitive.java:247`, at 0c906b96d7), so the array's `put` sees the default: a `ZZ32` coerces into `RR64` (`vr(1, 2)` runs), a `RR64` into `QQ` and a `ZZ32` into `NN32` do not. Workaround: pass values of the element type. |
- **R-1321**
  | ? | under walk a list display of numerals at a declared `List` type is built at its numerals' defaults and refused: `l: List[\RR64\] = <\|1, 2\|>`, 'RHS expression type ArrayList[\ZZ32\] is not assignable to LHS type List[\RR64\]', and at `List[\QQ\]` and `List[\NN32\]`; compiled, each binds | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/inference.tex`, "The Static Arguments of a Call" | `explorations/reviews/numeral-places-audit/walk/NpListR.fss` | numeral places audit | siblings: 510, 511, 20. A display is the varargs operator `opr <\|[\E\] xs: E... \|>` (`Library/List.fsi:114`). Walk infers `E` from the elements' run-time types and fixes no static argument by a declared type (R-510), where the expected type fixes `E`, which the result type mentions. R-20's fix covers radix-point elements at `RR64`. Workaround: `<\|1.0, 2.0\|>`. |
- **R-1322**
  | ? | under walk an array literal that is a function's body at a declared array return type is returned as a paste, not an array: `f = fa()` for `fa(): RR64[3] = [1 2 3]` stops, 'Can't infer element type for array construction' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/expressions/aggregate.tex`, "Array Expressions" | `explorations/reviews/numeral-places-audit/walk/NpArrReturn.fss` | numeral places audit | siblings: 49, 1025. `Evaluator.forArrayElements` returns the paste (`interpreter/evaluator/Evaluator.java:857-865`, at 0c906b96d7), and only a typed declaration builds it (`LHSEvaluator.forLValue`); the return converts a numeral (`Numerals.atReturn`) but builds no paste. A typed binding of the result builds it: `g: ZZ32[3] = fz()` runs. Workaround: bind the literal to a typed local and return it. |
- **R-1323**
  | ? | under walk an array literal inside a tuple bound at a tuple type is not built: `t: (RR64[2], ZZ32) = ([1 2], 3)` stops, 'RHS expression type ((ZZ32,ZZ32),ZZ32) is not assignable to LHS type (Array1[\RR64,0,2\],ZZ32)' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/expressions/aggregate.tex`, "Array Expressions" | `explorations/reviews/numeral-places-audit/walk/NpArr1.fss` | numeral places audit | siblings: 49. `LHSEvaluator.forLValue` builds a paste only where the whole value is one (`interpreter/evaluator/LHSEvaluator.java:175-250`, at 0c906b96d7); a tuple goes to `Coercions.coerceTuple`, which finds no coercion of the inner paste. The cell is arr.14, after arr.13 in the program. Workaround: bind the array first. |
- **R-1324**
  | ? | against the one library the checker leaves the numerals of a `typecase`'s clauses or a `label`'s body and exits at their numeral types: `y = typecase s of String => 4 else => 5.5 end` is typed `OR(RadixPointNumeral[\2,1,10,55\],NaturalNumeral[\1,10,4\])`; so is such a label, which binds the `ZZ32` 4 | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/inference.tex`, "A Numeral Whose Conversions Tie" | `explorations/reviews/numeral-places-audit/chk/NpTypecaseC.fss` | numeral places audit | siblings: 1296, 963, 340. `defaultNumeral`, `joinNumerals`, `joinInto` and `numeralResult` (`scala_src/typechecker/impls/Functionals.scala:1454-1625`, at 0c906b96d7) match `If`, `CaseExpr`, `Try`, `Block`, `Do`, `AtomicExpr` and `LetExpr`, not `Typecase` or `Label`. Of `1` and `2` the type is `OR(NaturalNumeral[\1,10,1\],NaturalNumeral[\1,10,2\])`, a numeral type that P-174 gives no variable. Typed bindings convert. Workaround: `4.0`. |
- **R-1325**
  | ? | against the one library the checker instantiates a generic call at a union of numeral types where its argument is an `if` of two numerals: `idg(if c then 4 else 5.5 end)`, the identity at `T`, is typed `OR(RadixPointNumeral[...],NaturalNumeral[\1,10,4\])` and answers the `ZZ32` 4, not `RR64` 4.0 | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/inference.tex`, "The Static Arguments of a Call" | `explorations/reviews/numeral-places-audit/chk/NpIfC.fss` | numeral places audit | siblings: 978. Inference takes `T` from the `if`'s own type; `defaultAtUnfixed` (`scala_src/typechecker/impls/Functionals.scala:1636-1641`, at 0c906b96d7) defaults a join only where its type is already below the parameter's. Walk answers the `ZZ32` 4 too, by R-1317. Workaround: `4.0`. |
- **R-1326**
  | ? | against the one library the checker refuses a list comprehension of a numeral at a declared element type other than its default: `l: List[\RR64\] = <\| 1 \| j <- 0#2 \|>` gives 'Right-hand side has type List.List[\Any\], but declared type is List.List[\RR64\].', also at `QQ`; walk binds both | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/comprehensions.tex`, "Comprehensions" | `explorations/reviews/numeral-places-audit/chk/NpListCompC.fss` | numeral places audit | The checker instantiates the comprehension's big operator at its bound, `Any`, and at the expected type only where the comprehension at the bound does not fit it (`inference.tex`, the revision box after "A Numeral Whose Conversions Tie"); the body's numeral is typed without the element type, so the instance at `RR64` does not take it. Not traced further. Workaround: `1.0`. |
- **R-1327**
  | ? | against the one library the checker types an untyped array literal of numerals beside a typed value at a union with the numerals' own types: `a = [k 2 3]` for `k: ZZ32` is an `Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],NaturalNumeral[\1,10,3\]),0,3\]`, where the numerals convert into `ZZ32` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/aggregate.tex`, "Array Expressions" | `explorations/reviews/numeral-places-audit/chk/NpArr1UntypedC.fss` | numeral places audit | siblings: 1295, 1151, 978. `numeralsAtDefault` (`scala_src/typechecker/impls/Misc.scala:1002-1027`, at 0c906b96d7) converts only where every element is a numeral, and the element type is the join of the elements' types; P-174 lets no static argument hold a numeral type. R-1295 holds the refusal at a declared type. The code generator stops first (R-1245). Workaround: declare the type. |
- **R-1328**
  | ? | compiled against the one library a negated numeral at `QQ` loses its sign, with no error: `q: QQ = -0.5` runs as `1/2` and `q: QQ = -3` as `3`, where walk gives `-1/2` and `-3`; at `ZZ64`, `ZZ`, `RR64` and `RR32` the sign holds | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/literals.tex`, "Literals" | `explorations/reviews/numeral-places-audit/walk/NpNeg.fss` | numeral places audit | Read in the code: at a library type the checker converts a negated numeral through the type's coercion over its four numbers, which carry no sign; only at a program's own type does it apply the prefix minus (`CoercionOracle.buildNonTuple`, `scala_src/typechecker/CoercionOracle.scala:208-219`, at 0c906b96d7). The code generator signs a JVM constant itself (`compiler/codegen/CodeGen.java:2550-2560`); a `QQ` is a `Ratio` object. Workaround, not run: negate a bound value. |
- **R-1329**
  | ? | compiled against the one library a generic varargs call whose numerals' narrowest default is `ZZ64` raises `CastError` when it runs: `vg("c", 1, 3000000000)` for `vg[\T\](c: String, xs: T...)`, which the checker types at `ZZ64`; at `RR64`, `vg("c", 1, 2.5)` converts both | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/inference.tex`, "A Numeral Whose Conversions Tie" | `explorations/reviews/numeral-places-audit/walk/NpVarargsWide.fss` | numeral places audit | siblings: 511, 978. `vgr(1, 3000000000)` for `vgr[\T\](xs: T...): T` is typed `ZZ64` (`chk/NpVarargsC.fss`). The non-varargs `pickb(3000000000, 1)` answers the `ZZ64` 1. Not traced; a likely cause is the `1` left at its `ZZ32` default in a `ZZ64` array, since a `ZZ32` is a subtype-free sibling. Walk runs it unpromoted (R-511). |
- **R-1330**
  | ? | `fortress typecheck`, and a `.test` file's `typecheck` key, check a program without the numeral fold, so they refuse what `fortress compile` accepts: `q: QQ = -0.5` gives 'Right-hand side has type RR64, but declared type is QQ.', and `[-1 2 3]` at `ZZ32[3]` a union element type | NEGATIVE-VERIFIED | implementation gap (tools) | silent | `explorations/reviews/numeral-places-audit/chk/NpNegC.fss` | numeral places audit | siblings: 1295. `PhaseOrder.typecheckPhaseOrder` has no `INTEGERLITERALFOLDING` (`compiler/phases/PhaseOrder.java:108-114`, at 0c906b96d7), nor has `desugarPhaseOrder` (`:116-123`); `compilerPhaseOrder` has it (`:138-148`). R-1295's negated half shows only so, and its `XXX` test uses the `typecheck` key; 66 `.test` files of the compiled folders use that key. Workaround: check with `compile`. |
- **R-1331** (met in passing, not a numeral's)
  | ? | against the one library the checker refuses a list display of one value of a type parameter: `wrap[\T\](x: T): List[\T\] = <\|x\|>` gives 'Could not check call to operator <\|_\|> - [\E\](E...)->List.List[\E\] is not applicable to an argument of type T.'; walk runs it | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/aggregate.tex`, "List Expressions" | `explorations/reviews/numeral-places-audit/chk/NpSideListTC.fss` | numeral places audit | The generic varargs operator `opr <\|[\E\] xs: E... \|>` (`Library/List.fsi:114`) is not applicable to one argument of an unbounded type parameter `T`. Not traced. Workaround: a generic of another shape, as `wrapB[\T\](x: T): Box[\T\]`. |

## Why the departures exist

### Walk

Walk decides a numeral's type at run time, at the place that the value reaches.

- **A numeral evaluates to its default, marked.** `Evaluator.forIntLiteralExpr` and `forFloatLiteralExpr` (`interpreter/evaluator/Evaluator.java:1661-1666`) call `Numerals.integer` and `Numerals.radixPoint`. These answer the default value (`ZZ32`, `ZZ64`, `ZZ` or `RR64`) as a value that carries the numeral's site: its four numbers and its exact value (`interpreter/evaluator/values/Numerals.java:49-120`).
- **The mark travels with the value.** It goes through every construct that answers one of its subexpressions' values: a block, `if`, `case`, `typecase`, `label`, `exit`, `try`, `atomic`, a tuple's elements and an array paste's elements.
- **A place converts the marked value from its exact value.**
  - A typed binding or assignment converts in `LHSEvaluator.forLValue` and `forVarRef`, through `Coercions.coerce` and its `numeralCoercionFor` (`values/Coercions.java:62-67`, `:104-107`).
  - A parameter converts at dispatch, in `OverloadedFunction.bestMatchForNumerals` (`values/OverloadedFunction.java:2592`).
  - A declared return type converts in `Numerals.atReturn` (`values/Numerals.java:620-633`, called at `FunctionClosure.java:221` and `MethodClosure.java:87`).
  - An array element converts when a declaration builds the paste into the library array, whose `put` dispatches on the element type (`LHSEvaluator.libraryArray`, `:126-152`).
  - A place without a type keeps the default alone, with `Numerals.plain` (`LHSEvaluator.java:270`, `env/LazilyEvaluatedCell.java:76`).

This works wherever the answer depends only on the value that arrives and on the place's declared type. Walk departs in five kinds of cell.

1. **The answer depends on a result that did not run.** The narrowest default of a join is a property of all its results, and walk sees the one that ran: R-1296 and R-1317, 9 cells. Only this kind needs static information.
2. **Inference sees each numeral at its default, and groups numerals only at whole-type parameters, one argument each.** `Numerals.forInference` hands inference the defaults (`values/Numerals.java:643-650`). It groups the numerals of a type parameter only where each parameter's type is that parameter and the counts of arguments and parameters are equal (`:655`, `:660`). So a varargs `T...`, a tuple `(T, T)` and a list display, which is a varargs call, are not grouped (R-511, R-1249). Beside a typed value, a numeral meets it at its default and not as a value that converts (R-977, R-1319). This kind holds 10 cells. Every argument is present at the call, so a run-time rule can fix it.
3. **Walk fixes no static argument by a declared type**, except at a reduction: R-510 and R-1321, 5 cells. The declared type is known at the binding, but no step passes it to the call.
4. **A step strips the mark before the place sees it:** R-1320 and R-1318, 4 cells.
   - A varargs array receives `Numerals.plain(arg)` (`values/NonPrimitive.java:247`).
   - A tuple assignment is desugared into an untyped tuple binding first (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:531-546`). The checker gets the same desugared tree (R-1318).
5. **Walk builds an array paste only at a typed declaration:** R-49, R-1025, R-1322 and R-1323, 13 cells.
   - `Evaluator.forArrayElements` answers the paste (`Evaluator.java:857-865`). Only `LHSEvaluator.forLValue` and the top-level builder turn it into an array.
   - So an argument, an assignment, a return and a tuple element get the paste (R-49, R-1025, R-1322, R-1323).
   - An untyped binding is refused outright (`LHSEvaluator.java:196`), where its elements, all present, would give the element type by the meeting rule.

The other 3 cells are R-395 (a tuple-typed overloaded parameter: `OverloadedFunction.bestMatchWithCoercion` finds no tuple coercion), R-1017 (the dispatch rule on both paths) and R-1316, the fold's quotient.

### The checker

The checker types a numeral by its own numeral type, `NaturalNumeral[\n,r,v\]` or `RadixPointNumeral[\n,m,r,v\]`, wherever it stands. It does so in `Misc.scala`'s cases for `IntLiteralExpr` and `FloatLiteralExpr` (`scala_src/typechecker/impls/Misc.scala:488-497`), which do not read the expected type that the call passes them. The numeral converts later, in one of two post-hoc passes.

- **At a place with a declared type**, `STypeChecker.checkExpr(expr, expected, …)` (`scala_src/typechecker/STypeChecker.scala:540-566`) checks the expression, and finds that its type is no subtype of the declared one. It then tries, in order:
  - `numeralJoinInto` (`impls/Functionals.scala:1522`), whose `joinInto` (`:1568-1627`) rebuilds the result positions of `Block`, `Do`, `AtomicExpr`, `TryAtomicExpr`, `If`, `CaseExpr`, `Try`, `LocalVarDecl`, `LetFn` and `TupleExpr` with each numeral converted;
  - `buildCoercion` on the whole expression;
  - `defaultFits`.
- **At a place without one**, `defaultNumeral` (`:1454-1465`) converts a lone numeral, each element of a tuple, and the results of the same list of joins (`joinNumerals`, `:1546-1563`) into their narrowest default, but only where every result is a numeral. Anything else is left as it is, or goes to `tupleJoin` (`:1472-1520`).
- **An array literal** has its own copy of the rule, `numeralsAtDefault` (`Misc.scala:1002-1027`). It converts only a literal whose every element is a numeral, into their default, and never reads a declared element type (`SArrayElements`, `:895-986`).
- **A generic call** instantiates by inference. A typed value beside a numeral of another default meets it at their union (R-978). A join argument is typed before any default, so its numeral types reach the instance (R-1325).

So the checker's rule is a list of shapes. Every shape outside the list keeps numeral types, or is refused:

- an array literal at a declared type (R-1151), or beside a typed value (R-1295, R-1327);
- a `typecase` or a `label` (R-1324);
- a comprehension's body (R-1326);
- a join as a generic's argument (R-1325);
- a typed value meeting a numeral at a type parameter (R-978);
- a `typecase`'s selector (R-963).

The list grew one commit at a time. In each, the forms that its tests named were added:

- `53a6074ed7` (2026-11-09): a numeral where nothing fixes a type takes its default;
- `a26e74f5c8` (2026-11-09): each numeral's place is one value, with `numeralJoinInto`;
- `d3095ca77f` (2026-11-17): a block's last expression after a local declaration, and a tuple's element;
- `bdee2a4c65` (2026-11-30): `try`, `case` and `atomic`;
- `bb5ae1091e`: a numerals' array literal at its default.

The specification states the rule by places as well. P-173 names a typed binding, an assignment, a field, a parameter and a return type. `inference.tex`'s untyped rule names "the branches of an `if` or `case` expression" (`:369-371`). Its list of expected-type contexts (`:129-150`) is written for calls. So each construct that a test had not yet met was, in both texts, a place that nobody had named.

### One mechanism in each path, against the row-by-row fixes

**Checker: an expected type passed down to every result position, and one meeting rule where none reaches.**

1. The numeral cases of `checkExpr` convert at the expected type when one reaches them and its type has a coercion from the numeral type. The conversion is `buildCoercion` at the leaf, with the range check of `outOfRangeAt`. A negated numeral at a library type takes the type's prefix minus there, which closes R-1328.
2. Every construct hands its expected type to its result positions. `if`, `typecase`, `label` and `exit` pass it already (`Misc.scala:549-605`, `:684-716`, `:727-790`). `try`, `atomic` and the array literal do not (`:816`; `forAtomic`, `:152-153`; `:895-986`).
   - An array literal passes its expected array type's element type down to its rows and elements. A single element is the case `SArrayElement`, `:862-893`.
   - A comprehension's body takes the element type of the instance that the expected type gives.
   - A tuple already passes its element types (`:506-528`).
3. Where no expected type reaches, one function meets the results of every join and aggregate: `if`, `case`, `typecase`, `try`, `label` and its exits, a block, `atomic`, an array literal, and the arguments at one type parameter. It takes the narrowest type that holds every numeral and every typed value, by `inference.tex`'s whole-type rule. It replaces `joinNumerals`, `joinInto`, `tupleJoin`, `numeralResult`, `numeralsAtDefault` and the union of R-978.
4. The selector of a `typecase` is checked as a place without a type (R-963).

That closes, of the compiled path's 45 checker departures: R-1151 (19), R-1295 (6), R-978 (4), R-963 (1), R-1324 (4), R-1325 (1), R-1326 (2) and R-1327 (2), 39 in all. R-837 (2) and R-1017 (1) are other rules. R-1316 (1) is the fold. R-1318 (2) is the desugaring. Of the 12 run departures, it closes R-1328 (2). R-1329 (1) is likely closed by the meeting rule but is not traced. R-340 (8) and R-322 (1) are the code generator's.

**The row-by-row way** adds one shape at a time to `joinInto` and its siblings, as the five commits above did. PLAN's line for climb batch 39 is one rung for R-1151, R-1295 and R-1296 (`explorations/coordinator/PLAN.md:86`). Built so, it closes R-1151's 19 cells and R-1295's 6, if the literal's repair reads the expected type. It leaves R-1324, R-1325, R-1326, R-1327, R-978 and R-963, 14 more checker cells.

**Walk: the same two halves at run time, and P-12 for the joins.**

- Pass the declared type down the evaluator. A typed binding, an assignment, a return type, a parameter type, a tuple element type and an array element type each hand it to the expression they evaluate. `forArrayElements` then builds the array at its element type wherever one is known. A generic call fixes its static arguments by it (`EvaluatorBase.java:90`, R-510's repair). The varargs array keeps the mark (`NonPrimitive.java:247`). That closes kinds 3 and 4's varargs half, and kind 5's typed cells (arr.10, arr.11, arr.14, arr.15): 11 cells.
- Apply one meeting rule to the values that are present: the elements of an untyped array literal, and the arguments at one type parameter, varargs and tuple elements among them. The narrowest type holds each numeral, from its exact value, and each typed value. That closes kind 2 and kind 5's untyped cells: 19 cells.
- Kind 1, 9 cells, depends on results that did not run. Under P-12 and P-59, walk runs the checker after the switch-over and uses the conversions that the checker inserts (Q-walk, `PLAN.md:81`). From then these cells take the checker's answers, as long as the checker's mechanism above is right. Fixing them before that means repeating the checker's meeting rule in a walk pre-pass over the tree. Under P-12 walk also gains each array literal's static type, which would serve kind 5 too.
- The tuple assignment's desugaring, R-1318, is a shared phase: bind the temporaries at the variables' types, or desugar into a typed tuple binding.

### What it touches and costs

- **The checker's mechanism: one rung, two if R-978's inference is split off.** It touches `Misc.scala`: the numeral cases, `STry`, `forAtomic`, `SArrayElement(s)`, `STypecase`'s selector, and the comprehension's instance. It touches `Functionals.scala`: `defaultNumeral`, `joinNumerals`, `joinInto`, `tupleJoin`, `numeralResult` and `defaultAtUnfixed`, about 200 lines that become one function, and the inference of a type parameter that numerals and values fix. It touches `STypeChecker.checkExpr` and `CoercionOracle.buildNonTuple`.
  - Its tests are this matrix's checker cells, as compiled tests under the one library: the `XXX` tests of R-1151 and R-1295, promoted, and a test for each draft. These should use the `compile` key until R-1330 is fixed.
  - It is a change of the checker, so it costs the count stage, which must stay at 0, the checker's timing (`compiler.md`, "The checker's time") and `ant testQuick`.
  - Its risk is the library's own numerals, which it re-types everywhere.
- **Small fixes, about one rung together:**
  - R-1318, the tuple assignment's desugaring: a shared phase, so `testSystem` and `testQuick`.
  - R-1330, the fold in `typecheck` and `desugar`: two lines of `PhaseOrder.java`. Run the compiled `typecheck` tests after it, since their programs may now fold.
  - R-1316, a folded quotient at a float type.
  - R-1329, once traced.
- **Walk's rung, if it comes before Q-walk: one walk rung.** It passes the declared type down `Evaluator.java` (the visit methods of the constructs above), `LHSEvaluator`, `FunctionClosure` and `MethodClosure`, the parameter binding in `NonPrimitive`, and `forArrayElements`. It puts the meeting rule into `Numerals.forInference` and into the untyped array literal. It closes 30 cells, and costs `ant testSystem` and the demos. Kind 1, the 9 join cells, is better left to Q-walk: under P-12 the checker's conversions supersede any walk pre-pass.
- **Not in these:**
  - the code generator's R-340 and R-322 (9 cells) and R-1245 (every array cell), with its walls;
  - R-837, a field's type;
  - R-1017, P-46's choice of a more specific declaration beside a generic one, on both paths; its own repair, by its row's notes, times the checker too.

So the elemental part needs about three rungs: the checker's mechanism, the small fixes, and one walk rung, with Q-walk taking the 9 join cells. PLAN's line has one rung. Built row by row, that rung closes R-1151's and R-1295's 25 cells and R-1296's 3. It leaves 14 checker cells of this mechanism (R-1324, R-1325, R-1326, R-1327, R-978, R-963) and 41 of walk's 44.

## Open questions

1. **A generic identity's numeral at a declared type that the numeral's default does not coerce into.** Cells gen.16 `q: QQ = idg(0.5)` and gen.17 `u: NN32 = idg(5)`, for `idg[\T\](x: T): T`.
   - (a) `inference.tex`, "The Static Arguments of a Call": the expected type fixes a type parameter only where "the declared return type mentions [it] other than as the whole type". Its own example, `b: ZZ64 = id(3)`, instantiates `id` at `ZZ32` and coerces the result. So `T` is `RR64` or `ZZ32`, the result does not coerce into `QQ` or `NN32`, and both are static errors. Walk refuses both.
   - (b) The rule's intent: the expected type fixes the result's type, and `T` is the result, so the numeral converts into `QQ` or `NN32`. The checker accepts both: `QQ` 1/2 and `NN32` 5.
   - The two readings agree wherever the default coerces into the declared type (`ZZ64`, `RR64`, `ZZ`), and differ at `QQ`, `NN32`, `NN64` and `RR32`. Plain sense leans to (b): `u: NN32 = idg(5)` refused beside `u: NN32 = 5` accepted would surprise. The words and the example are (a). Whichever is chosen, one path departs.
2. **A numeral under a type ascription.** Cells asc.2 `1 typed RR64` and asc.3 `0.5 typed QQ`.
   - (a) `type-annotation.tex`, "Type Ascription": "The type of the subexpression must be a subtype of the ascribed type." A numeral reaches a number type only by a coercion (P-174), so both are refused. Walk refuses both. R-392 holds that the checker's ascription coerces where the text excludes it.
   - (b) An ascription declares the type of its expression, and P-173 lets a declared type fix a numeral's type. So `1 typed RR64` is `RR64` 1.0. The checker gives (b).
   - P-173's list of places does not name the ascription.

## Report items

**Defects.** Each is in "Departures by row" or "Draft rows", with its cells. Since the brief forbids `ledger.py add`, each defect without a row needed a ledger row, filed after the audit: R-1316, R-1317, R-1318, R-1319, R-1320, R-1321, R-1322, R-1323, R-1324, R-1325, R-1326, R-1327, R-1328, R-1329, R-1330 and R-1331. Five rows' claims are narrower than the cells show, and each wants a rewrite or a note:

- R-1151: also `NN32`, `ZZ64`, one element, two dimensions, a top-level binding, a field, a return type, an argument, an assignment, an `if` and a tuple around the literal;
- R-1295: `RR64` and `NN32`; its negated half holds only under `typecheck`;
- R-978: `ZZ64`, the varargs and the display; the compiled run gives the default or a `CastError`;
- R-340: a typed binding of a `typecase` or `label`;
- R-511: the list display.

Met in passing, and not reduced:

- Compiled against the one library, reading an element of a list comprehension stops with `ClassCastException: class CovariantCollection$\=Singleton?fortress\|AnyType\%Any? cannot be cast to ...CovariantCollection?T?`. This is so whether the comprehension is untyped, `<| 1 | j <- 0#2 |>`, or typed, `List[\RR64\] = <| 0.5 j | j <- 0#2 |>` (`walk/NpListUntypedComp.fss`, `walk/NpReduce.fss`).
- A bare `SUM <|1, 2.5|>` raises `IncompatibleClassChangeError: Class ...FVoid does not implement the requested interface ...BigOperator...` (`walk/NpReduceMixed.fss`).

No ledger row found holds either. Neither is a numeral's, and no run separates the comprehension from the subscript, so neither has a draft.

**Decisions.**

- The checker's column comes from `compile`, not `typecheck`, since `typecheck` skips the fold (R-1330). The alternative was the brief's `typecheck`, which gives wrong answers at negated numerals.
- The readings 1 to 6 above, each with its ground.
- Each cell counts one departure on each path at most. A checker cell whose run then gives a wrong value counts once, under the checker.
- The label and typecase cells that share one `run` body, which R-340 stops, are counted as R-340 cells. The crash shows for the body; lbl.5 and tc.3 show it alone.

No decision of the curator covers these choices.

**Points to report.** The brief's points:

- the matrix (above);
- each departure's row or draft (above);
- why the departures exist, and the mechanism and its cost (above).

**For FACTS.**

1. `fortress typecheck` and the `typecheck` key of a `.test` file run no numeral fold, so they check a different tree from `compile`.
   - Limits: `desugar` likewise; `compile`, `link` and walk fold.
   - The choice a worker would get wrong: proving a checker fix for a folded expression (a negated numeral, a quotient) with a `typecheck` test.
   - Defect R-1330. Evidence: `compiler/phases/PhaseOrder.java:108-114`, and the commands under "How the cells were run".
   - Detail: this note, "How the cells were run".
2. F-342 says that a literal with "a negated numeral among its elements is refused where it is bound at a declared `ZZ32` array type, as `[k 2 3]` or `[-1 2 3]`". After the fold, `[-1 2 3]` at `ZZ32[3]` compiles; only `typecheck` refuses it. The entry's negated half is wrong for `compile`.
   - Evidence: cells neg.1 and mat.10, `chk/NpArr1MixedC.fss` and `chk/NpArr2C.fss`, through `compile`.
3. Against the one library, `typecase` and `label` results, an untyped mixed array literal, and a type parameter that a typed value and a numeral fix are typed with numeral types inside a union. These are R-1324, R-1327 and R-978. The compiled run gives the numeral's default, or raises `CastError` through an array.
   - Evidence: cells lbl.3, tc.2, unt.4, gen.6, gen.10, va.6 and lst.10.
   - Detail: "The matrix".

**Commands.**

- `explorations/reviews/numeral-places-audit/one.sh MODE NAME`: one probe on one path. MODE is `walk`, `chkc` (the checker through `compile`) or `comp` (compile and run).
- `all.sh` runs them all, about 25 minutes at one JVM at a time.
- `collect.py` prints every cell from the outputs. `W` names the built tree; `OUT` names the output folder.

**Rules for the skills.**

- Check a numeral's typing with `fortress compile`, not `fortress typecheck`, which skips the fold. Evidence: R-1330.
- An all-uppercase object name such as `FO` is an operator word, so `FO.f` is a syntax error (R-193 holds the rule; it cost a run here). Give a test's object a mixed-case name.

**Questions for the curator.** Each is a decision not taken.

1. Open question 1, a generic identity's numeral at a declared type that its default does not coerce into: reading (a), the text and its example, or reading (b), the intent. Default if he does not say: (a), the text as written, with the checker's acceptance recorded as a departure.
2. Open question 2, a numeral under a type ascription: (a) refused, as the text says, or (b) converted, as a declared type. Default: (a), with R-392.
3. Whether `inference.tex` should state, once for every construct, the expected type of each result position, and the meeting rule over every join and aggregate, in place of the lists of places in "The Static Arguments of a Call" and "A Numeral Whose Conversions Tie". The alternatives:
   - one rule, which the mechanism above implements;
   - keep naming forms as they are met.

   Default: one rule, since every gap in this matrix is a form that neither list names.
4. Whether climb batch 39's rung on R-1151, R-1295 and R-1296 is scoped as the checker's mechanism above, closing 39 checker cells, or as its three rows. Default: the mechanism, with walk's 9 join cells (R-1296, R-1317) left to Q-walk and its other numeral cells to one walk rung.
