<!-- The record of climb batch 45: two runs, planned on 2026-12-24 right after climb batch 44's run 2 landed, on the curator's standing go. Run 1 is for the night; run 2 brings the probe session's finished patches after run 1's landing. Pieces of the clean-up of the compiled path whose design is known, with run 2's settled fixes as filler. Run 1 has thirteen rungs. Three more, of run 2, bring a finished patch of the probe session. One stands in reserve. What the batch gives, decides and leaves out; how it is run; and each rung's section, which is its worker's brief word for word. A place that waits for a probe's report stands between two @@ signs, and the generator refuses a section that still holds one. -->

# Climb batch 45

## 1. For the curator

One batch in two runs, run 1 for tonight. It cleans up places of the compiler where one thing is decided several times, and it repairs small defects that the last batch found and whose answer is known. Run 1 has thirteen pieces of work (rungs), which can all start at once. Its list is fixed at the launch.

**Run 2 follows run 1's landing, and nothing of the probe session's work is lost.** It takes the three pieces that the probe session builds as finished patches, once they are ready: the checker keeps the declaration that a call chose, native operations become a node of their own, and a check of the checked tree counts what breaks its rules. None was ready at run 1's launch, and run 1 does not wait for them. The piece on native operations waits for your word as well (point 6 below). The piece in reserve helps to fill run 2's lanes.

**What the clean-up gives**

- **One reader and one writer for the names of compiled classes.** About twenty places take such a name apart as text today. The patch is finished. No name changes.
- **The checker decides five things in one place each,** where two or three places decided them, each in its own way.
- **One order of declarations.** Six places sort declarations today, four by the file's name and two by its whole path, so the folder of a program can change its class files.
- **A task says itself when it begins and ends.** Today each generated task does half of that, and the run time repairs the rest at three places.
- **A kept result knows every switch that made it.** The build drops the classes of a source that is gone. The gate's last step no longer clears a folder between two programs.
- **Every whole-number operation of the library is tested against Java's exact arithmetic,** at its limits. No such test exists. It comes before the code generator writes these operations itself.

**What a programmer gets**

- **Programs that die compiled run:** a parameter of type `()`, an object that holds one pair, a `throw` inside a tuple, a function whose result has a narrower type than it declares, a `typecase` whose branches give two number types.
- **Fewer valid programs are refused:** `(a, b) = if c then (1, 2) else (3000000000, 4) end`; a file whose `extends` clause has another order than its interface.
- **`fortress api` writes an interface that the compiler takes again,** also for a program that can be run. Since the last batch the compiler refuses what the command writes there.
- **Wrong programs are refused:** section 2 has the four kinds.
- **The interpreter** no longer hangs without a word at `import PlusOf.{Foo, opr +}`.

**Decided without you.** Each stands unless you turn it round. One word is enough, also after the landing.

1. **The names of classes keep their spelling.** The patch only brings reading and writing together. The compact names that you asked for, and the question whether they repeat a part by a reference, stay with you (P-194).
2. **A name used as a value is refused where it is a getter of the type around it,** also if a top-level variable has that name. You write `self.v`. The specification says so. Today the program reads the wrong value.
3. **`covariant` on a function's, a method's or an alias's parameter is refused.** It means nothing there, and nothing reads it. No program of ours has it.
4. **A result that is a function or a pair gets a cast where its type is narrower than the declared one,** in the library too. The rung lists each library function that this reaches.
5. **The interpreter gets repairs too,** though this is the compiler's clean-up: the lane would stand empty otherwise.
6. **You said yes to this one on 24 December, at 20:06 UTC, and it comes in run 2.** With the probe session's piece on native operations, the parser no longer rewrites a native binding. The compiler keeps it as what it is until the code is written. How a binding is written in the library, and that it is checked, stays as you decided (P-58). But P-58 also says, in one sentence, that the compiled path rewrites each binding at the parse into an import of Java and a call: that sentence is what the piece ends. It described a step inside the compiler that the coordinator had recommended, and with your yes it is out of P-58.
7. **The numerals of two branches are held together position by position.** In `(a, b) = if c then (1, 2) else (3000000000, 4) end`, `a` becomes a ZZ64 and `b` stays a ZZ32. The specification speaks of the numerals of the branches as a whole, not of positions. This reading follows its own rule for a type parameter, where only the numerals that one parameter takes are held together. By the letter `b` would be a ZZ64 too.

**What it leaves out:** section 5 has each piece with its reason. The largest is the unboxing's own ground: which declaration a call runs, and which methods a class holds. The probe session builds both now.

**Time and tokens,** from what the last two runs took. A rung took 148 minutes of a lane and 1.0M tokens, its worker and its skeptic together; one with a finished patch 139 minutes and 1.1M. What a run has once took 2.3M and 2 hours 15 minutes.

| | rungs side by side | then merge, gate, landing | tokens |
|---|---|---|---|
| run 1, thirteen rungs | 7 h 30 min | 2 h 30 min | about 16M |
| run 2, the three patches | 2 h 20 min to 5 h | 2 h 15 min | about 5M to 6M |
| each round of repair, two last night | | 1 h to 1 h 50 min | about 1M |

A gate after a repair runs only what the repair can change, which shortens such a round. A launch of run 1 at 17:00 UTC so ends between 03:00 and 09:00 UTC.

## 2. How it is run

### The manifest

Climb batch 45, run 1 of 2: the rungs marked "now", N, B, D, O, C, H, V, U, T, X, Q, L and F. Run 2 takes E, J and P after run 1's landing, P by the curator's yes of 24 December, 20:06 UTC (P-58), and K as filler; its block is made again from this record by the same three commands, whose flags then name its rungs. `explorations/compile-ladder/plan-45/manifest/` makes the script's block from this table, the run's intro below, section 4 and `lists45.py`, which holds each rung's one line and its briefing:

    python3 -B lists45.py [--with E,J] [--without H]    every key is one place on this checkout
    python3 -B gen45.py   [--with E,J] [--without H]    writes tmp/manifest45.js
    node check45.js       [--with E,J] [--without H] [--write]

Without a flag the run holds the rungs marked "now". `--with` adds a patch's rung or the one in reserve, `--without` takes one out. Use the same flags for all three. The minutes only order the start.

| when | rung | slug | title | phase | minutes |
|---|---|---|---|---|---|
| now | N | `rung-one-reader-of-names` | One reader and one writer for the compiled names, by four patches | 6 | 60 |
| now | B | `rung-task-set-once` | A task begins and ends in one place, and a draw in an atomic block that runs again | 6 | 95 |
| now | D | `rung-checker-doubles` | Five questions of the checker, each answered in one place | 6 | 100 |
| now | O | `rung-one-order-of-declarations` | One order of declarations, and the run time's table by the library in use | 6 | 65 |
| now | C | `rung-what-names-a-kept-result` | What names a kept result, the classes of a deleted source, and the last step without a cleared folder | 6 | 90 |
| now | H | `rung-helpers-against-a-reference` | The integer helpers against exact arithmetic | 6 | 70 |
| now | V | `rung-void-and-lone-pair-parameters` | Five valid programs that die at a parameter: the void value, a lone pair, a throw, a captured size | 4 | 105 |
| now | U | `rung-results-at-declared-types` | Four results that die at their declared type | 4 | 110 |
| now | T | `rung-numerals-in-joined-tuples` | Tuples out of a branch: the numerals' one default, and a clause's name element by element | 4 | 115 |
| now | X | `rung-export-check-headers` | The export check: a mutable field, the order in a header, a compound api, an untyped parameter | 4 | 85 |
| now | Q | `rung-refused-names-and-kinds` | Four wrong programs refused: a getter's naked name, a name twice, a size as a type, a modifier without a meaning | 4 | 100 |
| now | L | `rung-walk-imports-and-overloads` | Walk: an import that hangs, an imported type of a library's name, and three calls | 4 | 110 |
| patch | E | `rung-chosen-declaration-kept` | The checker keeps the declaration that a call chose, by the probe's patches | 6 | 60 |
| patch | P | `rung-native-operation-node` | A native operation is a node of its own, by the probe's patches | 6 | 60 |
| patch | J | `rung-check-of-checked-tree` | A check of the checked tree that counts, by the probe's patches | 6 | 50 |
| reserve | K | `rung-operator-parameters-and-references` | Four answers of the checker on references and operator parameters | 4 | 105 |
| now | F | `rung-owed-tests-and-api-tool` | The api tool, a refusal that names its method, and tests that are owed | 4 | 60 |

N, E, P and J say `finishedPatch: true`. No rung writes state, brings a step into the gate, lands only with another, or declares a checker count or a crash. No program is known to leave the list of the gate's step 7.

### Which patches come in

At the launch, `git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md` says which branches are "ready to merge". On 24 December at 15:30 UTC none was: `probe/entry` had finished its first piece of three, and `probe/class-plan`, `probe/native-node` and `probe/tree-check` were at work. At 15:50 UTC `probe/native-node` had pushed its piece whole, `5fc277e964` at 15:23 (the node in `Fortress.ast`, `BuiltinPrimitiveRewriter.java` deleted, `NativeTypes.java` and its unit test), but the status file of 15:18 (`8fc8e670c9`) still said running; `probe/tree-check` was not pushed. Neither `probe/entry` nor `probe/native-node` held `1a0e96e513`, the landed code of climb batch 44b, so `take-probe.sh` exits 2 for both until the probe session merges `main`; `probe/class-plan` held it. **Run 1 does not wait for one: E, J and P are run 2's.** At its launch the status file is read again.

- **E** from `probe/entry` (pieces 2 and 3 of the candidates' list), **P** from `probe/native-node` (piece 7), **J** from `probe/tree-check` (piece 6). For each that is ready: `bash explorations/compile-ladder/plan-45/manifest/take-probe.sh E entry`, which writes its patches and its report into this tree, tries them on the head, and names the first that does not apply. Then the places between @@ signs in its section are filled from its report, and the flag `--with` names it.
- **If `probe/entry` is ready with piece 2 alone,** E takes that. Its section then loses the lines on piece 3.
- **E and P together** change one syntax-tree file and what is generated from it. Tried on their state of 14:50 UTC: git stops at three generated files and at nothing else, and the gather makes those again. E and J, P and J, and N with each of the three join without a stop, but that `probe/entry` still has to take in what the repair of the last gate changed in the dotted call.
- `probe/class-plan` brings a comparison and a design. Nothing of it lands before the rung that switches to the plan, which needs E on `main`. It is a later batch's.
- `probe/class-check-gate`, if it is there before the base build, is no rung: it is a tool, and the coordinator merges it as work between batches. It would then guard this batch.
- The probe session's other branches wait for a lane there and will not be ready tonight. After run 1's landing each merges `main` again before it is called ready, those of run 2 first.

**What can move in if a rung leaves run 1 before its start:** K. It is written, builds on nothing here and changes no method of a rung of the run.

### What is refused from now on

Four kinds, all by rung Q, each wrong by the text that its section quotes:

1. A getter's name used without a receiver in the body of its type, where a top-level declaration has the same name; both paths.
2. Two value parameters of one name in one list; both paths.
3. A size, `bool` or `opr` parameter written where a type stands; both paths.
4. `covariant` or `contravariant` on the static parameter of a function, a method or a type alias; compiled.

A search of 24 December over the library, the test folders, the demos and microGPT's three programs found no program that one of the four refuses but the expected failures themselves (`evidence/climb-batch-45-fable-review.md`, "The searches"). It read parameter lists written on one line, a size parameter written as `name: size`, and a type's own getters against the file's and the library's top-level names, so a getter inherited from another file is not covered: where a step refuses a program after all, the rule of "A refusal that hits somebody's program" holds.

### What every agent reads first

This run is climb batch 45, run 1 of 2, of the record CLIMB-BATCH-45.md: pieces of the clean-up of the compiled path and small repairs, on the landed tree of climb batch 44. Each section says what is wrong, what is right, what is known of the place, which files the rung changes and what it must not touch. Line numbers are those of 8e093244db; where the tree differs, find the place by the name that the section gives. A section's steps are independent, unless it says otherwise. Each is a commit of its own.

**No rung designs a new structure** (P-205). Where a section says "read, not tried", the place is known and the repair is a few lines. If a step turns out to need a design, or to be larger than the section says, stop that step, report what you saw, and do the next one.

**A decision in one place** (P-204). A consolidation deletes every copy that it replaces, in the same commit. What a copy did otherwise than the others is named in the report, with the program that shows it, or with the words that no program does. The team's code goes only where its idea lives on in what replaced it (P-210).

**What the probe session changes at this moment.** Another session builds finished patches for the parts below, and this batch's run 2 or a later batch takes them. So no rung edits them beyond what its section says: in CodeGen.java the evaluators of arguments (genParallelExprs, forExprsSerial, evaluateSubExprsAppropriately, evalVarargsArgs, evalArg), the searches for a call's declaration, the seven passes that decide a class's methods, castToTypeBelow, and the type of a typecase; the signature functions of NamingCzar.java and its tables of foreign types; BuiltinPrimitiveRewriter, ForeignJava and FortressMethodAdapter; Fortress.ast and what is generated from it; the getters and setters in DesugaringVisitor. If your repair can only be made there, stop the step and say so.

**A refusal that hits somebody's program.** If a step refuses a program of the library, a test or a demo of the team's, or microGPT, look at that program. Where its right spelling is plain, respell it in the same commit and keep what it checks (P-79); your report gives each line before and after. Where it is not plain, leave the step out of your branch and return the program with its message. Never touch a line of microGPT: there the step stays out. The revival's own tests that break the rule are corrected.

**What this run may decide.** Each step has an answer that the specification, the team's text or a decision gives. If you find that a step needs somebody's judgement after all, leave it out and say what the question is. Nobody answers during the night.

**The checker's speed** (P-148). A rung that changes the checker or the name binding makes its change fast in the same rung: D, T, X and Q, and K if it runs. When the change is right, time the count stage once on the base build and once on your tree, one right after the other. If yours takes several times as long, find out why and mend it. A small difference is noise. A question that the checker is asked again and again gets its answer kept by the rule of TypeAnalyzer.kept (F-235). Which declaration a call runs is kept by its question, QuestionShape in KeptChoice.scala: whatever the choice newly reads needs a place there.

**One JVM compiles many programs** in the gate's last step, and nothing is cleared between two. So a new piece of state belongs to one unit, one jar or one command, and what is written out of a set goes in the order of the declarations.

**No whole suite and no demo.** Your own tests, and the tests that name the thing that you changed. The gate runs the rest once.

**The programs that hold the construct.** When a step changes what the compiler or walk writes, accepts or refuses at a construct, search the gated programs for that construct before the step is called done, and run those that hold it: compiler_tests/, one_library_tests/, library_tests/, tests/ and the list of the gate's last step, explorations/compile-ladder/gate/suite-compiled.tsv. Do so also where you apply a finished patch, and choose by the construct, not by the case in hand. The last batch's two red lines were two of 32 programs with a where clause that nobody had run: two minutes of work, which cost three and a half hours. If a search gives more than some sixty programs, take those that use the construct in the way that you changed, and say in your report which you left.

**The specification** names no gap of an implementation any more, since its cleaning of 24 December. So a step that mends a gap changes no sentence there, unless its section names one. A sentence that states a rule, and that your change makes false, is still yours to report.

**An expected failure** that a section promotes stood red in the last landed gate, so its defect was there on this very code. A promoted test loses its XXX, and its companion ...Link.test goes where the plain test holds its assertion; your report names the test that holds it now.

**For the gather.** The record's section "How the rungs meet" says who edits what in each shared file. No conflict is expected but in the files that are generated from Fortress.ast, and only if both E and P are in the run: take the merged Fortress.ast, run the build, which writes src/com/sun/fortress/nodes/ and scala_src/nodes/FortressAst.scala again, and commit what it wrote. On the merged tree, compiled against the one library and under walk, run a program of your own for each of these places, each where two rungs meet: a function that returns an if of two pairs whose elements are numerals (U, T); an object with one pair as its parameter, made from an if of two pairs (V, U); a getter and a top-level variable of one name in a component that exports two apis (Q, X). And stamp a class whose name holds a slash, a tuple and a size in a program that a task runs (N, B).

### How the rungs meet

No two rungs edit one method.

| file | who edits what |
|---|---|
| `CodeGen.java` | N ten lines that read or write a name; B `generateMainMethod`, `generateTaskCompute`; O `PLACE_ORDER`; U `generateActualMethodCode` after the body, the ends of the two closures' `apply`, `forIf`, `forThrow`; V `addParams`, `initializeInitMethod` with its callers, `genericMethodTakesOneParameter`, `getFreeVars`. E the dotted call (`forMethodInvocation`, `typeVariableMethodOwner`); P `forFunctionalRef`'s native branch; J `forTypecase`, `castToTypeBelow` |
| `OverloadSet.java` | N four lines; O the ends of `ARM_ORDER` and `MEMBER_ORDER` |
| `Functionals.scala` | D `unmetCondition`; T `tupleJoin`, `preDefault`; O `declaredBefore`. E the method call |
| `Misc.scala` | T `met`. E the field read; J the typecase's type |
| `STypesUtil.scala` | O `declaredBefore`. J `assertAfterTypeChecking` |
| `Naming.java` | N from line 628 on; O the table of `bl` |
| `InstantiatingClassloader`, `MethodInstantiater`, `InstantiationMap`, `RTHelpers`, `NamingCzar` | N. P the foreign tables of `NamingCzar` |
| `BaseTask.java`, walk's and the compiled path's, `FortressTaskRunner` | B |
| `GraphRepository.java` | D `namesOpenedType`. P two other methods |
| `CoercionOracle.scala`, `KindEnv.scala`, `TraitTable.scala`, `TypeAnalyzer.scala`, `TypeSchemaAnalyzer.scala`, `OverloadingChecker.scala` | D |
| `DeclarationChoice.scala` | O, the order in `Ranked` |
| `Shell.java` | C `settings`. P two lines elsewhere |
| `build.xml`, `WellKnownNames.java`, `tools/suite-compiled/` | C |
| `ExportChecker.scala`, `ApiTypeExtractor.scala`, `TopLevelEnv.java` | X |
| `ExprDisambiguator.scala`, `TypeDisambiguator.java`, `VarianceChecker.scala` | Q |
| `CoercionDesugarer.scala` | U |
| `NodeComparator.java` | V |
| `ApiMaker.java`, `FortressMethodAdapter.java` (`toImplFFFF`) | F |
| walk: `Driver`, `DesugarerVisitor`, `DottedMethodApplication`, `SingleFcn`, `OverloadedFunction` | L |

### How far each step has been tried

| rung | how far |
|---|---|
| N | finished patches, built and run by the probe; the first fitted to the landed tree at the one place that run 2 had moved, and all four applied there in a scratch index on 24 December; not built there |
| E, P, J | finished patches, once their branches say so |
| B step 1, H | a design on record (`evidence/runtime.md`, T6 and T8); not built |
| the others, F among them | read at the place that the row names; the rung's own test is the trial |

Each defect of V, U, T, X, Q and L but four has an expected failure that stood in the gate of `1a0e96e513`, so it was there on the landed code. The four: R-1712, whose program the record of climb batch 44b ran on that batch's merged code; R-1692, which hangs and can have none; R-1658 and R-1542, whose probes ran on older code.

### Before the launch

1. The curator's go: a standing one since 15:22 UTC on 24 December, for this batch and its runs.
2. **The base.** The specification's cleaning has landed (`0d38731f18`), and `ledger.py landing-check` has no finding. The narrower gate after a repair is on `main` too (`4f72c3fb33`).
3. This branch, `wip/plan-45`, merged, with the Fable review's changes.
4. For run 2: the patches of the probe session that are ready ("Which patches come in").
5. The record landing of climb batch 44b changes rows and PLAN, and no code. The batch can start beside it, but the gather needs the main tree alone.
6. **The disk.** The script asks for 1.5 GB for each rung and 4 GB for the main tree: 23.5 GB for run 1's thirteen rungs. `df` showed 24.7 GB free at 16:05 UTC on 24 December, after a look through old scratch. Worktrees of finished work that could go, once somebody has looked that their branches are pushed: `fortress-sizeprobe`, `fortress-geq`, `fortress-wordprobe`, `fortress-harvest`, `fortress-cacheprobe`, `fortress-checkerprobe`, 3.7 GB together, and `fortress-base44b`, 0.5 GB, once the new base build stands. In the scratchpad `wbgrow`, `wtime` and `scout` hold 2.2 GB.
7. The base build `/home/user/fortress-base45`, the lists, the block, the scenarios, the launch commit: the manual, "Before the launch", with the three commands above.

**If run 1's launch comes late:** after 22:00 UTC leave out H and L. Then the gate still ends in the morning.

### The gate, and what it should show

Against climb batch 44b's (`compile-ladder/climb-batch-44b/gate/`).

- The checker's count 0, the distance 0, no crash. A new row is most likely Q's or X's refusal at a declaration of the library, and then that step should not have been on the branch.
- `testFast` gains `CompiledNameJUTest`, the class of H, and the unit tests of B, C and D. If H finds a wrong helper, its row has an expected failure and its test names the exception, so nothing turns red.
- Step 7 runs without clearing a folder between two programs, by C. A program whose verdict changes there shows a defect of the compiler or of the store.
- Class files. N alone renames: the classes of a generic operator with a slash in its name. B changes every task's class. O can change the order of methods where two files of one component's apis lie in different folders; none is known in the libraries. D changes none.
- The atomic runs and `DrandomScheduleFreeCompiled` are B's main test.

### After the landing

- `rungs.csv`: the phases of the table above.
- `perf-probes/names/REPORT.md`, section 7, "For FACTS": the correction of F-538 and three facts, which N's `record.md` carries.
- PLAN's lists lose the rows that close, "The build keeps the classes of a deleted source", and items 2, 5 and 9 to 11 of climb batch 44's review as far as they landed.
- The places that empty a caches folder: C's report says which are left, each with its reason (P-211).

## 3. What the batch is for

PLAN's next result after climb batch 44 is the clean-up of the compiler, and after it the unboxing (P-33). The candidates' list (`reviews/cleanup-batch-candidates-2026-12-24.md`) orders the clean-up in 18 pieces and three runs. Its run 1 is pieces 1 to 8, and four of these are being built as finished patches now. So this batch takes the pieces that need none of them, and those of the four that are ready.

| piece of the list | here |
|---|---|
| 2, 3 (the entry) | E, if ready |
| 6 (the tree's check) | J, if ready |
| 7 (the native node) | P, if ready |
| 11 (one reader of names) | N |
| 19 (a task's begin and end) | B |
| 22 (small doubles), f6 | D, the checker's part |
| 23 (one order) | O |
| f1, f2 | H, C |
| run 2's settled fixes | V, U, T, X, Q, and L under walk |

What the next step gains. The unboxing's first rung reads one table from one place: N gives it the static argument of a name as a value, H the reference against which an operation written by the code generator is tested, B a task whose generated part holds the work alone, and U and V fewer places where a value stands at a type that is not its own.

## 4. The rungs

The paths of Java and Scala files are under `ProjectFortress/src/com/sun/fortress/`.

### N. One reader and one writer for the compiled names, by four patches

**Wrong today.** The name of a compiled class holds its static arguments as text, `Maybe[T]` in Oxford brackets, and some twenty places take that text apart or put it together, each with its own loop over brackets and commas: 172 lines in 17 Java files. A field that bears the name of the caller's static parameter is renamed with it, NoSuchMethodError (R-1630). A generic operator whose name holds a slash does not load, ClassFormatError (R-1636). And two instances of an object at different operators are one type to a generic declaration, ClassCastException (the probe's D-3).

**Right after.** `runtimeSystem/CompiledName.java` reads a name into a value, its stem, arguments, rest and kind, and writes it back. Every reader but one prefix test asks it, and all code that joins brackets and commas. The spelling stays as it is, so no class file changes but the renamed classes of the operators with a slash. The three programs run.

**What settles it.** P-204, one place for each decision. P-194 asks for one encoder and one decoder first and the compact spelling after: this is the first half alone. The spelling of today is the team's (`Papers/Implementation/TypeMapping.tex`).

**The patches,** four, in explorations/coordinator/evidence/climb-batch-45/N/, in the order of their numbers, with git apply --index, each a commit: 1-one-reader-one-writer.patch, 2-codegen-lines.patch, 3-rows.patch, 4-link-check.patch. The report is explorations/perf-probes/names/REPORT.md: section 3 for what each patch does, section 7 for the rows and defects, section 8 for every place that reads or writes a name, section 9 for this rung's brief. The first patch differs from the probe's by one line, in `MethodInstantiater`, where climb batch 44 had taken a test away: `new BigInteger(onlyArgument(s).text())`. The report asked for that line.

The tests are in the patches: `CompiledNameJUTest`, and in the third `FieldNamedAsStaticParameter`, `GenericOperatorSlash`, which was an expected failure, and `OprInstancesApart`. Put the third patch's test files on first, alone, for the failing run.

**Already shown,** on 04d3f8648b, before climb batch 44's run 2: the byte oracle over 339 jars, 28,251 classes, where 23 jars differ for the two reasons of section 3; 662,174 comparisons of the old readers with the new, no difference; 118 tests of the harness and 50 unit tests; the class check's reports as before.

**Checks left.** Three, since run 2 has landed below the patches: the byte oracle once against the base build, whose jars that differ must be those of section 3, and which `tools/Respell.java -Dslash=true` must then find the same; `tools/DiffNames.java` over the jars of both libraries; and, by reading, the places where climb batch 44 changed the loader and `MethodInstantiater` after the probe was cut: a new line there that takes a name apart as text gets the reader too.

**Must not touch.** The spelling of any name. The three methods of `CodeGen.java` that count a descriptor's parameters by mangling it, `coveredApiCallTarget`, `forwardToMember` and `forwardToPrincipal`, which the report leaves to this rung: later pieces take these methods away. The fifth patch of the probe, the compact spelling, and its question belong to the curator. The suffixes such as $DefaultTraitMethods stay, for the rung that parts the run time from the compiler.

**Files.** `runtimeSystem/`: CompiledName, Naming, InstantiationMap, InstantiatingClassloader, MethodInstantiater, RTHelpers, Flatten, Instantiater; `compiler/`: NamingCzar, OverloadSet, codegen/CodeGen, codegen/VarCodeGen, codegen/ManglingClassWriter, codegen/ManglingMethodVisitor, nativeInterface/SignatureParser, runtimeValues/RTTI, ArrowRTTI, TupleRTTI; `nativeHelpers/stringOps`; `src/Union.java`; explorations/coordinator/tools/link-check/LinkCheck.java, which the fourth patch changes, though rung.md keeps the folder from a rung.

**Points to report.** A class file that differs for another reason than the two of the report. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 1630 and 1636. A new row for the probe's D-4, whose draft stands in section 7 of the report. D-1 is a second route of 365: a note there.

### B. A task begins and ends in one place, and a draw in an atomic block that runs again

**Wrong today.**

1. The task that a worker thread runs is a field, and each generated `compute()` sets it as its first instruction and never puts the old value back (`compiler/codegen/CodeGen.java:752-757`, `:6970-6990`). So `BaseTask.joinIfForked` and both halves of `joinOrRun` save and restore it round every call that can run another task. Five defects came of it, each repaired in its own way (R-876, R-971, R-979, R-1102 and the transactions of bf23583ad7).
2. A draw of `drandom` inside an atomic block that a conflict makes run again draws again, so its value, and every later draw of its task, depends on the schedule, on both paths (R-1471).

**Right after.** 1: `BaseTask.compute()` is written once and is final. It saves the current task, sets this one, calls the generated `body()`, and restores the old one in a finally. The copies in `joinIfForked` and `joinOrRun` go. 2: an abandoned evaluation leaves the task's place in the sequence of draws as it was.

**What settles it.** 1: P-204, and the design of explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md, T6. 2: `Specification/basic/expressions/atomic.tex:91-93`, by which the effects of an abandoned evaluation are discarded, and P-187, by which a draw depends on its task's place.

**What is known.** 1: the classes that write a `compute()` of their own and extend this BaseTask are the generated tasks, the generated main class, `BaseTask.ArmInLine`, which throws, `ArrayStoreJUTest.Task`, and `tests/unit_tests/TestTask` and `TestTask2`. `FortressExecutable.compute` is abstract, with one anonymous class at `:114` that is no BaseTask and stays. Code off the pool has no task: `compute()` keeps the test `thread instanceof FortressTaskRunner` in one place. `enterArmInLine` and `leaveArmInLine` set and restore the field for an arm that has no task object: they stay, and their comments follow. The numbers of the pedigree must not move. T6's second method, `enter(work)`, with the one pool, is not in this rung. 2: read, not tried: `dotProduct` advances in `makeNewRandom` (`runtimeSystem/BaseTask.java:108-111`; walk's `interpreter/evaluator/tasks/BaseTask.java:61-64`). It is kept at the start of a transaction and put back where that transaction is abandoned. A committed one, and a nested one that commits into its parent, keep what they drew. `gamma`, which numbers the tasks that a block makes, has the same shape: look whether an abandoned block's child tasks move it, and treat it alike if so.

**The tests.** 1: no program can see it. What shows it: `DrandomScheduleFreeCompiled`, `ForkByWorkJUTest`, `ArrayStoreJUTest`, the tests that name an arm in line, and the atomic programs of explorations/coordinator/tools/atomic-runs.sh at four threads. The byte oracle's differing classes are the tasks' and the main classes', and nothing else. A JUnit test: a task that another waits for leaves the waiter's current task as it was, also where its body throws. 2: a program that draws inside `atomic` in a parallel loop, sums the draws and compares the sum with the one of a sequential loop, on both paths, run at four threads; make a conflict sure with a shared variable, as `tests/` does for the transactions.

**Must not touch.** How arms are forked, joined or run in line. `Transaction.java` beyond the two calls of step 2. The evaluators of arguments in CodeGen.java.

**Files.** `runtimeSystem/BaseTask.java`, `FortressTaskRunner.java` if the setter's visibility changes; `CodeGen.generateMainMethod`, `generateTaskCompute`; `interpreter/evaluator/tasks/BaseTask.java` and where walk abandons a transaction; the three test classes.

**Points to report.** A class file that differs and is no task's and no main class's. A draw whose value changes for a program that has no conflict.

**Rows.** Closes 1471. Notes on 876, 971 and 979 only if their text names a method that is gone.

### D. Five questions of the checker, each answered in one place

**Wrong today.**

1. Whether a size condition is met, or stated by a where clause around, is decided in `Functionals.unmetCondition` (`scala_src/typechecker/impls/Functionals.scala:239`) and again in `CoercionOracle.whereHolds` (`scala_src/typechecker/CoercionOracle.scala:319`).
2. Whether a method's operator is a static parameter of its trait is decided by the name's text in `OverloadingChecker.isOprParameterMethod` (`:789`), though `IndexBuilder` gives such a method a class of its own, `ParametricOperator`.
3. Whether a name is one that the checker opened is asked by looking for a `#`, in `KindEnv.lookupOpened` (`scala_src/typechecker/staticenv/KindEnv.scala:249`), in `Formula.isOpenedSize` and in `GraphRepository.namesOpenedType` (`repository/GraphRepository.java:684`).
4. An answer about types may be shared only if its computation read no scope. Each reading is counted by hand, `traits.readContext()` at some twenty lines of `TypeAnalyzer.scala`, `CoercionOracle.scala`, `Functionals.scala` and `TypeWellFormedChecker.scala`. A new reading without its call compiles and passes its tests, and then an answer depends on what was asked before.
5. Two written types with a type parameter are never found alike, the same text twice included, so `TypeSchemaAnalyzer.removeDuplicates` keeps their duplicates (R-1673).

**Right after.** 1: one function of `nodes_util/SizeConditions` or beside it answers met, false, or open and not stated, and both ask it. 2: the class answers. 3: one predicate, beside the constant `openedSizeMark`, and the three ask it. 4: the kind environment counts its own reads. No call of `readContext` stands in the rules any more, but where an answer that was kept passes its mark on. 5: two such types are alike where they are the same but for the names of their static parameters.

**What settles it.** P-204, for 1 to 4. For 5 the function's own comment, 'syntactically equivalent under alpha renaming'.

**What is known.** 1: the two differ in one thing: at a constructor an open condition is left to the instance (`atConstructor`), and the words of the refusal are made by `unmetCondition` alone. 4: `TraitTable.contextReads` is the counter, and an analyzer holds both the table and the environment. The environment's readers are few: `lookup`, `staticParam`, `contains`, `conditions`, `isExact`. So the analyzer hands out an environment that counts its own reads; that is the way decided, and `env` keeps its name. A place that only extends the environment counts nothing. Reads of the cycle history are counted too, and are no reads of the environment: those calls stay, and the report lists them. 5: `syntacticEqGeneric` (`scala_src/types/TypeSchemaAnalyzer.scala:274`) instantiates each bound with the type's static arguments, and a bound declares no static parameter, so the instantiation answers None (`:301`). Row 1673 has the reading.

**The tests.** Nothing changes for a program with 1 to 4. What shows it: the byte oracle without a difference; the count stage's table and output equal; and for 4, once, a run of the count stage with `-Dfortress.analyzer.ground.cache=false` and `-Dfortress.analyzer.answers.cache=false`, whose output is the same. 4 can also count more than before, which costs time and changes no answer: the pair of timings shows it. 5 first gets a case in `TypeSchemaAnalyzerJUTest`, `[T]List[T]` with itself, which fails today, and one of two types that differ only in the parameter's name.

**Must not touch.** `DeclarationChoice.scala`; `ExportChecker.scala`, whose doubles are rung X's; the bodies of the subtype and exclusion rules.

**Files.** The files named above, and `nodes_util/SizeConditions.java`.

**Points to report.** An answer, a message or a class file that changes. A place where two of the copies had answered differently.

**Rows.** Closes 1673.

### O. One order of declarations, and the run time's table by the library in use

**Wrong today.**

1. Where the compiler writes from a set of declarations it sorts them, and six comparisons say the order: `STypesUtil.declaredBefore` (`scala_src/useful/STypesUtil.scala:66`), `Functionals.declaredBefore` (`scala_src/typechecker/impls/Functionals.scala:1962`), the ends of `OverloadSet.ARM_ORDER` and `MEMBER_ORDER` (`compiler/OverloadSet.java:406`, `:2640`), `CodeGen.PLACE_ORDER` (`compiler/codegen/CodeGen.java:1459`) and the `place` of `DeclarationChoice` (`scala_src/typechecker/DeclarationChoice.scala:296`). The first four go by the file's name, the last two by its whole path. So the same sources in other folders can give another order, and two of the six can disagree.
2. Compiled against the prelude, a program whose component is named `FlatString` dies where its own `object FlatString` is a static argument, VerifyError, since the run time's one table of types with a Java class holds the one library's rows under the prelude too (R-1739; explorations/compile-ladder/rung-own-type-beside-runtime-class/programs/FlatString.fss).

**Right after.** 1: one comparison of two places in a source says the order: the file's name without its folder, then line, then column. The six ask it, and each keeps what it compares after the place. 2: the table answers for the library in use, as the compiler's own does since climb batch 44, and the program prints PASS.

**What settles it.** 1: P-204; that two compiles of one source give the same class files (F-354); and that no order of the declarations decides a call (P-181), so the order can only decide how the class files are written. 2: walk, and P-190, by which no name of the library decides anything.

**What is known.** 1: `nodes_util/NodeUtil` or `Span` is the place for the one comparison, since both Java and Scala read it. `DeclarationChoice` keeps the first of a tie in this order, and a tie between two files of one name is not decided by it: say in the report what happens there, before and after. 2: the rows stand in `Naming.java:352-371`, entered by `bl`. `NamingCzar`'s table was mended by rung M of climb batch 44 (explorations/compile-ladder/rung-own-type-beside-runtime-class/REPORT.md). The run time knows its library by the class path: the classes under `src-one` come first with the one library.

**The tests.** 1: first a run that shows it. A unit test beside `compiler/codegen/SiblingFolderJUTest`: one program and two apis that both offer the overloads of a bridge, once with the folders named so that the paths sort as the names, once the other way round, with the same class files each time. See it fail on the code as it is. If no arrangement makes it fail, say so, and the byte oracle without a difference shows the rest. 2: the program as a test in `compiler_tests/`.

**Must not touch.** What decides which declaration a call runs. The seven passes that read `PLACE_ORDER`.

**Files.** The six places; `Span.java` or `NodeUtil.java`; `runtimeSystem/Naming.java`, its table alone.

**Points to report.** A class file of either library that changes, with the two declarations that changed their order.

**Rows.** Closes 1739. If the test of 1 fails today, a new row for the folder's part in the order, closed by the rung.

### C. What names a kept result, the classes of a deleted source, and the last step without a cleared folder

**Wrong today.**

1. The name of a kept result lists the switches that made it by hand, and two kinds are missing: those of the checker's own memories, `fortress.analyzer.*`, and `fortress.disable.contravariance`, which changes the code. So a check with such a switch turned off finds the old entry, checks nothing and exits 0 (`Shell.settings`, `Shell.java:98`; explorations/reviews/batch-44-review.md, section 2, 5).
2. The name that walk gives a parameter written `_`, and a tuple's variable, holds the whole path of its file, so an entry of walk's caches differs from folder to folder (`compiler/WellKnownNames.java`, `tempForUnderscore`, `tempTupleName`; the same review, finding 4).
3. `ant compileAll` keeps the classes of a deleted source, so a test that reads every built class judges code that is gone (R-1680).
4. The gate's last step moves each program's files out of the caches folder before the next one compiles, since what one program leaves was once able to change the next one's verdict (R-1130, closed long ago; explorations/coordinator/tools/suite-compiled/README.md). A kept result says today what it was made from, so nothing is left for this to prevent.

**Right after.** 1: every switch that `ProjectProperties` or a system property gives to the checker or the code generator, and that can change what is kept, is in the name, by one list that the readers of the switches use too, so that a new switch cannot be forgotten. 2: the name has the file's name and no folder. 3: after a source is deleted, `ant compileAll` leaves no class of it. 4: the step compiles all programs of a library into one folder and moves nothing.

**What settles it.** P-211: an incremental build is right by design, and no step rests on a clean one. The store's own rule: the name of a kept result covers all that it was made from (explorations/reviews/component-store-design-2026-12-23/NOTES.md, section 5).

**What is known.** 1: the switches are read at some 25 places by `ProjectProperties.getBoolean`; `fortress.bytecode.list`, `fortress.log.classloads` and the debug switches change no result and stay out, each named in the report. 2: `NodeFactory.terseSpan` strips a folder. Whether two such names can then be the same in one component: line and column part them. 3: `${build}` holds classes of Java, of Scala and generated ones; the sources of the generated ones are generated too. The rule that holds for all: a class file whose SourceFile attribute names a source that exists nowhere under the source folders goes. A small Java program that the target runs after the compile does it in one pass, and it must cost well under a second. `build-one` has the same need. 4: the driver's change is to take the move away, with its reason in the README. The whole list once, by `run.sh`, on your tree shows whether a verdict changes: it takes about ten minutes, and the gate repeats it.

**The tests.** 1: a method of `ComponentStoreJUTest`: a check, then the same check with a switch turned, does work again. 2: a method of `SiblingFolderJUTest` or of `TreeReadBackJUTest`: the same source in two folders gives the same tree text under walk. 3: a script beside the build's other checks, or a JUnit test over the program's one function: a class without its source goes, one with an inner class and its source stays. 4: the verdicts of the list equal the last landed gate's, explorations/compile-ladder/climb-batch-44b/gate/suite-compiled/verdicts.tsv.

**Must not touch.** `GraphRepository.java`. The build's own emptying of the caches, `build.xml:380-382`, `:516`, `:580-582`: it waits for the check at `run` that the parts of a program fit together. Say in the report which other places of explorations/reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md, section 6, are left and why.

**Files.** `Shell.java`, `repository/ProjectProperties.java`, `compiler/WellKnownNames.java`, `build.xml` in the target `compileAll`, one new class for 3, explorations/coordinator/tools/suite-compiled/, which is this rung's to change, though rung.md keeps the folder from a rung.

**Points to report.** A program of step 7 whose verdict changes without the move. A switch that was in no name and changes a result, with the result.

**Rows.** Closes 1680.

### H. The integer helpers against exact arithmetic

**Wrong today.** The library binds its whole-number operations to some 300 public static methods in `nativeHelpers/`, written by hand for each width, signed and unsigned, checked, wrapping and saturating. No Java test calls one. Each is tested through Fortress programs, at the values that somebody thought of. Seven closed rows are a wrong result at an edge that a reference would have shown: R-326, R-333, R-335, R-378, R-386, R-521 and R-860.

**Right after.** One JUnit class runs every integer helper that the one library binds against `java.math.BigInteger`: at each type's least and greatest value, one beside them, zero, one, minus one, each power of two and one beside it for the shifts, and some thousand random pairs from a fixed seed. The next piece that needs it is the unboxing, where the code generator writes the operation in the helper's place (P-191): the reference then tests both.

**What settles it.** The design, explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md, T8. What an operation is to answer: P-66 and P-69 to P-72, and `Specification/basic-lib/basic-integers.tex`.

**What is known.** The bindings are the strings `builtinPrimitive("com.sun.fortress.nativeHelpers.Class.method")` in `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` and `Library/*.fss`. The classes: simpleIntArith, simpleLongArith, simpleUnsignedIntArith, simpleUnsignedLongArith, simpleByteArith, simpleShortArith, simpleUnsignedByteArith, simpleUnsignedShortArith and simpleArbitraryPrecisionArith. The expected answer follows from the helper's kind: the exact value, or IntegerOverflow; the low bits; the nearest value of the type; a truth value; a comparison. The kind of a helper comes from the operator that the library binds it to, not from its Java name: read it off the Fortress declaration, and write it in the test's table, one line for a helper. So a helper that the library binds and the table lacks fails the test, and a new one cannot be forgotten. An exception is judged by its Fortress name. The test reads the library's text, which is in the tree at a build.

**The tests.** The class is the test. That it can fail: change one helper in a copy, or call one with the wrong kind, and see it red; the report has that run. Each wrong answer that it finds is a row with a Fortress program as its expected failure on both paths, and the helper is repaired in this rung where the specification or a sibling helper gives the answer in a few lines. Otherwise the table marks the line with the row's number, and the test asserts today's answer there.

**Must not touch.** The helpers that only the prelude binds (R-441, R-523, R-524, R-525): they go with it. The float helpers: their reference needs BigDecimal and a rounding rule, and that is its own piece.

**Files.** One new test class in `nativeHelpers/`, found by testFast as the other `...JUTest` classes are.

**Points to report.** Each helper whose answer differs from the reference. A helper whose kind the library's declaration leaves open.

**Rows.** None closes. New ones for what it finds.

### V. Five valid programs that die at a parameter: the void value, a lone pair, a throw, a captured size

**Wrong today,** each compiled; walk is right. Each has its expected failure.

1. `same(x: ()): Any = x`, called as `same(())`, dies when the body runs, NoClassDefFoundError (R-1706, `compiler_tests/XXXVoidParameterReadCompiled`).
2. `object Holder(v: ())` dies in its constructor, VerifyError (R-1709, `XXXObjectVoidValueParameterCompiled`), and so does an object whose one parameter is a pair, `object Holder(pr: (ZZ32, ZZ32))`, ClassCastException (R-1055, `XXXObjectTupleValueParameterCompiled`).
3. `name[\T\](v: ()): String`, a dotted method with static parameters, dies at its call, ClassCastException (R-1710, `XXXGenericMethodVoidParameterCompiled`).
4. `t: Any = (throw Stop, k)` stops the compile, 'subtypeCompareTo ... BottomType is not implemented!' (R-1707, `XXXThrowInTupleCompiled`).
5. Against the one library, `immutableArray1[\ZZ32,2\]().fill(7)` dies, NoSuchMethodError at a closure's constructor (R-1720, `one_library_tests/XXXOneLibraryRunImmutableArrayFill`).

**Right after.** Each does what walk does.

**What settles them.** `Specification/basic/types-vals-vars.tex`: "Special Types", by which `()` is a type with one value and BottomType lies below every type, and "Tuple Types"; `Specification/basic/objects.tex`, "Object Declarations". F-378 has the convention of parameters: a declaration's one parameter of a tuple type is its elements, one JVM parameter each, and `()` takes none.

**What is known,** read and not tried. 1: `CodeGen.addParams` (`compiler/codegen/CodeGen.java:4433`) returns at once for a lone parameter `()` and binds no variable, so the name is read as a top-level variable's class. A local variable of that name that holds the void value mends it; it is made where the name is read, or always, as the tuple's variable a few lines below is. 2: the factory takes the parameters spread, by its descriptor, and the constructor's descriptor has them spread too, but its body reads one variable for the declaration's one parameter. `initializeInitMethod` (`:6776`) makes the constructor's scope; what `addParams` does for a function is what it needs. A `var` field and a generic object take the same road. 3: `genericMethodTakesOneParameter` (`:9070`) answers no for the domain `()`, so the call casts the closure to an arrow of the receiver alone. A method without parameters has the same domain and must keep its road: the declaration's own number of parameters parts the two. 4: `nodes_util/NodeComparator.java` compares two types and has no case for two BottomTypes, nor for one beside another type; they are equal, and it needs an order beside the others. 5: `getFreeVars` (`:6857`) adds a captured variable's type to the closure's template only where that type is itself a type variable. Each static parameter that the captured type names belongs there, a size as a type. The row says that a program's own trait of this shape ran: find out why before you change it.

**The tests.** The six expected failures become plain tests, their companions `...Link.test` go. New cases: a `()` parameter captured by a function expression; `object P(pr: (ZZ32, String))` read through a trait and with `var`; a generic object at a pair; `tests/singleArgInference.fss`, which dies of 1, on step 7's list if it then passes; `tests/VectorMatrixCastsWalk.fss`, which dies of 5, the same.

**Must not touch.** The signature functions of NamingCzar, `evalArg` and the other evaluators, `forOpExpr`: a generic operator applied to a pair (R-1056) belongs to the piece that makes one evaluator of the five. A `()` as a `var` field under walk is R-1704, not here.

**Files.** `CodeGen.java`, the four methods named; `NodeComparator.java`.

**Points to report.** A class file of the one library that changes, and by which step.

**Rows.** Closes 1706, 1709, 1055, 1710, 1707 and 1720.

### U. Four results that die at their declared type

**Wrong today,** each compiled; walk is right.

1. A function's result whose type is a strict subtype of its declared arrow or tuple type dies where the caller uses it, IncompatibleClassChangeError: `narrow(f: Any -> ZZ32): ZZ32 -> ZZ32 = f`, then `narrow(g)(1)`; and `shapes(p: (Sq, ZZ32)): (Shape, ZZ32) = p` (R-1719, `compiler_tests/XXXResultAtSubtypeArrowReturned`). An overloaded function returned so dies too (R-1422, `XXXOverloadedFnValueReturned`).
2. `(a, n) = if k = 1 then (Disc, k) else (s, k) end` for `s: Shape`, `object Disc extends Shape`, dies the same way (R-1715, `XXXTupleBranchesWiderElement`).
3. `wide(x: Any, k: ZZ32, w: ZZ64): ZZ64 = typecase x of s: String => k; else => w end` stops the code generator, 'Error trying to close method scope', and so do a `label` and a `try` of two such results (R-1711, `XXXTypecaseClauseCoercedCompiled`; explorations/compile-ladder/rung-checker-accepts-what-dies/programs/LabelWide.fss, TryWide.fss, UnlikeDeclared.fss).
4. `throw f()`, where `f` is declared to give an exception trait, fails verification as its class loads (R-1542; explorations/compile-ladder/rung-compiled-frames-registry-69/probes/skeptic/SkThrowTraitValue.fss).

**Right after.** Each runs as under walk.

**What settles them.** `Specification/basic/types-vals-vars.tex`, "Arrow Types" and "Tuple Types", on which of them is a subtype of which; `Specification/basic/expressions/typecase.tex` and `throw.tex`: the subexpression of `throw` need only have a subtype of Exception.

**What is known,** read and not tried. A closure and a boxed tuple implement the interface of their own type alone, so whatever stores one casts it to the type of its place (F-640). Three places do not. 1: `CodeGen.generateActualMethodCode` compiles the body and calls `castToTypeBelow` (`compiler/codegen/CodeGen.java:4419`), which passes over arrows and tuples; the `apply` of the two kinds of closure does the same (`:5133`, `:5279`). `castTupleElement` (`:9703`) holds the test that is wanted: an arrow or a tuple type that differs from the value's gets `conditionallyCastParameter`. Call it after `castToTypeBelow`, which another session is changing: do not edit that method. For an overloaded name the value's type is an intersection of arrows. 2: `forIf` (`:5889`, `:5899`) has the same call after each branch, with the if's own type; the clauses of a `typecase` and a `try` have theirs. 3: the checker converts the union of the results as one, and `desugarUnionCoercion` (`compiler/desugarer/CoercionDesugarer.scala:193`) writes a `typecase` whose clauses are patterns of one name, `(x: T)`, and which has no else. `CodeGen.forTypecase` reads such a pattern as a tuple of one element. The clause form with a plain name, `x: T`, is the one that a program writes; the last constituent becomes the else. 4: `forThrow` (`:3363`) passes the value where FException's constructor takes an FValue; a cast to FValue before the call mends it, as the caught value's own way back has one.

**The tests.** The four expected failures become plain tests; R-1542's program becomes one, in `compiler_tests/`. New cases: a function that returns a parameter of a wider function type out of an `if`; a method, a getter and a function expression with such a result; `UnlikeDeclared.fss`, where an `if` of two unlike pairs stands at declared types; a union of three results, one of which needs no conversion.

**Must not touch.** `castToTypeBelow`, `heldAboveDeclared`, `forTypecase` and the evaluators of arguments. A function without a declared result whose `if` gives two object types (R-365, R-1562) is another mechanism, the descriptor, and belongs to the piece that gives a declaration one entry.

**Files.** `CodeGen.java`: generateActualMethodCode, the ends of the two closures' `apply`, forIf, forThrow; `CoercionDesugarer.scala`.

**Points to report.** Each function of the one library that gains a cast, from the class files that differ, and whether it stands in a loop of the library. A line of microGPT whose compiled code now casts in a loop: name it, measure nothing.

**Rows.** Closes 1719, 1422, 1715, 1711 and 1542.

### T. Tuples out of a branch: the numerals' one default, and a clause's name element by element

**Wrong today,** by the compiled checker; walk runs each.

1. `(a, b) = if c then (1, 2) else (3000000000, 4) end` is refused, 'Right-hand side has type OR((NaturalNumeral ...' (R-1701, `compiler_tests/XXXNumeralTupleUnlikeDefaults`). Walk gives each tuple its own defaults, so its `a` is a ZZ32 where the text below asks for a ZZ64.
2. `first(if k = 1 then (1, 2) else (3, 4) end)` for `first[\S, T\](p: (S, T)): S` stops the code generator (R-1714, `XXXNumeralTupleJoinAtTypeParameter`).
3. `(s, n) = q` in the clause `q: (Shape, ZZ32) =>` over the pair `(if b then Sq else Ci end, 3)` is refused, 'Right-hand side has type AND(...' (R-1718, `XXXTypecaseTupleNameOverUnion`).
4. Against the one library `Cell((s, 7))` for `object Cell[\T\](x: T)` is no `Cell[\(String, ZZ32)\]`, since the 7 keeps the numeral's own type in the instance (R-1735, `one_library_tests/XXXOneLibraryPairWithNumeralInstance`).

**Right after.** 1: the numerals at one position take one default together, the narrowest that holds them all, so `a` is a ZZ64 and `b` stays a ZZ32. The text speaks of the branches' numerals as a whole; the reading by position is this record's decision (section 6, 9), by the text's own rule for a type parameter, so the step needs nobody's judgement. 2 and 4: a type parameter that takes a numeral inside a tuple gets the numeral's default, as one that takes the numeral alone does. 3: two tuple types of one size meet element by element, and `q` can be taken apart.

**What settles them.** 1 and 2: `Specification/basic/inference.tex`, "A Numeral Whose Conversions Tie". 3: `Specification/basic/expressions/typecase.tex`, "Typecase Expressions". 4: `Specification/basic/expressions/literals.tex`, "Literals".

**What is known.** 1: `Functionals.tupleJoin` (`scala_src/typechecker/impls/Functionals.scala:1511`) gives each tuple its defaults and then asks that the tuples have one type. The narrowest default of several numerals stands already, `numeralDefault`: asked for each position over all the leaves, and `joinInto` with the tuple of the answers. `tupleMeeting` above it does this for typed elements. Nested tuples take the same road. A position that holds a numeral in one tuple and a typed value in the other stays as it is: what such names are is a question for the curator (R-1713). Walk's half is out of this rung, since walk checks no static types: it gets a row of its own, with an expected failure in `tests/` that asserts the ZZ64, unless walk's place for the defaults of a join (`Numerals`, `NonPrimitive`) takes it in a few lines. 2: `preDefault` (`:1730`) knows a numeral, a join of numerals and a written tuple, and no join of tuples: `flat` needs the leaves of a join. 3: `Misc.met` (`scala_src/typechecker/impls/Misc.scala:270`) keeps the intersection where the selector holds a union; for two tuple types of one size the meet of the elements, each by `met`, is the same type and has a class. For this very program `met` of `Shape` and the union of `Ci` and `Sq` would still be their intersection, for which the code generator may have no class: where every member of the selector's union lies below the clause's element, take the clause's element, `Shape` here. If that is not enough, stop the step and report it. 4: where the checker infers the instance is not traced. Trace it first. If it is not in `preDefault` or beside it, stop there and report the place.

**The tests.** The four expected failures become plain tests. New cases, each asserting the types by calls of an overloaded function: three branches with three sizes of numerals; a numeral with a radix point beside a whole one; a nested pair; a `typecase` and a `label` in place of the `if`; `(a, b): (ZZ64, ZZ32) = ...` unchanged; `first(typecase ...)`. What the kept choices read: a program whose two calls differ only in the numerals inside a tuple (F-635 and `KeptChoice.scala`).

**Must not touch.** `(a, b) = if c then (n, k) else (k, n) end` for a ZZ64 and a ZZ32: a question for the curator. What a computed constant is (`foldedQuotientAt`, `IntegerLiteralFoldingVisitor`; R-1699, R-1737): the same. `DeclarationChoice.scala`.

**Files.** `Functionals.scala`, the two methods; `Misc.scala`, `met` alone.

**Points to report.** A program of the library, the tests or the demos whose types change. A pair whose elements' meet has no class.

**Rows.** Closes 1701, 1714, 1718 and 1735. A new one for walk's half of 1, unless it is mended.

### X. The export check: a mutable field, the order in a header, a compound api, an untyped parameter

**Wrong today.** The compiled export check refuses four valid components.

1. An object whose field is `var x: ZZ32 = 1` where its api declares `settable x: ZZ32`, though the field has a setter (R-1702, `compiler_tests/XXXExportSettableFieldByMutableField`).
2. `trait Below extends { B, A }` for the api's `trait Below extends { A, B }`; so for the types of an excludes and a comprises clause, and for the bounds of a static parameter (R-1733, `XXXExportHeaderOrder`).
3. A component that exports an api and one that contains it, where a signature names a type that the contained one declares (R-1734, `XXXExportWholeOwnType`).
4. `f(a: RR64[3], n): ZZ32 = n` for the api's `f(a: RR64[3], n: ZZ32): ZZ32`, 'Missing parameter type for n' (R-1658).

**Right after.** Each is accepted. A component that lacks something is refused as before, with the words of before.

**What settles them.** `Specification/basic/components/source-code.tex`, "Export Statements": "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration", and the footnote on "the same header", which lets the order of the modifiers, of the clauses and of the types in the extends, excludes and comprises clauses differ. For 3: no rule asks for one name, since the two apis hold one declaration. For 4: `Specification/basic/components/type-inference.tex`.

**What is known,** read and not tried, all in `scala_src/typechecker/ExportChecker.scala` but the last. 1: `equalLValue` (`:1331`) compares the modifiers without `var`, so `settable` differs from none, and `needsSetter` (`:1268`) decides again what `NodeUtil.declaresSetter` says for every other reader: ask that function on both sides, and `needsSetter` goes. 2: `equalListTraitTypeWheres` (`:1112`) and `equalListTypes` (`:712`) compare place by place. An entry of the one matches one entry of the other, each used once; `equalListTypes` serves other lists too, whose order counts, as a tuple's elements: a second function for the three clauses and the bounds. 3: a component's own `Held` is qualified by the last of the exported apis that hold it (`compiler/disambiguator/TopLevelEnv.java:355`), and `equalIds` (`:758`) compares the names of the apis. Two such names are one type where both apis' tables give one declaration, as they do where one api contains the other. Two apis that each declare a `Held` of their own stay two types. 4: `scala_src/typechecker/ApiTypeExtractor.scala:207-219`, `sameParamTypes`, compares the api's normalized type, `Array1[\RR64,0,3\]`, with the component's as it is written. The two declarations are to be compared both as written, or both normalized; the row says that this is read alone, so run its program first.

**The tests.** The three expected failures become plain tests; 4 gets one in `one_library_tests/`, with an api of its own. New cases beside them: two traits in the clause swapped, one of them with a where clause; the same type twice; a field that is hidden; `settable` in the component where the api has none, which stays refused; two apis that each declare `Held`.

**Must not touch.** The unit of the rule on one definition for two apis (F-643). A type alias in a where clause (R-1732), a change of its own. The block of five repeated calls in `checkExports` that the team wrote for its debugger: it stays (P-210).

**Files.** `ExportChecker.scala`, `ApiTypeExtractor.scala`, and `TopLevelEnv.java` only if 3 is mended there.

**Points to report.** A component of the library or a test that is accepted now and was refused, or the other way round.

**Rows.** Closes 1702, 1733, 1734 and 1658.

### Q. Four wrong programs refused: a getter's naked name, a name twice, a size as a type, a modifier without a meaning

**Wrong today.** The first three on both paths, which share the name binding; the fourth compiled.

1. Beside a top-level `v: ZZ32 = 7`, `g(): ZZ32 = v` in `object O` with `getter v(): ZZ32 = 1` is accepted: walk dies, CastError, and compiled it reads 7 (R-1703, `tests/XXXGetterNamedNakedRefusedWalk`).
2. `f(x: ZZ32, x: ZZ32): ZZ32 = x` runs (R-852, `tests/XXXTwoParametersOfOneNameRefused`).
3. `object Held[\nat q\](x: q) end` loads, and `m(x: q)` in `trait A[\nat q\]` stops both paths with a ClassCastException of the implementation (R-1730, `tests/XXXSizeParameterAsTypeRefused`).
4. `idy[\covariant T\](x: T): T = x` compiles, though nothing reads the modifier (R-1712; explorations/compile-ladder/rung-checker-accepts-what-dies/programs/FnVariance.fss).

**Right after.** Each is a static error at its place, with words that say what to write.

**What settles them.** 1: `Specification/basic/declarations.tex`, "Reach and Scope of Declarations", by which a getter, a dotted method declaration, shadows there a top-level one; and the note in `Specification/basic/traits.tex`, "Method Declarations": "Getters must always be called with the special syntax: receiver.getterName". 2: the same section of declarations.tex, two declarations of one name in one reach. 3: `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters". 4: `Documentation/Specification/Prose/Language/types.tick:322-323`, which gives the modifier to a trait's parameter, and `Papers/Variance/lang.tex:122-124`, where a method's parameters have bounds and no variance.

**What is known,** read and not tried. 1: `ExprDisambiguator.extendWithMethods` (`scala_src/disambiguator/ExprDisambiguator.scala:740`) lets a type's dotted methods hide a variable of their name, and leaves accessors out, so the name finds the top-level one. An accessor hides it too, and the reference is then refused as one of a field without `self` is since climb batch 44 (R-1640), whose words serve: say `self.v`. The same for an inherited getter and an abstract field, where the compiled checker's words are wrong today. A parameter or a local variable of that name inside the method hides the getter, and stays right. So does a field of the type's own that bears the getter's name, which `extendWithMethods` keeps out of what the dotted names hide (`ownFields`): `compiler_tests/ExplicitGetterOfField` and `AccessorTypeNotFieldType` name such a field without a receiver and stay accepted. 2: `extractParamNames` (`:946`) gathers the names into a set, which drops the second. A list; and the loops of `checkForShadowingVars` (`:885-886`), which never reach the last name. `_` may stand twice. 3: `TypeDisambiguator.handleTypeName` (`compiler/disambiguator/TypeDisambiguator.java:462`) answers any static parameter as a type variable: ask its kind. A `bool` and an `opr` parameter alike. 4: `VarianceChecker` reads traits and, since climb batch 44, objects: a function's, a method's and an alias's parameters beside them. In the same file `verifyVarDecl` (`:187`) takes a setter from `settable` alone and misses a `var` field's: `NodeUtil.declaresSetter` answers (F-606), with a test of a covariant parameter as the type of a trait's mutable field.

**The tests.** The three expected failures become plain tests, and 4 gets a refusal in `compiler_tests/`. For each a neighbour that stays accepted: a local `v` beside the getter `v`, and a field of the type's own named as its getter; `f(_, _)`; `where` variables; `covariant` on a trait.

**Must not touch.** Whether a program may use a name that the library also offers (R-1629, R-1659, R-1235): a question for the curator. `ExportChecker.scala`.

**Files.** `ExprDisambiguator.scala`, `TypeDisambiguator.java`, `VarianceChecker.scala`.

**Points to report.** Each declaration of the library, the tests, the demos or microGPT that a step refuses, whose it is, and what you did.

**Rows.** Closes 1703, 852, 1730 and 1712.

### L. Walk: an import that hangs, an imported type of a library's name, and three calls

**Wrong today,** under walk; compiled each is right.

1. `import PlusOf.{Foo, opr +}`, for a component's own `opr +(a: Foo, b: Foo): ZZ32`, leaves the loader in an endless loop without a message (R-1692; explorations/reviews/equality-across-types-2026-12-23/ImportOperatorByName.fss).
2. `object Yes extends Boolean` beside `import OwnBooleanApi.{...}`, with the library's Boolean left out of the import, gets the library's type (R-1731, `tests/XXXImportedTypeNamedAsLibrarysWalk`).
3. `g(3)` for a field `g: ZZ32 -> ZZ32 = fn (x: ZZ32): ZZ32 => x + 1` of an object's body, in the object's own method: 'Unexpected method value' (R-1721, `tests/XXXBodyFieldOfArrowTypeAppliedWalk`).
4. With `m(self, a: ZZ32, b: ZZ32)` in `T` and `m(self, p: (ZZ32, ZZ32))` in `O` below it, `m(O, 3, 3)` runs `O`'s (R-1728, `tests/XXXFunctionalPairBesideTwoParamsWalk`).
5. `mk[\()\]()` for `mk[\T\]()` beside `mk[\T\](x: T)` is refused, and so is the library's `array1[\(), 2\]()` (R-1738, `tests/XXXGenericNullaryBesideOneAtVoid`).

**Right after.** Each does what the compiled path does.

**What settles them.** 1 and 2: `Specification/basic/components/source-code.tex`, "Import Statements": what an import names, and what an except clause leaves out. 3: `Specification/basic/expressions/function-calls.tex`, "Function Calls". 4 and 5: `Specification/basic/overloading.tex`, "Applicability to Named Functional Calls" and "Overloading Resolution". And P-209: both paths give one answer.

**What is known.** 1 and 2 have one cause, seen in stack dumps for 1 and read for 2. `Driver.evalComponent` (`interpreter/Driver.java:198-207`) repeats its injections until nothing changes. `DesugarerVisitor.injectAtTopLevel` (`interpreter/rewrite/DesugarerVisitor.java:438`) drops a name that two sources give differently and notes it as excluded, and then the import by name (`Driver.java:301`) and `injectLibraryTraits` (`:339-353`), which look at neither the excluded names nor the component's except clauses, put it back. So: a name that the import statement itself lists is that import's; a name that an except clause leaves out of a library's import is not injected from that library; and what is excluded stays out. An operator that both the library and the import give as functions is an overloading, as compiled: see how a function of that kind joins today (`tests/CrossComponentDispatchWalk.fss`). 3: `DottedMethodApplication` (`interpreter/evaluator/values/DottedMethodApplication.java:114`) finds the field's value where it looks for a method; a function that a value parameter holds is applied already, so its road is the one to take. 4: `SingleFcn.getNormalizedDomain` (`interpreter/evaluator/values/SingleFcn.java:53`) reads one tuple parameter as its elements for a functional method too; there the parameters beside `self` count. 5: the check of two declarations at an instance refuses two that have the same types there (`OverloadedFunction.java:747`), though the declared domains, `()` and `Any`, lie one inside the other: such a pair is decided by its declared domains.

**The tests.** The four expected failures become plain tests. For 1 a test with its own api; see the hang once, with a time limit of a minute, before the change. New cases: an import by name with an alias; an except clause that names an operator; the same type offered by two apis, which stays an error.

**Must not touch.** Getters and setters after the desugarer (R-1360, R-1647, R-1704, R-1727): another session changes that code. The choice between varargs declarations and generic ones (R-1722, R-1723).

**Files.** `interpreter/Driver.java`, `interpreter/rewrite/DesugarerVisitor.java`, `interpreter/evaluator/values/`: DottedMethodApplication, SingleFcn, OverloadedFunction.

**Points to report.** A program of the tests, the demos or the library whose load or answer changes.

**Rows.** Closes 1692, 1731, 1721, 1728 and 1738.

### E. The checker keeps the declaration that a call chose, by the probe's patches

**Wrong today.** The checker finds which declaration a method call, a field read or an assignment to a field runs, and keeps only its type. So the code generator searches for the declaration again, in about a dozen ways and often by text, and a signature is computed at 35 lines of `CodeGen.java` and 14 of `OverloadSet.java`.

**Right after.** The nodes FieldRef, MethodInvocation and the setter's form hold the chosen declaration, as a function call does. @@If piece 3 is ready too: one function takes a declaration and an instance and answers its class, name, signature and the form of each parameter, and every writer of a method asks it.@@ No class file changes.

**What settles it.** P-204; P-191, by which the code generator owns each value's representation: an unboxed entry is then added in one place.

**The patches,** in explorations/coordinator/evidence/climb-batch-45/E/, written there from the branch probe/entry by take-probe.sh: @@their names, a .patch each, in their order@@. The report: @@explorations/perf-probes/entry/REPORT.md@@.

**Already shown.** @@From the report: the oracle, the class check, the count and the distance, the tests.@@

**Checks left.** @@From the report. At least: what climb batch 44's repair of the gate changed in the dotted call after the branch was cut, 7f970db527, `typeVariableMethodOwner` and `forMethodInvocation`, by reading, with `compiler_tests/WhereVariableBoundReceiverCompiled`; and a kept answer of the checker holds the chosen declaration too.@@

**Must not touch.** The searches of the code generator: the next batch's rung takes them away.

**Points to report.** A class file that changes. A call that has no declaration kept, with its kind.

**Rows.** @@From the report.@@

### P. A native operation is a node of its own, by the probe's patches

**Wrong today.** The parser turns a body `builtinPrimitive("...")` into an import of Java and a call under a made-up name, and four later parts take that name apart again. The rewrite misses a local function and a component with a grammar, and it parses each such component three times (R-865, R-884, R-885, R-886, R-849, R-883).

**Right after.** The tree holds a node with the operation's text, the named helper and its types. The checker has one rule that sets the Fortress type against the helper's Java type. The generated wrapper classes stay for now and are written from the node.

**What settles it.** P-204, and P-58: how a binding is written, the named helper, and that each binding is checked. All three stay. P-58 no longer says that the compiled path rewrites each binding at the parse into a synthetic import of Java and a call: the curator said yes to this rung on 24 December, at 20:06 UTC, and the sentence left P-58 then. So the landing changes nothing in P-58, and the curator is told in one line that the parser no longer rewrites a binding.

**The patches,** in explorations/coordinator/evidence/climb-batch-45/P/, written there from the branch probe/native-node by take-probe.sh: @@their names, a .patch each, in their order@@. The report: @@explorations/perf-probes/native-node/REPORT.md@@.

**Already shown.** @@From the report.@@

**Checks left.** @@From the report, or none.@@

**Must not touch.** The wrapper classes and the helpers that lie around another, which a later rung takes away.

**Points to report.** Each of the team's methods that goes, with the place where its idea lives on. A binding that is accepted now and was refused, or the other way round. A message whose words change.

**Rows.** @@From the report.@@

### J. A check of the checked tree that counts, by the probe's patches

**Wrong today.** What the later phases may rely on in the checked tree is written nowhere. One assertion looks at seven kinds of node. A typecase gets a raw union as its type, and the code generator works round it (R-1479).

**Right after.** One walk over the tree says for each node what it must hold: a normal type, no inference variable, a chosen declaration. It runs after the check and after the desugaring, counts what breaks it, and refuses only the kinds whose count is zero. The typecase's type is written right.

**What settles it.** P-204. The unboxing reads a type at every expression, and a wrong type would give a wrong number in place of a crash (P-191).

**The patches,** in explorations/coordinator/evidence/climb-batch-45/J/, written there from the branch probe/tree-check by take-probe.sh: @@their names, a .patch each, in their order@@. The report: @@explorations/perf-probes/tree-check/REPORT.md@@.

**Already shown.** @@From the report, with the table of counts.@@

**Checks left.** @@From the report, or none. The time of the walk over the one library, if the report has none: the checker's speed, P-148.@@

**Must not touch.** `StaticChecker.java`. The causes of the counts: the next rung on this takes them.

**Points to report.** A kind that the check refuses. A cast that a class file lost or gained.

**Rows.** @@From the report; 1479 by the candidates' list.@@

### K. Four answers of the checker on references and operator parameters

**Wrong today,** by the compiled checker; walk is right but for 4.

1. `beside(name, Ball)` stops with 'Unbound type: T' where `name` has a generic declaration beside a plain one that fits, and `alone(name)` is accepted (R-1674, `compiler_tests/XXXReferenceBesideArgument`).
2. `app(fm[\3\])` for the functional method `fm[\nat n\](self): ZZ32` of `trait T[\nat k\]` is refused (R-1634).
3. `object Z extends { A[\OTIMES\], B[\OCIRC\] }`, each trait declaring `opr ODOT(self, y: ZZ32)` over its own operator parameter `ODOT`, is refused, 'Invalid overloading of ODOT in object Z'; and an object whose inherited operator breaks the Meet Rule under its real name is accepted (R-1569).
4. `f(x: Q[\OTIMES, OTIMES\])` for `trait Q[\opr OPA, opr OPB\]` compiles, and the class does not load, 'Duplicate method name' (R-1571).

**Right after.** 1, 2 and the valid object of 3 are accepted and run. The other object of 3, and 4, are refused.

**What settles them.** 1: `Specification/basic/inference.tex`, "The Static Arguments of a Call". 2: `Specification/basic/traits.tex`, "Method Declarations": a functional method is viewed as a top-level function. 3 and 4: `Specification/basic/trait-parameters.tex`, "Operator Parameters": a subtrait inherits such methods under the actual operators' names, and the restrictions hold for any instantiation.

**What is known,** read and not tried. 1: `TypeWellFormedChecker` (`scala_src/typechecker/TypeWellFormedChecker.scala:448-456`) leaves out the types of a reference's declarations, and the type of a tuple of arguments holds them again. 2: `rewriteOverloading` in `Functionals.scala` keeps the trait's lifted parameter in the reference's arrow, which only a call fixes. 3: `OverloadingChecker.checkProvider` reads `allMethods`, whose `STypesUtil.gatherMethods` keys an inherited method by its declared name (R-1243's cause). 4: `OverloadingChecker.checkOprInstances` reads only an extends entry and a constructor with static arguments, as `nodes_util/TypeInstances.java` finds them.

**The tests.** 1's expected failure becomes a plain test. The others have no gated test: explorations/compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md and SKEPTIC.md there name the programs of 3 and 4 (ProvSplit, ProvMeetNoCall, SkTypeAnn, SkTypeAnnR2). Each is written first, in `compiler_tests/`.

**Must not touch.** Which methods a class holds, `reachedOverloadings` and `allMethodsNotReplaced`: another session's. If 3 needs `gatherMethods` to change for every reader, stop that step.

**Points to report.** A declaration of the library or a test that a step refuses or accepts anew.

**Rows.** Closes 1674, 1634, 1569 and 1571.

### F. The api tool, a refusal that names its method, and tests that are owed

**Wrong today.**

1. `fortress api P.fss` writes `run(): ()` into the api of a component that also exports `Executable`, and the compiler then refuses the component with that api (R-1227).
2. The refusal of a Java method with a type that Fortress lacks names the type and not the method (R-1250), and the refusal of the whole import has no gated test (R-368).
3. `f(a, a)` beside `f[\T\](x: T)` and `f(xs: ZZ32...)` runs the right declaration today, and no gated test holds it (R-1506).
4. Six programs of `ProjectFortress/tests/` pass compiled and are not on the list of the gate's last step: FileWriteStreamParallelWalk, ImmutableArrayRangeSubscript, NativeHelperReaderWalk, OverloadConstructor2, OverloadConstructor3 and realArith.

**Right after.** 1: the written api holds what no other exported api declares. 2: the message names the method and its class. 3 and 4: the gate holds them.

**What settles it.** 1: the Working Draft, `Specification-1.0-frozen/preliminaries/overview.tex:449-452`: the api declares what is "not declared in other APIs exported by C". 2 to 4: the rows, and explorations/compile-ladder/climb-batch-44b/RECORD.md, "Left for the coordinator".

**What is known.** 1: `nodes_util/ApiMaker.java`, `forComponent`, reads no exported api. The sentence of `Specification/preliminaries/overview.tex`, "Automatic Generation of APIs", and the entry revival-environment of Appendix I state the tool's behaviour as it is: look what the cleaning left of them, and bring both to the new behaviour. 2: `compiler/nativeInterface/FortressMethodAdapter.java`, `toImplFFFF`, is given the method's name and throws with the type alone; the row has the fix as it once passed. Another session's patch rewrites that file and is not in this run: change the one method and its caller's words, no more. 3: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideGenericOne.fss asserts nothing: make it assert. 4: explorations/compile-ladder/gate/suite-compiled.tsv.

**The tests.** 1: a JUnit test of the tool, or a program and its written api compared. 2: an expected refusal with the method's name, and one of R-368's words, in `compiler_tests/`.

**Must not touch.** The export check.

**Points to report.** None is expected.

**Rows.** Closes 1227, 1250 and 1506.

## 5. What it leaves out, and why

**Built by the probe session, and not ready.** The searches for a call's declaration (piece 9) and the plan of a class's methods (10), which build on E. One evaluator of arguments (4), the run time apart from the compiler (5), all errors at once (1), a component's facts and the check at `run` (18), the dead code (8), the class check in the gate: each waits for a lane there. With piece 10 go the rows on which methods a class holds, R-1464, R-1623, R-1675, R-1687, R-1688, R-1695 to R-1697, R-1724, R-1725, R-1729, R-1740 and R-1741. Two of them, R-1688 and R-1740, run a wrong body in silence. A repair of one shape now would meet the plan's switch in the same methods, and seven such repairs are what the plan replaces.

**A question for the curator.** What a computed constant is (review-queue item 711, piece 12), and with it R-1699 and R-1737, though the text settles these two: they stand in the methods that the answer rewrites. The compact names (P-194, piece 17). A program's own name that the library has too (R-1629, R-1659, R-1235). Names bound to two unlike pairs (R-1713), and a call decided by the order of an overloaded function (R-1700). `<` beside the exact `=`.

**Its design is not known.** The dispatch of varargs (R-1507, R-1726), since a call can have any number of arguments. The where-clause variables that no template carries (R-1742, R-1743, R-867, R-869). A function over `Any` at the type of a function of a pair (R-1708), a new kind of wrapper. A coercion under conditions that may fail at the use (R-1716 with R-773). An object expression, whose captured names have no types before the check. The checker's large pieces (25 to 27), which need a probe each.

**It meets a patch that is being built.** Walk's getters and setters after the desugarer (R-1360, R-1647, R-1704, R-1727), whose cure is known: E changes the same lines. The headers rebuilt by hand (f3), which needs `Fortress.ast`. One writer of arrow and tuple classes (20), one factory of class writers (24), and the run-time classes' names written as text, for pieces 3, 5 and 16.

**It is not worth a lane tonight.** The tests' move onto the one library (f4): its next step is to read 567 expected failures against their rows, a probe. Every timing, and every change for speed.

## 6. Decisions of this record

Each is mine, on the evidence named; none is a question that a decision on record leaves to the curator. The seven that they may want to turn round stand in section 1.

1. **Two runs, not three.** Nothing in run 1 builds on another rung of it. Run 2 holds what comes as a finished patch of the probe session.
2. **Rungs by the place of the code, not by the row's area,** so that no two edit one method. So the export check's reading of a setter is X's, and the variance check's is Q's.
3. **Piece 11 before piece 5,** against the list's order. The probe built it without 5, and its patch applies on the landed tree.
4. **No rung on which methods a class holds,** though a row there runs a wrong body in silence: section 5.
5. **R-1699 and R-1737 stay out,** though the specification answers them.
6. **Step 7's clearing goes now,** the build's own later: the first has lost its reason with the store, the second waits for the check at `run`.
7. **Three patch rungs, in run 2,** and of the probe session's first four not the plan of a class's methods, which only compares. P has the curator's yes of 24 December, 20:06 UTC; the sentence of P-58 that stood against it is gone.
8. **The rungs that build on nothing wait for no patch.** They are run 1.
9. **The numerals at one position of the branches' tuples take one default together** (T, step 1). `Specification/basic/inference.tex`, "A Numeral Whose Conversions Tie", speaks of the branches' numerals as a whole. The reading by position follows the text's own rule for a type parameter, which holds together only the numerals that this parameter takes, and it is what walk does in kind. One word of the curator's turns it round.

## What this rests on

`reviews/cleanup-batch-candidates-2026-12-24.md`; `compile-ladder/climb-batch-44b/`, all five files; `reviews/batch-44-review.md`; PLAN, "Climb batch 42's content" and phase 4's lines for the checker, walk and the code generator; the ledger's rows by number; `reviews/architecture-debt-2026-12-22/`, RANKED and the run time's review; `perf-probes/names/REPORT.md` on `probe/names`; the probe session's brief and state, and its branches with the copies of its workers' trees as of 14:50 UTC; the times and tokens of runs `wf_74279671-fdb` and `wf_3cc86150-4f0`, read from their transcripts; and the code at each place cited, at `8e093244db`. Nothing was built and no program was run. The trials of patches ran in a scratch index and a scratch worktree.
