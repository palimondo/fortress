# Rung L (climb batch 42, `rung-lifted-coercion-name`): the lifted coercion's name

- problem: R-1500, the review of colliding JVM names' probe `CgCoercePrefixCall`, which stops walk, the prelude and the one library before the checker (`explorations/reviews/jvm-name-collisions-2026-12-17/codegen-dispatch-verified.md:38`)
- spec: an identifier is a word that begins with a letter or an underscore and is no reserved word (`Specification/basic/lexical-structure.tex:1399-1405`, "Identifiers"; the list, `:773-794`, "Reserved Words"); no sentence names the prefix (`grep -rn 'coerce\\_\|lifted coercion' Specification --include=*.tex` prints only `%` comment lines)
- precedent: the desugarer's generated names, a prefix, the mark `Naming.GENERATED` and a suffix (`ProjectFortress/src/com/sun/fortress/nodes_util/DesugarerUtil.java:131-133`; the mark, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:190`)
- deviation: none
- historical: `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:111`

One launch worked this rung; the worktree was seeded at its start (exit 0) and holds the branch's build.

## 1. What changed and why

The desugarer lifts each coercion of a trait or object `T` to a top-level function named by `NamingCzar.makeLiftedCoercionName` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1923-1925`), the prefix `LIFTED_COERCION_PREFIX` and `T`'s name. `NodeUtil.isLiftedCoercion` (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:1546-1550`) takes every function whose name starts with the prefix for such a function, and the index builder makes it a `Coercion` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:449-451`), whose constructor casts the return type to a trait type (`ProjectFortress/src/com/sun/fortress/compiler/index/Coercion.java:62-67`). With the prefix `"coerce_"`, a program's own `coerce_Celsius(x: ZZ32): Celsius` stopped both paths before the checker.

The prefix is now `COERCION_NAME + Naming.GENERATED`, `"coerce"` and U+270E, the desugarer's mark for a generated name (`NamingCzar.java:111`). No identifier holds U+270E: the specification's word characters are letters, digits, connecting punctuation, prime characters and apostrophe (`Specification/basic/lexical-structure.tex:349-352`), U+270E is a symbol (category So), and the parser's identifier characters do not hold it (`ProjectFortress/src/com/sun/fortress/parser/Identifier.rats:42-44`, over `parser/Unicode.rats:19` and `:29`, whose ranges skip from `\u2184` to `\u2c00` and from `\u20ef` to `\u302a`). So every lifted name, and no program's name, starts with the prefix, and `isLiftedCoercion` stays as it is. A lifted coercion of `ZZ` is now `coerce✎ZZ`, and the numeral fold's method `coerce✎ZZ№natural` (javap of the rebuilt `default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar`):

    $ javap -J-Dstdout.encoding=UTF-8 -p -cp default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar fortress.CompilerBuiltin | grep coerce
      public static FZZ coerce✎ZZ(FZZ32);
      public static FZZ coerce✎ZZ№natural(FZZ, FZZ, FZZ);
    (16 such methods, none named coerce_; the package of FZZ cut here)

`NumeralCoercionFoldJUTest` spelled the old prefix twice; it reads the constant now (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/NumeralCoercionFoldJUTest.java:57`, `:67`, and its import at `:10`). Two commits: `9e013ca7c4` (the test) and `42c543e49a` (the prefix and the JUnit test's two lines).

## 2. The test, its failure and its pass

`ProjectFortress/tests/OwnFunctionNamedLikeCoercionWalk.fss`, the probe's program with its value asserted: `assert(c.deg, 1005, ...)` after `c: Celsius = coerce_Celsius(5)`. No family of tests of generated names exists in `ProjectFortress/tests/` (a search of its file names and comments for generated, gensym, reserved and identifier found none), so the program is a file of its own. It has no `.test` file: every one of the 176 `.test` files in `tests/` holds a refusal key (`load_exception_contains` 174, `load_err_contains` 5, `load_exception_matches` 3, `load_exception_WIcontains` 1 lines), and a program that runs needs none.

The failing run under walk, on the base's code (the worktree at the base, `cc98657cc4`, with the test not yet committed and no edit made), from the tree's root:

    Expected failure: the harness reports OwnFunctionNamedLikeCoercionWalk red (FAILURES!!!, Tests run: 1, Failures: 1), the program stopped before the checker by 'ClassCastException: class com.sun.fortress.nodes.VarType cannot be cast to class com.sun.fortress.nodes.TraitType'
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-lifted-coercion-name/h1 ProjectFortress/tests/OwnFunctionNamedLikeCoercionWalk.fss
    # harness-one 2026-12-18T15:36:04Z; tree cc98657cc4; ... FORTRESS_THREADS=4; cache empty
    java.lang.ClassCastException: class com.sun.fortress.nodes.VarType cannot be cast to class com.sun.fortress.nodes.TraitType (...)
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The failing compiled half on the base's code, under the one library, from `ProjectFortress/`, with a private caches folder copied from the base build's `caches-one`:

    Expected failure: on the base's code, compiled with FORTRESS_LIBRARY=one, the compile stops before the checker with 'ClassCastException: class com.sun.fortress.nodes.VarType cannot be cast to class com.sun.fortress.nodes.TraitType' and exits non-zero; the run then finds no class
    $ FORTRESS_LIBRARY=one ../explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42 <tree>/tmp/rung-lifted-coercion-name/old-caches-one compile tests/OwnFunctionNamedLikeCoercionWalk.fss    # compile-rc=1
    Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.nodes.VarType cannot be cast to class com.sun.fortress.nodes.TraitType (...)
    	at com.sun.fortress.compiler.index.Coercion.<init>(Coercion.java:67)
    	at com.sun.fortress.scala_src.typechecker.IndexBuilder$.buildFunction(IndexBuilder.scala:450)
    $ FORTRESS_LIBRARY=one ../explorations/coordinator/tools/old-fortress.sh ... run OwnFunctionNamedLikeCoercionWalk    # run-rc=1
    Could not load OwnFunctionNamedLikeCoercionWalk

The passing runs, on `42c543e49a` built (the last change of code):

    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-lifted-coercion-name/h1 ProjectFortress/tests/OwnFunctionNamedLikeCoercionWalk.fss ProjectFortress/tests/CoercionCallRungC.fss ProjectFortress/tests/NumeralCoercionBodyWalk.fss ProjectFortress/tests/NumeralOwnTypeWalk.fss
    OK (4 tests)

    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-lifted-coercion-name/suite-list.tsv - tmp/rung-lifted-coercion-name/suite tmp/rung-lifted-coercion-name/suite-out
    LISTED	2	PASS 2	FAIL 0	LEAVES 0	GONE 0
    (verdicts.tsv: tests/OwnFunctionNamedLikeCoercionWalk.fss one listed PASS; ... prelude listed PASS)

The list held the program twice, under `one` and under `prelude`: it passes compiled on both libraries. It is not added to `explorations/compile-ladder/gate/suite-compiled.tsv` here: it is a new program of `tests/`, which the gate's step 7 tries as a candidate and adds where it passes (decision 4).

The JUnit test that read the old prefix, with the tree's own caches, after the edit:

    $ ant testOnly -DtestPattern=NumeralCoercionFoldJUTest
    [junit] Tests run: 10, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 22.036 sec
    BUILD SUCCESSFUL

## 3. Where the fix belongs, and the precedent

The decision "this function is a coercion that the desugarer lifted" is made from the name, at the prefix's one declaration (`NamingCzar.java:111`), and every reader reads that constant (the drift check, section 8). So the place is the constant, as fork X14 of the batch record has it (`explorations/coordinator/CLIMB-BATCH-42.md`, "Forks the batch takes", X14).

Precedent: the tree's generated names that a program could otherwise spell carry a character that no identifier holds. The desugarer's temporaries put `Naming.GENERATED` between a prefix and a suffix, at its two sites in `DesugarerUtil.java` (`:132` `gensym`, `:140` `gensymFn`); a function expression's class carries `$fn@` (`NamingCzar.java:1018-1024`). In `NamingCzar.java` one other generated name has no such character, the task class's `$task<N>` (`:1001-1003`, R-1499), which is rung T's.

The ways, before the choice (decision 1):

1. The prefix takes the mark, read from its one home, `Naming.GENERATED`: taken.
2. A check of each declared name against the generated ones, refusing `coerce_X`: it reserves names that the specification leaves free (`lexical-structure.tex:1402-1405`).
3. A flag on the lifted declaration in place of its name: a change of the syntax tree's definition (`ProjectFortress/astgen/Fortress.ast`), and walk's `Coercions.java` finds a coercion by its name in the environment (`:56`, `:123`, `:157`, `:253-256`), where no declaration is at hand.
4. `isLiftedCoercion` also testing the declaration's shape (a trait return type, the lifter's span): a program's `coerce_X` returning a trait type would still be taken for a coercion, and walk's lookup by name would still find it.

## 4. What the specification settles

`coerce_Celsius` is one word of letters and underscores beginning with a letter, an identifier (`Specification/basic/lexical-structure.tex:1402-1405`), and is not among the reserved words (`:773-794`; `coerce` is one, `coerce_Celsius` is not). So the program is valid and prints, and asserts, 1005. The specification spells no lifted name: the lifting is the implementation's, so its spelling is the implementation's choice.

## 5. Old against new

- `tests/OwnFunctionNamedLikeCoercionWalk.fss` under walk: the base's code fails (section 2), this tree's passes.
- The same program compiled on the one library: the base's code stops at the compile (section 2), this tree's passes on the one library and on the prelude (step 7's driver).

## 6. Suites and stages

The edit changes Java of a phase that both paths share (the prefix's readers in the index builder and the desugarer) and the code generator, the checker and walk's coercions, so both suites ran once, on `42c543e49a`, after the last edit:

    $ ant testSystem          # 4 shards: 265, 252, 271, 261 tests, 0 failures, 0 errors
    BUILD SUCCESSFUL
    Total time: 7 minutes 31 seconds
    $ ant testQuick           # compiler 2119, library 86, othercompiler 263 tests, 0 failures, 0 errors
    BUILD SUCCESSFUL
    Total time: 12 minutes 40 seconds

The onelibrary track and step 7's whole list are not run, as the section asks; the gate runs them.

The count stage and the distance stage ran once each on `42c543e49a`, the final code, built, with no change of code after their start, and no checker timing (the checker's code does not change; it reads which functions are coercions). Before: climb batch 41's landed tables (`explorations/compile-ladder/climb-batch-41/gate/`).

    $ diff explorations/compile-ladder/climb-batch-41/gate/checker-count.txt tmp/rung-lifted-coercion-name/checker-count-postedit.txt    # no output, rc=0
    #total	0
    #crash	none
    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-41/gate/distance.txt tmp/rung-lifted-coercion-name/distance-postedit.txt
    DISTANCE SAME   0

No site moved: `tmp/rung-lifted-coercion-name/dist-post/errors.tsv` holds only its header line, and the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` holds none.

The build after the edit recompiled every reader: no class of `ProjectFortress/build/` holds the text `coerce_`, and the five classes that held it inlined (`NamingCzar`, `CodeGen`, `NodeUtil`, walk's `Coercions`, `NumeralCoercionFoldJUTest`) hold `coerce✎`; scalac's `NumeralConversion$` (in `CoercionOracle.scala`), which held `coerce_` inlined, now reads the field (`getstatic NamingCzar.LIFTED_COERCION_PREFIX`). Of the 812 jars of the tree outside `tmp/`, none holds `coerce_` (a scan of every entry); 75 hold `coerce✎`.

## 7. Sentences of the specification made false

None. `grep -rn '~1500' Specification --include=*.tex` prints nothing (rc 1). No sentence of the specification, its notes or Appendix I names the prefix or a lifted coercion's name (`grep -rn -i 'lifted coercion\|coerce\\_\|LIFTED' Specification --include=*.tex`, less `%` comment lines, prints nothing). The `coerce_[\T\]` of `Specification/basic/conversions-coercions.tex` and `Specification/advanced-lib/algebraic-constraints.tex` stands only in `%` comments, a function of the team's earlier design, not the lifted name.

Outside the specification, two texts name the old prefix: F-347, "A place of a numeral as written, on the compiled path, is one value, made once." ("the method, `coerce_T№natural` or `coerce_T№point`"), and the skill's `references/build-and-caches.md:133` (its example `coerce_ZZ32`). `record.md` gives both.

## 8. Points to report

1. The test, failing on the base under walk and compiled, with its expected failure echoed, and passing after on each path: section 2.
2. The prefix as made: `NamingCzar.java:111`, `COERCION_NAME + Naming.GENERATED`, `coerce✎`. Each reader of the prefix, each reading the constant: `NodeUtil.java:1549` (`isLiftedCoercion`, which `IndexBuilder.scala:449` and `TypeWellFormedChecker.scala:65` call), `NamingCzar.java:1924` (`makeLiftedCoercionName`, which `NodeFactory.java:2856` and `:2860` call, and through them `CoercionLifter.scala:149`, `:196` and `CoercionOracle.scala:57`), `CoercionOracle.scala:850`, `CodeGen.java:9706`, `:9720`, `:9946`, `Coercions.java:56`, `:123`, `:157`, `:253`, `:256`. None spells it: `git grep -n 'coerce_' -- ProjectFortress/src` prints nothing. The JUnit test's lines, before: `NumeralCoercionFold.coercion(prelude(), "coerce_" + type, false, numbers, components)` (`:56`) and `... "coerce_" + type, true, ...` (`:66`); after: `NumeralCoercionFold.coercion(prelude(), NamingCzar.LIFTED_COERCION_PREFIX + type, false, numbers, components)` (`:57`) and `... NamingCzar.LIFTED_COERCION_PREFIX + type, true, ...` (`:67`); 10 tests, 0 failures after.
3. The count's and the distance's tables after the change, against climb batch 41's: the same, total 0, no site (section 6).
4. The drift check's places. The site that the diff changes is one naming-table entry, the prefix's value; it adds and widens no decision site. The places that decide from the prefix, each reading the constant: `NodeUtil.isLiftedCoercion` (a declaration; for the index builder and the well-formedness check), `CoercionOracle.scala:850` (the checker's numeral uses, a declaration's name), `CodeGen.java:9706`, `:9720` (a call's original name) and `:9946` (a declaration's name), walk's `Coercions.java:253` (an environment's names) and its three lookups by name (`:56`, `:123`, `:157`). Five of them test `startsWith` themselves rather than call `isLiftedCoercion`, each on a name that is no declaration (a reference, a string of the environment), so that predicate does not fit them; they agree since all read one constant. They were so before this rung and the section leaves them (CodeGen's, the checker's and walk's readers, "Not").
5. Open rows that cite a file this rung edits, beyond R-1500 (`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE`): for `NamingCzar.java`, R-675 (`:1951`, the size kinds, rung Z's), R-320 (`:1699-1702`), R-365 (`:1444-1447`), R-339 (`:1212`), R-845 (`:369-372`), R-995 (`:637-655`), R-1495 (`:578-581`) and R-1499 (`:1001-1003`, the task class's name, rung T's); for `NumeralCoercionFoldJUTest.java`, none. Each cites another declaration of the file than the prefix and holds a gap that this change does not touch; each stays (P-180; fork X3: a rung fixes no row beyond its section's).
6. Sentences of the specification made false: none (section 7).

No point holds the push: no step taken cannot be undone or acts against a decision on record.

## 9. Decisions

1. **The prefix takes the mark, `COERCION_NAME + Naming.GENERATED`.** Ways not taken: a check of names against the generated ones, a flag on the declaration, a test of the declaration's shape (section 3). Evidence: fork X14's default; `DesugarerUtil.java:131-133`, `Naming.java:190`.
2. **The mark after the word, `coerce✎T`, by the constants, not a literal.** Ways not taken: `coerce_✎T` or `✎coerce_T`, which work alike, and a literal `"coerce\u270e"`. Evidence: the desugarer's form is prefix, mark, suffix (`DesugarerUtil.java:132`, `:140`); `COERCION_NAME` (`NamingCzar.java:110`) and `Naming.GENERATED` are each the one home of their text, so neither is spelled twice.
3. **`isLiftedCoercion` unchanged.** The section edits it only if the prefix alone cannot make the name one that no program spells; it can (section 1).
4. **The new program is not added to step 7's list in this rung's commit.** Ways not taken: the line `tests/OwnFunctionNamedLikeCoercionWalk.fss	one` added to `explorations/compile-ladder/gate/suite-compiled.tsv`, as the order of work's step 10 says for a program that a change makes pass. Evidence: the section's step 1, "the gate then tries it and it joins step 7's list", and "Nothing else under explorations/"; the driver tries each program of `tests/` added since the base (`explorations/coordinator/tools/suite-compiled/run.sh`, its candidates), so the program joins at the gate, where it passed here under both libraries.
5. **No `.test` file beside the test.** Ways not taken: the `.test` that the section names with the program. Evidence: in `tests/`, a `.test` file holds keys of a refusal at load, as all 176 there do, and a plain program that runs needs none (the skill's `tests-writing.md`, "Where a test goes, and how it passes"); a `.test` with a refusal key would assert the opposite of the case.
6. **One file of its own for the test.** Way not taken: a case in an existing family's file. Evidence: no family of tests of generated names stands in `tests/` (section 2); the coercion files (`Coercion*RungC.fss`) test coercions, and this case is a function that is none.

## 10. Defects and their homes

- R-1500, a program's own function named like a lifted coercion taken for one: home 1, repaired by this change, its assertion in the plain gated test `tests/OwnFunctionNamedLikeCoercionWalk.fss`, on walk and, through step 7, compiled. The gather closes it with that test.

No other defect was measured.

## 11. The reserved points, for the skeptic

- A reader of the prefix that spells it: none (section 8, point 2).
- A cache entry or a jar outside the build that holds the old names: the build emptied `default_repository/caches` and `caches-one` (its log: "Caches <tree>/default_repository/caches started again, empty", and the same for `caches-one`); no jar of the tree outside `tmp/` holds `coerce_` (section 6). A tree's caches filled before this change hold the old names until its build changes the stamp, as every Java edit does.
- A program of the tracks or of step 7's list whose verdict changes: testQuick's three tracks and testSystem's four shards pass (section 6); step 7's list and the onelibrary track are the gate's.
