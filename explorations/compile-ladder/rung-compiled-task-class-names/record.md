# Rung T (`rung-compiled-task-class-names`): record lines for the gather

Climb batch 42, run 1. Commits on `wip/rung-compiled-task-class-names`: `8789db274b` (the test), `3b9bd727e7` (the name and the respelled test line). Detail: `REPORT.md` beside this file.

## Findings

1. **A type named `task<N>` no longer takes a task class's name, compiled.** Claim: the code generator names a component's task class `<component>$task@<N>` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1004-1006`, `gensymTaskName`) and a type of the component `<component>$<name>` (`:1043-1045`); `@` is no word character (`Specification/basic/lexical-structure.tex:350-352`), so no identifier, and no type's class, holds it. Conditions: both libraries; the numbering per component (R-1488) and the text `$task` stay. Evidence: `one_library_tests/ObjectNamedLikeTaskClass.test`, on the base 'java.util.zip.ZipException: duplicate entry: ObjectNamedLikeTaskClass$task0.class' and 'Tests run: 2,  Failures: 2,  Errors: 0', after the change 'OK (2 tests)' (`FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh <label> ProjectFortress/one_library_tests ObjectNamedLikeTaskClass.test`); under the prelude the review's `TaskObjectName.fss` compiles and prints `9`, `7`, its jar holding `TaskObjectName$task0.class` (the object) beside `TaskObjectName$task@0.class` (the task). Meaning: a program may name a type `task0`, as the specification allows (`lexical-structure.tex:773-794`, `:1399-1404`); R-1499 closes.
2. **A task trace and a jar name a task class `…$task@<N>`.** Claim: `runtime.printTaskTrace` prints a task's `getClass().getName()` (`runtimeSystem/BaseTask.java:211-224`), so a compiled trace line reads `Task: fortress.CompilerLibrary$task@0`; the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch (`runtimeSystem/InstantiatingClassloader.java:223-232`, `:295`, `:318-345`; `runtimeSystem/Naming.java:950-958` escapes no `@`). Evidence: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh tracenew ProjectFortress/compiler_tests RuntimeOwnOperationsCompiled.test`, 'OK (2 tests)' with its pattern respelled `task@[0-9]+` and red with the old `task[0-9]+`; a probe's expanded jar held `RangeInternals$\=task@0⟦com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32⟧.class`. Meaning: a test or tool that reads a task class's name matches `$task@`; `ArmInLineJUTest`'s `contains("$task")` (`compiler/codegen/ArmInLineJUTest.java:85`) still holds.

## FACTS.md

New entry, under "The harness and the gate" or beside F-507 in "Execution model", as the record pass places it:

- **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:1004-1006`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1043-1045`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1022`). The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Limits: the unused `gensymArrowClassName(String)` (`$implementation<N>`, `:1008-1011`) holds none (read in the code); outside the tree, the perf probes' JFR breakdown scripts count a task's frames by `\$task\d+` (`perf-probes/unboxing-sliceH/jfr-breakdown.py:64`, `:150`, `sites.py:70`, and the older copies beside them), which the new name does not match, so a profile of a tree with this change that reuses one matches `\$task@?\d+` there. Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, sections 1 to 3.

Sentences that this change makes false, with the words that make them true (edit no entry here; the record pass does):

- F-354: "In the code generator (R-1488): it numbers a component's task classes within the component, `<component>$task<N>` from 0 in the order in which it meets them (`NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`), …" becomes "… within the component, `<component>$task@<N>` from 0 in the order in which it meets them …".
- F-507: "… but for a nested later arm at one thread, whose trace names its copy's task class (`$task2` where the arm made a task names `$task1`)." becomes "… (`$task@2` where the arm made a task names `$task@1`)."

## Ledger

- R-1499: the gather closes it with `ObjectNamedLikeTaskClass` (`3b9bd727e7`). No note and no rewrite.
- R-1475: its notes name `$task0` to `$task2` and 'Task: P$task2' as measured at `182e188f7e`; they record that commit's run and stay as written. No change.
- No new row.

## Handover state line

Climb batch 42 run 1, rung T (task class names) on `wip/rung-compiled-task-class-names`: a component's task class is now `<component>$task@<N>`, so an object or trait named `task<N>` no longer collides with it (R-1499; `ObjectNamedLikeTaskClass` red on the base, green after); `RuntimeOwnOperationsCompiled.test`'s trace pattern respelled `task@[0-9]+`; no stage and no whole suite (a change of the code generator's names); no point holds the push.

## Revival change

**The change.** The team's compiler named a component's task classes `<component>$task<N>` (`NamingCzar.gensymTaskName`, `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:829-831` at `a874948ac`), in the form of a type's class `<component>$<name>`, so a program that declares an object or trait named `task0` beside a call that forks did not compile: 'ZipException: duplicate entry: …$task0.class'. The tree names them `<component>$task@<N>` (`NamingCzar.java:1004-1006`), and such a program compiles and runs (`ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass.fss`); a compiled task trace and a jar's entries name a task class `…$task@0`. The reason: `task0` is an identifier and no reserved word (`Specification/basic/lexical-structure.tex`, "Identifiers" and "Reserved Words"), and `@` is no word character, so no identifier holds it, as the team's own class name of a function expression, `<component>$fn@<span>` (`NamingCzar.java:1022`), already used.

**Provenance.** Ledger row R-1499, from the review of colliding JVM names (2026-12-17); the name follows fork X14's default of climb batch 42's record ("the task class takes one in its generated part, `@` as the function expressions' classes have"); climb batch 42, run 1, rung T.
