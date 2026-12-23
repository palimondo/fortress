# Check of rung T, rung-tests-else-clause-compiled

Verdict: **approved**. The change is right as the worker left it (`3d09c14fc3`). One commit of corrections, `3af5802ca6`, gives two defects that the check met their homes. No fix changes the rung's tests, and none is contested.

## 1. The change against the section

- The first commit, `b0981e5865`, is the patch on file: its added and removed lines equal those of `explorations/compile-ladder/plan-43/patches/T-else-clauses.patch`, by `diff`, with no difference.
- `1426ef3878` is the section's step 2. The `typecase` stands on several lines and its value goes through a local variable. The section's one-line form does not parse: my `OneLineSkeptic.fss`, which writes it so, ends under walk with `OneLineSkeptic.fss:6:67: Syntax Error`.
- No assertion is dropped: each of the eighteen files holds as many `assert(` as at the base (from 1 in `NatValueZZ32Walk` to 297 in `IntegerConversionsWalk`; 32 in `ArrayFactoryNumberTypes`). One assertion's line changes, `b DOT b` to `dotted`, with its value 8 and its message kept.
- No team file: none of the eighteen is in the tree at `a874948ac`.
- `git diff --name-only a45ec22ded...HEAD` lists no path outside `ProjectFortress/tests/`, `ProjectFortress/*_tests/` and `explorations/`, so no count or distance stage was owed, as the report says.
- `gate/suite-compiled.tsv` goes from 477 programs to 488, 485 under `one` and 3 under `prelude`, sorted, none twice. The eleven added are the eleven `PASS` lines of the tool's verdicts.

## 2. Failing on the base, passing on the change

The section asks for no test first: the rung is tests, and its proof is step 3. The base's failures are on record as the report cites them (`climb-batch-42d/gate/suite-compiled/verdicts.tsv:478`, `:482`, `:484`, `:490`; 16 of the 18 at `typecheck` in `suite-compiled-2026-11-24/programs.tsv`). For `InferVarargs` and `InferExpectedTypeCall` no run was on record. I compiled the base's text of each against the one library (the rung changes no source and no library, and its build's stamp equals the base build's, so this is the base's code):

    tmp/.../base/InferVarargs.fss:11:13-21:
        Any has no getter called asString
    File InferVarargs.fss has 1 error.
    tmp/.../base/InferExpectedTypeCall.fss:10:13-21:
        Any has no getter called asString
    File InferExpectedTypeCall.fss has 1 error.

The passes, read in the worker's logs, at `1426ef3878`, its last change of a test: walk, `OK (18 tests)`; compiled, `LISTED 18 PASS 11 FAIL 7 LEAVES 0 GONE 0`. The raw output of each of the seven that fail says what the report's table says, line by line; no error stands at a respelled line. The worker's expected failure `XXXOneLibraryStringStatsAvFlat` was seen green as it is ('Saw expected failure', `OK (1 test)`) and red with the read of `avFlat` taken out ('Saw wrong failure').

## 3. My programs

Each in `tmp/`, walk by the old code tool, compiled with `FORTRESS_LIBRARY=one`. The rung writes no state, so one thread.

1. The old clause beside the respelled one, over thirteen kinds of value (`ZZ32`, negative `ZZ32`, `ZZ64`, `ZZ`, `RR32`, `RR64`, `QQ`, `NN16`, `NN8`, `Boolean`, `Char`, `String`, an object with its own `asString`) and an object without one. Walk: equal at each, `PASS`. Compiled: refused at the old clause, `OldElseTextSkeptic.fss:13:13-21: Any has no getter called asString`.
2. The respelled clause against the written text and against `o.asString` of a clause `o: Object`, over the same kinds, and `(1,2)` and `()` for a pair and the void value. Walk `PASS`, compiled `PASS`. So "the same text" holds on both paths.
3. The clause `v: Vector[\ZZ32,2\] => v DOT v`, `else => 0`: 8 at `array1[\ZZ32,2\]`, 30 at a clause of size 3 over 1, 2, 5, and the `else` value 0 at a `ZZ64` vector and at a size 4. Walk `PASS`, compiled `PASS`. So the asserted 8 can come only from a `Vector[\ZZ32,2\]`. The same program prints `s.stats().asString` compiled, `avFlat = 8.0` in it: NEW-T-2's workaround works.

## 4. Findings

1. **A sibling of R-1293 outside an `else` clause had no home (correction, settled).** The report's search for other sites asked for `else => v.asString` only. `ProjectFortress/tests/ArrayElementAlgebra.fss:6`, the revival's, reads `v.asString` and `v.ilkName` on an `Any`; compiled against the one library:

       ProjectFortress/tests/ArrayElementAlgebra.fss:6:25-33:
           Any has no getter called asString
       ProjectFortress/tests/ArrayElementAlgebra.fss:6:48-55:
           Any has no getter called ilkName

   The section excludes any other respelling, so it gets a row, NEW-T-3, and a line among the settled fixes for a later batch. It is the only other one: a search of `ProjectFortress/tests` for `asString`, `asDebugString`, `asExprString` and `ilkName` read on a name typed `Any`, outside a clause that narrows it, prints that line alone. A copy that opens `v` at `o: Object` passes under walk; compiled, it dies at R-1602.
2. **The void value at a parameter of type `Any` stops the code generator (a new defect, home 2).** `f(())` for `f(x: Any)`: 'Error trying to close method scope', under the prelude and the one library; walk runs it. `evalArg` emits nothing for a `VoidLiteralExpr`, whatever the parameter's type (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9394-9395`, read). R-1080 holds the tuple expression at the same place, not this. Recorded by `ProjectFortress/compiler_tests/XXXVoidArgumentAtAnyCompiled.test` and NEW-T-4. Through `junit.sh`:

       . compile ProjectFortress/compiler_tests/XXXVoidArgumentAtAnyCompiled java.lang.Error:
        OK Saw expected exception
       OK (1 test)

   No rung of this batch changes `evalArg` or its callers' void case, by the diffs of their branches, so the gate should see it green.
3. **The base's refusal of two programs was cited from a row, not a run (correction, settled).** The report now quotes the two runs of section 2.

All three are in `3af5802ca6`. What settles them: `Specification/basic/expressions/field-access.tex`, "Dotted Field Accesses" ("If a getter is not provided, it is a static error"), and `Specification/basic/types-vals-vars.tex`, "Special Types" (the type `()`: "Its only supertype (other than itself) is `Any`").

My first versions of programs 2 and 3 met two defects that are on record, R-1080 (`f((1, 2))` at `Any`) and R-1655 (`fill(2)` at `ZZ64`); I bound the values first.

## 5. The rest of the list

- The report's citations opened and true: `ledger:1293` and `:1653`, `FortressLibrary.fss:5075`, `FortressLibrary.fsi:1958` and `:3037`, `String.fss:529`, `String.fsi:37-44`, `LongStringTests.fss:107`, `CovariantCollectionArmsWalk.fss:88-92`, `RECORD.md:524`. The omission of `avFlat` is the team's: `a874948ac:Library/String.fsi:25-32`.
- The four rows pass `ledger.py check --rows`; the two notes fit (`note 339 --check`, `note 661 --check`), and each is that row's defect by its message.
- The changes that `record.md` gives for F-138, F-616, F-617, F-610, F-97 and F-133 quote those entries as they stand, and no other FACTS or POSITIONS entry cites the two rows.
- The merge: `git merge-tree` of this branch with rung N's and rung D's, which also edit `suite-compiled.tsv`, reports no conflict.
- A loud failure made quiet: none. The new `else => 0` fails its assertion.

## 6. The curator's three criteria

- Slower: no. No source and no library changes. Step 7 gains eleven programs, and `testFast` two compile tests of a few seconds.
- Smallest: yes. One line in each of seventeen files, six lines in one.
- Correct: yes, by sections 2 and 3.
