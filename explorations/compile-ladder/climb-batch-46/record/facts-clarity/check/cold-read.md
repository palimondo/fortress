# Cold read of seven facts

Read: `CLAUDE.md`, the core of the `fortress-repo` skill, and lookups in its `references/` (not `revival-changes.md`, not `sources.md`). Nothing of the record, its history, git or a report. "Not in the skill" below means that a search of those references found nothing.

In "Could not resolve", **concept** is a term that I lack and did not find in the skill. **Wording** is a sentence that is unclear or reads two ways. **Skill disagrees** is a place where the skill, as a worker loads it today, says the opposite of the entry.

## F-665: `TreeCheck` checks the syntax tree after the type check and after the desugaring

**Established:** `fortress compile` looks twice at the tree of a component, once after the type check and once after the desugaring. It asks each node for what the code generator will read from it, and stops the compile at a node that breaks a rule. Rules, among others: an expression has a type; the type is solved, in normal form and in scope; a call holds the declaration that the checker chose; a node's type fits the types of its parts. The message calls itself a defect of the compiler and gives the node's place. The fault lies in the phase that the message names or in an earlier one, not in the user's program and not in the code generator.

**Conditions:**
- `TreeCheck.OPEN` exempts some kinds (a node class with one of its parts, as `If.arm`), each for one rule at one of the two looks, because good programs break the rule there. So a block or a tuple with no type passes at both looks, and a variable reference with no type passes after the desugaring.
- `fortress typecheck`, the checker count and the distance ask only one thing: whether a node is left that a phase should have replaced. An api is asked only that too, also in a compile.
- What OVERLOADREWRITE makes is not looked at.
- A type that is well formed, but wrong in the same way at every node, passes.
- Walk has no such check.
- An ascription is dropped after the type check. So the code of a block, an `atomic` expression or a call under an ascription can leave a value at the value's own type, or at the function's own return type, and not at the ascribed type. The type that the code really left is what `CodeGen.compile` returns.

**Consequence:** On this message, repair the phase that wrote the node, not the reader of the node and not the program. Build blocks, tuples and variable references with a type; the three factory calls named leave it out. A compile that passes does not prove the node right, since blocks, tuples and references are exempt. In the code generator, take the type of a value from what `CodeGen.compile` returns, not from the node's type. A clean count or distance says nothing about these rules.

**Evidence:** the refusals, observed on small trees in the unit test `TreeCheckJUTest`; the programs that must pass, in four compiled tests; the rest read in the code. Two report sections, and one for the ascription.

**Could not resolve:**
- "The choices a later worker would get wrong: to guard against a missing or raw type where it is read, and not to repair the phase that wrote it; to make a node with ...; and to read a node's type as ...": wording. The list gives the wrong choices, but its form is that of instructions, and "and not to repair the phase that wrote it" can be taken as the advice, the reverse of what is meant. I settled it by the sentence on the message, which blames the phase. This is the entry's most costly misreading.
- "raw type": concept, not in the skill. Perhaps a type not yet in normal form, or not yet solved.
- "normal form" of a type: concept, not in the skill. I do not know which form that is.
- "wrote the node wrong, and not the program and not the code generator": wording. For a moment, it reads as if the phase had written the program. Meant: neither the program nor the code generator is at fault.
- "called by `DesugarPhase.java`, and for the nodes that are left by the checker's own step `leftover`": wording. Either `leftover` calls the check for the nodes that are left, or the check is called for the nodes that `leftover` leaves. I take the first, from F-42.
- "leaves a value at the value's own type", "leaves one at the function's own range": wording, the code generator's jargon. I take "leaves" as "puts on the JVM's stack", and "range" as "return type".
- "so a clean run of them says nothing of the other rules, and a compile does": wording. I take: a clean compile does say something of them.

## F-42: the compiled checker goes on after an error

**Established:** The checker is a list of steps (`StaticChecker.STAGES`). An error in one step no longer ends the check of an api or a component: the later steps run too, and all errors are shown, except those that only follow from another. Exceptions: an error in `linking` or `hierarchy` ends the check of that unit, and an error of any later step can keep only the step `leftover` from running. A step that crashes counts as not finished, so the steps that need it do not run. A type check that crashes on one declaration goes on with the others and counts as finished. The crash is told only if no error is shown. An api's errors do not end the check of a component that imports it. The code generator also goes on, from one refused declaration to the next, and throws all its refusals together. A link compiles every component, also after a refused one.

**Conditions:**
- Three kinds of error are hidden as follow-ups: (1) an error of the overloading, export or variance check about a declaration that an earlier error refused, or about one whose header reaches a refused type; (2) an ambiguous call whose declarations the overloading check refuses; (3) any error of a component where it uses a declaration refused in an api.
- An error of the parse, the name binding or the grammars ends the work on a component, and in an api the whole command.
- The code generator stops in a body at its first refusal, and makes no code for a unit with a checker error, so its refusals show only once the check is clean.
- Members are matched by name alone, so an unrelated error can be hidden by a refused method of the same name in another type.
- After a variable with no written type and a refused value, the rest of the block is not checked.

**Consequence:** Do not add an early exit after an error. A new step is a row in `STAGES`, and its name goes into `COMPARING` if it compares declarations. After the errors shown are repaired, new ones can still appear: hidden ones, unchecked statements, the code generator's refusals. Three choices are a worker's and still open for the curator: what counts as a follow-up, that a type check's error shows although an ill-formed header may have caused it, and that a crash is hidden beside an error.

**Evidence:** `XXX` tests in `compiler_tests/`, grouped by what each shows; two reports and a skeptic's note. The limit on parse, name binding and grammar errors is only read in the code.

**Could not resolve:**
- "the steps that it needs: some without an error, the others only over": wording. "Over" is used for "finished" just after "the units that it runs over", so I read it first as an unfinished phrase. "A step that dies is not over", four sentences on, settles it.
- "where an earlier error refused a declaration at its place": wording. "Its" can be the later error's place or the declaration's own place. I take: the declaration at which the later error is reported.
- "A member is known by its name alone, so an error whose code calls another type's method of a refused method's name is hidden where the declaration around it names a type that has the refused one": wording. Read three times. "Known" to what (the follow-up filter, I suppose), and "the refused one" is the method.
- "to end the check at an error by hand": wording. I take "by hand" as "with an exit written into the code".
- `COMPARING`: the entry names no file for it. `StaticChecker` or `FollowUps.scala`, I cannot tell which.
- Skill disagrees: `references/compiler.md`, "The count stage", says that the checker checks the component only if no api has an error, and that in each unit it stops at the first stage that finds errors, so the count misses the errors of the later stages.

## F-111: what the checker-count and distance stages run

**Established:** Both stages run the ordinary compiler, through the type check and no further, over the interpreter's library. They use one program, `CheckStages.java`, with the switches and phases of `fortress typecheck` and the library setting `one`. It prints what the checker reports through its listener, and holds no copy of compiler code.

**Conditions:** They check the library, not the tests. One setting differs from a compile: the overloading checker's memo is off in the stages and on in a compile. The counts cannot move by an edit of the specification, the documentation, the test corpora, walk's evaluator and natives, or `explorations/` outside the three folders of the stages.

**Consequence:** After an edit of only those places, the stages need no run. They can need one after an edit of the compiler's phases up to the check, of the library, of the string of a `builtinPrimitive` binding, or of the Java signature of a helper that such a string names. An edit of a glue class needs none. If a stage and a compile disagree on an overloading error, suspect the memo.

**Evidence:** read in the code (`CheckStages`, `Shell.useSettingsOf`, `PhaseOrder.typecheckPhaseOrder`, the two `run.sh`); no run is claimed. One report section.

**Could not resolve:**
- "up to the type check": wording. With or without it. The rest shows that it is included.
- "Compiler code that names walk's classes, such as `SimpleClassLoader`, does not change what the checker reports": wording. `SimpleClassLoader` can be the compiler code or the class of walk that it names. The purpose is not said either; I take it as the answer to "but the compiler refers to walk's classes, so an edit of these could move the counts".
- "One setting differs from a compile's": Skill disagrees, or seems to. `references/compiler.md`, "Natives", lists other ways in which the checker differs from a compile in these two stages: a string that names a glue class does not stop the check there, nor does a declaration with a varargs parameter. If these are differences of the library and not of a setting, the entry does not say so.

## F-100: `ant compileAll` empties no caches folder

**Established:** A build leaves all three caches folders as they are, so one folder can hold the code of several builds. This is harmless for a compile, a link and walk: each entry's name includes the build's stamp, so an entry of another build is not found, and the component is made again when next asked for. `fortress run` compiles nothing, and refuses a program with a part or a Java wrapper from another build.

**Conditions:** After a build that failed, a run compares no builds. After `library-build.sh`, the tree's two folders `caches` and `caches-one` have no name left in `bytecode_cache/` that leads to another build's code, nor the `NAME.parts` folder of such a program, nor a wrapper of another build. The folders grow with each build (two builds: from 42 and 74 MB to 140 and 216 MB, measured once). What empties a folder: `ant cleanCache`, all three; three JUnit classes, the folder that they run with, unless `fortress.junit.reset` is false, as `testFast` sets it. `ant testOnly` on one of these classes empties the tree's own folder.

**Consequence:** An old jar in a folder is no defect of the build. After a changed build, run `library-build.sh` for both libraries, and compile or link your program again; 'Could not load NAME' after that script means only that. Whoever reads a whole folder runs the script first. Do not run `ant testOnly` on the three classes if the tree's caches are to stay. That the script removes the names is a worker's choice, open for the curator.

**Evidence:** a program run after a second build, before and after the script, observed; what empties a folder, read in `build.xml` and the test classes; one unit test and one script test. One report.

**Could not resolve:**
- "the gate's class check": concept, not in the skill under this name. Perhaps `link-check.sh`, which reads every class of a folder's jars, or the comparison of both libraries' class files.
- "It builds P-211, that no step rests on a clean build": wording. "It" and "builds" are odd in an entry about builds. I take: this behaviour carries out decision P-211.
- "so on one of them it empties the tree's own": wording. "Them" is the three test classes, not the folders named just before; the sentence takes a second reading.
- Skill disagrees: `references/build-and-caches.md`, "Building" and "After an edit", says that `ant compileAll` empties `caches` and `caches-one` when the implementation changed, and prints `Caches <folder> started again, empty`; that `cleanCache` deletes two folders; and `tests-running.md` repeats that the build has emptied the folder. A worker who holds both does not know which one to follow. `local_repository/caches` is not in the skill at all.

## F-673: `fortress run` compares the parts of a program

**Established:** Before the first statement, `fortress run` checks that the program's code, the code of each component that it reaches by name at any depth, and the library's root components were made for each other. They fit if all of these hold: one build, this one, made them, for this run's library; they were compiled against one text of each api and one version of each imported Java class; each fact that one part's code took from another part is what that part publishes now; each component named has code; each Java wrapper called is there and is this build's. If not, the run exits with 1, and prints the message, at most six lines on what does not fit, and the command `fortress link P.fss`.

**Conditions:**
- A linked program is judged by the parts of its link. A later compile of a part does not touch it.
- It can refuse a program that would run: an api changed only in a comment, a numeral coercion with another body and the same value, a missing component that the run would never reach.
- It can let through what it cannot judge: a part compiled while another component was not written or did not pass its check, code made by hand with nothing beside it in the store, builds after a failed build, files that vanish while the run reads them.
- It reads no source, so it does not see that a source is newer than its code (my inference from "reads no source").

**Consequence:** On this message, run `fortress link P.fss`; do not empty a caches folder. If it still refuses after a link, that is a defect to record. That a comment makes an api another one, and the words of the message, are a worker's choices, open for the curator.

**Evidence:** observed in the unit test `ProgramPartsJUTest`, against the prelude, and in `OneLibraryJUTest`, against the one library; read in the code for the comment, code made by hand, the failed build and the vanishing files. Two reports.

**Could not resolve:**
- "the library's root components": concept, not in the skill. I guess the library components that every program needs, whether its classes name them or not.
- "the store": concept, half resolved. The entry points to F-589. I take it as the caches that hold a component's jar.
- "They saw one text of each api": wording, resolved. "Saw" is "were compiled against".
- Skill disagrees: `references/build-and-caches.md`, "Before you believe a result", says "`fortress run` is different. It compares nothing", and "After an edit" says that `fortress run` could join jars of two builds.

## F-348: the class of every component is initialized before `run`

**Established:** Before a compiled program's `run`, the runtime initializes the class of the program's component, and then that of each component whose declarations its classes name, at any depth. It does so in one task on a separate pool of one thread. A component's class initializer makes the values of the numerals that need a coercion call: those whose value is no JVM constant and whose type names no type parameter. Each value is made once and kept in a static field.

**Conditions:** A component that is imported but named by no class is not initialized. Not done there: a numeral at a type that names a type parameter, which is converted at its first evaluation, and a top-level variable's initializer, which runs at the variable's first use, inside the transaction of an `atomic` block that reads it first (R-1751). The cost for imported components at each start is about 30 ms of processor time with the prelude and 130 to 180 ms with the one library.

**Consequence:** Such a coercion runs outside any transaction, and its side effects come before the program's first output. If it raises, the program ends before `run`, and no `try` in `run` catches it. Do not make the initialization lazy, and do not move it onto the program's pool, to save the cost at the start: a coercion that forks can then deadlock, because another worker waits for the class while the initializer waits for that worker's task.

**Evidence:** three compiled tests, named with what each shows; the deadlock at four threads, observed; an imported component's raising coercion under a `try`, observed with no test. `NumeralCoercionSpawnImported` is no guard: it passes under the lazy design too. Reports for the detail and the cost.

**Could not resolve:**
- "runs the numeral coercions of the component": wording. Either the coercions that the component declares, or the coercions at the numerals that stand in its text. I take the second, from "a numeral's one value at its place" and `references/compiler.md`, "What the code generator does".
- "root task": concept, not in the skill. I take it as the first task given to a fork/join pool.
- "passes also where the imported component waits for its first use": wording. It took me a second reading to see that this is the rejected design, and that the sentence says that the test proves nothing here.
- Whether the first use of a top-level variable inside a transaction (R-1751) is a defect or the rule: not said.
- Skill disagrees: `references/compiler.md`, "What the code generator does", says that an imported component's class is initialized only at its first use inside `run()`, calls that a defect (R-1797), and cites F-348 itself for it.

## F-663: for which declarations an import's alias works

**Established:** After `import A.{ Bar => Car }`, the alias `Car` works on both paths if `Bar` is a type or an object without parameters. If `Bar` is a function or an object with parameters, it works under walk only; compiled, the program compiles and then dies when it runs (R-1775). If `Bar` is a variable or an operator, it works on neither path, because the alias binds nothing (R-1181). The specification has the alias replace the declared name, so each of these is a defect.

**Conditions:** The compiled result for types and objects was tried against the one library only; nothing is known for the prelude. On both paths, a type cannot be used by its alias if another import, the library's included, offers the type's own name (R-1777). And an aliased function can still be called by its own name, so such a call stops if the importing unit declares a function of that name at the same parameter type (R-1779).

**Consequence:** In a program for both paths, use an alias only for a type or an object without parameters whose own name no other import offers. Import functions, objects with parameters, variables and operators by their own names. A failure of these kinds is known and has a row. A clean compile does not show that an aliased function works, so run it.

**Evidence:** two tests under `tests/`, one on both paths and one under walk, and the expected failures of the rows; the alias of a variable and the compiled `Car(4)`, in runs that no test holds. One report. The specification's section is named.

**Could not resolve:**
- "A type is refused by its alias where another import offers the type's own name": wording. It can read as if the alias refused the type. I take: the use of the type under its alias is refused.
- "a call of that name stops": wording. The entry does not say whether a static error stops it before the run or a failure during the run, nor with which message.

## Summary

| Entry | Verdict |
|---|---|
| F-665 | understood; the list of wrong choices can be read as advice; "raw type" and "normal form" unknown |
| F-42 | understood; "only over", "at its place" and the sentence on a member known by its name are hard; the skill says the opposite |
| F-111 | clear, but for the sentence on `SimpleClassLoader`; the skill lists more differences from a compile |
| F-100 | clear, but for "the gate's class check"; the skill says the opposite |
| F-673 | clear, but for "the library's root components"; the skill says the opposite |
| F-348 | clear, but for "the numeral coercions of the component"; the skill says the opposite and cites this entry |
| F-663 | clear, but for "refused by its alias" and how the call "stops" |
