# Cold read 2: the seven facts of batch 46

Read with `CLAUDE.md`, the `fortress-repo` skill's core and its references except `revival-changes.md` and `sources.md`. Nothing else was opened: no record, no report, no code.

"Could not resolve" separates three things: **concept** (a term that I lack and that the skill does not give), **wording** (a phrase that can be read two ways or that I had to reconstruct), and **against the skill** (the entry is clear, and the skill says something else today).

## F-665, `TreeCheck`

**Established:** A compile checks its own syntax tree twice, once after the type check and once after the desugaring. A Java class, `TreeCheck`, goes over every node of the component and asks whether the node has what the code generator will read from it. At a node that breaks a rule the compile stops, with a message that says 'A defect of the compiler', which of the two phases left the tree so, and where the node is. Named rules: an expression has a type; the type is solved, in normal form and in scope; a call holds the declaration that the checker chose; a node's type agrees with those of its parts.

**Conditions:**
- Components, in a real compile. `fortress typecheck`, the count stage and the distance stage ask only the one rule about left-over nodes (nodes that a phase should have replaced), and an api gets only that rule too.
- `TreeCheck.OPEN` lists exceptions, each a kind (node class plus the part looked at, as `If.arm`) with one rule and one stage. So an untyped block or tuple passes at both stages, and an untyped variable reference passes after the desugaring, though not after the type check.
- What OVERLOADREWRITE makes after the desugaring is never checked.
- A type that is well formed but wrong consistently is not noticed.
- Walk has no such check.

**Consequence:**
- When I see the message, I look for the fault in the phase that it names or an earlier one, not in the user's program and not in the code generator.
- I repair the phase that wrote the node. I do not add a guard in the code that reads the type.
- When I build a node, I do not use the `ExprFactory` factories that leave the type out, and I do not take a passing compile as proof that such a node is right.
- I do not take a node's type for the type of the value that its code leaves: ascriptions are dropped after the type check, so a block or call can leave a value at a narrower type than the node says. `CodeGen.compile` answers the real type.
- A clean typecheck, checker count or distance does not show that the tree is right.
- That every compile runs the check is a worker's choice, still open to the curator.

**Evidence:** Refusals observed on small trees in the unit test `TreeCheckJUTest`; good programs that must pass, in four compiled tests; the rest only read in the code. Detail in two reports.

**Could not resolve:**
- "in normal form" (concept): the entry uses it twice, once as a rule and once in the first trap, and does not say what the normal form of a type is. The skill has no such term. I guess the form to which the checker reduces unions, intersections and aliases. The entry names `TreeCheck.Rule`, where I would look.
- "the type is solved" (concept, small): I take it as "no inference variable is left in it". Not in the skill.
- "which only a compile asks" (wording): `DesugarPhase.java` calls the check at both stages, and the skill lists a command `fortress desugar` that stops after that phase. So that command should ask the rules too, or the sentence means "of these three, only a compile". It does not change what I would do.
- "the function's own range" (wording, small): "range" is the return type here, while in the skill "range" is always `0#n`. The context settles it.
- "No later look asks for what the phase OVERLOADREWRITE makes" (wording, small): "asks for" first reads as "demands". I take it as "nothing checks the nodes that this phase makes".
- The rule about left-over nodes is not in the list of rules, so one meets it first in the Limits. Resolved by reading on.

## F-42, the checker goes on after an error

**Established:** The compiled checker works through a list of steps (`StaticChecker.STAGES`) for each api and each component, and does not end at the first step that finds errors. It reports the errors of the later steps too, but leaves out those that only follow from an earlier error. The code generator does the same over declarations: it collects its refusals and throws them as one exception. A link compiles all components, also after a refused one.

**Conditions:**
- An error of the first two steps, `linking` and `hierarchy`, ends the check of that unit. A later error can only keep `leftover` from running.
- A step that crashes blocks the steps that need it. The type check survives a crash on one declaration. The crash is told only if no error is shown.
- An error in an api does not end the check of a component that imports it.
- Three kinds of follow-up are hidden: an overloading, export or variance error about a declaration that an earlier error refused, or whose header names a refused type; an ambiguous call whose declarations the overloading check refuses; a component's error where it uses a declaration that is refused in an api.
- Errors of the parse, the name binding or the grammars end the work on the component, or, in an api or in import statements, the whole command.
- The code generator makes no code for a component in which the check found an error, and stops a body at its first refusal.
- Follow-ups are matched by a member's bare name, so an independent error can be hidden by a refused member of the same name on another type.
- Statements after a variable without a written type whose value is refused are not checked.

**Consequence:**
- I do not write an early return that ends the check at an error.
- A new step is a row in `STAGES`, and its name goes into `COMPARING` too if it compares declarations.
- After I mend the errors shown, new ones can still appear: hidden follow-ups, statements not checked, code-generator refusals.
- Five choices are a worker's and not decided by the curator, so I do not cite them as decisions.

**Evidence:** Thirteen `XXX` compiled tests, grouped by what they show; the end of the whole command seen in links that no test holds; the grammars' case only read in the code. Detail in two reports and a review.

**Could not resolve:**
- "the parts of a compound api" (concept): the skill has no "compound api". I take it as an api that is made up of other apis. It matters little, since the step's name `linking` is given.
- "or a type that the header of such a declaration names, at any depth" (wording): either the type can stand nested inside another type in the header, as `Box[\List[\T\]\]`, or the types that the named type's own header names count too. The first seems meant.
- "the variance check" (concept, small): named as one step with the overloading and the export. The skill says only that generics are invariant and that `covariant` does not work yet, so I do not know what this step checks today.
- Against the skill: `compiler.md`, "The count stage", says that the checker checks the component only if no api has an error, and that in each unit it stops at the first of its stages that finds errors, so the count misses later errors. The entry says the opposite on both. I would follow the entry, but a worker who reads both meets a contradiction.

## F-111, what the count and distance stages run

**Established:** Both stages run the real compiler, not a copy, up to the end of its static check, over the interpreter's library. One Java program, `CheckStages.java`, drives both, with the settings and phases of `fortress typecheck` and the one library.

**Conditions:** They look at the library, not at tests. One setting differs from a compile: the overloading checker's memo is off in the stages and on in a compile, so it could explain a difference on an overloading error, though no run has shown one.

**Consequence:**
- After an edit only of the specification, the documentation, the tests, walk's evaluator or natives, or `explorations/` outside the three tool folders, the two counts cannot have moved, so I need not run the stages.
- After an edit of a `builtinPrimitive` string in the library, or of the Java signature of a helper that such a string names, they can move, so I run them. An edit of a glue class of walk's cannot move them.
- If a stage and a compile disagree about an overloading error, the memo is one thing to look at.

**Evidence:** Read in the code only (`CheckStages`, `Shell.useSettingsOf`, `PhaseOrder.typecheckPhaseOrder`, the two `run.sh`). Detail in one report.

**Could not resolve:**
- Nothing blocked me. "checker-count" and "distance" are defined in the skill. The entry does not say how the two stages differ, and need not.
- Small gap: the entry lists edits that cannot move the counts, and does not say whether an edit of the code generator or the runtime can. From "as far as its static check" I conclude that it cannot, but that is my inference.
- "One setting differs from those of a compile" (wording, small): it does not say whether `fortress typecheck`, whose switches the stages take, has the memo on or off.

## F-100, a build empties no caches

**Established:** `ant compileAll` leaves the caches folders as they are, so one folder can hold code of several builds. That does no harm to a compile, a link or walk, since the name of each entry holds the build's stamp, so they find only entries of the present build. `fortress run` compiles nothing and refuses a program that has a part or a wrapper of another build.

**Conditions:** Three folders: `default_repository/caches`, `local_repository/caches`, `default_repository/caches-one`. After a failed build, a run does not compare builds. The folders grow with each build. What empties them: `ant cleanCache` (all three), and the three JUnit classes for the folder that they run with, unless `fortress.junit.reset` is false, as in `testFast`. Run through `ant testOnly`, those classes empty the tree's own folder.

**Consequence:**
- I do not take an old jar in a folder for a sign of a failed clean, and I do not empty a folder after a build.
- After a build that changed the implementation, I link my program again before I run it.
- A tool that reads a whole folder needs `library-build.sh` first: it makes both libraries and removes the names in `bytecode_cache/`, the `NAME.parts` folders and the wrappers of other builds from the two folders `caches` and `caches-one`.
- After that script, 'Could not load NAME' means that the program has to be compiled or linked again.
- I do not run `CompilerJUTest`, `LibraryJUTest` or `OneLibraryJUTest` by `ant testOnly` if I want to keep the tree's own caches.
- That the script takes names away is a worker's choice, not decided.

**Evidence:** A run after a second build, before and after the script, observed; what empties a folder, read in `build.xml` and the test classes; sizes measured once; two tests named. Detail in one report.

**Could not resolve:**
- "each name in `bytecode_cache/` that leads to another build's code" (wording, small): a "name" is a link in the folder. The skill says that `bytecode_cache/` holds links to jars, so I could resolve it. Whether the code behind the name is deleted too, or stays and takes disk, is not said outright. "takes the names away" and "the folders grow" suggest that it stays.
- "each component is therefore made again when a compile, a link or walk next asks for it" (wording): it can be read as if `fortress compile P` also makes the library's components again. The skill says that `compile` compiles only P, and that only `link` makes a missing library jar. The entry does not say which command a worker needs.
- "unless `fortress.junit.reset` is false, as `testFast` sets it" (wording, small): `testFast` sets it to false. Clear on a second reading.
- Against the skill: `build-and-caches.md`, "Building", says that at its end the build empties `caches` and `caches-one` if their stamp differs, and prints `Caches <folder> started again, empty`; it repeats this at the table ("a build with a changed implementation empties the caches"), and `tests-running.md` says it of the suites. It also says that `ant cleanCache` deletes both folders, not three. The entry says the opposite.

## F-673, `fortress run` compares a program's parts

**Established:** Before a program's first statement, `fortress run` checks that its compiled pieces were made for each other, and refuses with exit code 1 and a fixed message on standard error if not. The message names up to six misfits and the command `fortress link P.fss`. The pieces are the program's code, that of every component that it reaches through class names, and the library's root components. To fit, they must all be of this build and this library, have seen the same text of each api and the same version of each imported Java class, rest on facts of the other parts that still hold, and be complete, wrappers included.

**Conditions:**
- A linked program is judged by the parts of its own link, so a later compile of one part does not matter to it.
- It can refuse too much: an api that differs in a comment, a numeral coercion with another body and the same value, a missing component that the run would never reach.
- It can judge too little: a part compiled while another component was missing or refused, code made by hand with no files beside it, a run after a failed build (builds not compared), files that vanish while they are read.

**Consequence:**
- When I see 'The parts of P do not fit together', I run `fortress link P.fss`. I do not empty a cache.
- If a freshly linked program is refused, that is a defect to record or repair.
- No refusal does not prove that everything fits.
- Three choices (a comment counts, an unreached missing component counts, the wording) are a worker's, not decided.

**Evidence:** Observed in `ProgramPartsJUTest` against the prelude and in `OneLibraryJUTest` against the one library; four of the limits only read in the code. Detail in two reports.

**Could not resolve:**
- "the library's root components" (concept): neither the entry nor the skill says which these are. I guess the few components that every program needs whether or not its code names them, as those of the library order or `FortressLibrary`. This is the one part of the definition of "the parts" that I cannot fill in.
- "Each fact of another part that a part's code was made for (F-630, the facts that a component publishes)" (wording): the gloss repeats the word "fact" without an example, and in this project "fact" is an entry of FACTS. I take it as details of a component's declarations that other components' code relies on. The only example, a numeral coercion's body, comes later, in the limits.
- "the store (F-589)" (concept, small): the place where the caches keep compiled entries. Resolved by the next paragraph, which names the files that lie beside each part's code.

## F-348, components are initialized before `run`

**Established:** When a compiled program starts, and before its `run`, the runtime initializes the class of the program's component and then of each component whose declarations its classes name, directly or through others. This happens in one task on a pool with one thread. A class initializer runs the coercion of each numeral of that component's source whose value is no JVM constant and whose type names no type parameter, once, and keeps the value in a static field.

**Conditions:**
- A component that is imported but whose declarations no class names is not initialized.
- Not done at that time: a numeral at a type that names a type parameter (converted at its first evaluation) and a top-level variable's initializer (run at first use, inside a transaction if an `atomic` block reads it first).
- The cost at each start is about 30 ms on the prelude and 130 to 180 ms on the one library, for the imported components.

**Consequence:**
- A numeral coercion's side effects come before the program's first output, in no transaction. If it raises, the program ends before `run`, and a `try` in `run` does not catch it. A test must expect that.
- I do not move the initialization to the first use, nor onto the program's pool, to save time at the start: a coercion that forks then hangs the program, since a second thread waits for the class initialization while the initializer waits for that thread's task.
- I do not rely on `NumeralCoercionSpawnImported` to guard this, since it passes with the wrong design too.
- That everything loads before `run` is a worker's choice, not decided. That a numeral's value is made once as the class loads is a decision, P-176.

**Evidence:** Observed in three compiled tests: an imported component, a coercion that forks, a coercion that raises in the program's own component. A coercion that raises in an imported component was observed without a test. The hang was observed at four threads. Cost measured at a named commit. Detail in four documents.

**Could not resolve:**
- "root task" (concept, small): the skill does not have the term. I take it as a task with no parent and no transaction, and the entry's "So such a coercion runs with no transaction" supports that.
- "If another worker took that task" (wording, small): "worker" is a thread of the pool here, and a person or agent three sentences later ("The choice a later worker would get wrong"). The context settles it.
- Against the skill: `compiler.md`, "What the code generator does", says that only the program's own component is initialized before `run()`, that an imported component is initialized at its first use inside `run()`, "F-348; a defect, ledger R-1797". The skill cites this very entry for the opposite of what it now says.

## F-663, an import's alias

**Established:** `import A.{ Bar => Car }` works fully for no kind of declaration, and for some kinds not at all. Types and objects without parameters: works on both paths. Functions and objects with parameters: works under walk; compiled, the program compiles and dies when it runs the call. Variables and operators: works on neither path, because the alias binds nothing.

**Conditions:** Two more limits, on both paths. A type cannot be used by its alias if another import, also the library's own, brings the type's original name. An aliased function's original name stays bound as well, so a call of that name fails if the importing unit declares its own function of that name at the same parameter type.

**Consequence:**
- By the specification the alias replaces the declared name, so all of these are defects with ledger rows (R-1775, R-1181, R-1777, R-1779), and I do not open new ones.
- On the compiled path I do not alias a function or an object with parameters, and I trust no clean compile of one. I alias no variable and no operator on either path, and do not use an alias to avoid a clash with a library type's name.

**Evidence:** Two tests under `tests/`, the type one on both paths (compiled against the one library), the function one under walk, and the expected failures that the ledger rows name. The alias against the prelude, the alias of a variable, and the compiled `Car(4)` come from runs that no test holds. Detail in one report.

**Could not resolve:**
- "a call of that name stops" (wording): not said whether the program is refused before it runs (as ambiguous, or as a duplicate) or dies at the call. Elsewhere the entry separates "is refused" from "dies as the program runs", so "stops" leaves it open.
- "where another import offers the type's own name" (wording, small): the other import can bring the same type or another declaration of that name. I take it as any declaration of that name.
- "the library's import among them" (wording, small): I take it as the import of the library that every program has without writing it. The entry does not say that it is implicit.
