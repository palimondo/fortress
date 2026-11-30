# Skeptic of rung G, climb batch 37: the code generator's and the run time's small defects

Head judged: 014f60658b (the worker's last commit). One launch of the skeptic worked this rung. REPORT.md and
record.md were on the branch already, so the journal step wrote nothing. My programs are under
`tmp/rung-codegen-runtime-small-defects/skeptic/`; each ran under `timeout -k 5 120`, the new code by the
rung's `bin/fortress` with a private copy of its caches, the old code by
`/home/user/fortress-base37/explorations/coordinator/tools/old-fortress.sh` with a private caches folder.

## What I checked

1. **Stages.** The section says "The stages. None." and G runs neither; the diff edits compiler and run-time
   Java outside the paths that a prose-only rung may touch, so the report's STAGE_BLIND list is the record, and
   the gate's tables on the merged tree measure the change. No file under `scala_src/` changed, so no count
   stage of mine. The wrapper change (row 368) reaches the stages' import of helper classes; no helper class
   that a library binding names has a private method of an unmapped type (`grep` of `nativeHelpers/*.java`:
   only `equalityRule`, bound by no Fortress source, holds `Class<?>`), so I expect no change in their tables.
2. **Test first.** In the worker's transcript, call `QTaJ5K` (00:13:58) echoed seven `Expected failure:` lines
   before `junit.sh base ...` on the base's code, with only the test's helper class built; call `9f7krw` read
   'Tests run: 19,  Failures: 11,  Errors: 0', each failure the one stated (the lines of REPORT.md section 2).
   The first fix built after it (`cycle-r790`, 00:14:46). The three cases added after their fixes were each run
   on the old code through `old-fortress.sh junit` with an `Expected failure:` line (`LBQdDt` for 396, `81FsYQ`
   for 889, the 366 case in `1byN7F`/`RXXbUM`). Passing: each row's cycle, then `ant testQuick` started at
   00:30:36 on cc525a4713, after the last code commit c4c80302ad: 'BUILD SUCCESSFUL', and `ant testOneLibrary`
   'BUILD SUCCESSFUL' (`tmp/rung-codegen-runtime-small-defects/testQuick.txt:5650`, `testOneLibrary.txt:249`).
3. **The diff**, against fork G1 (`explorations/coordinator/CLIMB-BATCH-37.md`, "Forks the batch takes", 6) and
   the section's steps 1-6: each fix is the way G1 gives, at the member named. The two helpers the worker added,
   `VarCodeGen.castCellValue` and `CodeGen.generateAnyTypeReference`, each serve every site of their edit; no
   trim is smaller in the code's forms. Row 396's cast is narrowed to `TupleType`, which keeps every other type's
   `CHECKCAST`, as the section's way asks no more.
4. **Precedent.** `generalizedCastTo(mv, jvmBoxedTypeName(...))` at `CodeGen.java:2580`, `:2677`; the plain
   branch's `AnyType` case; the `<init>`/`<clinit>` skip; `GETSTATIC RTTI_SINGLETON` at
   `MethodInstantiater.java:147`. All followed.
5. **Tests.** Each has one comment line and a topic name; citations name file and section. The checker judges
   each compiled test in its compile, which passes.
6. **Differentials** (below).
7. **Homes.** The worker's are right. One defect of mine needed a home: row 1158 (below).
8. **Ledger.** `ledger.py find` for each program of mine that failed on both codes: row 1055 (an object's one
   tuple value parameter), row 537 (two arms that differ in their bounds), and nothing for the nested tuple, now
   Row 1158. The rewritten row 368 widens nothing.
9. **The report.** The problem line cited `slice-2.md:17`, a probe line of rows 366 and 396 only; corrected to
   the triage rows of all six. Section 6 left the five programs moved to the one library unattributed; my run
   attributes them (below). Appendix I's edit, before and after, is right; `preamble.tex:105-106` stays for the
   curator (forCurator).
10. **Names.** `privateHelperOps`, `castCellValue`, `generateAnyTypeReference` and the seven test components each
    have one declaration in `ProjectFortress/src`, `tests/` and the compiled test folders; no `.test` file or
    source of the tree names a removed `XXX` name.
11. **Failure mode.** Row 790 turns a load failure into one interface (the set reading of `traits.tex`, "Trait
    Declarations"); row 368 skips a private method, which no wrapper could call. Neither gives a quiet wrong value.

## My programs, old against new

- `SkDup.fss` (row 790: a trait `TT extends { A, A }`, `O1 extends { A, B, A }`, a generic `{ G[\ZZ32\], G[\ZZ32\] }`,
  an object with a value parameter): new prints `3 g 1 2 1 DONE`, as walk; old 'java.lang.ClassFormatError:
  Duplicate interface name "SkDup$A" in class file SkDup$TT'.
- `SkTupVar.fss` (row 396: a nested tuple `var`, a closure reading a tuple `var`, an `atomic` write, an `atomic`
  accumulation over a parallel `for i <- 1#40`, a `var` tuple field beside a second value parameter, an arrow
  `var`): new at FORTRESS_THREADS=1 and =4 `7 b 7 8 t 820 40 6 3 DONE`, as walk; old 'Illegal class name
  "Lcom/sun/fortress/compiler/runtimeValues/FZZ32;"'.
- `SkTupVar2.fss` (a `(T, ZZ32)` var in a generic function, `(Any, ZZ32)`, `(ZZ32 -> ZZ32, ZZ32)`, `()`): new at
  1 and 4 threads `4 2 12 unit DONE`, as walk; old 'Illegal class name "Lfortress/AnyType$Any;"'.
- `SkTupField.fss`, `SkTupField2.fss` (an object whose one value parameter is a `var` tuple): old and new alike,
  'ClassCastException: class fortress.CompilerBuiltin$ZZ32 cannot be cast to class AnyTuple?2?': row 1055.
- `Sk413a.fss` (the row's sibling, `g[\nat n, Y extends Vctr[\ZZ32,n\]\]` beside a plain `g`): new `plain generic
  DONE`, as walk; old 'Expecting a TypeArg when checking genericity'. `Sk413c.fss` (a nested instance bound): new
  `nested other DONE`; old 'Unable to read serialized data for Sk413c$Vt??$RTTIc'. `Sk413d.fss` (two arms that
  differ only in their bounds): old and new 'java.util.zip.ZipException: duplicate entry', row 537.
- `Sk889c`-`Sk889f` (`(Bx[\Any\], ZZ32)`, `(ZZ32, Any)`, `(Any, ZZ32) -> ZZ32`, `Any -> Any`): new `ok ok DONE`;
  old the null-name NPE for the last three.
- `Sk889a`, `Sk889b`, `Sk889g`, `Sk889h` (`((Any, ZZ32), ZZ32)`, `(Any -> ZZ32, ZZ32)`, and the same with
  `String`): old and new alike, 'NullPointerException: Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()"
  because "id_or_op" is null'. A nested tuple or arrow element crashes whatever it holds: not row 889's cause,
  and the worker's "not measured" now measured. Row 1158.
- `Sk366a.fss` (row 366: `Op[\opr ODOT\]() extends Tr[\ODOT\]`, `typecase` arms `Op[\+\]`, `Op[\-\]`, a value at
  `Tr[\-\]`, a function returning `Tr[\+\]`, `Two[\opr ODOT, opr OTIMES\]`): new `plus minus neither tr tr
  Two[\+,-\] DONE`, as walk; old 'NoSuchMethodError: ... Sk366a$Op?+?$RTTIc.factory()'. `Sk366b.fss` (a generic
  function with only an opr parameter): `f DONE` on both codes and walk.
- `SkOprMeth.fss` (row 1157's program): walk on old and new code alike, 'NullPointerException: Cannot invoke
  "...FTraitOrObjectOrGeneric.finishFunctionalMethods()" because "tt" is null'.
- The reserved point, a program that changes its verdict: the five programs that commit c6ce27eb19 moved from
  the prelude to the one library in the gate's list, compiled and run under `FORTRESS_LIBRARY=one` on the old
  code (`old-fortress.sh` with its own one library, 'OK (14 tests)'): each printed `PASS` and exited 0, as the
  worker's run on the head ('LISTED 11 PASS 5 FAIL 6'). No program changes its verdict by this rung; the move
  applies the list's rule that a program passing under both runs under the one library.

## My fixes, each a correction

- 9d7a51457a, "Skeptic's fix: record the nested tuple static argument crash in extends (row 1158), cite the
  triage lines". The test `compiler_tests/XXXExtendsGenericAtNestedTuple` (`compile`,
  `compile_exception_contains=NullPointerException`). Echoed: "Expected failure: XXXExtendsGenericAtNestedTuple.test
  green, Saw expected exception ...". On the head, `ONE_JVM=1 .../junit.sh skNested ProjectFortress/compiler_tests
  XXXExtendsGenericAtNestedTuple.test`: ' OK Saw expected exception' / 'OK (1 test)'; on the old code,
  `old-fortress.sh ... junit .../XXXExtendsGenericAtNestedTuple.test`: ' OK Saw expected exception' / 'OK (1 test)';
  with a flat tuple for one run, then restored: 'Saw wrong failure. compile' / 'Tests run: 1,  Failures: 1,
  Errors: 0'. Row 1158 in record.md (`ledger.py check --rows` fails only its number rule); finding 4 names it.
  Settled by `tests-writing.md`, "How a defect is recorded", 2, and `traits.tex`, "Trait Declarations".
- 6961743cd2: F-268's corrected sentence in record.md names the crash that stays.
- 5f4ef5ece2: REPORT.md section 6 and record.md finding 9 attribute the five programs: they pass under the one
  library on the base too.

No code changed, so nothing was built and no suite run; the report's tables and tracks are those of the
worker's head, on its last code commit c4c80302ad.

## Where I differ from the worker

- Its decision 12, the move of the five programs: right by the list's rule, but its cause is the list's age, not
  this rung.
- Its "not done": nested elements were not measured; they are now, as row 1158.

## Verdict

Approved. The six fixes are the ways fork G1 gives, each test seen failing on the base and passing on the
head; my three commits are corrections of the record and a home-2 test, none contested.
