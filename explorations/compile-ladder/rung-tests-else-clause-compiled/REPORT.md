# Rung T, rung-tests-else-clause-compiled: eighteen test programs respelled so that the compiled path takes them

- problem: `explorations/fortress-gap-ledger.md:1568` (R-1293, seventeen programs refused at `v.asString` on an `Any`) and `explorations/fortress-gap-ledger.md:1253` (R-1653, `b DOT b` on two arrays)
- spec: `Specification/basic/expressions/typecase.tex`, "Typecase Expressions" (the `else` clause has no guarding type, so the variable keeps its type; a clause `x: T => e` gives `x` the type `T`); `Specification/basic/overloading.tex`, "Applicability to Named Functional Calls"
- precedent: for the clause, `Library/FortressLibrary.fss:5075`, `opr ||(a:String, b:Any):String = a || cast[\Object\](b).asString`; for the vector, `ProjectFortress/tests/CovariantCollectionArmsWalk.fss:88-92`, a local variable bound to a `typecase` whose clause names the matrix, and FACTS F-71 (the clause-binding form)
- deviation: the section writes the `typecase` on one line; the file has each clause on its own line, since a one-line `typecase` does not parse (`.claude/skills/fortress-repo/references/tests-writing.md`, "A test program"), and binds its value to a local variable, `dotted`, that the assertion reads (`ProjectFortress/tests/ArrayFactoryNumberTypes.fss:40-45`)
- historical: none; each of the eighteen files was added by the revival (`git cat-file -e a874948ac:<file>` fails for each)

## 1. What changed and why

The goal: the compiled path runs the eighteen programs, so that a gated compiled test holds the integer operations that climb batch 42d carried.

1. `explorations/compile-ladder/plan-43/patches/T-else-clauses.patch`, applied with `git apply` as it stands (`b0981e5865`): in each of seventeen files of `ProjectFortress/tests/`, one line, `else => v.asString || ...`, becomes `else => "" || v || ...`. `Any` declares no member (`ProjectFortress/LibraryBuiltin/AnyType.fsi:14`), and the library's `||` over `(String, Any)` appends the value's `asString`, so the text is the same.
2. `ProjectFortress/tests/ArrayFactoryNumberTypes.fss:40-45` (`1426ef3878`): the dot product is taken of a value that a `typecase` names a `Vector[\ZZ32,2\]`. The assertion keeps its value, 8, and its message. Its `else` clause gives 0, so an array that is no vector fails the assertion.
3. `explorations/compile-ladder/gate/suite-compiled.tsv` (`c660820219`): eleven lines, the programs that pass compiled, each under `one`: 477 programs become 488.
4. `ProjectFortress/one_library_tests/XXXOneLibraryStringStatsAvFlat.test` (`c660820219`): the expected failure of NEW-T-2 (section 5).

No assertion is dropped and no asserted value changes. `git diff a45ec22ded -- ProjectFortress/tests | grep '^[-+].*assert'` prints one pair:

    -    assert(b DOT b, 8, "a ZZ32 vector from array1 has the dot product")
    +    assert(dotted, 8, "a ZZ32 vector from array1 has the dot product")

and each file has as many `assert(` as at the base.

## 2. The runs

**On the base.** The section asks for no failing run first, and the record holds the base's: step 7 of climb batch 42d's gate, `explorations/compile-ladder/climb-batch-42d/gate/suite-compiled/verdicts.tsv:478`, `:482`, `:484` and `:490`, one library:

    tests/ArrayFactoryNumberTypes.fss	one	candidate	FAIL	compile exit 255: File ArrayFactoryNumberTypes.fss has 1 error.
    tests/IntegerConversionsWalk.fss	one	candidate	FAIL	compile exit 255: File IntegerConversionsWalk.fss has 1 error.
    tests/IntegerMaxNumMinNum.fss	one	candidate	FAIL	compile exit 255: File IntegerMaxNumMinNum.fss has 1 error.
    tests/NativeHelperShiftPowerWalk.fss	one	candidate	FAIL	compile exit 255: File NativeHelperShiftPowerWalk.fss has 5 errors.

with the messages in `explorations/compile-ladder/climb-batch-42d/RECORD.md:524`. Under the one library, sixteen of the eighteen stopped in the type checker in the count of 2026-11-24 (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`, as `:403`, `:449`, `:535`, `:895`). `InferExpectedTypeCall` stands there under its earlier name, `XXXInferExpectedTypeRungK` (`:1205`), and `InferVarargs` is younger than the count; R-1293's row names both. The base's text of these two, compiled against the one library by the check of the rung (`SKEPTIC.md`, section 2), is refused at its `else` clause alone:

    InferVarargs.fss:11:13-21:
        Any has no getter called asString
    InferExpectedTypeCall.fss:10:13-21:
        Any has no getter called asString

**Walk, at `1426ef3878`**, all eighteen files and `NatValueZZ32Walk.test`:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-tests-else-clause-compiled/walk <the eighteen> ProjectFortress/tests/NatValueZZ32Walk.test
    OK (18 tests)
    exit=0

**Compiled, at `1426ef3878`**, by step 7's tool over a list of the eighteen under `one`:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-tests-else-clause-compiled/list.tsv - tmp/rung-tests-else-clause-compiled/suite tmp/rung-tests-else-clause-compiled/suite-out
    LISTED	18	PASS 11	FAIL 7	LEAVES 0	GONE 0

The seven that fail there were then tried under the compiler's prelude by the same tool, `LISTED 7 PASS 0 FAIL 7`. The gate's step 7 tries every changed program under both, so this says that none joins the list under `prelude`.

The tool's first call built no one library: its limit of 900 s for `OneLibraryComponents.test` (`explorations/coordinator/tools/suite-compiled/run.sh`, `one_library`) ran out at the seventh of the fourteen components, `FortressLibrary` alone having taken 465,582 ms at a load average of 22 to 24 on the machine's 4 CPUs. The same `fortress junit` command run again on the same caches folder, with a limit of 1,700 s, took the components already compiled as they were and finished in 111 s, `OK (14 tests)`; that folder, copied to `pristine`, is what the second call of the tool ran from.

## 3. Each of the eighteen files, and each line that still stops one

| file | walk | compiled, one library | the line that stops it, and its row |
|---|---|---|---|
| ArrayFactoryNumberTypes | pass | PASS | |
| InferCoercionRungK | pass | FAIL | `:21`, `a + b` over `T extends Number`: 'Could not check call to operator +'. NEW-T-1 |
| InferExpectedTypeCall | pass | PASS | |
| InferVarargs | pass | PASS | |
| IntSemanticsRungI | pass | FAIL | `:57-62`, six shifts of a `ZZ64` by a written numeral: 'Ambiguous coercion in call to operator LSHIFT' or 'RSHIFT'. R-1277 |
| IntegerConversionsWalk | pass | PASS | |
| IntegerMaxNumMinNum | pass | PASS | |
| IntegerMinMaxRungM | pass | PASS | |
| IntegerOrderNumerals | pass | FAIL | it compiles; its run dies at `:60`, `SUFFIX_SUM x`: 'NoSuchMethodError: ... FVoid Arrow⟦☃,☃⟧.apply(... FVoid)' in `NaiveSeqGenerator`'s `generate`. R-339. Then the tool links it, since it imports `Shuffle`, and `Library/Shuffle.fss:23`, `seq((\|a\| - 1):-1:-1)`, is refused: 'Could not check call to function seq'. R-661 |
| IntegerPowerContractWalk | pass | PASS | |
| NatValueZZ32Walk | pass (refused at load, as its key names) | FAIL | `:19`, `u: NN32 = n`, rightly refused: 'Right-hand side has type ZZ32, but declared type is NN32.' The key in `NatValueZZ32Walk.test:1` names walk's words alone. Section 5 |
| NativeHelperShiftPowerWalk | pass | FAIL | `:105`, `:114`, `:171`, `:172`, shifts of a `ZZ64` or an `NN64` by a written numeral, as the section expects. R-1277 |
| NumeralLeftOfRR32Walk | pass | PASS | |
| NumeralWithNN32 | pass | PASS | |
| RR32SiblingRungV | pass | PASS | |
| StringAvFlat | pass | FAIL | `:17`, `st.avFlat`: 'String.StringStats has no getter called avFlat'. NEW-T-2 |
| WrapOperatorsRungD | pass | FAIL | `:40`, `:42`, `:68`, shifts of a `ZZ64` or an `NN64` by a written numeral. R-1277 |
| ZZ32BigEndsWalk | pass | PASS | |

No file stops at its respelled line any more. R-1277 stops three files, not the one that the section names: rung N's rule, that a numeral beside a value takes the value's type, reaches all thirteen lines, each a value shifted by a numeral. Step 7 tries the three on the merged tree. This rung ran none of them with rung N's patches.

## 4. Where the fix belongs, and the decisions

The fix belongs in the tests. The checker's refusals are right: `Any` declares no member, and `array1` is typed `Array1[\T,0,s0\]` (`Library/FortressLibrary.fsi:1958`), over which the library declares no `DOT`. The other sites: `grep -rnE 'else *=> *v\.asString' ProjectFortress/tests ProjectFortress/*_tests` prints nothing after the patch. One more test reads members of an `Any`, outside an `else` clause: `ProjectFortress/tests/ArrayElementAlgebra.fss:6`, `shown(v: Any): String = v.asString || " : " || v.ilkName`. The section excludes its respelling, so it gets a row, NEW-T-3 (section 5).

Decisions, none covered by a decision of the curator but where one is named:

1. The dot product is bound to a local variable and then asserted. Not taken: the `typecase` written inside the call of `assert`, over five lines, which parts the asserted value 8 from the expression that it checks; and `vector[\ZZ32,2\]()`, which types the value but no longer checks what `array1` gives. Evidence: `ProjectFortress/tests/CovariantCollectionArmsWalk.fss:88-92`.
2. The clause names a new variable, `v: Vector[\ZZ32,2\]`, as the section says. Not taken: the shorthand `typecase b of Vector[\ZZ32,2\] => b DOT b`. Evidence: F-71, by which only the clause-binding form gives the type at every clause on both paths.
3. The eleven programs that pass join step 7's list in this rung. Not taken: to leave them to the gate, whose step 7 would find them as changed programs. Evidence: the brief's step 10; the list's header, "A rung adds the programs that its change makes pass."
4. The seven that stop were tried under the prelude after the one library's run, not beside it. Not taken: both libraries in one call, as the gate runs them, which starts two JVMs at once.
5. NEW-T-2 gets an expected failure beside its row; NEW-T-1 and the key of `NatValueZZ32Walk.test` do not. A repair of NEW-T-2 edits `Library/String.fsi` and no test, so step 7, which tries only changed programs, would not notice that `StringAvFlat` passes; the `XXX` test turns red then. A repair of the other two edits the program or its `.test`, which step 7 then tries. Not taken: a row alone for NEW-T-2, the section naming the eighteen files only. Evidence: the brief's step 8; `ProjectFortress/one_library_tests/XXXOneLibraryEmptyLoop.test`, the same form.

## 5. Defects and their homes

- R-1293 and R-1653: repaired (home 1). The programs' own assertions hold them: step 7 compiles and runs the eleven, `ArrayFactoryNumberTypes` among them.
- NEW-T-1, `ProjectFortress/tests/InferCoercionRungK.fss:21` is ill-typed: `sameAddK[\T extends Number\]` adds two `T` values, and `Number` declares no operator (P-165). Home 3, a row in `record.md`, as R-1274, R-1275 and R-1276 are; the reproducer is the program. A copy whose bound reads `T extends { Number, AdditiveGroup[\T\] }` prints `PASS` under walk and compiled against the one library, so nothing after `:21` stops the file.
- NEW-T-2, `Library/String.fsi:37-44` declares no getter `avFlat` on `StringStats`, which `Library/String.fss:529` defines. Home 2, the expected failure `ProjectFortress/one_library_tests/XXXOneLibraryStringStatsAvFlat.test`, and a row in `record.md`. As it is, by `fortress junit` with `FORTRESS_LIBRARY=one`:

      ProjectFortress/tests/StringAvFlat.fss:17:19-26:
          String.StringStats has no getter called avFlat
       Saw expected failure
      OK (1 test)

  and, with the program's read of `avFlat` taken out for one run and then restored, red:

      Expected failure: with the read of avFlat taken out for this run, the compile is accepted, so the harness reports the XXX test red, 'Saw wrong failure'.
      junit.framework.AssertionFailedError: Saw wrong failure. compile
      Tests run: 1,  Failures: 1,  Errors: 0

- NEW-T-3, `ProjectFortress/tests/ArrayElementAlgebra.fss:6` reads `asString` and `ilkName` on an `Any`, which the compiled checker refuses rightly. Home 3, a row in `record.md`, as NEW-T-1; the reproducer is the program.
- NEW-T-4, met by the check of the rung: the void value written as an argument at a parameter of type `Any` stops the code generator. Home 2, the expected failure `ProjectFortress/compiler_tests/XXXVoidArgumentAtAnyCompiled.test`, and a row in `record.md`.
- The key of `ProjectFortress/tests/NatValueZZ32Walk.test:1`, `load_exception_contains=is not assignable to LHS type`, names walk's words, so step 7 counts the checker's right refusal as a failure. No defect of the language and no row: a settled fix, section 7.
- `IntegerOrderNumerals` meets R-339 and R-661, both on record; `record.md` gives each row a note.

## 6. Sentences of the specification made false

None. The change is in tests. `grep -rn '~1293' Specification --include=*.tex` and the same for `~1653` print nothing.

## 7. Points to report, and what stays open

- "Each of the eighteen files: its verdict under walk and compiled against the one library": reached, section 3.
- "Each line that still stops a file compiled": reached, section 3, seven files.

Open, each a settled fix that this rung's section excludes ("No other respelling"):

1. `ProjectFortress/tests/InferCoercionRungK.fss:21`: the bound `T extends { Number, AdditiveGroup[\T\] }`, as the library's `+` over an array has (`Library/FortressLibrary.fsi:3037`). Settled by P-165.
2. `ProjectFortress/tests/NatValueZZ32Walk.test:1`: `load_exception_matches=(?s).*(is not assignable to LHS type|Right-hand side has type ZZ32, but declared type is NN32).*`, the form of `ProjectFortress/tests/ReturnRuleTupleInstanceRefused.test:1`. The expression matches the compile's whole output.
3. `Library/String.fsi:37-44`: `getter avFlat(): RR32` in `StringStats`. Settled by the component, `Library/String.fss:529`, and by the team's own program that reads it, `ProjectFortress/tests/LongStringTests.fss:107`. No run shows the edit.
4. `ProjectFortress/tests/ArrayElementAlgebra.fss:6`: `v` opened in a `typecase` at `o: Object`, `o.asString || " : " || o.ilkName`. Settled by `Specification/basic/expressions/field-access.tex`, "Dotted Field Accesses": a getter that the receiver's static type does not provide is a static error. A copy so respelled passes under walk; compiled, it goes past the checker and dies at R-1602.

And one question of form, the coordinator's: the tool's limit of 900 s for the one library's build is short where several rungs run beside it (section 2).

## 8. The stages not run

Every path that this rung changes is under `ProjectFortress/tests/`, `ProjectFortress/one_library_tests/`, `ProjectFortress/compiler_tests/` or `explorations/`, so neither the checker count nor the distance can move, and neither ran. No whole suite and no demo ran.

The names added: `dotted`, a local variable, which no `.fss` or `.fsi` of `ProjectFortress/` or `Library/` declares as a function, a method or a variable (the word stands in comments and messages only), and the names of the two expected failures, which nothing else has.
