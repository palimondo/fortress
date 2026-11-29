<!-- The check of climb batch 36's record, `CLIMB-BATCH-36.md`, with its probe notes `compile-ladder/plan-36/probes/fixes-36.md`, before the launch and after the curator's go of 00:2x UTC on 2026-11-24, by a fresh reader on Fable: run 1's citations at their sources on `main`'s code (`4b0e3abd6a`), run 1's reproducers run again on a worktree seeded from the base build `/home/user/fortress-wsuite`, each repair against the team's sources, each rung against the decisions on record, the forks, the merge, the measures and the estimate, and the section for the curator; of run 2, the repairs, the decisions, the forks and the estimate. One fork judged consequential, K1, which the record names and whose default reverses no decision; six corrections of the record in place. -->
<!-- History. Written 2026-11-24, 01:15 to 01:3x UTC. The machine restarted at 01:16 UTC during the work; the worktree and the record were whole, and each reproducer below ran once to its end. The reviewer's worktree, `/home/user/fortress-chk36`, was seeded with `seed-worktree.sh /home/user/fortress-wsuite /home/user/fortress-chk36 -` and removed after. -->
<!-- Run 2's check, the last section, added 2026-11-29 by the same kind of reader on Fable, on `main` at `42d2ea546c`: sections F, Y, B and T, their forks and section 6's steps for run 2, read and run on the tree that run 1 landed; nine corrections of the record, none in a rung's section; one question, on P-180's sentence of 2026-11-24. Its programs ran from the main tree's build through `old-fortress.sh` with a private caches folder; nothing was built. -->

# The check of climb batch 36's record before its launch

## For the curator

**What I checked.** I read the batch record as a new reader. I ran the failing program of each rung of run 1 on today's code. I read each rule of the specification and each decision of yours that the record names, with its history. I read each fork.

**What I found.**

- Every program of run 1 fails today as the record says. So each rung has a test that fails first.
- The record's quotes of your decisions on `Byte(v)` and `x.asRR64` match your words of 23 November.
- One fork is bigger than the record said: fork K1, in rung K. It answers your question of last night, how `Ratio`'s declaration and `QQ`'s can be "equally good".
  - The record said that the checker was wrong and the specification right. That was not the whole truth. The team added a sentence to the specification in 2012. It says: in a trait with a `comprises` clause, `self` has the type of the trait met with the listed types. For `QQ` that type is exactly `Ratio`. The checker follows that sentence, also in the heading of `QQ`'s own declaration. So it sees two declarations on `Ratio`.
  - The team's sentence does not say whether it holds in a declaration's heading or only in its body. Fork K1 reads it for the body only. In the heading, `self` has the type of the trait that the declaration is written in. Then `Ratio`'s declaration is more specific than `QQ`'s, and the rules decide.
  - The other way keeps the team's sentence whole. The two declarations then have the same parameter types, and a second rule decides: the declaration in the type below hides the trait's. Nobody measured this way.
  - Your P-146 reads the self-typed traits as fork K1 does. It does not speak of a trait with a `comprises` clause. The record gave P-146 a reason, from a paper's proofs, that left P-146 on 31 October as not yours.
  - Fork K1 does not reverse a decision of yours. It follows your words of last night. It can be undone. So by your go it does not stop the launch. It is the first point of your review list for this batch.
- One program that compiles today is refused after rung K: `c = 0` for a number `c` of type `RR32`, under the prelude only. Today it compiles and then overflows the stack when it runs. No rule of the team refuses it. The refusal follows from fork K1.
- No rung changes a line of microGPT. No rung's section asks for a comparison of printed output.

**What I changed in the record.** Six things, all words, no design:

1. Your section and section 3 now say what the team's sentence of 2012 says, and that fork K1 narrows it.
2. The quote of P-146 is now P-146's text as it stands.
3. Fork K1 now names the other way.
4. Fork K8 now says that no rule of the team refuses the `RR32` program.
5. Rung K's first test prints a number that changes from run to run. The record gave 5 and 6. My run gave 2. The record now says so.
6. Rung G now writes a test for a numeral type as a variable's type and as a field's type. The record had a test only for a return type.

## 1. Changes of the record that I made

Each is in `CLIMB-BATCH-36.md` as committed with this review.

1. **Section 2, rung K's two bullets on "equally good"; section 3, "Which declaration is more specific"; section 4, K's mission.** The record cited `Specification/basic/expressions/var-ref.tex:53-54`, "The type of `self` is the type of the trait or object being declared", as "the declared type of `self` is the trait", and told the curator "The specification says: compare the types that each declaration was written with." The next sentence of the same paragraph (`var-ref.tex:63-69`, David Chase's commit `5a68404fdf` of 2012-07-19, under the comment "The new self-type idiom") says that for a trait with a `comprises` clause "the type of `self` is instead `T ∩ (U1 ∪ ... ∪ Un)`", and names no place. The checker's reading of the signature follows that sentence. Reason: a sentence that contradicts its source. The manifest needs no change for this.
2. **Section 3, "The signature at the plain trait type"; section 2, "Your review list"; section 4, K's mission; section 1, K's briefing line for P-146.** The record quoted P-146 with "because the proofs of the POPL 2019 paper ... assume that no declared type holds a type parameter inside an intersection" and said that P-146 keeps the plain signature "for a reason that holds for every trait", and to the curator "Your P-146 says so ..., for a reason that holds for these too". P-146 as it stands holds no such clause: its history block of 2026-10-31 08:38Z took it out, since "it came from the coordinator's ask, not from him" and bears on the dispatcher, not on the static test. Reason: a premise stated as the curator's that his entry does not hold. Section 1's briefing reason for P-146 read "the signatures keep the plain trait type, and why"; it now reads "..., in a self-typed trait". **The manifest's generator takes that reason from section 1, so `lists36.py` must carry the new words.**
3. **Section 3, fork K1.** It now says that it revises the team's sentence, and names the way not taken that keeps the sentence whole: the meet in the signature too, and the tie of two declarations at one domain decided for the declaration in the type below (`Specification/basic/traits.tex:584-590`: a trait does not inherit a declaration "whose parameter type (not including the type of the self parameter) is equal to the parameter type of a method declaration that occurs in the trait declaration"). Reason: a fork is given with its other way.
4. **Section 3, fork K8, and the review list's line on row 528.** They now say that the program compiles today and is refused after, by no rule of the team. Reason: check 3 of the brief, a refusal needs its rule shown or its lack said.
5. **Section 4, K, the first test's "Seen failing".** The count before `=/= 12` varies: the planner saw 5 and 6, my run 2. Reason: the worker states this failure and the skeptic checks it, so it must not pin the number.
6. **Section 4, G, "The tests first" and the reserved points.** Row 1124's one test, `tests/XXXNumeralTypeReturnTypeWalk`, covers the return type only, and the rung repairs three forms: the section now asks for a test of the variable's and of the field's form first. It names `tests/NumeralTypeNoValueWalk.test`, which pins 'Type mismatch binding 3' for a variable of a numeral type and which fork G3 may turn, and adds "A pinned message changed" to the reserved points. It gives the third test's failure as the harness reports it for a plain copy: 'Missing expected refusal at load'. Reason: a test before each fix, and the failure as the harness reports it. The manifest needs no change for this.
7. **Section 2, "Cost and time", the disk.** One sentence added with the review's reading, 10.95 GiB free.

## 2. Points for the coordinator to decide before the launch

1. **Fork K1 is consequential by the rule, in my reading; it does not hold the launch by the go's terms.** By `.claude/skills/coordinator/SKILL.md`, "The curator's role and decisions": it takes P-146's sentence on signatures past its words (P-146 defines the self-typed trait and speaks of it only), and it chooses between two ways where the principles do not point one way: the team's later word, the sentence of 2012, gives `self` the meet and names no place; the library as the team wrote it uses the idiom in the prelude's `Equality[\T\] comprises T`, where the 1,416 ties are. The default reverses no decision, follows his words of the evening ("how is it that you are saying that ratios implementation and QQs is the same, like equally good?", "there must be ... a rule ... and it must be stable"), agrees with rows 1112 and 1127 as landed, and can be undone. So it goes to him the second way, landed and then asked: a review-queue item with rung K as its work, and one line at the landing. The options, in the terms of their source:
   - **1, the default.** In a declaration's signature the `self` parameter has the type of the trait, `T`, also where `T` has a `comprises` clause; the bodies and the overloading check's exclusion test keep `T ∩ (U1 ∪ ... ∪ Un)`. `var-ref.tex:63-69` is revised, the team's sentence kept as the original text. Measured by the planner's hack: the distance 0, 5 of 1,770 compiled tests change, rows 1112, 1127 and 770 close, row 528's `c = 0` becomes a static error under the prelude.
   - **2.** The team's sentence whole: the meet in the signature too. The trait's declaration and a listed type's then have one domain, and the declaration in the type below hides the trait's (`traits.tex:584-590`), with the Return Type Rule read one way, the lower's return type below the upper's. No sentence of the team is revised, and row 528's program still compiles. Not probed: the distance, the tests that change and the prelude's `Equality` ties under it are unknown.
2. **Fork G3 against the words of row 1124 and of review-queue item 503.** Both say "P-12 leaves the other forms to the checker once walk runs it". The record calls that a routing. I agree that it is no decision: P-174's own text names row 1124 as "where the tree departs", P-180 fixes departures, and rows 974 and 981 were closed in the same load check, the second on his go of 08:4x UTC on 2026-11-23. Not consequential. The record-landing should bring row 1124's and item 503's words in line.
3. **`lists36.py`** must take section 1's new reason for P-146 (change 2 above).
4. **The disk margin is 0.95 GiB.** `df -P /home/user` gave 11,481,284 blocks available after my tree was removed, against the floor of 10,485,760 for four rungs. Another worker's gate was running in `/home/user/fortress-p103`. Read `df` again at the launch.
5. **Rung C's two new run tests are not known to pass after the fixes.** `Arr` and `Dot` die today at 'Duplicate method name "-?0"' in `Vector`'s class, as the record says; what they meet after rows 1091 and 994 are repaired, nobody ran (the record's "Not run"). Fork C3 covers it: a test that still fails stays an expected failure and names its row. A new wall there needs a row, `NEW-C-<n>`.

## 3. Points that would change a decision of the curator's

None. No fork's default reverses a decision on record, and no rung changes a line of microGPT (P-87, P-9).

## 4. The evidence, check by check

### Check 1, citations (run 1)

Read at their sources on `4b0e3abd6a`, and right: `compiler/index/FunctionalMethod.java:153-166` (`parameters()`, `if (!_selfFromBound) return ps;`); `Functionals.scala:943-956` (`groundFamily`, `tieType`), `:1104-1140` (`traitOfSelf`, `takesSelfAtTrait`, `head`, `sorted.headOption`); `OverloadingChecker.scala:567-575` (`selfTyped`: the exclusion test takes the declaration's own parameters where `parameters()` differs from them); `CoercionOracle.scala:85` (`moreSpecificDeclared`); `OverloadSet.java:962`, `:1421`, `:1784`, `:1788`; `CodeGen.java:1230` (`bridged`); `OverloadedFunction.java:1305` (`if (rOut != p) return false`), `:911` (`belowAtObjectArguments`); `BuildEnvironments.java:1211` (`checkNumeralTypesWritten`); `Constructor.java:847-881` (`genericKey`, `putIfAbsent`); `Numerals.java:514` (`FBigNum.make`); `KindEnv.scala:72`; `Library/FortressLibrary.fss:386-389`, `:635`, `:847`, `:954`, `:1065`, `:1374`; `CompilerBuiltin.fss:578`, `:663`; `overloading.tex:309-311`, `:353-372`; `traits.tex:584-590`; `changes.tex:3745-3753`. Rows 1100, 935, 1112, 1127, 543, 770, 528, 1124, 1125 and 1122 say what the record says. Wrong: the two of section 1 above, changes 1 and 2.

Not checked for want of time: the line numbers of `changes.tex` and `inference.tex` in the sections "Specification" of G, N and C, and section 6's list of skill passages.

### Check 2, reproducers (run 1)

Each ran once. Walk through `harness-one.sh` on plain copies; compiled through `junit.sh` with `ONE_JVM=1`; the one library through `old-fortress.sh /home/user/fortress-wsuite <tree>/tmp/old-one junit` with `FORTRESS_LIBRARY=one` and a private copy of the base build's `caches-one`.

- **K.** `P36GenericTiesDeclaredCompiled`: compiles, the run fails, 'FAIL:  2 =/= 12; each direct call on a Box runs the declaration on Box, the more specific by its declared parameter types'. `P36ComprisesSelfListedTypeCompiled`: 'Function body has type Q, but declared return type is R.' Row 1127's program as a plain run test: 'the return type of (Q & {R})->Q ... should be a subtype of the return type of R->R'. Row 543's program as a plain compile test: 'Right-hand side has type RightResult, but declared type is LeftResult.' at the binding of `left`. All as the record says, but for the count (change 5).
- **G.** Row 1125: 'FAIL: a ZZ32: 2 =/= a ZZ32: 3; a ZZ32 takes the declaration bounded by ZZ32, the more specific'. Row 1122: 'Overloading of ident[\T extends Round\](x:T):(T, FortressLibrary.ZZ32) ... fails the Return Type Rule'. Row 1124, plain copy with its `.test`: 'REACHED: a numeral type is a return type', 'Missing expected refusal at load'.
- **N.** Walk: 'Unification error: Closure/Constructor for Byte param 1 ($b:ZZ32) got arg 200:ZZ of type ZZ'. Compiled: 'ZZ32->Byte is not applicable to an argument of type ZZ.', and the same for `Digits`; its third assertion fails too, for want of an `assert` at `ZZ` in the prelude, as the record says.
- **C.** `OneLibraryStringEquality`: 'REACHED', then 'java.lang.NoClassDefFoundError'. `OneLibraryConditionalReduction`: 'REACHED', then 'Duplicate method name "narrowToRange"'. `OneLibraryVarargsCount`: 'REACHED', then 'Duplicate method name "copy"'. `Arr` and `Dot`: 'Duplicate method name "-?0"' in `Vector`'s class. 'Tests run: 12, Failures: 5': the compiles pass and the five runs fail.

No rung's test passes on the base, and none fails for another reason than its gap.

### Check 3, repairs against the team's sources

- **K.** `overloading.tex:353-372` asks for the comparison on declared parameter types, with no static argument inferred for generic declarations: it grounds the second cause and forks K2 (generic part) and K3 ("guarantee that among all applicable declarations, one is more specific than all the others"). `traits.tex:584-590` grounds the redeclaration below. The first cause rests on fork K1, which the text does not settle (section 2, point 1). Refused after and compiling today: row 528's `c = 0` under the prelude, by no rule of the team (change 4). The probe found no other.
- **G.** `advanced/overloading.tex`, "Declarations with Static Parameters", grounds rows 1125 and 1122. Row 1124's refusal at load rests on P-174, the curator's, and on the checker's refusal; a program that walk loads today is refused after, by his rule.
- **N.** P-174 and its history of 2026-11-23 14:33Z.
- **C.** No rule is at stake: three crashes.
- **Run 2.** F rests on P-165 and its history of 2026-11-23 14:33Z ("Yes", then "Agreed. 1" for the getter). B on `basic-lib/booleans.tex:60-69`, `:131` and F-403's form. T on `basic/expressions/atomic.tex:45-48`. Y on walk's behaviour, with item 617 not consequential.

### Check 4, decisions

Printed with their histories: P-146, P-157, P-60, P-45, P-37, P-38, P-174, P-173, P-165, P-180, P-12, P-103, P-87, P-9; F-225, F-394, F-318; review-queue items 58 ("the text's boundary stands; row 543 holds the change to it (P-180)"), 503, 616 and 617. P-174's history holds "This is all compile time computation. No method invocations." and his "YES!!" to "a static number in the coercion's body converts where it stands ... and the checker refuses it if v can't fit": fork N1 is that. Fork K5 is P-60's text, "A declaration with static parameters, whose instance dispatch must choose at run time, is outside the proof", with Appendix I's boundary and item 58. One premise given as the curator's and not in his entry: the reason for P-146's plain signatures (change 2).

### Check 5, the forks

- X1, X2: not consequential; the brief's order and the disk.
- **K1: consequential in my reading** (section 2, point 1); named by the record, default reverses nothing.
- K2: not; the text's definition and `traits.tex`.
- K3: not; the text's guarantee, and his "it must be a static failure if it's impossible to decide".
- K4: not; an order of the implementation, undone by one edit.
- K5: not; P-60, Appendix I and item 58.
- K6: not; F-377's cast extended.
- K7: not; a report.
- K8: not by itself; it follows K1, in the prelude only, at a program that dies today.
- G1, G2: not; walk brought to the checker's verdict (P-45).
- G3: not (section 2, point 2).
- N1, N2: not; P-174.
- C1, C2, C3: not; crashes, and tests.
- F1, Y1, B1, T1: not; P-165, item 617, F-403's form, `atomic`'s precedent.

A fork that the record does not name: none found.

### Check 6, the merge

Run 1 merges with no `landsOnlyWith`. By file: `CodeGen.java`, K at the emission of a call's arguments, C at `:974-1240`, N at the numeral coercion's method only; `Functionals.scala`, K alone; `changes.tex`, four rungs at entries apart, the nearest G's `:5447-5448` and N's `:5437-5439`; `FortressLibrary.fss`, N alone. No pair changes one behaviour two ways. No rung needs another's result: G is walk only; C's tests do not reach `QQ`. The one meeting is on the merged tree: K's tie-as-error and N's new tests first run together at the gate. Fork X1's reasons hold: the floor of four rungs is 10 GiB against 10.95 free, and `FortressLibrary.fss:386-387` (F) and `:388-389` (N) are adjacent lines.

### Check 7, the measures and the estimate

The count and the distance are 0 and 0 by the planner's hack run for K1; N's effect on them is not measured, and N runs both stages. microGPT: no line changes; N changes the body of the library coercions that walk runs for its numerals. The estimates use the reviews' figures rightly: E 0.62, L 0.91, M 1.27 and the fixed roles 1.14 of run 2 of 35 (`batch-35b-review.md`, section 7); run 1 of 35 wrote 5.69M against 4.5M. Both runs of 35 came 26 % and 31 % over their estimates without the reserve. So run 1 here, with the two largest rungs yet, more likely writes 6.4M to 7.2M than 5.6M; that is inside the record's range. Run 2's 3.8M fits.

### Check 8, the section for the curator

It gives each rung a program, its message today and the result after, the forks with their defaults, what is left out and why. It was wrong on the ground of rung K (changes 1 and 2), now corrected. Left as it is: "The forks that wait for you: None new" stands beside the review list's new line on K1; the coordinator words the ask.

## Run 2, on the landed tree, 2026-11-29

The check of run 2, climb batch 36b (rungs F, Y, B and T), before its launch, on `main` at `42d2ea546c`. Its code is run 1's landing, `61b50cd34a`, with three test files added by `a58edf89ba` (`git diff --stat 61b50cd34a 42d2ea546c -- . ':!explorations' ':!docs' ':!.claude'`). I read sections F, Y, B and T of the record's parts 1, 2 and 4, "The rule the rungs keep, and how they meet", the forks X1, X2, F1, Y1, B1 and T1, and section 6's steps for run 2. I built nothing and launched nothing. Walk and the prelude's compiled path ran from the main tree's build through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress <private caches>`, with the programs and the caches in the scratchpad, at one thread.

### What I checked, rung by rung

**F, the getter `asRR64` in place of `asFloat`.**

- The task stands. The one library still declares `asFloat(self): RR64` nine times for the eight types: `Library/FortressLibrary.fsi:321`, `:415`, `:522`, `:589`, `:661`, `:727`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:66`, `:132`, and `Ratio`'s body at `Library/FortressLibrary.fss:727`. Run 1 left its uses where the record gives them: `RR64`'s two coercions at `.fss:386-387`, rung N's numeral coercions beside them at `:388-389`. `git grep -c asFloat` gives 39 lines in eight library files, 33 files of `tests/` with 146 lines, 18 demos with 23 lines, and `one_library_tests/OneLibraryDot.fss:9`. No file of microGPT or of its helpers holds the name.
- Its first test fails today. `n: ZZ64 = 3` and `y: RR64 = n.asRR64` under walk: 'Cannot find definition for method asRR64 given receiver 3: ZZ64'. The one-library compile test fails by reading: no file of the one library declares `asRR64`.
- Fork F1 holds, and is P-165's text: "each declare the getter `asRR64`, so the written conversion into `RR64` is `x.asRR64` at every concrete type", and the vector norm "each by its own `asRR64`".
- A numeral as the receiver. 54 of the 146 test lines, in 12 files, and `Library/Random.fss:203` pass a numeral or a folded constant, as `asFloat(2.5)`, `asFloat(3)` and `asFloat(1/2)`. P-174 gives a numeral type no getter, so I ran the form. Under walk a numeral in the receiver's place takes its default type first: `println((3).asZZ64)` prints `3`, and the errors for `(2.5).floor` and `(1/2).numerator`, which name no dotted method, give the receivers as `2.5:RR64` and `Ratio`. Compiled against the prelude, `a: ZZ = (3).asZZ`, `b: ZZ = (9007199254740992).asZZ` and `c: RR64 = (3).asRR64()` compile and print `3`, `9007199254740992` and `3.0`. So `(2.5).asRR64` reaches the same declaration that `asFloat(2.5)` reaches today, and fork F1's "every use becomes `x.asRR64`" can be built at these lines too.
- The prelude's form. The prelude declares `asRR64()` as a method, on `ZZ32` and `NN32` only (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`, `:327`). Compiled against the prelude on this tree, `c: RR64 = i.asRR64` for a `ZZ32` is refused, 'ZZ32 has no getter called asRR64', and `n.asRR64()` for a `ZZ64`, 'No such method ZZ64.asRR64.' So after rung F the two paths spell the conversion differently until the switch-over. The rung's section keeps out of the prelude, and P-38 says why: "The compiler prelude's own text is not repaired: its defects go with it at the switch-over." No question follows. The skill's `compiler.md:144` tells a worker today to write `i.asRR64` against the prelude, which this run shows wrong.
- The specification. Every line that the section cites holds: `Specification/basic-lib/numbers.tex:61`, `:63`, `:71`, `:73`, and `Specification/appendices/changes.tex:578`, `:2882-2951`, `:4929`, `:5328`, `:5336`, `:5396`, `:5741`. `git grep asFloat -- Specification` finds no other line, and no line of the specification names `asRR64` yet. The sentence on the integer types' five getters (`Specification/basic-lib/basic-integers.tex:39-41`) stays true: it does not say that they are the only getters.

**Y, three run-time differences against the one library.**

- The task stands. Run 1's rung C changed the code generator and none of rung Y's files. The placeholder is at `compiler/runtimeValues/FValue.java:22` and in the second set at `ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FValue.java:28`; the second instance is made at `compiler/runtimeValues/Utility.java:50` and `:69`.
- Its three tests fail today as the section says. I did not run them again: run 1's gate ran the onelibrary track on this code, and its output, which is not committed, holds 'NoSuchMethodError: 'fortress.FortressLibrary$String com.sun.fortress.compiler.runtimeValues.FZZ32.asString()'' for row 1101, 'FAIL: the caught IntegerOverflow is the object IntegerOverflow' with 'FortressException: class fortress.FortressLibrary$FailCalled with string Bogus value from FValue.asString()' for rows 1103 and 1102, and `OneLibraryUncaughtRaise` passing with the placeholder pinned.
- Row 1140, the crash of a failing `assert` with a message, does not reach rung Y's own tests. The crash is in the form `assert(x, y, message...)`, whose message is built by `BIG ||` (`Library/FortressLibrary.fss:308-320`, the `BIG ||` at `:318`). `OneLibraryHelperRaiseSingleton` calls `assert(flag, message)` (`:303-306`), which builds nothing.
- `Utility.java` has one copy, which both libraries run. So the repair of row 1103 reaches the prelude too, as row 1103 says the defect does. No test pins the second instance (`git grep 'SEQV IntegerOverflow' -- ProjectFortress` finds rung Y's program only).
- Fork Y1 holds. Review-queue item 617 still reads "Not consequential".

**B, `⊕`, `⊼`, `⊽` and `majority` on booleans.**

- The task stands, and every citation holds: `Specification/basic-lib/booleans.tex:60-69`, `:131`; `CompilerBuiltin.fsi:464`, `:469-470`; `Library/FortressLibrary.fsi:2792-2794`, `.fss:4922-4924`.
- Its test fails today. `tests/XXXBooleanOplusNandNorMajorityWalk.fss` under walk: 'Operator OPLUS is not defined.', and the same for `NAND` and `NOR`.
- A program's own `OPLUS`. Six demos and three tests declare their own `OPLUS` and run under walk against the one library: `demos/Words.fss`, `wordcount2.fss`, `BirdCount1m.fss` to `BirdCount1p.fss`, `tests/FileConversion.fss`, `fmTest2.fss` and `fmTest3.fss`. After rung B each joins one overload set with the library's `OPLUS` on booleans. I ran the shapes in one component: a top-level `opr OPLUS(a: Boolean, b: Boolean)`, `NAND`, `NOR` and `majority` beside `opr OPLUS(x: ZZ32, y: ZZ32)`, a trait with `comprises` whose functional `OPLUS` two objects define, and an object's own `OPLUS`. Walk loads it and prints `true`, `7`, `3`, `3`, `true`, `false`, `true`, each the right answer. This is one component, not the library; the gather's demos and the gate's `testSystem` run the real programs. No program in the tree declares `majority`, `NAND` or `NOR` of its own.
- Fork B1 holds. P-37 keeps the prelude as it is. The form, top-level operators, is fork E1's, which F-403 still gives as "a default of the batch's plan, which the curator has not decided".
- The specification: no sentence on walk or the compiled path names these operators (`grep -n 'OPLUS\|NAND\|NOR\|majority' Specification/appendices/changes.tex` finds none, and `booleans.tex` holds no revision box). The `NOR` entry's wrong text at `booleans.tex:293-294` stays, as the section says.

**T, walk's `tryatomic`.**

- The task stands. `forTryAtomicExpr` is at `interpreter/evaluator/Evaluator.java:205-233`, with `throw new RuntimeException(e)` at `:229-231`. Run 1 did not touch the file.
- Both tests fail today, at one thread. `XXXExitOutOfTryAtomicWalk`: 'java.lang.RuntimeException: java.lang.RuntimeException: ... exit from nonexistent label block done'. `XXXThrowOutOfTryAtomicWalk`: 'java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom'.
- Fork T1 holds, and is the text's: a `tryatomic` "acts exactly like `atomic`" (`Specification/basic/expressions/atomic.tex:45-48`).
- The specification holds no sentence on walk's `tryatomic` outside the Working Draft's own text, so the rung makes none false.

**The merge.** No two rungs edit one declaration. F and B meet in `FortressLibrary.fss` 56 lines apart at the nearest (`:4866` and `:4922-4924`) and in `.fsi` at `:727` and `:2792-2794`. Only F edits the specification. The tests that F rewrites are none of the tests that B, T and Y promote.

**The specification, by row.** `grep -rn '~1121\|~1101\|~1102\|~1103\|~1110\|~1111' Specification --include=*.tex` prints nothing: no sentence cites a row that run 2 closes.

**The manifest.** After my changes: `lists36.py --run 2`, "bad lists 0"; `gen36.py --run 2` and `check36.js --run 2` with `OUT36` in the scratchpad, "the tracked script's block equals the generated one" and "problems: 0". So the spliced block stands and needs no new splice.

### Changes of the record that I made

Each is in `CLIMB-BATCH-36.md` as committed with this section. None is in section 1, in a rung's section of part 4 or in the intro, which the block is made from. No rung's scope and no fork's default changed.

1. **The header, a new comment line.** It names this check and its changes. Reason: the record's history says who changed it and when.
2. **Section 2, "The go".** One sentence with the curator's go of 17:0x UTC on 2026-11-29, in his words from `coordinator/BOOT.md`. Reason: the record named only the go of 2026-11-24, and run 2 launches on the later one.
3. **Section 2, rung F's bullet, and "Cost and time".** "about 30 lines of the library" is now "39 lines in eight files of the library", and "about 50 files" is "about 60 files". Reason: the counts on the tree, 39 lines and 62 files.
4. **Section 2, rung F, one bullet added.** The prelude keeps a method `i.asRR64()` on `ZZ32` and `NN32` only. Reason: the section told the curator "After: `3.0`" without saying that the prelude's spelling differs until the switch-over.
5. **Section 3, "That these defects are fixed now".** It now quotes P-180's sentence of 14:00Z on 2026-11-24 and says that run 2's sections name their own rows only, with a pointer to the question below. Reason: the record quoted P-180 as it stood before that sentence.
6. **Section 4, "The rule the rungs keep", run 2, one line added under the rule's line.** The nearest lines of F and B, that only F edits the specification, and that the rewritten tests are none of the promoted ones. Reason: "far apart" made exact for the gather. The rule's own line is word for word as before, since `check36.js` reads it.
7. **Section 6, "Before the launch", run 2's line.** "a base build at run 1's landing" is now a base build at run 2's base, `main`'s head at the launch, with the command that shows that `/home/user/fortress-base36b` at `42d2ea546c` still serves; the two steps that are done are marked done; the disk as read at this check, 11.04 GiB. Reason: the base is not run 1's landing, since `main` gained three test files after it.
8. **Section 6, "For the record-landing workflow", after run 2.** Twelve entries added to the three, in six lines: F-353 and F-336 (rows 1101 and 1103, Y), F-401 (rows 1110 and 1111, T), F-323, F-311, F-151, F-168 and F-109 (the name `asFloat`, F), and F-299, F-308, F-310 and F-313 as one line (the `asFloat` bindings, F). Reason: each names a row that run 2 closes, or the name that rung F removes, and the list lacked it.
9. **Section 6, the skill writer's list, the item on `compiler.md:144`.** It now gives the prelude's form with the two messages measured above, for that passage and for `revival-changes.md:112`. Reason: the passage rewritten as the list had it would tell a worker to write `i.asRR64` on both paths, which the prelude refuses.

### The question

**Does run 2 take P-180's sentence of 24 November?**

- The source. P-180 gained this sentence at 14:00Z on 2026-11-24, after the record was written and after run 1 landed: "Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays." Its history gives his words of 13:08 UTC that day: "the current batch that we are in the middle of is by the skill, and then by file in hand should be the standing rule." Review-queue item 622, decided, ends: "Still to do: the planner's manual gives each rung its rows." `coordinator/BOOT.md` says that the decision "is in no manual" yet. The briefs of run 2 do not carry it: P-180 is in no rung's briefing, and each section's "Rows." names its own rows only.
- The rows, by `ledger.py find --open --all --cites FILE`. T: 16 open rows cite `Evaluator.java`; one is in the method that T edits, row 952, `tryatomic` inside `atomic` runs as plain code (`Evaluator.java:205-214`). Y: row 350 at `Utility.java:45`, `IntegerOverflow` carries no value, and row 321 at `FValue.java`, the prelude's `toString`. F and B: 74 open rows cite `Library/FortressLibrary.fss` and 50 `.fsi`, 109 rows in all; none is about a declaration that F or B edits. Rows 579 and 1000 cite two of F's line numbers, `.fss:727` and `.fsi:321`, for `round` and the floor and ceiling brackets, which have moved from those lines. Plan 37's triage has sorted these rows for the batch of small fixes: 952 and 350 "medium", 321 "goes" with the prelude (`compile-ladder/plan-37/triage/slice-5.md:115`, `:78`; `slice-4.md:68`).
- The ways.
  1. **The default: run 2 goes as it is scoped.** Each rung fixes its own rows. The other open rows of its files stay with the batch of small fixes, climb batch 37, which his go of 29 November names as the next step and which groups the rows by file. The post-batch review of run 2 names, for each rung, the open rows in the members that it edited and why each stayed. This keeps every brief and the spliced block.
  2. Each section's "Rows." gains one sentence: the open rows in the members that the rung edits, each to fix or to report with its reason: row 952 for T, rows 350 and 321 for Y, none for F and B. Four sections change, so the block is generated and spliced again, and the base moves to that commit. It can add the repair of row 952 or row 350, both "medium", to a rung.
  3. Each rung takes every open row of its files that needs no decision. For F and B that is a share of 109 rows. This is another batch.
- Way 1 keeps what the record does today. It reverses no decision: no defect is left without a home, and his words of 13:08 UTC put "the current batch" before the standing rule. But it reads P-180's sentence for a run written before it, so by the rule of the `coordinator` skill's "The curator's role and decisions" I judge it consequential. By "The go" it takes its default and does not hold the launch, and it goes to him after.

No other question. No fork's default reverses or bends a decision on record.

### Points for the coordinator before the launch

1. **The base is `main`'s head after this commit,** so that each worktree holds the record as corrected. The rungs' sections in the block are unchanged either way.
2. **The main tree is not clean.** `git status --porcelain` shows `?? explorations/compile-ladder/plan-37/manifest/`, another worker's folder. The gather needs the status empty.
3. **The disk margin is 1.04 GiB** (`df -P /home/user`, 11,581,332 blocks available against 10,485,760). `/home/user/fortress-wsuite`, the old base build, is still there.

### What I did not check

- The two one-library compile tests that F and B write, and the three one-library tests of Y, were not run by me. The first fail by reading; the second by run 1's gate on this code.
- Whether a getter on a type parameter bounded by a number type, as `u.asRR64` for `U extends ZZ32`, runs compiled against the one library after rung F. Row 1101 is that case for `asString`. Rung F's tests call the getter at the eight types themselves.
- The real demos and tests with their own `OPLUS` against a library that declares it. My program holds the same shapes in one component.
- The estimate of run 2, 3.8 million tokens. Run 1 wrote 5.35 million, 4 % under its estimate (`reviews/batch-36-review.md`, its title).

### For the curator

**What run 2 does.** It has four tasks, on the tree that run 1 landed.

- **F.** A number becomes a float by `x.asRR64`. That is a getter: a method that is called without parentheses. Today the library spells it `asFloat(x)`. The task renames it on the eight number types, and rewrites every use: 39 lines of the library, 33 tests, 18 demos and the specification's sentences. This is your decision P-165.
- **Y.** Three small faults of compiled programs that use the interpreter's library. One example: a program catches an overflow and asks whether the caught object is the object `IntegerOverflow`. Under the interpreter the answer is yes. Compiled, it is no. After the task it is yes.
- **B.** Three more operators on booleans: exclusive or, nand and nor. And the function `majority` of three booleans. The specification has them. The interpreter's library does not, so `true ⊕ false` is an error today.
- **T.** One fault of the interpreter. A `tryatomic` block is a block that runs as one step or fails. Today an exit or an exception cannot leave it: the program dies. After the task both leave it, as they leave an `atomic` block.

**What I found.**

- Every task still stands. Run 1 changed none of the code that run 2 repairs.
- Every program that should fail today does fail, with the message that the record gives. I ran the interpreter's programs myself. The compiled ones ran in run 1's gate, on this same code.
- No task changes a line of microGPT.
- No decision of yours is reversed.
- I changed nine things in the record. All are words and lists: counts, the go that you gave on 29 November, the commit that the run starts from, and entries that the record's lists had missed. I changed no task and no default.
- One thing to know about `x.asRR64`. Before the switch-over, the compiler's own small library still has its old form: `i.asRR64()`, with parentheses, and only on two of the eight types. The task does not touch that library, because it is deleted at the switch-over. That follows your decision P-38.

**One question, which does not stop the launch.**

On 24 November you added a rule to P-180: each task also fixes the other open defects in the files that it edits, or says why one stays. The record of run 2 was written earlier that day. So its four tasks fix their own defects only.

- The numbers. Task T edits one method, and one other open defect is in that method. Task Y's files hold two. The library's two big files, which F and B edit, hold 109 open defects in all.
- The default: run 2 goes as it is written. The other defects stay for the batch of small fixes, which you named as the next step and which sorts all open defects by file. The review after the run says which defects stayed and why.
- The other way: each task also gets the open defects of its own method, to fix or to explain. That changes four briefs before the launch. It can add one middle-sized repair to task T and one to task Y.
- Your words of 24 November put "the current batch" before the new rule. So I read the default as yours. I ask because the rule as written has no exception.

Nothing stops the launch.
