# Rung T of climb batch 42, run 1: task class names that no type can take (R-1499)

- problem: the review of colliding JVM names compiled `TaskObjectName.fss` (an object `task0` beside a forking call) and the compile died 'ZipException: duplicate entry: TaskObjectName$task0.class' (`explorations/reviews/jvm-name-collisions-2026-12-17/generated-names-verified.md:13`); ledger R-1499, `explorations/fortress-gap-ledger.md:1510`
- spec: `task0` is an identifier: a word that begins with a letter and is no reserved word (`Specification/basic/lexical-structure.tex:1399-1404`), and `task` is no reserved word (`:773-794`); `@` is no word character (letters, digits, connecting punctuation, primes, apostrophe, `:350-352`), so no identifier holds it
- precedent: a function expression's class `<component>$fn@<span>`, `NamingCzar.gensymArrowClassName` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1022`), the team's own form
- deviation: the `@` follows the generated word and comes before a number (`$task@<N>`), where the precedent's comes before a span (`$fn@<span>`); none from the specification
- historical: `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java` (the team's `gensymTaskName`, `a874948ac`'s `NamingCzar.java:829-831`)

One launch of the worker worked this rung.

## 1. What changed and why

`NamingCzar.gensymTaskName` named a component's task class `<component>$task<N>` and `makeInnerClassName` a type of the component `<component>$<name>` (`NamingCzar.java:1043-1045`); neither checked the other, so an object or trait `task<N>`, `N` below the component's count of task classes, took a task class's name and the compile died writing the jar (R-1499). The task class's name now holds `@`, which no identifier holds, in its generated part: `<component>$task@<N>` (`NamingCzar.java:995-1006`). R-1488's numbering per component (the shared `int[]` count, `CodeGen.java:314-315`, `:457`, `:476`) and the text `$task` that `ArmInLineJUTest` finds (`compiler/codegen/ArmInLineJUTest.java:85`) stay. `CodeGen.delegate` takes the name where it took it (`CodeGen.java:6938`) and adds the Oxford brackets of a generic task after it (`:6940-6943`), unchanged.

One reader of task class names broke: `compiler_tests/RuntimeOwnOperationsCompiled.test:4` matches a task trace line by `task[0-9]+`. It is the revival's test (`70c26e3fd5`), not the team's. Respelled, its value kept:

    before: run_out_matches=(?s).*Task: [^\n]*task[0-9]+\nTask: RuntimeOwnOperationsCompiled\n.*PASS.*
    after:  run_out_matches=(?s).*Task: [^\n]*task@[0-9]+\nTask: RuntimeOwnOperationsCompiled\n.*PASS.*

Commits: `8789db274b` (the test), `3b9bd727e7` (the name and the respelled line).

## 2. The test, failing and passing

`ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass.fss` with `ObjectNamedLikeTaskClass.test` (`link`, `run`, `run_out_contains=PASS`): an object `task0` with a getter `v` of 7, beside `add(work(3), work(4))`, whose two arguments call a function with a `for` loop and so fork; it asserts 9 and 7 inside, then prints `PASS`. No family of generated-name tests exists in `one_library_tests/` (its 287 files, listed), so the case has a file of its own.

On the base's code, before the edit was built (the worktree at `cc98657cc4`, nothing edited but the test):

    echo 'Expected failure: on the base code the link case is red, its compile dying with java.util.zip.ZipException: duplicate entry: ObjectNamedLikeTaskClass$task0.class, and the run case is red with no PASS (the program has no jar to load); JUnit ends FAILURES!!! with 2 failures of 2 tests'
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/one_library_tests ObjectNamedLikeTaskClass.test

    . link ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass
     UNEXPECTED exception
    java.lang.RuntimeException: java.util.zip.ZipException: duplicate entry: ObjectNamedLikeTaskClass$task0.class
    Failed to satisfy run_out_contains; expected
    Tests run: 2,  Failures: 2,  Errors: 0

After the edit, `ant compileAll` ('BUILD SUCCESSFUL', both caches folders 'started again, empty'), the library order (five compiles, each `rc=0`) and `OneLibraryComponents.test` under `FORTRESS_LIBRARY=one` ('OK (14 tests)'), the last run of the test, after the last change of code:

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh after ProjectFortress/one_library_tests ObjectNamedLikeTaskClass.test

    . link ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass  OK (time = 6541ms)
    . run ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass (1308ms) PASS
    OK (2 tests)

## 3. The readers of task class names, checked

- `RuntimeOwnOperationsCompiled.test` (the trace that a test reads): on the edited code with its line unchanged, red; with the line respelled, green.

      echo 'Expected: ... RuntimeOwnOperationsCompiled red on its run_out_matches, the trace now naming a $task@N class where the regex asks task[0-9]+'
      ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh traceold ProjectFortress/compiler_tests RuntimeOwnOperationsCompiled.test
      Task: fortress.CompilerLibrary$task@0
      Task: RuntimeOwnOperationsCompiled
      Failed to satisfy run_out_matches; expected
      Tests run: 2,  Failures: 1,  Errors: 0

      ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh tracenew ProjectFortress/compiler_tests RuntimeOwnOperationsCompiled.test
      OK (2 tests)

  The trace's line is `getClass().getName()` of the task (`runtimeSystem/BaseTask.java:211-224`, `traceName`, `callerClassName`), so it prints the new name as made.
- The class loader: it finds a class's jar by the top-level name, which stops at the first `$` or at a character that is no Java identifier part (`runtimeSystem/InstantiatingClassloader.java:223-232`), so `X$task@0` lies in `X`'s jar as `X$task0` did; it reads a name as generic by its Oxford brackets (`:295`, `:2536-2537`) and expands the template `<name>⟦⟧` (`:318-345`), whatever stands before the bracket; the mangler escapes `/ . ; $ < > [ ] :` and not `@` (`runtimeSystem/Naming.java:950-958`). Run: the one library's jars hold generic task templates (`fortress/FortressLibrary$task@0⟦⟧.class` with its `.xlation`; templates: two in `FortressLibrary`, three in `RangeInternals`, three in `CovariantCollection`, by `unzip -Z1`), and a probe of a `SUM` and an atomic `for` over `0#40` at four threads, compiled and run on the one library with `-Dfortress.bytecodes.expanded.directory`, printed `780` twice and its expanded jar held the instance the loader stamped: `RangeInternals$\=task@0⟦com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32⟧.class` (295 entries). The `\=` prefix marks a mangled segment; since the mangler escapes no `@`, it comes from the bracket's escaped `/` (read in the code, no comparison run).
- The expanded jar: written and closed with such an entry, read back by `unzip -Z1` (above).
- `ArmInLineJUTest`: read, not run, as the section says: it counts a `NEW` whose type `contains("$task")` (`ArmInLineJUTest.java:85`), which `X$task@0` holds; the gate's misc track runs it.
- The prelude: the review's probe `TaskObjectName.fss`, copied under `tmp/`, compiled and ran on the edited code: 'compile rc=0', then `9`, `7`, 'run rc=0'; its jar holds `TaskObjectName$task0.class` (the object, with its `$RTTIi` and `$RTTIc`) beside `TaskObjectName$task@0.class` (the task).
- No other reader: `grep -rn '\$task\|"task"\|task[0-9]'` over `ProjectFortress/src/com/sun/fortress` finds the maker, `ArmInLineJUTest.java:85` and a comment's example, `BaseTask.java:32` ('Fib$task0 tmp = new Fib$task0(arg);'), now stale (section 9); over the test corpora (`.test`, `.fss`, `.fsi`) it finds only `RuntimeOwnOperationsCompiled.test`.

## 4. Where the fix belongs, and the precedent

The name is made in one place, `NamingCzar.gensymTaskName`, and taken in one, `CodeGen.delegate` (`CodeGen.java:6938`); no other code makes a task class's name (the grep above). The maps name `NamingCzar` for the code generator's names (`explorations/coordinator/map/spec-to-implementation.md:131`); the feature table has no row for task classes.

Precedent: of the four makers of a component's class names in `NamingCzar.java`, the function expression's (`gensymArrowClassName(String, Span, Set)`, `:1021-1027`, `$fn@`) holds a character that no identifier holds; the type's (`makeInnerClassName`, `:1043-1045`) is the identifier itself; the task's held none until this change; the fourth, `gensymArrowClassName(String)` (`:1008-1011`, `$implementation<N>`, a counter of the JVM), holds none and has no caller (`grep -rn 'gensymArrowClassName(' ProjectFortress/src`: the two callers, `CodeGen.java:4992` and `:5148`, take the three-argument form). The desugarer's temporaries carry `Naming.GENERATED`, ✎ (`runtimeSystem/Naming.java:190`), which rung L takes for its prefix. No precedent repaired this defect: `$fn@` is in the conversion's first commit, `5a68404fdf`.

## 5. What the specification settles

`task0` is an identifier and no reserved word (provenance lines), so the program is valid and runs as walk runs it ('Walk prints 9, 7', `generated-names-verified.md:13`). `@` is no word character, so no identifier, and no type's name, holds it. No sentence of `Specification/` names a task class: `grep -rn 'task[0-9]\|\\$task\|task class' Specification --include=*.tex` prints nothing, and `grep -rn '~1499' Specification --include=*.tex` prints nothing. So the change makes no sentence of the specification false.

## 6. Programs run, old against new

- `ObjectNamedLikeTaskClass.test`: base red (section 2), edited code green.
- `TaskObjectName.fss` under the prelude: the base's run is the review's (`generated-names-verified.md:13`, 'duplicate entry'); the edited code's prints `9`, `7`.
- `RuntimeOwnOperationsCompiled.test`: the base passes it (the base's tree passed its gate before it landed); the edited code fails it as written and passes it respelled.
- The loader probe (section 3): edited code only, a new program.

## 7. Checks not run, and why

- The stages: none, as the section says (the edit names a class of the code generator). Files edited, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java` (`gensymTaskName` and its comment only), `ProjectFortress/compiler_tests/RuntimeOwnOperationsCompiled.test` (line 4), `ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass.fss` and `.test` (new). The test file of `compiler_tests/` is beyond the section's list (section 10).
- Whole suites: none; the edit is the code generator's, which the skill leaves to the gate (`tests-running.md`, "When to run a whole suite"). The four-thread atomic runs: not asked; the edit is not near transactions, top-level mutable state or the loader's first load.
- `ArmInLineJUTest`: not run, by the section; the misc track runs it.
- Step 7's list: no program of `ProjectFortress/tests/` declares an object or trait `task<N>` (`grep -rnE '^\s*(value\s+)?(object|trait)\s+task[0-9]'` over `ProjectFortress`, `Library` and the model programs prints only this rung's test), so no program off `suite-compiled.tsv` can pass by this change: the list is empty and nothing ran.
- The demos: the edit is not walk's, a shared phase's or a library's.

## 8. The drift check's places

The diff widens one decision site of the kind "a mangled name or a naming-table entry": the task class's name, made in `NamingCzar.gensymTaskName` alone (`NamingCzar.java:1004-1006`) and taken in `CodeGen.delegate` alone (`CodeGen.java:6938`), which adds a generic task's brackets (`:6940-6943`). Its readers: the class loader by the top-level name and the brackets (`InstantiatingClassloader.java:223-232`, `:295`, `:318-345`), the task trace by `getClass().getName()` (`BaseTask.java:211-224`), `ArmInLineJUTest.java:85` by `contains("$task")`, and `RuntimeOwnOperationsCompiled.test:4` by its regex, now `task@[0-9]+`. No second place makes the name, and no reader in the original tree parses it by another rule. Outside it, the perf probes' JFR breakdown scripts count a frame or an allocation as a task's by the regular expression `\$task\d+` (`explorations/perf-probes/unboxing-sliceH/jfr-breakdown.py:64`, `:150`, `unboxing-sliceH/sites.py:70`, and the older copies in `microgpt-compiled/`, `unboxed-store/`, `unboxing-slice2/` and `unboxing-slice3/`), which `$task@<N>` does not match: on a tree with this change their task samples fall into another category. They record past probes' runs, on trees whose task classes were `$task<N>`, and stay as written; a later profile that reuses one matches `\$task@?\d+` there (the skeptic's finding, `SKEPTIC.md` beside this file).

## 9. Defects and their homes

- R-1499, a type named `task<N>` colliding with a task class: home 1, fixed, asserted by `one_library_tests/ObjectNamedLikeTaskClass`; the gather closes the row with it.
- Read in the code, no run shows it: `NamingCzar.gensymArrowClassName(String)` (`NamingCzar.java:1008-1011`) has no caller and keeps a counter of the JVM, which F-354 forbids for a generated class's counter; dead code, no defect of behaviour, left for a clean-up (section 11).
- Read in the code: the example in `runtimeSystem/BaseTask.java:32`'s comment, `Fib$task0`, now names no class the code generator makes (it makes `Fib$task@0`); a comment, no defect of behaviour, left (section 11).

No new ledger row: no run shows a defect beside R-1499.

## 10. Points to report

- The test, failing on the base with its expected failure echoed, and passing after: section 2.
- The new name as made, and each reader checked: `<component>$task@<N>` (`NamingCzar.java:1004-1006`; the jar entries `TaskObjectName$task@0.class`, `fortress/FortressLibrary$task@0⟦⟧.class`); the class loader, the expanded jar, the task trace and `ArmInLineJUTest`, section 3.
- The drift check's places: section 8.
- Each open row that cites a file I edited, beyond the section's (`ledger.py find --open --all --cites` on each edited file; the two test files have none): rows citing `NamingCzar.java`, each at another declaration, each staying since the rung fixes no row beyond its section's (P-180; fork X3): R-675 (a size beyond its kind, near `:1951`, rung Z's), R-1500 (the lifted coercion's prefix, `:111`, rung L's), R-320 (an api implemented by a component of another name, `:1699-1702`), R-365 (an `if` of two object types as a return, `:1444-1447`), R-339 (a generic at `()`, `:1212`), R-845 (walk's `import java`, `:369-372`), R-995 (a hand-written class's type with two names, `:637-655`), R-1495 (a program's type named like a library's payload class, `:578-581`, a collision of a type with a fixed name, not with a generated one).
- The files I edited, for STAGE_BLIND: section 7. A file edited beyond those named: `ProjectFortress/compiler_tests/RuntimeOwnOperationsCompiled.test:4`, the reader that the new name breaks, respelled with its value kept; reversible.

## 11. Decisions

1. The name `<component>$task@<N>` (fork X14's default). Ways not taken: `<component>@$task<N>`, which would have left `RuntimeOwnOperationsCompiled.test` as written but puts the mark outside the generated word, against the precedent `$fn@` and the fork's "in its generated part"; `<component>$@task<N>`, which loses the text `$task` that `ArmInLineJUTest` finds; `$task✎<N>`, the desugarer's mark, which names a syntax tree's generated names where `@` names generated classes; a check of each type's name against the task classes' names, which reserves names that the specification leaves free (fork X14). Evidence: sections 3, 4 and 5.
2. The broken reader respelled, not kept by another name: `task[0-9]+` to `task@[0-9]+` in `RuntimeOwnOperationsCompiled.test:4`, its value kept (a trace line naming a task class, then the component's root task). Way not taken: a regex that accepts both spellings, which would check less.
3. The test in a file of its own in `one_library_tests/`: no family of generated-name tests is there; the case shows only on the compiled path, so one compiled test and no walk copy (fork X18).
4. `gensymArrowClassName(String)` and `BaseTask.java:32`'s comment left: the section names `gensymTaskName` alone; each is a clean-up with one answer, for a later batch.
5. The commit footer: the skill's (`committing.md`), as the brief says, where the session's reminder named another.

## 12. For the curator

Nothing: no fork or ask remains. Settled fixes not made (for a later batch's clean-up): delete `NamingCzar.gensymArrowClassName(String)` and `implementationCount` (`NamingCzar.java:1008-1011`), which have no caller; correct the example of `runtimeSystem/BaseTask.java:32` to `Fib$task@0`.

## 13. For FACTS

In `record.md`: one entry, and the sentences of F-354 and F-507 that this change makes false, with the words that make them true.

## 14. Commands worked out

- The expanded classes of a compiled run: `JAVA_FLAGS="$JAVA_FLAGS -Dfortress.bytecodes.expanded.directory=$PWD/exp" FORTRESS_LIBRARY=one bin/fortress run P` writes `exp/expanded.jar`, closed when the program exits; list it with `unzip -Z1`.

## 15. Rules for the skills

- A grep for the readers of a generated name must take in the regular expressions of `.test` keys (`run_out_matches`), which name a class by a pattern, not by its text: the section's grep for `$task` and `task<N>` missed `task[0-9]+` in `RuntimeOwnOperationsCompiled.test:4`.

## 16. Overlaps

`NamingCzar.java`: this rung's hunk is `:995-1006` (three lines added), so rung Z's `forKindInt` and `genericDecoration`, below it, move down by three lines; rung L's constant (`:111`) and Z's import (`:101-106`) lie above it. No declaration is shared.
