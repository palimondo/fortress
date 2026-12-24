<!-- The record of climb batch 44: one batch of two runs with a fixed list, approved by the curator on 2026-12-23 ("Yes", to the coordinator's proposal of about 19:05 UTC; the go at 19:19 and 19:25 UTC, after the rehearsal and the Fable review: HELD.md, "The go for climb batch 44"). What the batch gives, decides and deletes; how it is run and rehearsed; and each rung's section, which is its worker's brief word for word. Its rungs were drafted in CLIMB-BATCH-44-notes.md; each defect was looked for again in main's code on 2026-12-23. A place that waits for a worker's final report stands between two @@ signs, and the generator refuses a section that still holds one. -->

# Climb batch 44

## 1. For the curator

One batch in two runs. The first lands four finished pieces. The second lands ten repairs on top of them. The list is fixed: nothing that a run finds adds to it.

**What the first run gives**

- **`fortress run` runs the program that you just compiled.** Today, after an edit, a type check and a compile, the old text can still print. Each kept result now says what it was made from, and is used only where that still holds. A changed library no longer leaves an old constant in your compiled program.
- **The type checker answers a question once.** `RationalTest` asks 3,030 times which declaration a call runs, and only a few hundred of the questions differ. The checker's part of its compile goes from 25 to 31 seconds down to 3 to 4. Where one process compiles many programs, it goes from 18 seconds to 0.9.
- **The gate's last step takes about 15 minutes, not 52,** since one process compiles all of its 500 programs. For that, nothing of one compile may reach the next. Twelve kinds of leftover were found, and all go. One example: after one program with a wrong `covariant`, every later program was refused with that program's error.
- **The test suites start their longest part first,** which saves about four minutes.

**What the second run gives**

- **A pair prints as a pair.** `println(<|(1, 2), (3, 4)|>[1])` prints `4` when it is compiled. It will print `(3,4)`, as in the interpreter. This comes first, since the last batch made the wrong answer more frequent.
- **The checker stops accepting programs that then die.** Today a crate of strings can pass for a crate of integers.
- **Mistakes with fields are refused.** An object that never defines a field that it inherits, or the setter of one that can be set, compiles today, and dies when something uses it. Where the field comes from an imported interface, it still compiles: the interface cannot say whether the field is defined behind it.
- **Sizes.** `2^-1` as a size is refused. A valid program with a condition on its type is no longer refused.
- **Six kinds of valid programs that die compiled run.** One is `matrix[\RR64,2,2\](1.5)`. So does a pair that holds the variable of a `typecase` clause.
- **The interpreter's check at load** accepts one valid program that it refuses today, and refuses two that it accepts. `override` with a parameter of type `Any` works on both paths.
- **Your own type may be named `Character`, `FlatString` or `Boolean`.** Today such a program dies compiled.
- **The check of what a file promises to others** finds three mistakes that it misses today, and its error names only what is missing. A file whose two interfaces share a part is no longer refused.
- **The library** divides a `ZZ32` by a `ZZ64` with `DIVREM`, compares a `ZZ32` with a fraction in both orders, and finds two numbers equal when their values are (item 4 below).
- **Small ones.** The first array of a new length makes fewer classes. A class that fails to load gives its own error at the second request too. A second program that uses a grammar compiles.

**Decided without you.** Each stands as written unless you turn it round. One word is enough, also after the landing.

1. **The caches take the team's design,** the store. It gains the two things that our own repair had and the store lacked: a class file that was written over is noticed, and the result of a `typecheck` is kept. All else of our repair is in the store already. That follows your word of 17:15 UTC on 23 December: "continue the Teams work".
2. **A program that was linked keeps the library that it was linked with,** until it is linked or compiled again. The team wrote it so for a linked component: "not corrupted by actions on other components". After a plain `compile`, `run` takes the newest library, as today.
3. **`n SEQV 7` is `true`** for a `ZZ64` 7, by your rule that a number written beside a value takes the value's type. It has one ugly side: your own function of two `Any` parameters that prints, called as `show(x, 7)` with an `RR64` `x`, now prints `7.0` and not `7`. No program that we have does this. `print` and `format` stay as they are, by an exception to the letter of your rule: at a parameter that takes any number of values, as `format`'s `Any...`, each value stands by itself, so a number written there keeps its default type. Without the exception `format("loss %f after %d steps", x, 7)` stops, since its 7 becomes `7.0`.
4. **`=` between two numbers that no type can hold together says whether they are the same number, exactly:** the `ZZ64` 3 equals the `RR64` 3.0, where today the answer is `false`, and 2^53 + 1 does not equal the float 2^53. This is what the second Fable review recommends, and you asked me to take its answer as the default. `n < x` and `n + x` stay errors, as today, until you write the conversion.
5. **A program that the specification calls wrong is refused from now on,** also where it happens to run today. Section 2 lists 15 kinds, one of them a limit of our compiler and no fault of the program. If such a refusal hits the library, a team test or a demo, the program is respelled only where its right form is plain. Else the step stays out, and you read about it. No line of microGPT is changed for it.
6. **Two interfaces may both declare an `area`,** if two functions of the component serve them. One function that serves both is refused. The team wrote into the specification's notes in November 2009: "A definition in a component must not match more than one declaration in exported APIs." It built that check, and the check works for types alone. I apply its word, the definition, to functions too.
7. **The checker's target of one second is reached where one process compiles many programs, and not in a fresh one.** There a check of `RationalTest` takes 0.9 seconds; in a fresh process it takes 3 to 4, and about 2.5 of them are Java warming up. What is there lands, and the rest is planned later. It does not wait for the benchmark suite.

**What it deletes**

- *Of the team's code, no file.* With the store, `PathTaggedApiName.java` becomes `TaggedApiName.java`: its tag is the content now, not the path. Out of the caches' code go the parts that judged a kept result by its date: `OutOfDateVisitor` and `CacheVisitor` with their helpers in `GraphRepository.java`, the methods that give a date in seven files, the six methods of `ForeignJava.java` that kept a file of dependences, and four methods of `NamingCzar.java` that named files by their path. Their idea, a kept result that knows whether it still holds, lives on in the store, which does it by content.
- *Of the revival's code,* the search for a call's declaration inside `Functionals.scala`, which moves whole into a module of its own.
- *Two lines of the team's stop running and stay in their file as a comment:* the map in `FException.java` that keeps every raised exception for ever, and that nothing reads. The comment says what it seems to be for.
- *Two repeated checks of the team's,* marked "for debugging", and a debug text of the code generator run only when somebody debugs.
- *Tests.* Nothing is lost. Expected failures become plain tests under a new name; the reports list each with its new name.

**What it leaves out,** each kept for a later planning:

- `=` on tuples of any length, which you want designed first. Tuples of four and more stay as they are.
- Whether a program may use a name that the library also has, such as a local `even` or a function named as an imported constant. That needs your judgement.
- `<`, `>` and their kin between two such numbers. They should answer exactly too, and need a small design first.
- Your own whole-number type as a shift count or an exponent, `x^k`. It needs a judgement first: what the library's closed trait of whole numbers, `AnyIntegral`, should promise (your P-44).
- A check, when a program runs, that its parts still fit the library. Until it is there, the build goes on emptying the caches' folders.
- A sum over a number type of your own; operators as parameters in the interpreter; the interpreter's half of a getter's type.
- What comes after it, in this order: the clean-up of the compiler, then the unboxing. The benchmark suite is designed with you before any speed work on programs.

**Time and tokens.** Before the launch, a rehearsal puts all finished pieces on one tree and looks for what they do to each other. The first run then takes about 3 hours. The second takes about 7: its ten rungs about 5, the merge, the gate and the landing the rest. Tokens: about 4M for the first run and 12M to 14M for the second, at the 1.2M to 1.4M a rung of the last two batches. The rehearsal is not in it, 1M to 2M by my guess.

## 2. How it is run

### The manifest

Run 1 is climb batch 44, run 2 climb batch 44b. `explorations/compile-ladder/plan-44/manifest/` makes each run's block of the script from this table, the run's intro below, section 3 and its own `lists44.py`, which holds each rung's one line and its briefing:

    python3 -B lists44.py --run N      every key is one place on this checkout
    python3 -B gen44.py --run N        writes tmp/manifest44.js or manifest44b.js
    node check44.js --run N [--write]  checks it in a scratch copy of the script, and splices it

Each stops at an open place and at a report that is not on `main`. With `--open` they tell these and go on, and nothing is spliced. The minutes only order the start.

| run | rung | slug | title | phase | minutes |
|---|---|---|---|---|---|
| 1 | C | `rung-store-of-components` | The disk caches as the team's store of components, by nine patches | 6 | 80 |
| 1 | J | `rung-one-compile-after-another` | A compile leaves nothing for the next one, and the gate's last step compiles in one JVM | 6 | 50 |
| 1 | D | `rung-checker-choice-of-declaration` | The checker's choice of a call's declaration, a module whose answers are kept, by eight patches | 4 | 55 |
| 2 | P | `rung-tuple-at-any-parameter` | A pair, or the void value, passed where a parameter has the type Any | 4 | 75 |
| 2 | A | `rung-checker-accepts-what-dies` | Four verdicts of the checker against the rules, the type of a typecase's variable, and its check repeated at a refusal | 4 | 125 |
| 2 | F | `rung-fields-inherited-getter-naked` | Fields: an inherited one that nobody defines, a getter of another type, and a trait's field without self | 4 | 120 |
| 2 | Z | `rung-sizes-uncomputed-reference-coercion` | Sizes: an uncomputed size at the class loader, a reference to an overloaded name, and a coercion's object clause | 4 | 110 |
| 2 | G | `rung-compiled-dying-programs` | Six kinds of valid programs that die compiled | 4 | 130 |
| 2 | W | `rung-walk-load-check-override-any` | Walk's load check over expansions, no parameters and varargs, and override at Any on both paths | 4 | 150 |
| 2 | M | `rung-own-type-beside-runtime-class` | A program's own type named as a run-time class, and a size named twice | 4 | 110 |
| 2 | E | `rung-export-check-two-apis-where` | The export check: two apis satisfied by one function, one api's errors in another's, and where clauses | 4 | 100 |
| 2 | B | `rung-library-integers-order-of-operands` | The library's integers and fractions in either order, a numeral beside a value at Any, equality by value, and owed tests | 4 | 140 |
| 2 | K | `rung-loader-first-error-array-witness` | A failed class's first error, the array factories' witness without a length, and a grammar's cached parentheses | 6 | 100 |

The other fields: C, J and D say `finishedPatch: true`, and J `landsOnlyWith: ['C']`. No rung writes state, brings a step into the gate, declares a checker count or a crash, or has the stage as its test. No program is known to leave the list of the gate's step 7. A section's paragraph "Points to report" becomes the list of that name, one point for each sentence.

### What is refused from now on

Fifteen kinds. The first fourteen are wrong by the text that the rung's section quotes; the eighth shows when the program runs, the others are static errors. The fifteenth is valid, and the compiler cannot do it yet:

1. A crate of strings where a crate of integers is asked for, also where another interface declares a plain `Crate` (A).
2. A numeral out of its type's range in a `try` with a `finally` (A).
3. `covariant` or `contravariant` on an object's parameter (A).
4. An object that does not define a field that it inherits, or the setter of a `settable` one, where the trait is of its own component, compiled; the interpreter refuses it already (F).
5. A field whose own getter gives another type, `x: ZZ32` beside `getter x(): String`, compiled (F).
6. A trait's field read without `self.` in the trait's body (F).
7. A reference with a written size, `k[\0\]`, where no fitting declaration's condition holds; the interpreter refuses it already (Z).
8. A class at a size that is no number, such as `2^-1`; the interpreter refuses it already (Z).
9. One function or variable that serves a declaration of each of two interfaces, neither containing the other (E).
10. A method of an exported trait without the `where` clause that the interface writes (E).
11. An entry of an `extends` clause without the `where` clause that the interface writes (E).
12. `f(x: Any): String` beside `f(): ZZ32`, under the interpreter; the checker refuses it already (W).
13. `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32` (W).
14. A method's size parameter that has the name of a size variable of its trait's `where` clause (M).
15. `p.m(s asif Object)` on a value of a type parameter whose bound overloads `m`, compiled. It ran the wrong declaration without a word. The same call on a value of the trait's own type is refused already (R-818; G).

### What every agent of run 1 reads first

This run is climb batch 44, run 1 of the record CLIMB-BATCH-44.md. Its three rungs, C, J and D, bring finished patches onto the batch's code. The rehearsal had them on one tree, in the order C, J, D, built, with their tests, and its results stand in each section. Nobody repeats them, and nobody designs a patch again.

Three of these rungs change what the compiler remembers, so what they do to each other matters more than what each does alone. If you see that one of them keeps something that another one empties, or the other way round, report it, whichever rung is yours.

C, J and D carry changes of the tools under explorations/coordinator/tools/ in their patches. Those files are theirs to change here, though rung.md keeps the folder from a rung.

With C in a tree, a file's date decides nothing. A touch compiles nothing. To force a compile, change the text, or remove the unit's entries, analyzed_cache/P-*. `fortress compile -debug repository 1 P.fss` says for each unit whether it is in the store.

C renames a Java class, and no step of the build removes the class file of a source that is gone (ledger R-1680). So C's worker runs `ant clean` once after its patches and before its build, and the gather does the same once in the main tree, after it has applied the rungs and before it builds.

For the gather. The order is C, J, D. Two patches meet at the end of the case of a reference in Functionals.scala: J's first makes a reference keep its overloadings in the order of their declarations, and D's third makes the types of a reference once and keeps them. git stops there when D comes after J, and nowhere else. Both hold on the merged tree: D's lines, with the one call `addOverloadings(fn, byPlace, false)` in the place of the two nested ones. The rehearsal's file holds the lines as they were tested: explorations/coordinator/evidence/climb-batch-44-rehearsal/functionals-c-j-d.txt.

### What every agent of run 2 reads first

This run is climb batch 44, run 2 of the record CLIMB-BATCH-44.md: ten repairs on the landed tree of run 1. Each section says what is wrong, with a program that shows it, what is right, and what is known of the place. The defects were seen again on main's code on 23 December. Where a section names a repair, it is what the reading or a trial points to. If the code shows a better place, take it and say why. If the repair turns out to need a design, or to be larger than the section says, stop that step, report what you saw and do the next one: no rung designs a new structure (P-205). A section's steps are independent, unless it says otherwise. Each is a commit of its own.

**A refusal that hits somebody's program.** Some steps refuse programs that run today, since the text calls them wrong. If such a step refuses a program of the library, a test or a demo of the team's, or microGPT, look at that program. Where its right spelling is plain, respell it in the same commit and keep what it checks (P-79); your report gives each line before and after. Where it is not plain, leave the step out of your branch and return the program with its message. Never touch a line of microGPT: there the step stays out. The revival's own tests that break the rule are corrected. Nothing stops for this.

**What this run may decide.** Each step here has an answer that the specification, the team's text or a decision gives. If you find that a step needs somebody's judgement after all, leave it out and say what the question is.

**The checker's speed** (P-148). A rung that changes the checker or the name binding makes its change fast in the same rung. A, F, Z, E, W and M do, G with its third case and B with its third step. When the change is right, time the count stage once on the base build and once on your tree, one right after the other. If yours takes several times as long, find out why and mend it. A small difference is noise. No profile and no second pass where there is nothing to find. A question that the checker is asked again and again gets its answer kept by the rule of TypeAnalyzer.kept (F-235), and never in a memory of your own. Which declaration a call runs is kept since run 1, by its question, `QuestionShape` in `KeptChoice.scala`: whatever the choice newly reads needs a place there. A program checked with `-Dfortress.analyzer.answers.cache=false` gives the same messages if nothing is missing.

**One JVM compiles many programs since run 1,** in the gate's last step, and nothing is cleared between two. So a new piece of state in the compiler belongs to one unit, one jar or one command, and what is written out of a set goes in the order of the declarations (`STypesUtil.declaredBefore`), never in the set's own.

**No whole suite and no demo.** Your own tests, and the tests that name the thing that you changed. The gate runs the rest once.

**The store of components is in this tree.** A touch compiles nothing. After an edit of a library component, `fortress compile` of that component is enough: a program made by `fortress compile` then runs with it, and one made by `fortress link` keeps the old one until it is linked or compiled again. After an edit of a library's interface, run `explorations/coordinator/tools/library-build.sh`. If you try an edited class before the build's on the class path, take a fresh copy of the caches: the store names what such a run makes by the build's stamp. To see an entry's lines, read the `.fingerprint` file beside it.

**Where a test goes.** A section names the files that hold tests of the same family. A new case goes there. If you delete or rename a test file, your report names the test that holds its assertion now.

**For the gather.** The record's section "How the rungs meet" says who edits what in each shared file. Among the finished patches git stops at one place, `CodeGen.methodCall`, between G and M: explorations/coordinator/evidence/climb-batch-44-run-2-patches/gather/methodCall-g-m.txt has the lines that take the place of both sides. On the merged tree run these programs, each where two or more rungs meet. Their folders are explorations/coordinator/evidence/climb-batch-44-run-2-patches/programs/ and explorations/perf-probes/batch-44-trials/programs/.

- On both paths, compiled against the one library: `MeetTuplesAndNumerals` (A, B), `MeetReceiverAndNumerals` (G, B), `MeetOneCallTwice` (B on run 1's checker), `MeetOverrideAndReceiver` (G, W), `MeetOwnTypesAndRest` (M, W, G, B, K, A). The last two have run compiled alone so far, since they need the interpreter's half of W.
- Compiled against the one library: `MeetEqualityByValue` (B, A, G, K); `OwnNameAndZero` (M, G).
- On both paths: `OverrideAnyOwnType` (P, W), a call at the object's own type that hands a written pair to a parameter of type `Any`. Neither rung alone can run it compiled.
- Compiled, and still to be written: `v.m((1, 2))` for a `v` of a type parameter whose bound declares `m(x: Any)` (P, G).

### How the rungs meet

**Run 1.** On the index alone, the patches of C, J and D apply in this order to main at 9b69657116, but for the one place that the gather's paragraph above names. Each rung's folder applies to main alone, tried at 3175b5f48d. Main's `ProjectFortress/` and `Library/` have not changed since 26837a83fe; its tools and `build.xml` have.

Where they meet without a conflict, which only runs can show, is the rehearsal's work, below.

**Run 2.** Each shared file, and who edits what. No two rungs edit one declaration, but for the first line.

- `CodeGen.java`: P in `evalArg`, and in `forMethodInvocation` at the call that puts the arguments on the stack; G in the same method some hundred lines above, where the receiver's type is a type variable, on the line after P's call, and in `methodCall`, `parameterTypesAtInstance`, `bindAndGenerateClauseBody`, `bindElements`, `forAssignment` and `forFunctionalRef`; W in `generateForwardingFor` and `tupleElementsMethods`; M at the five callers of the special types, `castReceiver` and `methodCall` among them. **The one conflict of the finished patches is in `methodCall`,** between G and M: G's form of the method, with M's two questions in it. explorations/coordinator/evidence/climb-batch-44-run-2-patches/gather/methodCall-g-m.txt has the lines that take the place of both sides, as they were tested.
- `Functionals.scala`: A in `tupleJoin`; Z in the case of a reference. `Misc.scala`: A at the three places that give a `typecase` clause's variable its type, M some 350 lines below, where an object's name is a value. `CoercionOracle.scala`, `TypeAnalyzer.scala`, `VarianceChecker.scala`, `STypeChecker.scala`: A alone.
- `DeclarationChoice.scala`, `Numerals.java`, `NonPrimitive.java`: B alone. `OverloadedFunction.java`: B at the choice of a numeral's type at a call; W at the load check.
- `OverloadingChecker.scala`: F beside `checkSetters`; W in the loop of `checkOverloading`. `ExprDisambiguator.scala`: F at the scope of a trait's body; M at `checkForShadowingType`. `AbstractMethodChecker.scala`: F alone. `ExportChecker.scala`: E alone.
- `Naming.java`: Z. `NamingCzar.java`: M. `InstantiatingClassloader.java`, `NodeReflection.java`, `CodeGenMethodVisitor.java`, `FException.java`: K.
- `FortressLibrary.fss`: B at the integer types, at `QQ` and at the general `=` with its helpers; K at `array1` and `array2`.
- `Library/String.fsi`: B. `Specification/appendices/changes.tex`: A, F and B, each at entries of its own. `Specification/basic/inference.tex`: A; `conversions-coercions.tex` and `expressions/literals.tex` beside it: B.

What run 1 has moved under them: the choice of a call's declaration is in `DeclarationChoice.scala` after D, and `Functionals.scala` is some 560 lines shorter; `tupleJoin`, the case of a reference, `outOfRangeAt`, `isAbstractMethod` and the case of two instances in `TypeAnalyzer` stand as they were. J has emptied the variance checker's errors (R-1607), mended a folder's name in a class (R-1668), and given the lists that the overloading checks read the order of the declarations, so none of this is in run 2.

**The finished patches of run 2 ran together on 23 December,** all on one tree above run 1's, with both libraries built: nothing that one does hurts another (explorations/coordinator/evidence/climb-batch-44-run-2-patches/README.md, "What they do to each other" and "What ran"). On 24 December each rung's patches, with B's `infinities.patch` last among its three, applied alone on the tree that run 1's gather had committed (`a753eff0a0`), in the order that its section gives; all together they stop at the one place above.

The gather's paragraph in the run's intro, above, has the programs that it runs on the merged tree, each where two or more rungs' changes stand in one call or one expression.

### What is tried, and what is only read

The draft called a repair known where a run shows its cause and the place is named. That is not a trial. This table says how far each has come. Five steps were tried on 23 December, each alone and all together with G's patches, under the names W5, M1, E1, F1 and A3: all work, none hits a program of the library or a test of the team's, and none changes a class file of the one library (`perf-probes/batch-44-trials/REPORT.md`).

| rung, step | how far | the smallest trial that settles it |
|---|---|---|
| W4 compiled (W5), M1, E1, F1, A2 (A3) | finished patches, a pair for each, tests and code | none |
| G1, G2, G3 | finished patches, 1 to 6 of `perf-probes/dying-programs/` | none |
| F3, a trait's fields out of scope | half tried: with the line gone the one library loads, and 625 of 1,121 programs of the interpreter's suite ran, none failing | none; the gate shows the rest |
| K3, the array factories' witness | a finished patch, tried on both paths, and again on run 1's tree | none |
| A6, the type of a `typecase` clause's variable | a finished pair of patches, made and tried on run 1's tree | none |
| B3, a numeral beside a value at `Any` | a finished patch, fitted to run 1's tree and tried there | none |
| B4, `=` by the exact value | two finished patches, tried on run 1's tree on both paths; with the second, the infinities, only `FortressLibrary` of the fourteen components was compiled again | none; the suites, the count and microGPT are the gate's |
| K5, a grammar's cached parentheses | tried by climb batch 41 | none |
| all others, W4 under the interpreter among them | read, each a few lines at a place that a run points to | none: the rung's own test is the trial |

### The rehearsal, before run 1's launch

**Done on 23 December,** but for the last of the workflow's tools, point 6, which runs now. Step 7's list passes whole (rung J's section). The report: `evidence/climb-batch-44-rehearsal.md`; the patches that the rungs apply are in the folder beside it. The four places of point 3 hold, but for one count, which nobody gave back after a check in the midst of a compile: C's ninth patch repairs it. Its brief was:

One worker, on one tree seeded from the base build. Its reason: C, J and D each change what the compiler remembers, and each was tried without the other two. It gives back patches that a rung can apply alone, and the text for the open places of this record.

1. **The tree.** The eight patches of C, then J's, then D's, one commit for each, on main's head. J's third patch stays out, since C cures what it cures. The conflict in `Functionals.scala` is settled as the gather's paragraph says. `ant clean` once, then the build and both libraries.
2. **Their tests:** `ComponentStoreJUTest`, `ComponentFactsJUTest`, `NumeralCoercionFoldJUTest`, `NeighbourCompilesJUTest`, `SiblingFolderJUTest`, `DeclarationChoiceJUTest`, `KeptChoiceJUTest`, the four test classes of the checker's older memories (`ReductionMemoJUTest`, `ExclusionMemoJUTest`, `TraitTableMemoJUTest`, `AnswersMemoJUTest`), `MethodSizeJUTest`, `DispatchOrderJUTest`, `OpenedSizeTableJUTest`, `SyntaxAbstractionJUTest`, and the two refusals that D adds.
3. **New tests for the places where they meet.** Each is written to fail if the one piece forgets the other:
   - *What one JVM remembers from program to program.* D's kept answers beside C's kept interfaces: two programs that ask the same question of a call and must get different answers, since an interface of one name says something else in each folder. Compiled one after the other in both orders, each gives the class files and the messages of a JVM of its own.
   - *A component checked in the midst of another's compile.* C checks a library component when a program asks for its facts. J starts the numbers of fresh static parameters again at each check (`SNodeUtil.startFreshNames`), and C gives back only the table of opened names (`KindEnv.giveBackOpened`). D keeps answers while a component is checked. So: a program that needs both kinds of names and asks for facts in the middle compiles to the same class files as with the facts already there.
   - *The memory of interfaces,* `CacheBasedRepository.getApi`: an interface that is edited between two compiles of one JVM is read anew by both C's memory and D's trait table.
   - *The order of a reference's overloadings* (found on 23 December by this planning): D names a chosen declaration by its position in that list, and J changes the list's order. A kept answer and a fresh one name the same declaration, whatever the order in which the JVM met them.
4. **The whole list of step 7,** once, by J's driver on this tree: 495 verdicts, those of the last landed gate, and no line `SLOW`. J's own proof had neither C nor D under it.
5. **The count stage** once: the table and the output of the last landed gate, and the seconds of CPU. **The one library's fourteen** compared with main's class files: only the 90 numerals and two opened names of C's report differ, and what D's report names.
6. **The workflow's tools** that no real tree has seen, by the list in `reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md`, section 9, "Still to be shown".
7. **What it hands over.** For each rung, its patches on file under `explorations/`, each applying to main alone, with every test of a rung green on that rung's own branch. So the two tests of J's second patch, which need C, become two methods of `ComponentStoreJUTest`. The lines for the gather. The text for each open place here.

### The launch of run 1

On 23 December at 21:30 UTC, at `5f8704a944`, after the rehearsal and the Fable review of this record (`evidence/climb-batch-44-fable-review.md`).

### Between the two runs

1. Run 1 landed and pushed. Its record landing need not have ended.
2. This record's sections of run 2 were read against the reports of run 1's three rungs and their skeptics, and against the tree that its gather had committed (`a753eff0a0`); their line numbers are of that tree. No report sends anything to a rung of run 2: what the three left goes to new rows, for the next planning. Read once more only what the judges, the gate's repairs and the review of run 1 change after it, and what the review routes to one of these rungs.
3. The skill's sentences that run 1 makes false, before any worker of run 2 reads them. The `record.md` of the rungs C and J lists each with its place and what holds now ("For the skill", "Rules for the skills").
4. The finished patches of run 2 tried on the landed tree: `bash explorations/compile-ladder/plan-44/manifest/try-patches.sh`, a few seconds. Each rung's have to apply alone; together they stop at the one place that the gather knows.
5. A new base build on the landed tree, and the generator's block for run 2.
6. The disk. The script asks for 19 GB free for ten rungs. The worktrees of what has landed by then go first: those of the caches, of the checker's probe, of the last step, of the rehearsal and of climb batch 43.

**Rung B's fourth step,** `=` by the exact value, is in this run by the curator's word of about 00:30 UTC on 24 December, to take the default of the second Fable review ("take its new default"; `HELD.md`; review-queue item 714). It is commits of its own, so it can be taken back alone.

### The gate, and what it should show

**Run 1** against climb batch 43's (`compile-ladder/climb-batch-43/gate/`): 4,582 tests, none failing; 72 atomic runs; the checker's count 0 and the distance 0, no crash; step 7's 496 programs, the 495 of that gate and `tests/IntSemanticsRungI.fss`, which joined there.

- `testFast` gains the classes named under the rehearsal and loses none. It starts the one library's track first.
- Step 7 runs by J's driver, about 15 minutes. A line `SLOW` is new: it names a compile of more than 60 seconds. None is expected: `RationalTest`, which stood at 34, compiled in 7 on the rehearsal's tree.
- The incremental library equals the one from nothing.

**Run 2** against run 1's. The tests grow. An expected failure that is promoted under a compiled folder may take its companion `...Link.test` with it, so a class can count one test less than before; the rung's report names the test that holds the assertion now, and the gate's judge reads it there. Step 7's list gains the programs that the rungs add, `tests/ArrayElementAlgebra.fss` among them. No program leaves it. `compiler_tests/XXXTupleClauseSpreadRungG` becomes a plain test by A. B's fourth step gives the library's general `=` a longer body, and nobody has timed it: compare the seconds of microGPT's quick checks with run 1's. A new row of the checker's count is most likely F's or A's refusal at a declaration of the library, and then that step should not have been on the branch.

### After the landings

- `rungs.csv`: the phases of the table above.
- The class check, `explorations/coordinator/tools/link-check/`, is on `main` since 23 December (`1b3822fadd`). The coordinator runs it over the jars that run 1's gate kept, by its README, "What a batch's gate keeps", and adds it to the gate's steps, report only. After run 2 it runs again, and the lines of its `known.tsv` for R-1603 and R-1495 go: what they covered has to be gone.
- P-150 takes its exception: one step of the gate keeps one JVM for its compiles (the curator, 16:4x UTC on 23 December).
- Rows, FACTS and POSITIONS as each rung's `record.md` says. Review-queue items 713 and 714 close. PLAN loses the batch's two lines under phase 6, and its list for the next planning what landed, each entry that names climb batch 44 or 44b: "A pair or `()` at a parameter of type `Any`", R-1495, the first half of "The disk caches" and of "The checker's speed", and items 1, 2, 4, 5, 13 and 14 of climb batch 43's list.
- The skill's `references/revival-changes.md` takes B's two answers: the point on `n SEQV 7`, and the paragraph on each number type's own `=`.
- The places that still empty a caches folder go one by one, now that the store tells a stale entry (P-211), but for the build's own: those wait for the check at `run` (PLAN's list for the next planning). The list is in `reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md`, section 6.

## 3. The rungs

Run 1 holds C, J and D, run 2 the ten from P to K. The paths of Java and Scala files are under `ProjectFortress/src/com/sun/fortress/`. Line numbers in run 2's sections are of the tree that run 1's gather had committed, `a753eff0a0`; where the landed tree differs, find the place by the name that the section gives. Each defect of run 2 was looked for again on 23 December on main's code before run 1: by a run of its program, by its expected failure in the last landed gate, or in the code, where a section says that something is read.

### C. The disk caches as the team's store of components, by nine patches

**Wrong today.** `fortress compile` judges a kept result by the dates of files, and never looks at the class file. Edit, `typecheck`, `compile`, `run`: the old text prints (R-757). Two programs of one name in two folders: the other one runs (R-1612). A source replaced by an older file: the replaced program runs (R-1613). A result of an earlier phase is taken as finished (R-1614). An interface that a root interface of the library imports is edited, and nobody reads it again (R-1615). A half-written result stops every later run (R-1616). A renamed method of a Java helper is not seen (R-1617). Two scripts and the compiler work out the folder apart (R-1618). One folder used with two libraries keeps the wrong class file (R-1619). And the code generator takes facts out of other components' results and tells nobody: a program keeps the constant that a changed coercion gave it (R-1611), and one source gives two sets of class files (R-1576, R-1667, R-1540).

**Right after.** A finished component or interface is a thing that never changes. It is named by the hash of all that it was made from: the text, each interface that it refers to at any depth, the compiler, the library, the settings, and each fact that its code took from another component. A compile looks whether that thing is there. Nobody asks any more whether something is still good. This is the team's own store of components, the specification's "fortress", finished as far as today's commands need it. The curator chose to extend the team's work (17:15 UTC on 23 December).

**The patches,** nine, in explorations/coordinator/evidence/climb-batch-44-rehearsal/C/, in the order of their numbers, with git apply --index: 0001-the-store.patch, 0002-the-folder-by-one-rule.patch, 0003-a-linked-program-keeps-its-parts.patch, 0004-no-place-on-the-disk.patch, 0005-a-component-publishes-its-facts.patch, 0006-opened-names-numbered-in-a-component.patch, 0007-a-jar-that-was-written-over.patch, 0008-unfinished-work-under-its-own-name.patch, 0009-what-one-jvm-keeps.patch. The seventh and the eighth bring what our own repair had and the store lacked: a class file that something wrote over is made again, and the result of a `typecheck` is kept. The ninth comes from the rehearsal: a check of another component in the midst of a compile gives back the count of the fresh names too. The first eight are those of explorations/reviews/component-store-design-2026-12-23/patches/, unchanged, and NOTES.md there is the probe's report: section 2 for what the team left open and what stands there now, section 5 for the parts, section 6 for the tests. The report of the comparison with our own repair: explorations/reviews/cache-designs-compared-2026-12-23/REPORT.md.

The tests are in the patches: `repository/ComponentStoreJUTest`, 23 methods, and `compiler/codegen/ComponentFactsJUTest`, three. The first patch holds the tests of its own rows, so its test file goes on first, alone, for the failing run. Three of the 23 come from the rehearsal, in the ninth patch: an interface of one name in another folder, an interface that is edited between two compiles of one JVM, and the names of opened types from one compile to the next (R-1667).

**The word.** The file beside a kept result is its fingerprint, the curator's word (14:39 UTC on 23 December). "Record" is the project's memory and nothing else. A comment or a message of the patches that still says record for that file is mended here.

**Already shown.** On main's code before this batch: the prelude's five jars the same byte for byte; of 5,158 classes of 410 test programs two differ, by the numbers of opened names; in the one library's fourteen jars one class of List differs so, and 63 of FortressBuiltin by 90 numerals that are constants now. 177 compiled tests named for numerals, coercions, opened types and apis pass. Two trees built apart from the same sources share one store. These ran on the first six patches; on all eight the 20 methods of `ComponentStoreJUTest` pass. On the rehearsal's tree, with all nine and J and D on it: `ComponentStoreJUTest` 23, `ComponentFactsJUTest` 3 and `NumeralCoercionFoldJUTest` 10 pass; the prelude's 583 class files are main's byte for byte; of the one library's 3,478, 64 differ, 63 of FortressBuiltin by the 90 numerals and the one of List. On main with C alone `ComponentStoreJUTest` passes too. The rehearsal found one defect where C and J meet, which no class file or message had shown, and the ninth patch repairs it.

**Checks left.** None. The gate runs the interpreter's suite, the atomic runs, microGPT, the count and the distance on it for the first time.

**What a user notices,** and so what the skeptic tries. A touch compiles nothing. A text that comes back is there at once. A program that was linked keeps its library until it is linked or compiled again. A compile that is refused leaves the last good program in place. A jar that a tool wrote over is made again by the next compile or link of its component. A command that stops at an earlier phase, as `typecheck` does, keeps its result under a name of its own: the same command finds it again, and nothing takes it for a finished one (R-1614).

**Its known limits,** which are no findings: `run` looks at no jar's content, and a compile of a program does not look at the library's jars, where `link` does. Four old entries of a unit are kept, so six variants of one name in one shared folder make each other again.

**Not in this rung.** A check, at the run of a program that was only compiled, that its parts fit together: `run` judges nothing, so such a program can meet another library's interface, and ends in a NoSuchMethodError. Until that check is built, the build goes on emptying the caches folders. The class headers behind R-1610. R-342 with R-1520: the interpreter refuses a pair of operators only on the run that analyses their component. The team's `HygienicRenamer`, `JavaDBRepository`, `linker/` and `bin/comp/` stay (P-210); of the linker only the lines change that the third patch names.

**Points to report.** Each piece of the team's code that a patch takes away or renames, with the place where its idea lives on. A command that compiles again where it did not, or the other way round, in a use that a script or a test relies on. A sentence of the skill or of a tool's header that the store makes false.

**Rows.** Closes 757, 1612 to 1619, 1576, 1611, 1667, 1684 and 1540. A note on 1242: a compile that leaves no class file now fails.

### J. A compile leaves nothing for the next one, and the gate's last step compiles in one JVM

**Wrong today.** A second compile in one JVM can give something else than in a JVM of its own. After one program with a wrong variance annotation, every later one is refused with that program's error (R-1607). After one refused Java import, every program that imports from the same package is refused (R-1299). After a `walk`, each compile dies. After a `compile`, `parse` refuses a native that it accepts alone (R-882). And a class name holds a piece of the folder's name if the folder's path begins with the tree's own (R-1668). So the gate's last step starts a new JVM for each of its 500 programs, and takes 52 minutes.

**Right after.** A compile gives the same class files and the same messages, whatever the JVM compiled before it. The gate's last step compiles its programs one after another in one JVM, and then runs them two at a time. It takes about 15 minutes with the same verdicts. Nothing is cleared between two programs, and a program that fails is not tried again: a leftover is a defect of the compiler, and it is repaired there (the curator, 16:44 UTC on 23 December).

**The patches,** four, in explorations/coordinator/evidence/climb-batch-44-rehearsal/J/, in the order of their numbers, with git apply --index, each a commit of its own. 0001-ten-kinds-of-state.patch: the ten leaks, with `compiler/codegen/NeighbourCompilesJUTest`. 0002-r-1668-the-separator.patch: R-1668, with `SiblingFolderJUTest`. 0003-the-driver.patch: the driver `suite-compiled/CompileSuite.java` with its `run.sh` and `run-subset.sh`. 0004-the-longest-track-first.patch: testFast starts its longest track, the one library's, first. The first three were made on the branch wip/step7-one-jvm, and BUILT.md in explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/ is their report; the patches in the folder beside it have other numbers. explorations/reviews/workflow-redesign-2026-12-23/REPORT.md, section 10, point 10, has the measurement that the series began with.

**It lands only with C.** Two of the twelve leaks are C's to cure: an interface of the same name in another folder, and the numbers of opened types. C's ninth patch holds their two tests. Without C the driver could give a wrong verdict.

**Already shown.** Each leak's test red on the code before and green after it. The driver tried with a time limit, a full heap, a kill and a stack overflow: the program that was compiling fails, and the others go on. The whole list of step 7, compiled in one JVM in the list's order, in one JVM in the reverse order, and in a JVM for each: every exit code, every message, each of the 4,663 files of the 431 jars and every analyzed tree the same. The step itself ran once by the new driver, on a machine under load: 495 verdicts as they were, and one time-out, `CrossComponentDispatchWalk` in its link, which passes alone. BUILT.md, "The proof", has the numbers. On the rehearsal's tree, with C and D on it, and on main alone: `NeighbourCompilesJUTest` 10 and `SiblingFolderJUTest` 1 pass, and no class file of either library changes.

The whole step 7 ran there once by this driver, with C and D under it, where a component's jar is a link: all 496 programs of the list pass, the last landed gate's 495 and `tests/IntSemanticsRungI.fss`, which joined there, with no line `SLOW`, `JVM-ENDED` or `COMPILER-JVM-FAILED`. It took 988 s at a load of 15 to 20; one JVM compiled 494 of the programs in 256 s, in at most 1,580 MiB.

**Checks left.** None. No program can show the order of testFast's tracks: the gate's log does.

**Points to report.** A kept thing that a neighbour could still see, beyond BUILT.md's section "What stays from one compile to the next, and why it is right". A verdict of the last step that differs between the two drivers.

**Rows.** Closes 1607, 1299, 882 and 1668.

### D. The checker's choice of a call's declaration, a module whose answers are kept, by eight patches

**Wrong today.** The checker asks the same question again at every call. In `tests/RationalTest.fss` it asks 3,030 times which declaration a call runs, and only a few hundred of the questions differ. For a numeral it works out every number type that the numeral can become, to find the one whose name it knew before. That program's check takes 25 to 31 seconds of CPU in a new JVM. Any program with many calls of an overloaded name pays the same way.

**Right after.** Each question is answered once in its scope. The choice of a declaration is a module of its own, `DeclarationChoice`, that takes types, returns its choice as a value and reports no error itself. The curator's target is less than a second (09:20 UTC on 23 December). In a warm JVM `RationalTest`'s check reaches it, 0.9 s for 18. In a new JVM it does not, 3 to 4 s for 25 to 31, of which about 2.5 s are the JVM's warm-up. The program's whole compile among 1,540 others in one JVM takes 3.8 s of CPU for 28.5. No step is added here to reach the target; what is left is said as it is.

**The programs that are accepted and refused, and every message, stay the same.**

**The patches,** eight, in explorations/coordinator/evidence/climb-batch-44-rehearsal/D/, in the order of their numbers, with git apply --index, each a file 000N-*.patch: 0001, a numeral's default by its name; 0002, the module; 0003, the kept answers; 0004, the function that a coercion calls; 0005, a receiver, a type's coercions and their targets; 0006, walks that pass over types; 0007, two lists of parameter types compared type by type; 0008, a test alone, from the rehearsal: declarations in another order give the same choice. The first seven are the probe's, unchanged. Its report is explorations/perf-probes/rational-compile/REPORT.md: sections 5 and 6 for the design, section 8 for the series, 8.3 for what is kept and 8.4 for what each step could break.

The tests are in the patches: `DeclarationChoiceJUTest`, `KeptChoiceJUTest`, and two programs whose refusal must come each time, `compiler_tests/XXXRefusedEachTime` and `XXXCoercionTieEachTime`. These two are refusals that are right, not expected failures of a defect.

**Already shown.** On 2,796 compiles, 1,256 on the compiler's prelude and 1,540 on the one library: each verdict, each message and each of 18,032 classes as main's, but for two texts that vary on main too, the order of two lines before an internal error (`compiler_tests/XXXImportExceptOperator`; with J in the tree it no longer varies) and the number in a made name (`tests/XXXGenericBoundObjectOverlapWalk`). The count stage's total is 0, and its output is the same text; its JVM takes 186.6 s of CPU with the patches and 201.3 s on main's build, as a pair, so nobody times it again. In 86 programs each of 5,848 kept choices and of some 320,000 other kept answers was worked out again, and none differs. `KeptChoiceJUTest` fails on each of four builds that were broken on purpose. The library with the 82 `=` back, once, as the curator asked (09:20 UTC on 23 December): `RationalTest`'s check from 24.5 to 3.3 s. On the rehearsal's tree, with C and J on it: `DeclarationChoiceJUTest` 4, `KeptChoiceJUTest` 7, the two refusals and the four classes of the older memories pass, and no class file of the prelude or of the one library's fourteen changes by D.

**Checks left.** One, by reading: two small changes that were made after the audit of the kept answers, the words of a refusal that is given again, which `XXXRefusedEachTime` holds, and the last change of patch 0007. Read these two in the code.

**Where to attack it.** An answer that was kept where it read something that has changed since: a second scope with another bound for the same name; a second component in one JVM; a component checked in the midst of another; a call that is refused, asked again; two declarations of one type at two places. The key names a declaration by its place in the list of the reference, so also a list in another order.

**Points to report.** An answer or a message of the checker that changes; none is expected.

**Rows.** None: the slowness has no row.

### P. A pair, or the void value, passed where a parameter has the type Any

**Wrong today,** compiled; the interpreter is right in each case. The programs are in explorations/compile-ladder/plan-44/probes/.

    println(<|(1, 2), (3, 4)|>[1])          prints 4, and (3,4) in the interpreter
    p = (1, 2) ; println(p)                 prints 2
    show(p)   for show(x: Any): String      gets the ZZ32 2, not a pair
    h(p)      for h: Any -> String = show   IncompatibleClassChangeError
    t.n(p)    for a trait's n(x: Any)       IncompatibleClassChangeError
    f((k, k)), f(())   for f(x: Any)        stop the code generator

The first five lines compile without an error. R-1166, R-1080 and R-1679 hold the first three and the last. The function type and the dotted method were found by this planning. A pair in a `try` with a `catch` also fails the JVM's verification (`one_library_tests/XXXOneLibraryTryIgnorePair`).

**Right after.** Every line does what the interpreter does. A tuple type is a subtype of `Any` (`Specification/basic/types-vals-vars.tex`, "Tuple Types"), and `()` is a value.

**What is known.** `CodeGen.evalArg` (`compiler/codegen/CodeGen.java:9402`) spreads a tuple by the type of the argument, whatever the parameter's type is; for a tuple that is written out it does nothing, with the comment "Passed to Any, probably."; and it puts nothing on the stack for a written `()`. A generic function, `g[\T\](x: T)`, gets the pair right today. The dotted call has a case for a method that takes a tuple as one value (`callTakesTupleBoxed`, `:8997`), which a parameter of type `Any` does not meet. A function that is called with a pair and declared twice, `f(x: Any)` and `f(a: ZZ32, b: ZZ32)`, must still run the second (F-378 has the convention of tuples).

**The tests.** The four expected failures become plain tests: `compiler_tests/XXXPairCallAtAnyCompiled` with its companion `PairCallAtAnyCompiledLink.test`, `XXXTupleArgumentAtAnyCompiled`, `XXXVoidArgumentAtAnyCompiled`, and `one_library_tests/XXXOneLibraryTryIgnorePair` with `OneLibraryTryIgnorePairLink.test`. New: the line with the list, which needs the one library; the function type; the dotted method on a trait and on an object; the function declared twice.

**Points to report.** A call of the library or of microGPT whose compiled code now makes a tuple in a loop: name it, measure nothing.

**Rows.** Closes 1166, 1080 and 1679. Look at 917 beside them.

### A. Four verdicts of the checker against the rules, the type of a typecase's variable, and its check repeated at a refusal

**Wrong today.** The first three programs are in explorations/reviews/architecture-debt-2026-12-22/programs/, the fourth is explorations/perf-probes/variance/CovObject.fss.

1. `takes(FullCrate[\String\]())` for `takes(c: Crate[\ZZ32\])` compiles and prints 1, if a loaded interface declares a type `Crate` without static parameters (R-1604, `CrateOfAnother.fss`).
2. For `q = typecase x of String => (1, 2) else => (3, 4) end`, `(c, d) = q` is refused, 'Right-hand side has type OR((NaturalNumeral ...', and the same where a `label` gives the tuples (R-1608, `NumeralTupleTypecase.fss`, `NumeralTupleLabel.fss`). An `if` of the same tuples runs.
3. `n: ZZ32 = try 3000000000 finally g() end` compiles, and its class fails verification (R-1609, `OutOfRangeFinally.fss`).
4. `value object Tag[\covariant S\](x: RR64)` compiles, a `Tag[\Dog\]` passes for a `Tag[\Animal\]`, and the program dies when it loads (R-1620).
5. At each refusal of an expression the checker checks the whole expression again, twice, and throws both answers away: "Repeat calculation for debugging" (`scala_src/typechecker/STypeChecker.scala:571-572`). Nested refusals multiply it.
6. A tuple that holds the variable of a `typecase` clause dies as it loads, 'Unable to read serialized data for Intersection', where the clause's type is the selector's or lies below it: `p = (n, n)` in the clause `n: ZZ32` of `typecase v` for a `v: ZZ32` (explorations/coordinator/evidence/climb-batch-44-run-2-patches/programs/TypecaseNameInTuple.fss; the interpreter runs it). The checker leaves the variable the type `AND(ZZ32, ZZ32)`. It is a sixth route of R-559.

**Right after.** 1, 3 and 4 are refused, 2 is accepted, 5 happens only when somebody debugs, 6 runs.

**2 and 6 go together.** `(e, f) = typecase i of m: ZZ32 => (m, 2) else => (i, 2) end` is refused today, with a message. With 2 alone it compiles and dies of 6. If 6 has to leave the branch, 2 leaves with it.

The sentences. For 1, the call is refused today wherever no second `Crate` is loaded. For 3, `Specification/basic/expressions/literals.tex:230`: "It is a static error if the numeral's value lies outside the range of that type, or rounds to an infinity there." For 4, `Papers/Variance/lang.tex:113-115`, an object's "type parameters do not have variance annotations because they are always invariant", and `Documentation/Specification/Prose/Language/types.tick:322-323`, which gives the modifier to a trait's parameter. For 2, `Specification/basic/inference.tex`, "A Numeral Whose Conversions Tie".

**What is known.** 1: `scala_src/types/TypeAnalyzer.scala:268` looks the static parameters up by the trait's bare text (`declaredTypeCons`), where the guard one line above has just found the trait itself; it is the only caller. 2: tried, and works: explorations/perf-probes/batch-44-trials/patches/A3-1-tests.patch, first and alone for the failing run, then A3-2-code.patch. `tupleJoin` gets no new cases. It asks `resultLeaves` beside it for the results of the join, sees that each is a tuple and that their numerals' defaults give one type, and calls `joinInto`; these two have every form already, the exits of a label among them. Two more programs run so: a tuple of numerals beside a `throw`, which died, and `if c then (n, 2) else (3, n) end`, which was refused. The report's section 6. The sentence of `Specification/basic/inference.tex:389-391` names the branches of an `if` or a `case` alone: it gains the other forms that the code reads, `typecase` and the exits of a `label` among them, in the revision form, with its entry in Appendix I (P-95). 3: `CoercionOracle.outOfRangeAt` reads a `try` only where it has no `finally` clause, though a `finally` adds no value of its own: the `try`'s value is still its block's or a `catch` clause's (`Specification/basic/expressions/try.tex:84-87`), as `tupleJoin` reads it. 4: `VarianceChecker` passes over each declaration that is no trait. No object of the library, the tests or the demos has the modifier (searched on 23 December). 5: the two lines are the team's, and their idea is a place to step into with a debugger. They stay, and run only when debugging is on, by a switch such as `useful/Debug` has for the other parts. No type of that list is the checker's yet. 6: tried on run 1's tree, and works: explorations/coordinator/evidence/climb-batch-44-run-2-patches/A/typecase-variable-1-tests.patch, first and alone for the failing run, then typecase-variable-2-code.patch, after the two patches of 2. `Misc.met` gives the variable the clause's own type where that lies below the selector's, at the three places that made the intersection. With it `(m, m)` beside `(i, i)` compiles too, which is refused today. The one library's fourteen components compile, and eleven of their classes differ: ten lose casts of a clause's variable, and one names its type in the table of local variables. The README beside the patches has the runs.

**The tests.** In `compiler_tests/`, each program as a refusal with its message or as a run that asserts `c` and `d`; 3 in the family of the numeral tests where one fits. The patch of 2 has its tests, in `NumeralTupleBranchesUntypedCompiled`, and that of 6 in `TypecaseNarrowsVariable`; it also promotes `XXXTupleClauseSpreadRungG`. Program 1 varies with what the store holds: run it with both interfaces compiled before and without.

**Not in this rung.** A pair with an `RR64` in one branch and a numeral in the other still dies (R-1694). `if c then (n, 7) else (7, n) end` for a `ZZ64` `n` is still refused, though the single `if c then n else 7 end` is a `ZZ64`.

**Points to report.** What 5 changes in the messages, if anything: a message may be signalled by the repeat today. Whether the refusal of `(n, 7)` beside `(7, n)` for a `ZZ64` `n` breaks a sentence of the specification: if it does, it is a new row.

**Rows.** Closes 1604, 1608, 1609, 1620 and 340. 559 takes 6 as its sixth route, repaired; the other five stay.

### F. Fields: an inherited one that nobody defines, a getter of another type, and a trait's field without self

**Wrong today.**

1. `object I extends R end`, with `trait R` declaring `y: ZZ32`, compiles, and a read of `r.y` dies, AbstractMethodError. The interpreter refuses the object (R-1641).
2. `x: ZZ32 = 5` beside `getter x(): String = "a"` is accepted on both paths, and `O.x` is the string (R-1639).
3. `g(): ZZ32 = v` in a trait with a field `v` is accepted on both paths, and dies where it is read (R-1640).
4. The specification gives an implicit setter to a `settable` field alone. Both paths give one also to an object's `var` field and to a field declared by `:=`, by the team's later commits of 18 August 2008, `3a97529083` and `56afbe7a16` (R-1638).

**Right after.** 1 is refused where the trait is of the object's own component, and 3 is refused, on both paths; 2 is refused compiled; the text of 4 says what the team built.

The sentences. `Specification/basic/traits.tex:745-746`: "Traits may also include abstract field declarations that are implicit declarations of abstract getter methods." `Specification/basic/declarations.tex:603-604`: "the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter." `Specification/basic/traits.tex:433-435`, the team's note of 8 November 2008: a naked reference to a field "within trait declarations are not allowed. We require a dotted field access by a 'self.' prefix." For 4 the team's later word wins (P-26).

**What is known.** 1: tried, and works: explorations/perf-probes/batch-44-trials/patches/F1-1-tests.patch, first and alone for the failing run, then F1-2-code.patch, one line in `AbstractMethodChecker.isAbstractMethod` (`:264`): a trait's field is an abstract getter where the trait is the component's own. A missing setter is refused with it: `object I(z: ZZ32)` under `settable z: ZZ32` compiled, and died at the assignment. A hidden field declares no getter, so the inherited one stays without a definition, and the object is refused too. A trait of an imported interface stays accepted, and a read there still dies (R-1693): the interface cannot say whether its component gives the field a getter with a body. The report's section 5. 2: `OverloadingChecker.checkSetters` compares a setter with a getter, and nobody compares a getter with its field, nor a setter with it. The interpreter compares no static types until it runs the checker (P-12), so its half stays in the row. 3: `ExprDisambiguator.scala:168` puts a trait's fields in scope, under the comment that says not to. With that line gone the one library loaded and 625 of the interpreter's 1,121 tests ran, none failing. 4: `basic/traits.tex:768-783` and `basic/objects.tex:303-306`, in the revision form, with an entry in Appendix I. Beside it, the field `in` of `STypesUtil.ProvidedMember` is the revival's own and nothing reads it: it goes.

**The tests.** The patch of 1 has its tests: `XXXAbstractFieldUndefined`, whose key becomes the refusal, `AbstractFieldDefined` with nine ways to define the field, and the companion `AbstractFieldUndefinedLink.test` deleted. Promoted: `tests/XXXNakedTraitFieldRefusedWalk`. For 2 a compiled refusal; the interpreter's `tests/XXXFieldGetterTypeRefusedWalk` stays as it is. New cases: a setter of a type that the field's type does not fit; a getter of a wider type, accepted.

**Points to report.** Each declaration that a step refuses, whose it is, and what you did. The text of 4 before and after.

**Rows.** Closes 1641, 1640 and 1638, and narrows 1639 to the interpreter. 1693, the field of an imported interface's trait, stays open.

### Z. Sizes: an uncomputed size at the class loader, a reference to an overloaded name, and a coercion's object clause

**Wrong today,** each compiled; the interpreter is right.

1. `mk[\0 - 1\]()` for `mk[\int e\](): Any = IBox[\2^e\](0)` and `object IBox[\int k\](v: ZZ32)` makes a class at a size that is no number, and the program runs on (R-1631).
2. `app(k[\0\])` for `app(f: () -> ZZ32)`, with `k[\nat n\](): ZZ32 where { n > 1 }` beside `k[\nat n\](x: ZZ32): ZZ32`, compiles, and the run dies, 'Unable to read serialized data' (R-1632).
3. `coerce(y: Holder[\T\]) = BoxS[\T\](y.v.area())` in `object BoxS[\T extends Object\](a: ZZ32) where { T extends Shape }` is refused, 'Ill-formed type: BoxS[\T\]' (R-1633).

**Right after.** 1 stops the program with the words that a size out of range has, 2 is a static error, 3 compiles and runs.

The sentences, `Specification/basic/trait-parameters.tex`. For 1, `:96`: these parameters "are instantiated at runtime with numeric values", and `:428-430`: a size condition that is not computed "is an error there as a false one is." For 2, `:417-419`: "A call of a functional or a method is a static error where a size condition of its declaration is false at the call's static arguments"; a reference with written static arguments is decided where it is made (climb batch 42d). For 3, the interpreter runs it, and no text refuses it.

**What is known.** 1: `Naming.refusedInstance` (`runtimeSystem/Naming.java:1413`) passes over every size that is no numeral. `readPostfix`, which it calls for the conditions, already tells an uncomputed size from one that still names something open. The open one is passed over, as today. 2: the case of a reference in `Functionals.scala` refuses only where no declaration meets its conditions, and gives the reference the type of all of them. The one that fails has to leave its type and its overloadings. Since run 1 the types of a reference are kept, so what is left out must be out before that question is asked. 3: `CoercionLifter.makeLiftedCoercion` lifts the coercion with its own `where` clause and without the object's. The body's check has read the object's clause since climb batch 42d (`impls/Decls.scala:53-69`); if the lifted clause serves both, one of the two readings goes.

**The tests.** 1 in the family of refused instances in `compiler_tests/`, asserting that the line after the call is not reached; 2 as a refusal beside those of `k[\nat n\]`; 3 as a test of the interpreter that the gate's last step compiles.

**Points to report.** A size of the library's that the loader now refuses.

**Rows.** Closes 1631, 1632 and 1633.

### G. Six kinds of valid programs that die compiled

Cases 1 to 3 are finished patches of a probe: bring them on, and design nothing again. Cases 4 to 6 you work out.

**Wrong today.** The interpreter runs the first five.

1. `v.zero` for `v: T`, `T extends { Number, MultiplicativeRing[\T\] }`, at `RR64`: NoSuchMethodError. So the library's `matrix[\RR64,2,2\](1.5)` dies (R-1602).
2. `w.atSize[\2\](1)` for `w: Wide = Later`, `object Later extends { Other, Narrow }`: AbstractMethodError, and the same for a vector's `subarray` (R-1603).
3. `Sum.by[\+\](1, 2)` for `by[\opr ODOT\](x: ZZ32, y: ZZ32): ZZ32` in `object Sum`: the checker crashes, ClassCastException (R-1686, `MethodOwnOperator.fss`).
4. `typecase a of x: Shape => x.nm()` for `a: Sq`, `object Sq extends Shape`: the class fails verification (R-1067).
5. `f := fn (x: Any): ZZ32 => 8` for a local `var f: ZZ32 -> ZZ32`, then `f(1)`: ClassCastException (R-1637; explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md, section 4, has the four kinds of cell).
6. `Qux OCIRC 5` for `object Qux extends Baz[\OCIRC\]`, where another file's interface declares `trait Baz[\opr OP\]`: NullPointerException in the code generator (R-1645).

**Right after.** Each prints what the interpreter prints. The sixth, at which the interpreter stops by a defect of its own (R-1519), prints `got 5`, as it does where the trait stands in the same component.

**The patches of 1 to 3,** in explorations/perf-probes/dying-programs/patches/, tests and code in turn, with git apply --index in the order of their numbers. The report is explorations/perf-probes/dying-programs/REPORT.md, its section 6 above all. They apply on run 1's code too.

- 1-tests-type-variable-receiver.patch, 2-code-type-variable-receiver.patch. A dotted call on a type variable finds the method's owner among the variable's bounds at every call, not only at one with static arguments, and the receiver is cast to it. So `methodCall` takes a trait's type alone, and its guess for a type variable goes, with the team's note "BUG HERE" that asked for this repair. No fallback is needed: the checker finds a method on a type variable only through the same bounds.
- 3-tests-sized-method-later-supertrait.patch, 4-code-sized-method-later-supertrait.patch. `parameterTypesAtInstance` names each static parameter by its place, of whatever kind, by `STypesUtil.staticParamToArg`.
- 5-tests-method-own-operator.patch, 6-code-method-own-operator.patch. `FnNameInfo.boundsFor` lets every static parameter that is no type stand for itself, and an operator gets its place too. The checker calls `boundsFor`.

**Already shown,** on main's code before this batch: section 5 of the report has each test failing before and passing after, and 110 neighbouring tests; section 4 has 19 programs of the probe's own. The one library's fourteen components compile, and five of their classes differ. No line of microGPT's three programs casts or calls otherwise, and each quick check passes 7 of 7.

**Checks left.** For 3, the count stage once on the base build and once on your tree, since the checker calls the changed function (P-148). Nothing else of 1 to 3.

**What 1 refuses from now on.** `p.m(s asif Object)` on a type variable, where the bound overloads `m`: "Can't compile a dispatched call whose arguments are not all type assumptions" (R-818). A receiver of the trait's own type has this refusal already. Until now such a call ran the wrong declaration without a word.

**What is known of 4 to 6,** all in `compiler/codegen/CodeGen.java`. 4: `bindAndGenerateClauseBody` and `bindElements` store a clause's name at the guard's type, where the checker gives it the meet of the guard and the selector's type. Rung A's sixth step changes that type only where the guard lies below the selector's, and here it lies above. 5: `forAssignment` (`:2950`) stores the value as it is, where a declaration's first value is cast to the variable's type. With the cast there, the two casts after a cell's read may become one (`VarCodeGen.castCellValue`). 6: `forFunctionalRef` (`:5660`) looks the trait up in the component's own table alone.

**The tests of 4 to 6.** Each program above with its value asserted. For 4 `compiler_tests/XXXTypecaseClauseNameAboveSelector` is promoted, with its companion `TypecaseClauseNameAboveSelectorLink.test`; add the clause of a tuple pattern. The patches of 1 to 3 hold theirs, in the files of their families; `tests/ArrayElementAlgebra.fss` then compiles and joins the list of the gate's last step (R-1678), where `tests/ZZOneGetterWalk.fss` stands already.

**Not in this rung.** Three neighbours that the probe found and left: R-1687, R-1688 and R-1689.

**Points to report.** What differs from the patches as filed. A line of microGPT whose compiled code now casts or calls otherwise in a loop by 4, 5 or 6: name it, measure nothing.

**Rows.** Closes 1602, 1603, 1678, 1686, 1067, 1637 and 1645. Narrows 764 to its second half, a `bool` parameter that passes the checker and stops when the program runs (R-763).

### W. Walk's load check over expansions, no parameters and varargs, and override at Any on both paths

**Wrong today.**

1. The interpreter refuses the valid set `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, whose third declares the meet of the other two (R-1514; explorations/compile-ladder/fix-deterministic-compile/probes/VarargsMeetOnly.fss).
2. The interpreter accepts `f(x: Any): String` beside `f(): ZZ32` (R-1648). The checker refuses it.
3. Both paths accept `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32` in an object (R-1651).
4. `override m(x: Any)` over an inherited `m(a: ZZ32, b: ZZ32)` works on neither path. The interpreter refuses it when it loads (R-1650). The checker accepts it, and the code generator dies, 'Index 1 out of bounds for length 1' (R-1652).

**Right after.** The first set loads, and the third runs at two integers. 2 and 3 are refused. The override runs on both paths.

The sentences. `Specification/advanced/overloading.tex:193-194`: "The Subtype Rule also requires a relationship between the return types of the two declarations.", and `:200-201`. The argument `()` and the pair `(ZZ32, ZZ32)` lie below `Any`. The chapter's "Principles of Overloading" judges a varargs declaration on its expansions. For the override, `Specification/basic/traits.tex:673-677`: it overrides an inherited declaration "whose parameter type, not counting the type of the self parameter, is a strict subtype of the overriding declaration's parameter type."

**What is known.** 1 to 3 in the interpreter: `interpreter/evaluator/values/OverloadedFunction.java`, `meetExistsIn` (`:856`), which looks for the meet among the declared parameter lists alone, and `acrossLengths` (`:1405`), which reads one parameter beside several and no varargs. The checker offers a varargs declaration at its expansion (`OverloadingChecker.declarationsAt`). Two dotted methods, one without parameters, stay unread: after the desugarer a field's getter and setter cannot be told there from two methods (R-1647). 3 in the checker: the loop of `OverloadingChecker.checkOverloading` reads a varargs declaration beside a plain one at the plain one's own number of parameters only. 4 in the interpreter: `Constructor.overriddenBy` (`:1011`) passes over an inherited method of another length. This half of 4 is read and not tried.

4 compiled: tried, and works: explorations/perf-probes/batch-44-trials/patches/W5-1-tests.patch, first and alone for the failing run, then W5-2-code.patch. `CodeGen.generateForwardingFor` handed the inherited method's parameters on one by one. Now `tupleMakingBridge` makes a tuple of them and calls the override, and `tupleElementsMethods`, which had the same body written out, calls it too. An override of a method without parameters died as well, 'Operand stack underflow': the bridge passes the void value there. The report's section 2.

**The tests.** `tests/VarargsExpansionDispatch.fss` takes 1, as calls that assert which declaration runs, also for three traits with one, two and any number of parameters. Promoted: `tests/XXXReturnRuleAnyBesideNullaryRefusedWalk`, `tests/XXXReturnRuleDottedAnyBesideVarargsRefused` and `tests/XXXOverrideAnyBesideTwoParamsWalk`. The patch of 4 has the compiled test, `OverrideAnyBesideTwoParamsCompiled`, promoted, with methods of two, three and no parameters. It calls through the trait: a call at the object's own type hands a written pair to a parameter of type `Any`, which stops the code generator until rung P is in (R-1080), so the gather runs that one. The interpreter's load check reads every program: run the programs of `tests/` that name overloading, varargs or `override`.

**Points to report.** A declaration of the library, a test of the team's or a demo that the interpreter now refuses.

**Rows.** Closes 1514, 1648, 1650, 1651 and 1652.

### M. A program's own type named as a run-time class, and a size named twice

**Wrong today.**

1. Compiled against the one library, a program's own object named `Character`, `JavaString`, `ZZ32Vector`, `StringVector` or `FlatString` is written in the class files as the run-time class of that name, and the run dies, NoSuchMethodError. The interpreter prints `mine` and `130` (R-1495; explorations/reviews/jvm-name-collisions-2026-12-17/probes/CgCharacterName.fss). The defect is wider than its row: a program's own `trait Boolean`, with the library's left out of the import, dies on both libraries, VerifyError (explorations/coordinator/tools/link-check/programs/OwnTraitBoolean.fss; the team's `compiler_tests/Compiled6.u.fss` has such classes, which the class check finds).
2. A method's size parameter with the name of a size variable of its trait's `where` clause is accepted on both paths: `m[\nat q\](x: Bytes[\q\]): ZZ32 = x.n` in `trait AnyW comprises { W[\q\] } where [\nat q\]` (R-1592).

**Right after.** The first runs as in the interpreter. The second is refused, as the same name of a type is today: 'Type E is already declared.'

The sentences. For 1, nothing in the specification reserves these names, and no list of names in the compiler decides anything (P-190). For 2, `Specification/basic/declarations.tex:426-431`: it is a static error "for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are overloaded or one declaration shadows the other".

**What is known.** 1: tried, and works: explorations/perf-probes/batch-44-trials/patches/M1-1-tests.patch, first and alone for the failing run, then M1-2-code.patch. `NamingCzar` entered each row of its table of special types twice, under the name with its interface and under the bare name (`compiler/NamingCzar.java:579-582`), and a program's own type, which has no interface in its name, found the second. That line goes. A type without an interface in its name belongs to the component that is being compiled, so `fortressTypeIsSpecial`, `payloadObjectClass` and `payloadObjectRow` take that component's name: `thisApi()` at five calls of `CodeGen.java`, and the checker's own at `scala_src/typechecker/impls/Misc.scala:682`, which refused a program's own `object FlatString` as a value. The subscript of a vector (`CodeGen.java:7194`) needs no edit: `forSubscriptExpr` throws at its first line. No type of the library had lost its interface. The report's section 3. By reading, the same line cures `Boolean`: its row goes into the table by the same method as `Character`'s (`:594`), so it stood there under its bare name too, for either library, and each type is now asked for with its component's name. Nobody has run that. If the program still dies, find its own cause, and mend it here if it is as small. 2: `TypeDisambiguator.refuseDeclaredInReach` reads a `where` clause's type variables and not its size variables. Beside it, the refusal of two traits of one name stands in `ExprDisambiguator.checkForShadowingType`, away from the others; it moves to `TypeDisambiguator.declareTypes` with no change of behaviour (a settled fix of climb batch 42d).

**Not in this rung.** Whether a program's own function, variable or trait may have a name that the library offers (R-1629, R-1659, R-1235). It waits for the curator's word.

**The tests.** The patch of 1 has its test, `one_library_tests/OneLibraryRunOwnTypeNames`, a type for each of the five names. Add `OwnTraitBoolean.fss`, whose last line prints `no`, as a test in `compiler_tests/`, and in `one_library_tests/` with the import that the one library asks for: see each fail on the old code first. R-1592's program in `tests/TypeAliasDeclaredTwiceRefused.fss`. What shows that no type of the library lost its class: the class files of the one library are the same, byte for byte.

**Points to report.** A class file of the one library that changes; none is expected.

**Rows.** Closes 1495 and 1592. 1495's text takes the wider claim: any type of the table, `Boolean` among them, on both libraries.

### E. The export check: two apis satisfied by one function, one api's errors in another's, and where clauses

**Wrong today.** The programs of 1 and 2 are in explorations/reviews/architecture-debt-2026-12-22/programs/.

1. A component whose one `twice(x: ZZ32): ZZ32` satisfies the same declaration of two exported interfaces, neither containing the other, is accepted. The same at a trait is refused (R-1605, `TwoExportsOneFunction.fss`).
2. A component that lacks `firstOnly` for one interface and `secondOnly` for the other is told that the second lacks both (R-1606, `TwoExportsLacking.fss`).
3. An interface's `abstract pick[\U\](x: U): U where { U extends Mw }` in a trait is satisfied by the component's `abstract pick[\U\](x: U): U` (R-1656).
4. An interface's `trait Cx[\E\] extends Base where { E extends Base }` is satisfied by the component's `trait Cx[\E\] extends Base` (R-1657).

**Right after.** 1 is refused with the words that the trait has, 'Multiple exported API declarations must not be satisfied by a single definition.' 2 names `secondOnly` alone. 3 and 4 are refused.

**What must stay accepted.** Two interfaces that both declare a function of one name, where two functions of the component serve them: `Shapes` declares `area(s: Square)`, `Solids` declares `area(c: Cube)`, and the component has both. Two interfaces of which one contains the other. Two that both contain a third, whose one declaration is seen twice: today such a component's trait is refused, wrongly. And two traits, one in each interface, whose operator parameters have one name, `trait Fst[\opr OP\]` and `trait Snd[\opr OP\]`: they are two definitions.

The sentences. `Specification/basic/components/intro.tex:41`: "A definition in a component must not match more than one declaration in exported APIs." It stands in a note, not in the text: the team added it on 11 November 2009 with "the technical decisions since F1.0beta and the issues to discuss" (`93f5018fd2`), and built it into the export check, where it takes effect for types alone. The coordinator applies its word, the definition, to functions too. So the unit is the definition, not the name. A comment in the checker, `ExportChecker.scala:126-128`, speaks of the name; its own message speaks of the definition. For 3 and 4 `Specification/basic/components/source-code.tex:392-405`: a trait is satisfied "by a declaration that has the same header", whose footnote lets only the order of the modifiers, the clauses and three clauses' types differ, and an abstract method by "a method declaration with the same header".

**What is known,** all in `scala_src/typechecker/ExportChecker.scala`. 1: tried, and works: explorations/perf-probes/batch-44-trials/patches/E1-1-tests.patch, first and alone for the failing run, then E1-2-code.patch. `checkExports` recorded an exported name only inside the test that it is recorded already, so never. Recording each name, as the row proposes, would refuse the two functions of `area`. So each function of the component is kept with the first declaration that it matched, and a second match in another interface is the error; `existsMatching`, which answered whether, became `matching`, which answers which. A function can also serve a variable of an arrow type, and that counts. The blocks for variables, for traits and objects, for dimensions and for units became one function, since each of these has one definition for its name. The block for operator parameters is gone, since they have not. 22 components of the library, the test folders and microGPT export more than one interface, and the refusal hits none. A dimension or a unit in an interface is refused before this check, 'Unbound type', so no program shows those two. The report's section 4. 2: the three lists of errors are made before the loop over the interfaces and not emptied in it. 3 and 4: `equalFnHeaders` and `equalTraitTypeWheres` do not compare the clauses; `equalOptWhereClauses`, which does, is there since climb batch 42d. With three interfaces 1's messages show 2's defect too.

**The tests.** The patch of 1 has its tests: `XXXExportOneDefinitionTwice`, a function and a variable, and `ExportTwoDefinitionsOneName` and `ExportTwoWholes`, accepted. In `compiler_tests/` beside them: 2, pinning its message; an interface that contains the other, accepted; 3 and 4 in the family of `ExportTraitWhereClause`. The team's `XXX1i` holds the trait's form.

**Points to report.** A component of the library or a test of the team's that 1, 3 or 4 refuses.

**Rows.** Closes 1605, 1606, 1656 and 1657.

### B. The library's integers and fractions in either order, a numeral beside a value at Any, equality by value, and owed tests

**Wrong today.**

1. `i DIVREM n` for `i: ZZ32` and `n: ZZ64` is refused on both paths, and so are `DIVMOD` and `DIVIDES`, where `n DIVREM i` and `i DIV n` answer (R-1681).
2. `z CMP q` for a `ZZ32` and a `QQ` is refused, where `q CMP z` and `z < q` answer (R-1654).
3. `n SEQV 7` is `false` for a `ZZ64` 7, since the 7 is read as a `ZZ32`.
4. `n = x` for the `ZZ64` 3 and the `RR64` 3.0 is `false` with no warning, on both paths, and so for each of the ten pairs of number types that no type holds. No conversion fits, so the library's general `=` answers, and it says `a SEQV b`. Compiled, a number whose static type hides it meets the same answer: `b = 0` for a zero `ZZ64` or `ZZ32` in code over `I extends Integral[\I\]`, so that a generic Euclid divides by zero, and `a = 7` for a `ZZ64` 7 held at `Any`, `Number` or a type parameter. The interpreter is right there. The change of 23 December took these compiled answers away (`82a6177fb4`; explorations/reviews/equality-across-types-2026-12-23.md, section 3).

**Right after.** 1 and 2 answer by value, in either order. In 3 the 7 is a `ZZ64`, and the answer is `true`. In 4 two numbers of the library's types are equal when their exact values are, whatever their types and however they are held: the `ZZ64` 3 equals the `RR64` 3.0, and the `ZZ64` 2^53 + 1 does not equal the `RR64` 2^53. An infinity of `QQ` equals the float's infinity of its sign, and a NaN equals nothing. Any other two values compare by `SEQV`, as before, unless their type declares an `=`; so does a program's own number type beside another type. No conversion is added: `n + x` and `n < x` stay refused.

**What settles them.** 1: the specification's `ZZ` declares `opr DIVREM(self, other: ZZ)` for itself (`Specification/basic-lib/basic-integers.tex:306`), and every integer type but one converts into a wider one (P-74). 2: the specification's `QQ` declares `opr CMP(self, other: QQ): Comparison` (`Specification/basic-lib/numbers.tex:417`). 3: the curator's rule, "when numerals are being operated in pairs with known types, they must always take the left side's type" (11:54 UTC on 22 December; P-173); the coordinator told them on 23 December at 02:51 UTC that it makes `n SEQV 7` `true`, with no exception. 4: the curator took the default of the second Fable review at about 00:30 UTC on 24 December (review-queue item 714). `=` on numbers always asked whether they are the same number, in the specification's number chapters and in the interpreter's library; `false` was never decided, it followed from the change of 7 November. Every implicit conversion is exact (P-74), so the comparison is. And both paths must give one answer (P-209). The study: explorations/reviews/equality-across-types-2026-12-23.md, sections 1, 3 and 9; the review: explorations/reviews/equality-across-types-2026-12-23/evidence/fable-review-2.md. To refuse such a comparison is another question, and nothing here prevents it.

**What is known.** 1: the three stand once, in `Integral` (`Library/FortressLibrary.fss:799-805`), whose `self` is the trait, into which no integer converts. Each integer type declares `MINNUM` and `floorAverage` at its own type for the same reason, the way that climb batch 42d's judge chose. 2: `QQ` inherits the `CMP` of a trait, with the same fault; its own has the trait's body.

3: a finished patch, fitted to run 1's tree and tried there: explorations/coordinator/evidence/climb-batch-44-run-2-patches/B/7-any-is-one-type.patch. Its reasons and its two limits are in explorations/perf-probes/generic-equals/REPORT.md, section 15.1. One limit departs from the letter of the curator's rule, and the first page tells them: the arguments of a varargs parameter, as `format`'s `Any...`, each stand by themselves. Its hunks for the checker stand in `DeclarationChoice.scala`, where run 1 has moved `atOneType` and its caller. What the new clause reads, the value's type, the parameter's type and whether that is a varargs one, is in the key of a kept answer already, so the key does not change. The specification: the first two passages of the report's section 15.5, and the sentence of `Specification/appendices/changes.tex:7870` that says `false` for this very case, which that section does not list.

4: two finished patches, after 3: explorations/coordinator/evidence/climb-batch-44-run-2-patches/B/8-equals-by-value.patch, the body of the general `=` with three private helpers, and `debugText` made private; then explorations/reviews/equality-across-types-2026-12-23/infinities.patch, which gives an infinity its value in `QQ`, 1/0 or -1/0. Both ran on both paths. `tests/XXXNumeralBesideAnyWalk.fss` then holds what stays of the accepted difference between the paths (the end of section 15.2 of the report). The specification: the last two passages of section 15.5, which stand at `changes.tex:3137-3140` and `:5941-5945` today. In the first, "A NaN or an infinity equals no number of an exact type" is false with the second patch: it becomes that a NaN equals nothing, and an infinity only the infinity of its sign. The sentence before the second, on `a = 0`, becomes false with it, and changes too.

**The tests.** Promoted: `tests/XXXDivRemNarrowerIntegerFirstWalk`, `tests/XXXRationalCmpIntegerFirst`, both compiled by the gate's last step too. 3 and 4: each patch holds its own; put its test files on first, alone, for the failing run (`git apply --include`). 4 gets two groups of assertions more, in `tests/NumberMixedEqualityWalk.fss`, which the interpreter's suite runs and the gate's last step runs compiled: the generic Euclid at `ZZ`, `ZZ64` and `ZZ32`, which answers 6 at each (explorations/reviews/equality-across-types-2026-12-23/EuclidAnyInteger.fss, which prints and asserts nothing); and numbers held at a type parameter, unbounded, under `Number` and under `Integral`, beside a numeral and beside a `ZZ32`, in both orders, at equal and at other values, with `=/=` (explorations/reviews/equality-across-types-2026-12-23/HiddenNumbers.fss, the same; the patch has `Any` and `Number` already). See both fail compiled on the old code. Then the tests that climb batch 43 owes, each of which holds an answer that no gated test holds today:

- A compiled test of `m(1, 2)` for `m[\U\](x: U): String` beside `m(a: ZZ32, b: ZZ32): String`, which prints the second's answer (R-1547), and of `3037000500 + j`.
- `tests/InferCoercionRungK.fss:21`: `T extends { Number, AdditiveGroup[\T\] }`, so that it compiles (R-1676). `Library/String.fsi` declares the getter `avFlat(): RR32` of `StringStats`, which its component has and the team's test reads; `one_library_tests/XXXOneLibraryStringStatsAvFlat` is promoted (R-1677).
- The key of `tests/NatValueZZ32Walk.test` matches the checker's right refusal too: `load_exception_matches=(?s).*(is not assignable to LHS type|Right-hand side has type ZZ32, but declared type is NN32).*`
- Four messages of `tests/RR32SiblingRungV.fss`, `:65`, `:66`, `:70` and `:71`, name declarations that climb batch 43 took away. Their values stay.
- The three shifts of an `NN64` by a written numeral that stop `tests/NativeHelperShiftPowerWalk.fss` and `tests/WrapOperatorsRungD.fss` compiled (R-1277) go into a program of their own, so that the two files join the gate's last step.
- The team's `tests/XXXtypeParamShadowing.fss` is refused since climb batch 42d, as its text asks. It loses the `XXX` and gets a `.test` with the refusal's words.

**Not in this rung.** `=` on tuples of more than three (R-923). The curator wants it for any length, which needs a design. `<` and its kin between two numbers that no type holds, and the compiled `case` that needs the general `=` (R-1690): both are on PLAN's list for the next planning. R-1541, which 4 hides at a `ZZ32` in generic code and does not repair.

**Points to report.** Each program of the library, the tests, the demos or microGPT whose printed line changes with 3: a function of two parameters of type `Any` that prints a numeral beside an `RR64` now prints `7.0`; the probe found none. Each comparison there whose answer changes with 4; the probe's marker found none that is not a wrong `false` today.

**Rows.** Closes 1681, 1654, 1676 and 1677. Row 1016 is written again: the compiled path now finds a number typed `Any`, `Number` or a type parameter equal by its value, and what stays of the row is the end of section 15.2.

For the record's writer. P-165: its general `=` compares two numbers by their exact values and any other two values by `SEQV`; and its sentence "Where no type takes both ..." becomes "Where no type takes both, as an `RR64` and a `ZZ64`, they compare by their exact values; the written conversion, `x.asRR64 = y`, rounds first, and the unwritten `=` does not." Its sentence that the tree departs by 82 declarations is no longer true. F-324's sentence on the ten pairs with no common type says the same as P-165. The study's section 12 has three facts for FACTS. And the sentences of P-173 and F-599 on `n SEQV 7` say `true`.

### K. A failed class's first error, the array factories' witness without a length, and a grammar's cached parentheses

**Wrong today.**

1. A class that failed to load is remembered as loaded. Its second request answers with nothing, and the program dies of another error than the first, which hides the cause (`runtimeSystem/InstantiatingClassloader.java:261`, `:283`).
2. `FException` puts every raised exception into a map that nothing reads and nothing empties, from any thread and with no lock (`compiler/runtimeValues/FException.java:18`, `:26`, and the same file in `src-one`). A program that raises and catches in a loop keeps each one.
3. The first array of each new length makes 83 classes. `array1` and `array2` try twelve clauses, each on a type that holds the length.
4. For each instruction the code generator builds the text of the whole Java call stack, for a debug line that nobody asked for (`compiler/codegen/CodeGenMethodVisitor.java:114`).
5. A grammar's interface that is read back from the caches has lost the parentheses that its template wrote. So every program that uses the grammar in a later JVM is refused, 'Could not determine all parameter types of function expression.' (R-1468; `one_library_tests/GrammarParenGapUse.fss` under another name, compiled after `GrammarParenGap` is in the caches).

**Right after.** 1: each request gives the first error, with the class and its cause named. 2: no exception outlives its use. 3: about 40 classes. 4: the text is built only when that debug level is on. 5: the program compiles.

**What is known.** 1: the name enters the history before the class is defined. R-417's note has the history of this line. 2: the map is the team's, of July 2012 at the latest. Its idea seems to be the way back from a Fortress exception value to the Java exception that carried it. That idea is finished nowhere else, so the lines stay in both files as comments that say this, and stop running (P-210). 3: a finished patch, tried again on run 1's tree: explorations/compile-ladder/plan-44/probes/array-witness.patch, 26 lines. The witness is `__same[\T\](x: T): T = x`, and a clause reads `ZZ32 -> ZZ32`. A function type matches only its own type there, also where the element type is `Any` or `Bottom`. Tried on 23 December on main's code: the one library's fourteen components compile; `tests/ArrayFactoryNumberTypes.fss`, `tests/ArrayInferredElementVectorWalk.fss` and `ArrayFactoryOtherTypes.fss` beside the patch pass on both paths; `ManySizes.fss` there, 100 lengths, makes 4,431 classes in place of 8,757. 4: `Debug.isOnFor(2, Debug.Type.CODEGEN)`. 5: `NodeReflection.getPrintableFields` (`:218`) leaves a template gap's info out of what it prints; climb batch 41 added it there, and both programs compiled.

**The tests.** 1: a unit test of the loader, or a compiled program that asks twice for a class that cannot be made: the same message twice. 3: `ArrayFactoryOtherTypes.fss`, and the older tests of the factories. 5: a unit test that writes an interface of the library and a grammar's, reads each back and finds it equal; explorations/reviews/disk-caches-2026-12-22/scripts/RoundTrip.java is its start, and it fails on the grammar today. For 2 and 4 no program can see them.

**Points to report.** An array that is a vector or a matrix where it was not, or the other way round.

**Rows.** Closes 1468. A note on 417 if 1 makes its last sentence false.
