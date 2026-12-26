<!-- The check of the chunk "check" (F-665, F-42, F-111, F-295, F-100, F-673, F-348, F-233, F-261, F-663): each rewritten line against the old one, the code, the reports and the cold reader's answers, with the failures by class, their wording, what each text adds, and three questions that small runs settled. Read on `main` at `f65be402a1`. -->

# The check of the chunk "check"

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`. "C5" is the claim's number in `plan.md`. Each proposed wording says what its source says; the source stands beside it.

| Entry | Fidelity | Comprehension | Coverage | Rule |
|---|---|---|---|---|
| F-665 | pass | wording, 3 sentences; two terms | pass | one mark missing |
| F-42 | one limit too narrow, settled by a run | wording, 6 sentences | pass | two marks missing |
| F-111 | one inference given as read in the code | wording, 3 places | pass | pass |
| F-295, removed | - | - | pass; one reason in its note is wrong | pass |
| F-100 | one new sentence says too much of one test class | wording, 2 places | pass | pass |
| F-673 | pass | one term; one pointer comes late | pass | one mark missing |
| F-348 | reads as if the curator had decided the moment | wording, 2 sentences; one term | pass | the same mark |
| F-233, removed | - | - | pass | pass |
| F-261, removed | - | - | pass | pass |
| F-663 | right, and now narrower than what is known: settled by a run | wording, 1 sentence | pass | pass |

**The mechanical checks** print nothing: no opening holds a number, and there is no file with rows. The seven lines of `proposals.apply` are those of `clean.txt`, word for word. No new line holds a line number, a state word, a skill's name or a list of bare numbers.

## What small runs settled

Compiled path, the prelude, the tree's own build at `f65be402a1`, `FORTRESS_THREADS=1`, in a copy of the tree's caches folder in my scratchpad, which is deleted. Nothing in the repository was written.

1. **F-42, what an error before the check ends.** `fortress link` of a program that has a type error of its own (`n(): ZZ32 = "text"`) and imports one api:

   | the fault in the other unit | what the link tells |
   |---|---|
   | component, a body: `do x + end` | the syntax error, and the program's type error |
   | component, a body: a `do` without `end` | the same two |
   | component, a body: `nosuch(x)` | 'Variable nosuch is not defined.', and the program's type error |
   | component, an import statement: `import B1.{...` without its brace | the syntax errors of that file **alone** |
   | api: a syntax error | the syntax errors of that file alone |
   | api: `b(x: NoSuch)` | 'NoSuch is undefined.' alone |

   So the new sentence holds but for a component's import statements. They are read while the graph of the units is made (`GraphRepository.addComponentGraph`, `readCUFor`, `Parser.importCollector`), which is before the `try` in `refreshGraph`.
2. **F-663, the alias against the prelude.** A program that does not import `FortressLibrary`, with `import Al.{ Bar => Car, Lone => Single }`, a trait and an object without parameters. It uses them in an `extends` clause, as parameter types and as a value. `link` exits 0, and the run prints `bar`, `lone`, `single`, `barbar`. So the alias of both works against the prelude too. The program:

       component AlUse
       import Al.{ Bar => Car, Lone => Single }
       export Executable
       object Yes extends Car
         twice(): String = sure() || sure()
       end
       told(c: Car): String = c.sure()
       kind(s: Single): String = "single"
       run(): () = do
         println(told(Yes))
         println(told(Single))
         println(kind(Single))
         println(Yes.twice())
       end
       end

   `Al` declares `trait Bar` with a method `sure(): String` that answers "bar", and `object Lone extends Bar`, whose `sure` answers "lone".
3. **F-449, outside the chunk.** `explorations/compile-ladder/plan-39/probes/owed-rows/TwoGenericPostfixUse.fss`, compiled alone, then run:

       The parts of TwoGenericPostfixUse do not fit together, so it is not run.
         TwoGenericPostfixUse needs TwoGenericPostfixApi, which is not compiled.
       To compile what has changed and to link the program again:  fortress link TwoGenericPostfixUse.fss

   Exit 1, before its first line. Linked, it prints `REACHED`, `3`, `4`. So F-449's opening, its message 'Unable to read serialized data for' and its sentence "stops after its first line" are false today, as the assessor and the writer read it. F-673 is right.

## F-665

**Fidelity: pass.** Each sentence holds in `TreeCheck.java` (the class comment, `Rule`, `OPEN`, `refuseLeftNodes`), `DesugarPhase.checkTrees`, `STypesUtil.assertAfterTypeChecking`, `PhaseOrder.typecheckPhaseOrder` and `compilerPhaseOrder`, and `CodeGen.compile`, which answers a `Left`.

**Comprehension.** The cold reader has the source meaning everywhere, but by a second reading at three sentences.

- *Wording, the costliest.* "The choices a later worker would get wrong: to guard against a missing or raw type where it is read, and not to repair the phase that wrote it; ..." has the form of advice, and he saw that it can be taken as the reverse. Proposed: "Three things look right and are wrong. A guard where a type is read that is missing or not in normal form: the phase that wrote the node is to be repaired. A node made with a factory of `ExprFactory` that leaves the type out, `makeBlock(span, exprs)`, `makeTupleExpr(span, exprs)` or `makeVarRef(span, id)`: a compile that passes does not prove such a node right. And a node's type taken for the type of the value that its code leaves." It also does away with "raw type", which no source defines for the reader; the probe's report uses it for a type that is not in normal form ("in normal form, no longer a raw union", its section 1).
- *Wording.* "the phase that it names, or one before it, wrote the node wrong, and not the program and not the code generator". Proposed: "the fault is in the phase that it names, or in one before it, which wrote the node; it is neither in the program nor in the code generator."
- *Wording.* "`compiler/TreeCheck.java`, called by `compiler/phases/DesugarPhase.java`, and for the nodes that are left by the checker's own step `leftover`". Proposed: "`compiler/TreeCheck.java`. `compiler/phases/DesugarPhase.java` calls it at both stages, and the checker's own step `leftover` calls it for the nodes that are left (F-42, the steps of the check)."
- Small: "so a clean run of them says nothing of the other rules, and a compile does" is better as "so a clean run of them says nothing of the other rules, which only a compile asks".
- *Concept:* "normal form" of a type. For every worker, `compiler.md`, with the checker: the form that the checker's `normalize` gives a type, so that two nodes of one type say so alike (`TreeCheck.Rule.NORMAL`, its comment). `concepts.md` lacks it.

**Coverage: pass.** C1 to C9 stand where `proposals.md` says. The limit on what `OVERLOADREWRITE` makes passes the test: whoever changes `OverloadRewriter` would count on the check.

**Rule.** The mark that the writer left out is owed. The entry states as a property that a compile is stopped, and that is the probe's decision 4, "The check runs in every compile and not only at the gate". `resort.md`: "Read the claim's report section for a choice that the entry states as a property, and mark it." The task: whoever wants to shorten a compile has the probe's figure for the check's share before him, and needs to know whether the curator bound it. The writer's own words: "That every compile asks, and not the gate alone, is a worker's choice, which the curator has not decided (`perf-probes/tree-check/REPORT.md`, "10. Decisions", 4)."

## F-42

**Fidelity.**

- *One limit is too narrow, now settled.* "an error of the parse, the name binding or the grammars ends the work on a component, and in an api the whole command (read in the code)". A component's import statements belong to the second half (run 1). Proposed: "An error of the parse, the name binding or the grammars ends the work on a component. In an api, or in a component's import statements, it ends the whole command (observed in links of two components, which no test holds; the grammars, read in the code)."
- Everything else holds. `STAGES` gives the first two steps as the only ones whose error stops more than `leftover`. A cycle through coercions is found by the later step `acyclic` and ends nothing, as the entry has it: only `hierarchy` ends the check. `Check.canRun`, `Check.types` and `checkAlone` hold the two sentences on dying, `FollowUps.without`, `withoutThoseOf` and `Refused.uses` the three kinds and the limit on members.

**Comprehension.** The reader has the meaning, but read six sentences two or three times.

- *Wording.* "each with the units that it runs over and the steps that it needs: some without an error, the others only over", and then "A step that dies is not over, ... is over". "Over" has two meanings within one line. Proposed: "Each says which units it checks and which steps have to come first: some must have found no error, the others must only have come to their end." And: "A step on which the checker dies does not come to its end, so no step that needs it runs. But a type check that dies on one declaration checks the others and comes to its end."
- *Wording.* "where an earlier error refused a declaration at its place". Proposed: "where an earlier error refused a declaration that it compares, or a type that the header of such a declaration names, at any depth" (`Refused.remaining`, `reads`).
- *Wording.* "A member is known by its name alone, so ...". Proposed: "These rules know a member by its name alone. So an error whose code calls the method `size` of one type is not shown where the `size` of another type is refused and the declaration around the error names that other type" (`Refused.uses`; `size` is an example).
- *Wording.* "to end the check at an error by hand". Proposed: "to write an early return that ends the check at an error".
- *Wording.* "its name goes into `COMPARING`". Proposed: "into `StaticChecker.COMPARING`".
- The skill says the opposite: `concepts.md` has the lines.

**Coverage: pass.** C1 to C13 stand; the 13 tests are all there, each in the right group by its own first comment.

**Rule.**

- Two more of the probe's decisions stand in the entry as properties: "throws all its refusals at the end as one exception" (decision 1; the other way prints them as `File X has N errors.` and changes every test with `compile_exception_*`) and "A link compiles every component, also after a refused one" (decision 6). `proposals.md` names 2 to 4 and does not say why not these. Add to the mark: "that the code generator's refusals come as one exception; and that a link goes on after a refused component". The curator was told that a compile shows all errors at once, and of neither of these.
- The opening holds two things, that the check goes on and that follow-ups are left out. I pass it: they are what all claims of the entry share, which errors one compile tells, and both words are what a search uses.

## F-111

**Fidelity.** "so it can be the reason where a stage and a compile differ on an overloading error" stands under "Evidence: read in the code". It is inferred. F-43 has: "no run has shown a hit that this makes wrong", and the count gave the same errors with the memo on and off in one run. As it stands, a reader stops at the memo. Proposed: "so it could be the reason where a stage and a compile differ on an overloading error, though no run has shown that". The rest holds (`CheckStages`, `Shell.useSettingsOf`, both `run.sh`).

**Comprehension.**

- *Wording, the opening.* "up to the type check". With or without it? And F-42 calls one step of the check by that name, so it can read as if the overloading and the export check were left out. Proposed: "**The checker-count and distance stages run the compiler as it is, as far as its static check, over the interpreter's library.**" (`CheckStages.java`, its header: "the compiler's phases as far as its check").
- *Wording.* "One setting differs from a compile's". The reader set the skill's list of differences against it (`compiler.md`, "Natives": a glue class's name and a varargs parameter do not stop the check there). The first comes of the library that is checked, and of no setting (F-298); for the second I looked no further. Proposed: "One setting differs from those of a compile against the same library".
- *Wording.* "Compiler code that names walk's classes, such as `SimpleClassLoader`". Proposed: "Some compiler code names walk's classes, as `compiler/environments/SimpleClassLoader.java` does; none of it changes what the checker reports."

**Coverage: pass.** C9 is F-296's, and the repoint of its words is right, "`compile`" being no setting of the stage any more. C10's comparison and C11's tests change no decision. The one skill line that cites the entry (`coordinator/references/sources.md:210`) means C2, which stays.

## F-295, removed

**Coverage: pass.** C1 and C2 are in F-53, as it stands today. C3, C4 and C5 are in the headers of `check-stages/CheckStages.java`, `distance/table.py` and `distance/run.sh`. No live file cites the entry (skills, tests, tools, PLAN, queue, FACTS, POSITIONS searched).

One reason is wrong, and the removal stands without it. `proposals.md` says for C5 that F-53 names a table with no total as a fault that turns the gate red. F-53 says that of the count stage. For the distance, `compare.sh` prints 'DISTANCE NO TABLE' and exits 0. What C5 is for stands in the table's own row, `none:` with the reason, and in `run.sh`'s header. In the note of `proposals.apply`, "and what the `#crash` row and a table with no total mean" is to read "and what the `#crash` row means".

## F-100

**Fidelity.** One new sentence says too much: "`ant testOnly` names no folder, so on one of them it empties the tree's own". `OneLibraryJUTest.suite` answers a single failing test, before it comes to `resetRepository`, unless `FORTRESS_LIBRARY=one` is set; then the folder is `caches-one`. Proposed, which also clears "them": "`ant testOnly` names no folder. So a run of `CompilerJUTest` or `LibraryJUTest` by it empties the tree's own `caches`, and one of `OneLibraryJUTest`, which needs `FORTRESS_LIBRARY=one`, its `caches-one`." The line for the skill writer in `concepts.md` needs the same condition. The rest holds (`library-build.sh`, `others`; `build.xml`, "The caches and the implementation", `cleanCache`, `testOnly`, `fastTrack`; the report's sections 3 and 5).

**Comprehension.**

- *Wording.* "as the gate's class check does": the reader could not say which step. Proposed: "as the gate's class check does (`explorations/coordinator/tools/class-check.py`)".
- "It builds P-211" is the form that the rules give; the reader resolved it.
- The skill says the opposite in five places: `concepts.md` has them. I read each, and each is false as listed.

**Coverage: pass.** C9 is F-589's. For `global.map` the skill already says that the linker writes it anew. C12: a folder of the main tree holds an old `implementation.stamp` today, and nothing reads it, so whoever finds one does nothing with it.

## F-673

**Fidelity: pass.** `ProgramParts.judged`, `part`, `published`, `misfit`; `NativeWrappers.fits`; `MainWrapper.main`. "And reads no jar" is rightly out (`ProgramParts.names` reads it where no `.asked` lies there). Run 3 shows the message, a missing component and the exit code.

**Comprehension.** The reader has all of it.

- *Concept:* "the library's root components". For every worker, `build-and-caches.md`: the components of the library's root apis, on which every unit depends whether it names them or not (F-589). `concepts.md` lacks it.
- Small: "in the store" is used one sentence before its pointer. Put "(F-589, the store)" at "Code with nothing beside it in the store".

**Coverage: pass.** C6 stands in the comment at `ProgramParts.code` and in its test; the last limit but one of C8 in F-589.

**Rule.** The mark leaves out the probe's decision 2, "A missing part is refused, if the code names it", which the entry gives as a limit: "where the run would never come to a missing component". Proposed: "A worker's choices, which the curator has not decided: that a comment makes an api another one; that a missing component is refused also where the run would not come to it; and the words of the message (`perf-probes/facts-fields/REPORT.md`, "4. Decisions", 4, 2 and 3)."

## F-348

**Fidelity.** "The choice a later worker would get wrong: to initialize a component at its first use" and "It builds P-176, a numeral's value made once, as the class loads" let a reader conclude that the curator decided the moment before `run`. P-176 has the field "filled when the class loads"; it does not say that every component's class loads before `run`. That is decision 3 of `compile-ladder/rung-numeral-leftovers/REPORT.md`, "R-979 is repaired by initializing every component class of the program at the start, in the root task", with four ways not taken. The curator was told of its cost (`CLIMB-BATCH-46.md`, "Decided without you", 5), and item 722 of the queue has: "No word of his on this case is on record." Proposed, after "as the class loads.": "That all these classes load before `run`, and not each at its first use, is a worker's choice, which the curator has not decided (`compile-ladder/rung-numeral-leftovers/REPORT.md`, "11. Decisions", 3)." The same sentence is the mark that the rule asks for.

The rest holds: `FortressExecutable.initializeInRootTask` and its comment; `ProgramParts`, its constructor; the review's 1.2, where the program was run at four threads; the cost from `start-time.txt`, 30 to 32 ms and 126 to 180 ms; `NumeralCoercionRaisesCompiled`, which has no `try`.

**Comprehension.**

- *Wording.* "A component's class initializer runs the numeral coercions of the component" reads two ways, the coercions that it declares or those at its numerals. Proposed: "A component's class initializer converts the numerals that stand in the component's source: where a numeral's value is no JVM constant and its type names no type parameter, it runs the coercion once, for a static field (F-347, a numeral's one value at its place)."
- *Wording.* "`NumeralCoercionSpawnImported` passes also where the imported component waits for its first use". Proposed: "`NumeralCoercionSpawnImported` shows nothing of this: it passes also where the imported component is initialized at its first use, since its coercion's work is too short."
- *Wording, small, the opening.* "that it uses before `run`" can be read together. "**Before `run`, a compiled program initializes the class of every component that it uses, in a root task on a pool of one thread.**"
- *Concept:* "root task", listed in `concepts.md`. The skill says the opposite and cites this entry (`compiler.md:240`), also listed.

**Coverage: pass.** C2 and C4 stand in the code's comments. No live file cites the entry for either; `sources.md:1445` and `:1456` cite it for what stays, and `:1445` is true again.

## F-233, removed

**Coverage: pass.** I looked for a task in which a worker would decide otherwise: a change of `SLetFn` (the three tests hold it) and a local function written without its return type (the compiler accepts it, or says 'reference cycle', as `XXXLocalFunctionRecursiveUntypedReturn` pins). None. No live file cites it.

## F-261, removed

**Coverage: pass.** F-331 has that `unsigned` keeps the bits, F-132 that `^` raises where the result does not fit, F-263 that a power takes an exponent of any integer type. So nobody converts an exponent by `unsigned`, and whoever does has the rule. The old opening was too wide, as the note says (the comment at `powerCount32`). Both repoints are examples of an argument, and F-263 serves there.

## F-663

**Fidelity: right as written, and the limit falls.** "compiled, that was run against the one library alone" was true of the reports. Run 2 shows both cases against the prelude. The limit then changes no decision, and the kinds of evidence say what no test holds. Proposed, for the body: "For a type and for an object without parameters it works on both paths." For the evidence: "observed in the tests `tests/ImportAliasTypeWalk`, on both paths, compiled against the one library, and `tests/ImportAliasFunctionWalk`, under walk, and in the rows' expected failures; the alias of a type and of an object without parameters against the prelude, the alias of a variable and the compiled `Car(4)`, in runs that no test holds". The rest is right against R-1775, R-1181, R-1777 and R-1779 as they stand.

**Comprehension.**

- *Wording.* "A type is refused by its alias" can read as if the alias refused it. Proposed: "The use of a type by its alias is refused where another import offers the type's own name, the library's import among them (R-1777)."
- How "a call of that name stops" is the row's to say: walk at its run, 'undefined variable', the compiler 'apparently malformed overload set' (R-1779). No change.

**Coverage: pass.** C1 to C8 stand. The closed rows' numbers are rightly out of the section's name.

## What the new texts add

The lengths are in characters, the whole line, and in brackets the opening.

| Entry | Old | New | What is added | The test |
|---|---|---|---|---|
| F-665 | 2173 (229) | 3152 (205) | what a kind is; the untyped nodes that pass, with the choice; what `typecheck`, the count and the distance ask; what `OVERLOADREWRITE` makes; the kinds of evidence | each passes, and holds at its source |
| F-42 | 2815 (220) | 3652 (158) | the two steps that end the check; what `leftover` is; the type check that dies on one declaration; "All other errors are shown"; three choices marked; the groups of the tests | each passes; the limit on the parse needs the repair above |
| F-111 | 1755 (164) | 1753 (118) | the memo; what an edit of a binding, a helper or a glue class can move | both pass; the memo's sentence needs "no run has shown" |
| F-295 | 1042 (121) | removed | | |
| F-100 | 2396 (114) | 2379 (107) | P-211; the failed build; `ant testOnly`; one choice marked | each passes; `ant testOnly` needs its condition |
| F-673 | 2662 (127) | 2878 (143) | F-629; what is observed and what is read; two choices marked | each passes |
| F-348 | 2553 (126) | 3202 (126) | why one thread; the choice that it warns of, with the program that never ended; P-176; the route; the kinds of evidence | each passes; P-176 needs the mark beside it |
| F-233 | 536 (79) | removed | | |
| F-261 | 320 (123) | removed | | |
| F-663 | 1331 (200) | 1458 (111) | the scope of the compiled run | fails the test now, since run 2 |

## For the coordinator

- F-449 is to be corrected, and its opening first (run 3). A run of a program that `compile` alone made is refused before its first statement where the code names a component without a jar; `fortress link` compiles that component. It belongs to no chunk of this run.
- Item 722 of `review-queue.md` still says of a numeral in an imported component "at the component's first use, a defect that rung F of climb batch 46 repairs (R-1797)". It is repaired, as the assessor and the writer say.
- For the skill writer, beside `concepts.md`: `compiler.md`, "The count stage", explains the row `#crash` as "the first crash of the overloading check that the run survived". `checker-count/run.sh` has it as "the first crash of a stage of the check".
