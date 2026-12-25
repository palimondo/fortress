<!-- The record of climb batch 45: two runs, planned on 2026-12-24 right after climb batch 44's run 2 landed, on the curator's standing go. Run 1, launched that evening, holds thirteen rungs: pieces of the clean-up of the compiled path whose design is known, with run 2 of climb batch 44's settled fixes as filler. Run 2, planned on 2026-12-25 while run 1 ran, brings five finished pieces of the probe session, E, J, P, M and A, one on another, or the first three with the filler K. What the batch gives, decides and leaves out; how it is run; and each rung's section, which is its worker's brief word for word. A place that waits for something that nobody has yet, such as a report of the probe session, stands between two @@ signs, and the generator refuses a section that still holds one. A name in braces, such as {commit E}, is a commit of the stack, which the generator fills in. -->

# Climb batch 45

## 1. For the curator

One batch in two runs. Run 1 was for the night of 24 December. It cleaned up places of the compiler where one thing was decided several times, and it repaired small defects that the last batch had found and whose answer was known. Run 2 comes after run 1's landing and brings five pieces that the probe session has built. The first part here is run 2's.

### Run 2: five finished pieces

You said on 24 December at 23:42 UTC: five pieces if the trial merge holds, otherwise three. The probe session has built each piece, tested it, and then merged the five on one tree. Each takes a question that the compiler answers in many places and answers it in one.

**1. The checker writes down which declaration a call chose, and one function says where its code stands** (rung E).

- *What it gives.* Today the checker finds the declaration and keeps only its type. The code generator then searches for it again, in about a dozen ways and often by text. The unboxing will give many declarations a second method in the JVM. Then only one place may know which method holds what.
- *What a program sees.* Eight defects go. A function as a value works in more shapes: `f = gg[\ZZ32\]` for two generic `gg`, or `f = g` for a `g` of one and a `g` of two parameters. One wrong answer in silence goes too: a generic function over a pair is now chosen by what the pair holds, as the interpreter does it.
- *The team's code that goes.* Six of the nine ways to compute a method's signature, two ways to name a closure, and the code for a value of several declarations. Their idea stands in the one function, `Entry`.

**2. A check of the checked tree** (rung J).

- *What it gives.* After the type check the compiler looks at every part of the program: does it have a type, does the type fit its parts, is the chosen declaration there? A defect of the compiler is then told at its line. Today it shows later as a crash, or as nothing. The unboxing reads a type at every expression, and a wrong one would give a wrong number.
- *What a program sees.* A `typecase` gets the right type, so `(a, b) = typecase x of ... end` compiles. No program that ran is refused: of 1,975 more programs the check stopped four, and all four had died before.
- *The team's code.* Their check of seven kinds of node keeps its name and asks the new one.

**3. A native operation is a node of its own** (rung P). You said yes to this one at 20:06 UTC.

- *What it gives.* The parser no longer rewrites a binding into an import of Java that four later parts take apart again. One table says which Java type stands for which Fortress type, for both paths.
- *What a program sees.* A program's own binding works in a local function and beside a grammar. A refusal names what the Java helper offers. One thing is newly refused, see below.
- *The team's code that goes.* Two tables of foreign types. Their rows stand in the one table.

**4. One plan of a class's methods** (rung M).

- *What it gives.* Seven passes decide today which methods the class of a trait or an object holds. Each was added where a program had fallen into a gap of the others. The plan decides it once. The team's paper on dispatch describes such a plan, and their code had built two halves of it.
- *What a program sees.* Fifteen defects go. Some of them ran the wrong method without a word. `override` compiles in generic types too.
- *The team's code that goes.* Three of the seven passes: they copied inherited methods, chose among methods of one name, and listed a trait's methods. With them go two helpers and a debugging print. The plan holds the three ideas, and a tool of the probe prints more than the old print did.

**5. One evaluator of a call's arguments** (rung A).

- *What it gives.* Five methods evaluated arguments, each a little otherwise, and six fields told one of them what another had left. The unboxing has to decide here whether a number travels without a box.
- *What a program sees.* An overloaded function's name can stand as an operand or in a list. The elements of `<|f(), g()|>` are evaluated at the same time, see below.
- *The team's code that goes.* Four of the five methods, with their helpers and two of the fields. The fifth and the other fields are ours. The one evaluator keeps what each did right.

**If a piece turns out bad,** it stays out and the others land. Each has its own worker and its own skeptic, though all five change the same files. This works because each starts from a tree that already holds the pieces before it, as the probe session merged them. Only the first piece is hard to take out, since the other four were written on it. For that case the tree without it is prepared.

**Decided without you.** Each stands unless you turn it round.

1. **The elements of a list, and all operands of such an operator, run at the same time.** So `<|print1(), print2()|>` can print in either order. The specification says it of every operator's operands ("Operator Applications"), and the interpreter does it.
2. **A binding whose Java helper takes a wider number than its parameter is refused:** `f(x: ZZ32): ZZ64 = builtinPrimitive("...longNeg")`. The compiler converted in silence, the interpreter refuses it already, and no binding of the library does it.
3. **A varargs method beside another of its name is refused with a message** where some arguments fit both. Such a program died before.
4. **The filler, K, waits for a later batch.** The five fill the lanes, and K would be the one piece that nobody has tried together with the others. If only three pieces come, K joins them.

**Two questions for you.** Neither holds the run. The first one lands with the answer that I recommend. The second changes nothing in this run.

**Question 1. Two methods of a generic type that become one.**

    object Shelf[\T extends Object\]()
        find(x: T): String = "by its own kind"
        find(x: Object): String = "by anything"
    end

`Shelf[\ZZ32\]().find(1)` gives "by its own kind", and with a string it gives "by anything". At `Shelf[\Object\]` both methods take the same: any object. What does `Shelf[\Object\]().find("s")` give?

- *Today.* The interpreter stops there: "Overloading of find ... fails because their parameter lists have the same types". The compiler accepts the program, and it dies at the same place: "ClassFormatError: Duplicate method name". Both seen in a run, in the night to 25 December.
- *The specification* compares two declarations as they are written, over everything that a type parameter can stand for ("Declarations with Static Parameters"). As written, the first is the more specific one. It says nothing of a type at which the two become one. For operator parameters it goes the other way and looks at each instance ("Operator Parameters").
- *The team* did not agree. Their type checker judges the declarations once and accepts them. Their interpreter judges again at each instance and refuses.
- *The ways.*
  - **a. The more specific one runs, on both paths: "by its own kind".** The compiled half is built and is part of piece 4. The interpreter has to learn it, in the next batch. Nobody has looked yet how much work that is. Until then the two paths differ here, which P-209 calls a defect, so it gets a row.
  - **b. Both paths refuse.** The compiler cannot see every instance, since a generic function can make one from its own parameter. So the refusal would come while the program runs. And a generic type that somebody wrote would break at a type that somebody else puts in.
  - **c. The type itself is refused,** as Java does. That forbids pairs that never meet in any program. Nobody has counted how many the library holds.
- *I recommend a.* The program then means the same at every type.

**Question 2. A method that a library keeps to itself.**

    (* the library's interface shows only: trait Greeter end, greet(g: Greeter): String *)
    trait Greeter
        word(): String = "hello"
    end
    greet(g: Greeter): String = g.word()

    (* a program *)
    object Parrot extends Greeter
        word(): String = "squawk"
    end

The program's author cannot know that `Greeter` has a `word`. What does `greet(Parrot)` give?

- *Today* "squawk", on both paths, seen in the same night.
- *The specification:* a declaration that the interface does not show is "not visible from outside the component" ("Export Statements"). It does not speak of two that have one name by chance.
- *The team's paper on dispatch:* "third parties extending T should not be prevented from using the name m as a method name, and the two methods [...] should not interact" (`Papers/Dispatch/body.tex`, "Conclusions and Future Work"). So "hello". Java does it so for a method without `public`.
- *The ways.*
  - **a. The two do not interact: "hello".** It takes a rung of its own on both paths: the compiled name of a hidden method then carries its component, and the interpreter's search for a method learns the same.
  - **b. It stays.** Then a library that adds a helper for itself can change what a program does.
  - **c. The program is refused.** Then the author meets an error about a name that nobody showed them, and the paper says "should not be prevented".
- *I recommend a,* after this run. Piece 4 mends only the neighbouring crash: a library's own hidden method is now found in every object (R-1695).

**Time and tokens,** by what run 1's rungs took. A finished patch took its worker 77 minutes and 0.5M tokens. A skeptic took 80 minutes and 0.6M.

| | rungs side by side | then merge, gate, landing | tokens |
|---|---|---|---|
| five pieces | 3 h 30 min | 2 h 30 min | about 8M |
| three pieces and K | 3 h 15 min | 2 h 30 min | about 7M |
| each round of repair | | 1 h to 1 h 50 min | about 1M |

### Run 1: thirteen pieces, as planned on 24 December

Run 1 cleans up places of the compiler where one thing is decided several times, and it repairs small defects that the last batch found and whose answer is known. Its thirteen pieces of work (rungs) can all start at once.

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
6. **The piece on native operations,** which had this number, is run 2's third piece now, with your yes of 24 December.
7. **The numerals of two branches are held together position by position.** In `(a, b) = if c then (1, 2) else (3000000000, 4) end`, `a` becomes a ZZ64 and `b` stays a ZZ32. The specification speaks of the numerals of the branches as a whole, not of positions. This reading follows its own rule for a type parameter, where only the numerals that one parameter takes are held together. By the letter `b` would be a ZZ64 too.

**What it leaves out:** section 5 has each piece with its reason.

**Time and tokens,** from what the last two runs took. A rung took 148 minutes of a lane and 1.0M tokens, its worker and its skeptic together; one with a finished patch 139 minutes and 1.1M. What a run has once took 2.3M and 2 hours 15 minutes.

| | rungs side by side | then merge, gate, landing | tokens |
|---|---|---|---|
| run 1, thirteen rungs | 7 h 30 min | 2 h 30 min | about 16M |
| each round of repair, two last night | | 1 h to 1 h 50 min | about 1M |

A gate after a repair runs only what the repair can change, which shortens such a round. A launch of run 1 at 17:00 UTC so ends between 03:00 and 09:00 UTC.

## 2. How it is run

### The manifest

Climb batch 45, run 2 of 2: the five finished pieces of the probe session, E, J, P, M and A, in the order in which they were merged one on another. Run 1 (N, B, D, O, C, H, V, U, T, X, Q, L and F) was launched on 24 December at 16:14 UTC from the block of commit `9885aa580d`. `explorations/compile-ladder/plan-45/manifest/` makes run 2's block from this table, the run's intro below, section 4, `stack45.tsv`, which holds the merges of the five, and `lists45.py`, which holds each rung's one line and its briefing. Four commands, in this order and with the same flags:

    python3 -B stack45.py [--without M,A --with K] [--push]    each piece as one commit on the base; writes tmp/stack45.json
    python3 -B lists45.py [--without M,A --with K]             every key is one place on this checkout
    python3 -B gen45.py   [--without M,A --with K]             writes tmp/manifest45b.js
    node check45.js       [--without M,A --with K] [--write]

Without a flag the run holds the five. **With the flags as they stand here it holds three, E, J and P, and the filler K:** the version for a trial merge that does not hold with five. The three are the first of the stack, so their starts and their sections are the same in both versions. The minutes only order the start.

| when | rung | slug | title | phase | minutes |
|---|---|---|---|---|---|
| run 1 | N | `rung-one-reader-of-names` | One reader and one writer for the compiled names, by four patches | 6 | 60 |
| run 1 | B | `rung-task-set-once` | A task begins and ends in one place, and a draw in an atomic block that runs again | 6 | 95 |
| run 1 | D | `rung-checker-doubles` | Five questions of the checker, each answered in one place | 6 | 100 |
| run 1 | O | `rung-one-order-of-declarations` | One order of declarations, and the run time's table by the library in use | 6 | 65 |
| run 1 | C | `rung-what-names-a-kept-result` | What names a kept result, the classes of a deleted source, and the last step without a cleared folder | 6 | 90 |
| run 1 | H | `rung-helpers-against-a-reference` | The integer helpers against exact arithmetic | 6 | 70 |
| run 1 | V | `rung-void-and-lone-pair-parameters` | Five valid programs that die at a parameter: the void value, a lone pair, a throw, a captured size | 4 | 105 |
| run 1 | U | `rung-results-at-declared-types` | Four results that die at their declared type | 4 | 110 |
| run 1 | T | `rung-numerals-in-joined-tuples` | Tuples out of a branch: the numerals' one default, and a clause's name element by element | 4 | 115 |
| run 1 | X | `rung-export-check-headers` | The export check: a mutable field, the order in a header, a compound api, an untyped parameter | 4 | 85 |
| run 1 | Q | `rung-refused-names-and-kinds` | Four wrong programs refused: a getter's naked name, a name twice, a size as a type, a modifier without a meaning | 4 | 100 |
| run 1 | L | `rung-walk-imports-and-overloads` | Walk: an import that hangs, an imported type of a library's name, and three calls | 4 | 110 |
| run 1 | F | `rung-owed-tests-and-api-tool` | The api tool, a refusal that names its method, and tests that are owed | 4 | 60 |
| run 2 | E | `rung-chosen-declaration-kept` | The checker keeps the declaration that a call chose, and one function says where its code stands | 6 | 75 |
| run 2 | J | `rung-check-of-checked-tree` | A check of the checked tree that counts, and a typecase of the right type | 6 | 95 |
| run 2 | P | `rung-native-operation-node` | A native operation is a node of its own, and one table says which types cross | 6 | 80 |
| run 2 | M | `rung-one-plan-of-a-class` | One plan of a class's methods in place of seven passes | 6 | 90 |
| run 2 | A | `rung-one-evaluator-of-arguments` | One evaluator of a call's arguments in place of five methods | 6 | 85 |
| reserve | K | `rung-operator-parameters-and-references` | Four answers of the checker on references and operator parameters | 4 | 105 |

N, E, J, P, M and A say `finishedPatch: true`. No rung writes state, brings a step into the gate, lands only with another, or declares a checker count or a crash. No program is known to leave the list of the gate's step 7.

### How the five go in

**A stack.** The five change the same files: `CodeGen.java` all of them, `OverloadSet.java` three. So the probe session merged them one on another, on `probe/together`, in the order E, J, P, M, A. Each merge resolved what met, once, and each can be built by itself. `stack45.py` puts these merges on the batch's base, a commit for each on the one before, and checks that what a build reads is then, file by file, the tree that the probe session tested. The branch of a rung starts at the commit before its own. The manifest's field for it is `stackedOn`, new in the script. So:

- **Nobody resolves again.** A rung's patch goes on without a stop, because it was made for this very tree. The gather puts the five on in the same order. Without a repair of a skeptic, the result is the tree of the trial merge.
- **Each piece has its worker and its skeptic.** `$BASE` is the rung's own start in their messages, so `git diff $BASE...HEAD` shows the one piece and nothing of those beneath it. The worker sees the tests fail on the base build, which holds none of the five, and builds once, with its piece in.
- **A piece can stay out.** The gather leaves it out, and the others go on. Tried on the merges of 24 December, by git alone:

| left out | what git does with the others |
|---|---|
| M | nothing stops |
| A | nothing stops |
| J | P's lines in `TreeCheck.java` and its test have no file to go to: they stay out |
| P | A stops at `CodeGen.forNativeOperation`, which is P's method: it stays out |
| E | P, M and A stop, and J's `TreeCheck.java` does not compile: each was written on E. The probe session prepares the merge of the four without E, and the gather takes the stack over to it by one patch |

**Why not otherwise.** Five branches from one base would make the gather resolve some forty places, after the workers and skeptics had each worked without the others. One rung with five patches would give one skeptic 27,000 lines of patch, and the pieces would stand or fall together. `landsOnlyWith` alone ties landings and says nothing of trees. It would let four pieces fall with E.

**What this needs of the probe session, after run 1's landing.** Its plan is to merge `main` into the end of `probe/together`. That gives the last tree and not the four before it. The same work done piece by piece gives all five, on `main`'s landed head:

    git cherry-pick -m 1 <the five merges, one after another>      # each brings its own piece's change

Each place where run 1 meets the five belongs to one piece (`explorations/perf-probes/together/REPORT.md`, section 8), so nothing is resolved twice:

| piece | what git reports | what git does not report |
|---|---|---|
| E | `OverloadSet.java`, three places; `openedSizeCall`; `initializeInitMethod` | the names in `Entry.templateClass`, `emitPlainElementsInstanceOf`, `objectArrow` and `ArrowRTTI.Intersection.className` ask N's reader |
| J | nothing | the two lines in `forTypecase`; the exception for a union's coercion in `TreeCheck` |
| P | `FortressMethodAdapter.java` | the rule for the new node in `TreeCheck`, today `dd103490b7` |
| M | `dumpMethodChaining`, `inWrittenOrder`, `known.tsv` | the name in `ClassPlanComparison.closureClass` |
| A | the three bodies; the task of a forked argument; three test programs and two link tests | the exception for a numeral's own type in `castFor` |

The last of the five trees must be the one that the merge of `main` with the two patches of that section gives. So each way checks the other. Then: the third tree and the last are built and tested, since a run may end at either. The four without E are merged as well. `stack45.tsv` takes the commits.

**If the trial merge holds for fewer than five,** the probe session's merges end earlier, or leave a piece out, and `stack45.tsv` and the flags follow. `stack45.py` refuses a run whose tree nobody has tested.

### What run 1 refuses from now on

Four kinds, all by rung Q, each wrong by the text that its section quotes:

1. A getter's name used without a receiver in the body of its type, where a top-level declaration has the same name; both paths.
2. Two value parameters of one name in one list; both paths.
3. A size, `bool` or `opr` parameter written where a type stands; both paths.
4. `covariant` or `contravariant` on the static parameter of a function, a method or a type alias; compiled.

A search of 24 December over the library, the test folders, the demos and microGPT's three programs found no program that one of the four refuses but the expected failures themselves (`evidence/climb-batch-45-fable-review.md`, "The searches"). It read parameter lists written on one line, a size parameter written as `name: size`, and a type's own getters against the file's and the library's top-level names, so a getter inherited from another file is not covered: where a step refuses a program after all, the rule of "A refusal that hits somebody's program" holds.

### What run 2 refuses from now on

1. A binding of a program's own whose Java helper takes another number type than the parameter has, such as `f(x: ZZ32): ZZ64` on `longNeg(long)`: by P, compiled. Walk refuses it already.
2. A varargs method beside another of its name with as many parameters, where some arguments fit both, is refused with a message: by M, compiled. It died before.
3. A program at which the compiler makes a broken tree, with the words "A defect of the compiler, found in the tree that the type check left": by J, compiled. The probe asked 1,975 programs beyond the suites, and the four that it stopped had died before.
4. A name of two declarations that no arrow type joins, taken as a value without a type, `g = pick` for `pick(x: ZZ32)` beside `pick(x: String)`, is refused with a message (R-1574): by E, compiled. It died at the run before.

### What every agent of run 1 read first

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

### What every agent of run 2 reads first

This run is climb batch 45, run 2 of 2, of the record CLIMB-BATCH-45.md: pieces of the clean-up of the compiled path that the probe session has finished, on the landed tree of run 1. Nobody designs a patch again. Nobody repeats what the probe or the trial merge has run: each section says what that is.

**The stack.** The finished patches edit the same methods. So the probe session merged them one on another and tested the result: explorations/perf-probes/together/REPORT.md. These merges stand on the batch's base as commits, in this order: {stack}. A rung's branch starts at the commit before its own, so its tree holds the pieces beneath, and its change is its own piece.

**Your patch** is one commit, which your section names. This writes it as two files, in your tree:

    bash explorations/compile-ladder/plan-45/manifest/patch45.sh <commit> tmp/$SLUG

Put them on as rung-patch.md says. After both, git diff <commit> -- ProjectFortress Library default_repository/configuration prints nothing: what you build is the tree that the probe session tested. If you change a line of the patch, say which, and why.

**A test that already passes.** Run 1 has repaired some of the same rows in another way, and its landed code is the base. Your section names those tests. Such a test shows nothing of your piece, so look for no failure of it. Every other test of your patch fails on the base build.

**A fault in a piece beneath yours** belongs to that piece's rung. Your report names it with the program that shows it. Mend it only if your own piece brings it out.

**The tools.** Some patches change files under explorations/coordinator/tools/: J the count of the tree check and a line of the distance stage, M a list of the class check. Those files are theirs to change here, though rung.md keeps the folder from a rung.

**Read and not run.** The probe session found some places by reading where run 1 and a piece contradict each other though git joins them. Where a section says "read, not run", the rung shows the fault first, on its tree without these lines, and then its repair. That takes one build more, and it is the one thing here that nobody has shown.

**What this run may decide.** Each piece's decisions stand in its report, with the ways that were not taken. If you find that one needs somebody's judgement after all, leave it as the patch has it, and say what the question is.

**The checker's speed** (P-148). The pieces change what the checker keeps and add one walk over the tree. One pair of timings answers for all: the count stage once on the base build and once on the tree of the last rung of the stack, one right after the other. That rung's worker makes it, and nobody else times. If the new tree takes several times as long, find out why and mend it. K, if it runs, has a pair of its own.

**One JVM compiles many programs** in the gate's last step, and nothing is cleared between two. So a new piece of state belongs to one unit, one jar or one command, and what is written out of a set goes in the order of the declarations.

**No whole suite and no demo.** The tests of your patch, and the gated programs that your section names under "Checks left". The gate runs the rest once.

**A refusal that hits somebody's program.** If your piece refuses a program of the library, a test or a demo of the team's, or microGPT that was accepted, look at that program. Where its right spelling is plain, respell it in the same commit and keep what it checks (P-79); your report gives each line before and after. Where it is not plain, return the program with its message. Never touch a line of microGPT.

**The specification** names no gap of an implementation. So a piece that mends a gap changes no sentence there. A sentence that states a rule, and that your change makes false, is yours to report.

**An expected failure** that a patch promotes loses its XXX, and its companion ...Link.test goes where the plain test holds its assertion. Promote one only if its run prints PASS: that the program compiles now is not enough.

**For the gather.** The order is the stack's. With every piece approved, git diff {last} -- ProjectFortress Library shows the skeptics' repairs and nothing else. Two patches then meet only where a skeptic changed a line that a later piece changes too. If a piece was not approved, the others go in without it:

- M or A out: nothing stops.
- J out: P's lines in TreeCheck.java and TreeCheckJUTest.scala stay out with it.
- P out: A stops at CodeGen.forNativeOperation, which is P's method. It stays out.
- E out: the others were written on it. Put on all of them, E too, each as a commit of its own. Then take E out by one more commit, whose patch is git diff {last} {without E}. It gives the others the form that they have without E. The titles of E's commit and of the last one say that E does not land. Nobody has built that tree before you.

If two are out and this does not settle a place, do not guess: return it unresolved. Leave the branch wip/climb-batch-45b-stack alone.

### How the rungs meet

**Run 1.** No two rungs edit one method. The entries of E, P and J are those of the plan of 24 December.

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

**Run 2.** All five edit `CodeGen.java`. Who owns what there after the merges, which stand in the stack:

| file | who edits what |
|---|---|
| `CodeGen.java` | E the writers of methods, `forFnRef`, `memberValue`, `overloadedValue`, `entryAboveCovered`, and the call's type at `forMethodInvocation`; J `forTypecase`; P `forNativeOperation`, `callNativeWrapper` and one test of `functionalRefToPackageClassAndMethod`; M `writePlanned`, `dispatched` and the deletion of the seven passes; A `evalArguments` to `callNamed`, the three bodies, and `evalFor` in P's method |
| `OverloadSet.java` | E the entry of a set and of its arms, and the deletion of nine methods; M the arms of an inherited method; A the deletion of two methods |
| `Entry.java`, `ClassPlan.java`, `NativeTypes.java`, `TreeCheck.java`, `Taken.java` | new, one for each piece. M adds `Member.entry`, by which the plan asks E. P adds a rule to J's `TreeCheck` |
| `Fortress.ast` and what is generated from it | E and P |
| `NamingCzar.java` | E the signatures; P the foreign tables; M one name |
| `Functionals.scala`, `Misc.scala` | E the chosen declaration; J the typecase's type |
| `STypesUtil.scala` | J `assertAfterTypeChecking`; M deletes `allMethodsNotReplaced` |
| `FnNameInfo.java`, `DeclaredMethod.java` | E; M a constructor and a line |
| `InstantiatingClassloader.java`, `Instantiater.java` | A `castTo` of a tuple; M the methods that give way at an instance |
| `NodeComparator.java` | A and run 1's V, the same line |
| tools | J `tree-check/` and a line of `distance/shadow-patch.py`; M `link-check/known.tsv` |

K edits `TypeWellFormedChecker`, `Functionals.rewriteOverloading` and `OverloadingChecker`, none of them in a method of the five.

### How far each step has been tried

Run 1, at its launch:

| rung | how far |
|---|---|
| N | finished patches, built and run by the probe; the first fitted to the landed tree at the one place that run 2 had moved, and all four applied there in a scratch index on 24 December; not built there |
| E, P, J | finished patches, once their branches say so |
| B step 1, H | a design on record (`evidence/runtime.md`, T6 and T8); not built |
| the others, F among them | read at the place that the row names; the rung's own test is the trial |

Each defect of V, U, T, X, Q and L but four has an expected failure that stood in the gate of `1a0e96e513`, so it was there on the landed code. The four: R-1712, whose program the record of climb batch 44b ran on that batch's merged code; R-1692, which hangs and can have none; R-1658 and R-1542, whose probes ran on older code.

Run 2, on 25 December at 00:30 UTC:

| what | how far |
|---|---|
| each of the five alone | built and run by its probe, on `edd5734705`, before run 1 landed |
| E with M; E with A; E with J | built and tested, each pair by one of the probes |
| the five together | merged, `dd103490b7`; not built yet |
| the five with run 1 | read and merged dry, with two patches of what has to change; not built |
| the stack on the base | `stack45.py` made it from the merges of 24 December, and the tree is that of `dd103490b7`, file by file |
| one piece left out | by git alone, the table of "How the five go in" |
| K | read at the places that its section names |

### Before the launch

**Run 2:**

1. Run 1 has landed and is pushed, with its base build and worktrees gone.
2. **The probe session** has put the five on `main`'s landed head, one merge for each ("How the five go in"), has built and tested the last tree and the third, and has written into its report what each run showed. Its status file says that they hold. If the five do not hold and the three do, the flags `--without M,A --with K` go with every command below.
3. `stack45.tsv` takes the new commits and the line `without E`. The reports come again: `git checkout origin/probe/together -- explorations/perf-probes/together explorations/perf-probes/entry explorations/perf-probes/tree-check explorations/perf-probes/native-node explorations/perf-probes/class-plan explorations/perf-probes/one-evaluator`, and their lines in INDEX.
4. The places between @@ signs in the five sections are filled from the trial merge's report. `gen45.py --open` lists them.
5. The Fable review of run 2's part of this record.
6. This branch, `wip/plan-45b`, merged: the record, the script with `stackedOn`, the manual, the scenarios, and four of the roles' files. PLAN's item on these four rules, "Climb batch 44b's review and record, for the batch's role files", is then done and goes.
7. The disk: the script asks for 11.5 GB with five rungs, and for 10 GB with three and K.
8. The base is `main`'s head now. Its base build is `/home/user/fortress-base45b`. Then the four commands, the first with `--push` and the last with `--write`, the scenarios, and the launch commit: the manual, "Before the launch".

**Run 1,** as it was planned:

1. The curator's go: a standing one since 15:22 UTC on 24 December, for this batch and its runs.
2. **The base.** The specification's cleaning has landed (`0d38731f18`), and `ledger.py landing-check` has no finding. The narrower gate after a repair is on `main` too (`4f72c3fb33`).
3. This branch, `wip/plan-45`, merged, with the Fable review's changes.
4. For run 2: the patches of the probe session that are ready ("Which patches come in").
5. The record landing of climb batch 44b changes rows and PLAN, and no code. The batch can start beside it, but the gather needs the main tree alone.
6. **The disk.** The script asks for 1.5 GB for each rung and 4 GB for the main tree: 23.5 GB for run 1's thirteen rungs. `df` showed 24.7 GB free at 16:05 UTC on 24 December, after a look through old scratch. Worktrees of finished work that could go, once somebody has looked that their branches are pushed: `fortress-sizeprobe`, `fortress-geq`, `fortress-wordprobe`, `fortress-harvest`, `fortress-cacheprobe`, `fortress-checkerprobe`, 3.7 GB together, and `fortress-base44b`, 0.5 GB, once the new base build stands. In the scratchpad `wbgrow`, `wtime` and `scout` hold 2.2 GB.
7. The base build `/home/user/fortress-base45`, the lists, the block, the scenarios, the launch commit: the manual, "Before the launch", with the three commands above.

**If run 1's launch comes late:** after 22:00 UTC leave out H and L. Then the gate still ends in the morning.

### The gate, and what it should show

**Run 2,** against run 1's gate:

- The checker's count 0, the distance 0, no crash. J changes a line of the distance stage's tool: `stages-fit.sh` says whether both stages fit.
- `testFast` gains four unit-test classes, `EntryJUTest`, `ChosenDeclarationJUTest`, `NativeTypesJUTest` and `TreeCheckJUTest`, and some eighty new programs. Expected failures fall by the promoted ones. The numbers of tests that go down with a `...Link.test` have their assertion in the plain test.
- A compile that stops with 'A defect of the compiler, found in the tree that the type check left' names a phase that wrote a node wrongly. The first suspects are run 1's T and U. The line names the node.
- The class check loses the rows that M closes, R-1696 first.
- The two libraries from nothing against the incremental build: no difference. Many class files differ from run 1's, by M and A, and none by J but `RangeInternals`, none by P.
- microGPT compiled: all three pass. None of the five was timed.

**Run 1,** against climb batch 44b's (`compile-ladder/climb-batch-44b/gate/`).

- The checker's count 0, the distance 0, no crash. A new row is most likely Q's or X's refusal at a declaration of the library, and then that step should not have been on the branch.
- `testFast` gains `CompiledNameJUTest`, the class of H, and the unit tests of B, C and D. If H finds a wrong helper, its row has an expected failure and its test names the exception, so nothing turns red.
- Step 7 runs without clearing a folder between two programs, by C. A program whose verdict changes there shows a defect of the compiler or of the store.
- Class files. N alone renames: the classes of a generic operator with a slash in its name. B changes every task's class. O can change the order of methods where two files of one component's apis lie in different folders; none is known in the libraries. D changes none.
- The atomic runs and `DrandomScheduleFreeCompiled` are B's main test.

### After the landing

Run 2:

- The curator's word on question 1. If it is not the default, the piece of M to change is `ClassPlan.atInstance` with `Instantiater`, and the row says so.
- Question 2, if the answer is the recommended one: a rung on both paths, on the list for the next planning. Its design is decision 8's third case in explorations/perf-probes/class-plan/REPORT.md.
- One pair of compiled microGPT runs, run 1's landed tree against run 2's, one right after the other with nothing beside it. M takes a choice out of `Diag.mul` and `Select.mul`, and A takes 2,679 casts out of the one library, so a difference is likely, and no probe has timed one.
- The list for the next planning gets what the pieces have designed and not built: steps 4 to 10 of E's section 5.2, pieces 13 (J's section 6) and 16 (P's section 5), the decisions 8 to 10 of M's plan, and one rule for the cast (the trial merge's section 8.2, point 3).
- The skill: each report's section for the skills.
- PLAN loses pieces 2, 3, 4, 6, 7 and 10 of the candidates' list, and of piece 9 the first three steps.

Run 1:

- `rungs.csv`: the phases of the table above.
- `perf-probes/names/REPORT.md`, section 7, "For FACTS": the correction of F-538 and three facts, which N's `record.md` carries.
- PLAN's lists lose the rows that close, "The build keeps the classes of a deleted source", and items 2, 5 and 9 to 11 of climb batch 44's review as far as they landed.
- The places that empty a caches folder: C's report says which are left, each with its reason (P-211).

## 3. What the batch is for

PLAN's next result after climb batch 44 is the clean-up of the compiler, and after it the unboxing (P-33). The candidates' list (`reviews/cleanup-batch-candidates-2026-12-24.md`) orders the clean-up in 18 pieces and three runs. Its run 1 is pieces 1 to 8. The probe session builds them as finished patches, and has gone on into the list's run 2. So this batch's run 1 takes the pieces that need none of these patches, and its run 2 takes the patches that are finished.

| piece of the list | here |
|---|---|
| 2, 3 (the entry), and the first three steps of 9 | E |
| 6 (the tree's check) | J |
| 7 (the native node) | P |
| 10 (the plan of a class's methods) | M |
| 4 (one evaluator of arguments) | A |
| 11 (one reader of names) | N |
| 19 (a task's begin and end) | B |
| 22 (small doubles), f6 | D, the checker's part |
| 23 (one order) | O |
| f1, f2 | H, C |
| run 2's settled fixes | V, U, T, X, Q, and L under walk |

What the unboxing gains from run 2. Its rungs need one place that knows where a declaration's code stands (E), one that knows which methods a class holds (M), one where a value takes its form (A), one row for each type that crosses into Java (P), and a type at every expression that can be believed (J).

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

### E. The checker keeps the declaration that a call chose, and one function says where its code stands

**Wrong today.** The checker finds which declaration a method call, a field read or an assignment to a field runs, and keeps only its type. So the code generator searches for the declaration again, in about a dozen ways and often by text, and computes a signature at 35 lines of `CodeGen.java` and 14 of `OverloadSet.java`. Where two of these places differ, a valid program dies compiled: a reference to an overloaded generic function as a value (R-1489, R-1717), or to one with declarations of one and of two parameters (half of R-1420); a generic functional method with self second (R-594), or as a value inside its generic trait (R-1013); a method that an imported trait hands down (R-1696); a call over generic declarations that only their bounds tell apart (R-537); a call under a type assumption of a generic trait (R-1088). And one runs the wrong declaration in silence: `one(p)` for `p: (ZZ32, Object) = (1, 3)` runs `one(x: Any)` beside `one[\T extends Any\](x: (T, ZZ32))`, where walk runs the other.

**Right after.** `FieldRef`, `MethodInvocation` and the setter's form hold the chosen declaration, as a function call does. `Entry.of(declaration, place, instance)`, in `compiler/codegen/Entry.java`, answers the class, the name, the signature, the kind of call and the form of each parameter. Every writer of a method and every arm of a dispatch method asks it. The programs above run.

**What settles it.** P-204; P-191, by which the code generator owns each value's representation: an unboxed entry is then added in one place. For the silent case `Specification/advanced/overloading.tex`, "Declarations with Static Parameters".

**The patch.** The commit {commit E}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`: the branch `probe/entry` at `43e6697f0`, on run 1's landed tree. The report: explorations/perf-probes/entry/REPORT.md. Its section 5 is the design of the next piece, of which steps 1 to 3 are in the patch.

**Where run 1 meets it.** N gave the compiled names one reader and one writer, and the patch, cut before it, spells brackets by hand in `Entry.templateClass`, `OverloadSet.emitPlainElementsInstanceOf`, `CodeGen.objectArrow` and `ArrowRTTI.Intersection.className`. Each asks N's functions now, by the trial merge. The names are the same. Rung L's expected failure `XXXGenericOverloadedValueAtWritten` shows the defect of R-1489: run it. If it prints PASS, it becomes a plain test, and L's row closes with it, @@its number after run 1's landing@@.

**Already shown,** on `edd5734705`, before run 1 landed: both libraries' class files the same; the byte oracle over 339 jars, of which 6 differ, all by R-1696; the class check with nothing new; the count and the distance 0; 414 tests of `compiler_tests` and 414 of `one_library_tests`; every expected failure of the two folders. @@On run 1's landed tree: what the trial merge's report says of the build of this piece and of the last tree.@@

**Checks left.** Three, and no more:
1. The search: the gated programs that name an overloaded or a generic function as a value, call a dotted method on a value of a type parameter's type, or use `asif`. The probe ran those of `compiler_tests/` and `one_library_tests/`. Run those that run 1 added or changed: git diff --name-only 9885aa580d {start E} over the test folders gives them. @@Or none, if the trial merge ran them.@@
2. `XXXGenericOverloadedValueAtWritten`, as above.
3. `compiler_tests/WhereVariableBoundReceiverCompiled` and the programs with a where clause that call a method on such a value: the place where the last batch's gate turned red, and where this patch moves the code.

**Must not touch.** The searches that steps 4 to 10 of the report's section 5.2 take away: the next batch's rung does. `MethodInstantiater`'s guess at an interface call.

**Points to report.** A class file of a library that changes. A program that runs another declaration than before, beside those of the rows. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 1489, 1717, 1696, 1013, 537, 594 and 1088, each with the test of the report's section 6. R-1420 loses its half on numbers of parameters. Notes on 1228, 1354, 1437, 724 and 1574, by the report's section 8.1. New rows: its drafts 1 to 3. F-473 is written anew.

### J. A check of the checked tree that counts, and a typecase of the right type

**Wrong today.** What the later phases may rely on in the checked tree is written nowhere. One assertion looks at seven kinds of node, and dies with a `ClassCastException` where it finds one (R-1479). A typecase gets the raw union of its arms' types, and the code generator works round it. So `(a, b) = typecase x of ... end` is refused, 'Right-hand side has type OR((ZZ32, String),BottomType), but left-hand side is a tuple of 2 variables', and a function that a typecase answers cannot be called.

**Right after.** `compiler/TreeCheck.java` walks the tree after the check and after the desugaring, and asks each node what the report's section 2 lists. It refuses 375 of the 390 pairs of a rule and a kind. The 15 others stand in its list `OPEN`, each with its cause. A typecase has the join of its arms' types.

**What settles it.** P-204. The unboxing reads a type at every expression, and a wrong type would give a wrong number in place of a crash (P-191). For the typecase `Specification/basic/expressions/typecase.tex`, "Typecase Expressions".

**The patch.** The commit {commit J}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`: the branch `probe/tree-check` at `fc94a6f82` on E and run 1's landed tree. The report: explorations/perf-probes/tree-check/REPORT.md; its section 8 has the three lines that E asks for.

**Where run 1 meets it, read, not run.** Rung U and this piece contradict each other at two places that git joins (explorations/perf-probes/together/REPORT.md, section 8.2). @@If the trial merge has seen these faults in a run by now, this paragraph says so, and the checks below shrink to its citation.@@
1. A function and a tuple implement the interface of their own type alone. So U casts the arms of `if`, `try` and `label` to the type of the whole, `castResult`. It left out a typecase's arms, since the raw union differed from every declared type and the cast outside always came. With the join, the type outside is often equal, and no cast comes. A call then ends in `IncompatibleClassChangeError`. The repair is in the patch: `castResult` for the arms too, two lines of `forTypecase`.
2. U writes the coercion of a union as a typecase whose `else` reads the value as `u asif C`, C the union's last type. `TreeCheck` asks that the value of an `asif` lie below the named type, and the union lies above it. So a good program would stop as a defect of the compiler. The repair is in the patch: after the desugaring, `TreeCheck` accepts an `asif` whose value has a union type with the named type among its members. The program's own `asif`s are all asked after the type check. No line in `OPEN`, which would let every wrong `asif` through.

**Already shown,** on `edd5734705`: the count over 639 and 866 compiled programs; 1,975 further programs, of which the check stopped four that had died before; 118, 45 and one test files with a typecase; the byte oracle, 6 jars that differ by one name in 12 classes of `RangeInternals`; the class check with nothing new; the count of the checker 0. @@On run 1's landed tree: from the trial merge's report.@@

**Checks left.**
1. Both faults of "Where run 1 meets it", each seen before its repair. This tree is the one to show the first: with A in it, `evalFor` casts a function's result in any case and hides it. Build once without the two repairs. `ResultAtSubtypeArrowReturned` should die in its case `byType`, and `TypecaseClauseCoercedCompiled` should not compile. Then put the repairs in, build, and see both pass.
2. A test that no folder has, for the first: a typecase of `f: Any -> ZZ32` and `g: ZZ32 -> ZZ32` that is called where it stands, and one that is an arm of an `if`. It fails without the repair also where A is in the tree. It goes into `compiler_tests/`.
3. `XXXTypecaseTupleClauseTakenApart` pins a refusal by the checker, which the join ends. So it turns red in any case. Its run has to print PASS before it is promoted; then U's row closes with it, @@its number@@.
4. `XXXTypecaseNameTupleBranches` and `XXXTypecaseNameTupleIntersection` once more: this patch changes both, and run 1's T changed the rule for a clause's name.
5. Run 1's T, U and Q write or change nodes. So the count once on this tree, by `run.sh` of the patch's new folder `tools/tree-check/`, less than half an hour, which has to end with 'Broken and refused: none'. @@Or none, if the trial merge has it.@@

**Must not touch.** The causes in `OPEN`: piece 13, designed in the report's section 6, takes them. `StaticChecker.java`.

**Points to report.** A valid program that the check stops, with the node. A cast that a class file lost or gained, beside those of the report and of the two repairs.

**Rows.** Closes 1479. Notes on 1481, 1489 and 1690, by the report's section 9. New rows: its two drafts, a case inside a case and an ascription inside an ascription. F-377 is corrected, and F-640's last choice, which names this very piece, is done.

### P. A native operation is a node of its own, and one table says which types cross

**Wrong today.** The parser turns a body `builtinPrimitive("...")` into an import of Java and a call under a made-up name, and four later parts take that name apart again. The rewrite misses a local function (R-865) and a component that imports a grammar (R-884). It picks the wrong one of two helpers of one name (R-885), refuses with words about the library's own transfer (R-886, R-849), and parses each such component three times (R-883). Which Java type stands for which Fortress type is written in four tables.

**Right after.** The tree holds a node `NativeOperation` with the operation's text, its arguments, the named helper and its types, from the first desugaring to the end, on both paths. The checker finds the helper. One table, `compiler/NativeTypes.java`, and one rule in it, `NativeTypes.choose`, say which helper fits. The checker, walk, `import java`, the writer of the wrappers and the code generator read it. The wrapper classes stay for now.

**What settles it.** P-204, and P-58: how a binding is written, the named helper, and that each binding is checked. All three stay. The curator said yes to this piece on 24 December, at 20:06 UTC, and P-58's sentence on the rewrite at the parse went out then. So the landing changes nothing in P-58.

**The patch.** The commit {commit P}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`: the branch `probe/native-node` at `29218222d` on E, J and run 1's landed tree. The report: explorations/perf-probes/native-node/REPORT.md. It deletes `compiler/BuiltinPrimitiveRewriter.java`. Since run 1's C the build removes the classes of a deleted source: see that no class of that name is left under `ProjectFortress/build`, and say so. The files under `nodes/` and `scala_src/nodes/FortressAst.scala` are generated: `git status` shows none of them changed after the build.

**Where run 1 and J meet it, read, not run.**
1. `TreeCheck` refuses a call without its chosen declaration, and does not know the new node, which holds a chosen Java method. So an operation without one would pass. The patch has the rule, `TreeCheck.forNativeOperationOnly`, and its unit test, `TreeCheckJUTest.testANativeOperationWithoutItsJavaMethod`: see the test fail with the rule taken out, then pass. @@Unless the trial merge has.@@
2. Run 1's F made the refusal of a Java method name the method (R-1250), in `FortressMethodAdapter.java`, which this patch writes anew. The patch has F's message. `XXXJavaImportOwnClassType` shows it. `XXXJavaImportBesideOtherPackage` reads another error of that code.

**Already shown,** on `edd5734705`: the class files of both libraries and all 40 wrapper classes the same byte for byte; the byte oracle, no jar differs; the class check with nothing new; the count 0; the 596 bindings of the one library and those of the prelude pass the rule; the native tests of both paths, 63 and 38 runs compiled and 44 programs under walk. @@On run 1's landed tree: from the trial merge's report.@@

**Checks left.**
1. The two points above.
2. The search: the gated programs that hold `builtinPrimitive` or `import java`. The probe ran them, in the folders that its section 6 names. Run those that run 1 added or changed, on both paths where both run them, and `ComponentStoreJUTest`, since run 1's C changed what names a kept result and this patch changes what a fingerprint holds.

**Must not touch.** The wrapper classes and the helpers that lie around another: piece 16, designed in the report's section 5, takes them away.

**Points to report.** A binding that is accepted now and was refused, or the other way round, beside the report's section 3. A message whose words change. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 865, 884, 885, 886, 849 and 883. R-877 loses its half on `JavaString`. A new row: the report's draft, `import java` with a boxed Java class. Its section 8 has the corrections of F-298, F-299, F-301, F-308, F-321 and F-519, and of the notes of R-368, R-845, R-1250 and R-1617.

### M. One plan of a class's methods in place of seven passes

**Wrong today.** Seven passes of `CodeGen.java` decide one after another which methods the class of a trait or an object holds. Each was added where a program had met a gap of the others, and each has its own test of which declaration answers which. The shapes that no pass thought of are the rows.
- A wrong body runs in silence: a generic method that a subtrait narrows (R-1464), or at a narrower or wider bound (R-1688); one at the type's own static parameter (R-1675); an override at `Any` beside a narrower method (R-1729); a method of the first supertrait's conditional parent (R-1740); an overload at a where clause's type (R-1741).
- The call dies: a result narrowed to a static parameter (R-1623); a finder at a wider bound (R-1687); a method that the trait's api does not declare (R-1695); an imported functional method with a narrower result (R-1697); a generic method that a generic trait hands down (R-1354).
- The class does not load where two methods become one at an instance (R-1244).
- The compiler stops: a generic functional method beside a plain one (R-724), `override` over a static parameter (R-1106) or of a generic method (R-1230), a varargs method beside another (half of R-1086).

**Right after.** `compiler/codegen/ClassPlan.java` lists for one type each slot of its class, a name and a descriptor, and what stands there. It reads the checker's index and nothing that a pass wrote. `CodeGen.writePlanned` writes it. The seven passes are gone. The programs above run, and a varargs method is refused with a message where some arguments fit both declarations.

**What settles it.** P-204; `Specification/basic/traits.tex`, "Method Declarations"; P-45, for the choice on the arguments. The plan is the team's: `Papers/Dispatch/body.tex`, "Copy Inherited Methods and Assign Unique Integers" and the two sections after it.

**The patch.** The commit {commit M}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`: the branch `probe/class-plan-switch` at `c14f82e23` on E, J, P and run 1's landed tree, with the 13 places where it meets E resolved. The rule there: the plan says which declaration answers, the entry says where its code stands. The report: explorations/perf-probes/class-plan/REPORT.md.

**Two decisions of the probe that the curator reads.** Leave both as the patch has them. Decision 7: where two methods of a generic type become one at an instance, the one that is more specific as written runs. Walk refuses such a program, so the difference gets a row (P-209), with `compiler_tests/MethodsMeetAtInstance` as its program. Decision 8: its first two cases are built. The third is not, and stays out: a program's own method that has by chance the name of a library's hidden one still replaces it, on both paths. `tests/XXXUnexportedMethodName` and the report's draft 2 hold it.

**Where run 1 meets it.** O gave the comparison in `dumpMethodChaining` its one order of places. That method goes, and the plan reads its declarations through `CodeGen.byPlace`, which has this order. V's tests of a lone `()` or pair as a parameter now run through the plan.

**Already shown,** on `edd5734705`: `compare.sh` finds nothing new over both libraries, the suites and the rows' programs, 25,880 slots; every program of the suites that compiled still compiles; the byte oracle, 107 of 339 jars differ, each group of methods explained; with E in the tree the class files are the same byte for byte. @@On run 1's landed tree: from the trial merge's report.@@

**Checks left.**
1. explorations/perf-probes/class-plan/compare.sh over the libraries and the rows on this tree, 'NEW: 0' each. @@Or none, if the trial merge has them.@@
2. The search: `compare.sh suites` stands for it, since it asks every program of the suites. Run 1 added programs after the probe's run. V's come first: `VoidParameterDispatchCompiled`, `GenericMethodVoidParameterCompiled`; then the others of run 1 that declare a trait or an object with methods.
3. Some run tests of `one_library_tests/`: the probe's first build passed 170 test files on the prelude while every program on the one library died.

**Must not touch.** The names of methods and finders (R-1389, R-1212). `STypesUtil.reachedOverloadings`. `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal`. The arms with another number of parameters (R-1310).

**Points to report.** A method that a class lost or gained and that is in no group of the report's table. A program that is refused anew. Each of the team's methods that goes, with the place where its idea lives on: the report's section "How far the switch is" has the list.

**Rows.** Closes 1464, 1623, 1675, 1687, 1688, 1695, 1697, 724, 1106, 1230, 1244, 1354, 1729, 1740 and 1741. R-1696 is E's. R-1086 loses the half where no arguments fit both; R-1724 is a refusal with a message now. Notes on 1257, 1264 and 1389. New rows: the report's drafts 2 and 3, and walk's refusal by decision 7. Nine entries of FACTS name a pass that is gone: F-338, F-378, F-400, F-436, F-455, F-490, F-561, F-563 and F-584.

### A. One evaluator of a call's arguments in place of five methods

**Wrong today.** `genParallelExprs`, `forExprsSerial`, `evaluateSubExprsAppropriately`, `evalVarargsArgs` and `evalArg` of `CodeGen.java` each evaluate the arguments of a call a little otherwise, and six fields tell one what another left on the stack. What a program sees of it: an overloaded function's name as an operand, a varargs argument, a tuple's element or a first value stops the compile, though its declared type chooses a declaration (what is left of R-1420); a generic operator at a pair dies (R-1056); a bracketing operator with one parameter stops the code generator at two operands; the operands of `<|f(), g()|>` run one after another. Run 1's V and U mended R-1707, R-1719 and R-1422 by lines of their own in these methods.

**Right after.** `evalArguments(x, args, at)` takes with `Taken` what the called method's parameters ask, leaves one value for each, and answers what it left. One rule, `castFor`, says when a value is cast. A function's result goes through the same place. The fields are gone.

**What settles it.** P-204; P-191, since a value takes its form in this one place later. For the operands `Specification/basic/expressions/operator-app.tex`, "Operator Applications": they are evaluated in parallel.

**The patch.** The commit {commit A}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`: the branch `probe/one-evaluator` at `f5fce9771` on E, J, P, M and run 1's landed tree. The report: explorations/perf-probes/one-evaluator/REPORT.md. With it the tree holds all five pieces.

**Where run 1 meets it.** U's `castResult` and this piece's `evalFor` repair the same three bodies, of a function, a local function and a function expression. The patch takes `evalFor` there, which also takes a body that is a bare overloaded name. `castResult` stays for the arms. So two functions still say when a function or a tuple is cast: that they are not one yet goes into your report, with the reason in the trial merge's section 8.2, point 3. The tests of R-1707, R-1719 and R-1422, `ThrowInTupleCompiled`, `ResultAtSubtypeArrowReturned` and `OverloadedFnValueReturned`, passed before this piece in part: run 1's cases pass on the base build, the cases of this piece fail.

**Read, not run.** U's skeptic found that no value has the class of a type that names a numeral's own type, so `castResult` never casts to one. `castFor` always casts to an arrow or a tuple type. The patch brings the exception into `castFor`. The program that shows it: a function without a declared result type, whose body is `if k = 1 then (Disc, 1) else (s, 1) end`, its result handed to a parameter of type `Any`. @@If the trial merge has run it, its result.@@

**Already shown,** on `edd5734705`: the byte oracle, 143 of 339 jars differ, and `CastDiff.java` finds casts and stack frames alone in each of the 5,038 classes that differ; the class check with nothing new, the verifier's rules among it; 535 and 140 tests near the change; `ArmInLineJUTest` at four threads. Nothing was timed. @@On run 1's landed tree: from the trial merge's report.@@

**Checks left.**
1. The program under "Read, not run": without the exception it should die, with it print. It becomes a test in `compiler_tests/`.
2. The search: the gated programs with a varargs operator, a bracketing operator, or an overloaded function's name where a value stands. The probe chose its tests by their names. So search by the construct, `<|` among them, and run those that are not among its lists. If they are more than sixty, take those that write an effect in such an operand.
3. V's tests of a lone `()` or pair as a parameter, whose calls this piece makes now.
4. The pair of timings of the count stage for the whole run, as the last rung of the stack.

**Must not touch.** How arms are forked, joined or run in line. `Entry`: `Taken` is made from the call's domain still, and a later step makes it from the entry.

**Points to report.** A program whose operands ran in order and whose output changes. A class file that differs by more than casts and stack frames. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 1056. R-1420 names what is still refused after E and this piece. New rows: the report's draft 4, and a note on R-1546 from its draft 5; what its drafts 1 to 3 describe is closed by the tests of the patch. Its section 6.2 has the corrections of F-350, F-390, F-473, F-507, F-561, F-613 and F-636, and of R-1475.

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

**Must not touch.** Which methods a class holds, and `reachedOverloadings`: the plan of a class's methods, a later run's. If 3 needs `gatherMethods` to change for every reader, stop that step.

**Points to report.** A declaration of the library or a test that a step refuses or accepts anew.

**Rows.** Closes 1674, 1634, 1569 and 1571.

## 5. What it leaves out, and why

**Run 2,** beside what stands below. The filler K, where five pieces come: they fill the lanes, and K would be the one piece that nobody has tried with the others. The probe session's pieces that are not finished: the run time apart from the compiler (5), all errors at once (1), the place and the form of a value (14), the class check in the gate, a component's facts (18), the dead code (8). The later steps that the five designed: steps 4 to 10 of piece 9, pieces 13 and 16. The rows without a rung that climb batch 44b left, R-1705 first, a wrong choice in silence, then R-1683, R-1685, R-1689, R-1693, R-1694 and R-1698: each needs a rung that somebody works out, and they stand in PLAN for the next planning. For an ending of the names (P-194, the compact spelling) the curator's word is awaited.

What follows is of 24 December, for run 1.

**Built by the probe session, and not ready.** The searches for a call's declaration (piece 9) and the plan of a class's methods (10), which build on E. One evaluator of arguments (4), the run time apart from the compiler (5), all errors at once (1), a component's facts and the check at `run` (18), the dead code (8), the class check in the gate: each waits for a lane there. With piece 10 go the rows on which methods a class holds, R-1464, R-1623, R-1675, R-1687, R-1688, R-1695 to R-1697, R-1724, R-1725, R-1729, R-1740 and R-1741. Two of them, R-1688 and R-1740, run a wrong body in silence. A repair of one shape now would meet the plan's switch in the same methods, and seven such repairs are what the plan replaces.

**A question for the curator.** What a computed constant is (review-queue item 711, piece 12), and with it R-1699 and R-1737, though the text settles these two: they stand in the methods that the answer rewrites. The compact names (P-194, piece 17). A program's own name that the library has too (R-1629, R-1659, R-1235). Names bound to two unlike pairs (R-1713), and a call decided by the order of an overloaded function (R-1700). `<` beside the exact `=`.

**Its design is not known.** The dispatch of varargs (R-1507, R-1726), since a call can have any number of arguments. The where-clause variables that no template carries (R-1742, R-1743, R-867, R-869). A function over `Any` at the type of a function of a pair (R-1708), a new kind of wrapper. A coercion under conditions that may fail at the use (R-1716 with R-773). An object expression, whose captured names have no types before the check. The checker's large pieces (25 to 27), which need a probe each.

**It meets a patch that is being built.** Walk's getters and setters after the desugarer (R-1360, R-1647, R-1704, R-1727), whose cure is known: E changes the same lines. The headers rebuilt by hand (f3), which needs `Fortress.ast`. One writer of arrow and tuple classes (20), one factory of class writers (24), and the run-time classes' names written as text, for pieces 3, 5 and 16.

**It is not worth a lane tonight.** The tests' move onto the one library (f4): its next step is to read 567 expected failures against their rows, a probe. Every timing, and every change for speed.

## 6. Decisions of this record

Each is mine, on the evidence named; none is a question that a decision on record leaves to the curator. Those that they may want to turn round stand in section 1. Decisions 10 to 15 are run 2's.

1. **Two runs, not three.** Nothing in run 1 builds on another rung of it. Run 2 holds what comes as a finished patch of the probe session.
2. **Rungs by the place of the code, not by the row's area,** so that no two edit one method. So the export check's reading of a setter is X's, and the variance check's is Q's.
3. **Piece 11 before piece 5,** against the list's order. The probe built it without 5, and its patch applies on the landed tree.
4. **No rung on which methods a class holds,** though a row there runs a wrong body in silence: section 5.
5. **R-1699 and R-1737 stay out,** though the specification answers them.
6. **Step 7's clearing goes now,** the build's own later: the first has lost its reason with the store, the second waits for the check at `run`.
7. **Three patch rungs, in run 2,** and of the probe session's first four not the plan of a class's methods, which only compared then. Since 23:42 UTC on 24 December it is five, by the curator's word, since the switch to the plan is built and one evaluator is finished. P has the curator's yes of 24 December, 20:06 UTC; the sentence of P-58 that stood against it is gone.
8. **The rungs that build on nothing wait for no patch.** They are run 1.
9. **The numerals at one position of the branches' tuples take one default together** (T, step 1). `Specification/basic/inference.tex`, "A Numeral Whose Conversions Tie", speaks of the branches' numerals as a whole. The reading by position follows the text's own rule for a type parameter, which holds together only the numerals that this parameter takes, and it is what walk does in kind. One word of the curator's turns it round.
10. **A stack, and not five branches from one base.** The curator's word asks for a worker and a skeptic for each finished patch, and the trial merge has resolved where the five meet. Only a start of its own for each rung gives both. The script needs one field for it.
11. **The order is the trial merge's:** E, J, P, M, A. E is in every conflict. The first three are the smaller version of the run, so one record gives both.
12. **`landsOnlyWith` is not used.** By it a refused E would take four finished pieces along. In its place the tree without E is prepared.
13. **The failing run is made on the base build,** which holds none of the five. A build of each tree without its own piece would cost ten to twenty minutes a rung and show the same.
14. **One pair of timings for five pieces** (P-148), on the tree that holds all.
15. **The two repairs between U and J belong to J,** though U wrote the code: they are wrong only with J in the tree. If J stays out, they do too.

## What this rests on

`reviews/cleanup-batch-candidates-2026-12-24.md`; `compile-ladder/climb-batch-44b/`, all five files; `reviews/batch-44-review.md`; PLAN, "Climb batch 42's content" and phase 4's lines for the checker, walk and the code generator; the ledger's rows by number; `reviews/architecture-debt-2026-12-22/`, RANKED and the run time's review; `perf-probes/names/REPORT.md` on `probe/names`; the probe session's brief and state, and its branches with the copies of its workers' trees as of 14:50 UTC; the times and tokens of runs `wf_74279671-fdb` and `wf_3cc86150-4f0`, read from their transcripts; and the code at each place cited, at `8e093244db`. Nothing was built and no program was run. The trials of patches ran in a scratch index and a scratch worktree.

**Run 2's part** rests on the probe session's status file at `3822d516fb`; the reports of the five pieces and of the trial merge, at `d8d01d10b3`; the script, its manual and the roles' files at `a67d6e4a2a`; the rungs of run 1 as they stood on their branches at midnight UTC on 25 December; the times and tokens of run 1's agents, from their transcripts; and the specification and `Papers/Dispatch/` at the places cited. The merges of the stack, with each piece left out, ran on git's objects alone. The programs of the two questions, `ShelfTalk` and `ParrotTalk` as section 1 prints them, ran on the base build of run 1, under walk and compiled. Nothing was built.
