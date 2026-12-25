<!-- The skeptic's work on rung F of climb batch 46: two builds back and forth, an api edited and taken back, a seeded worktree, a link beside library-build.sh, runs beside compiles; five repairs, each with its test or run, the largest that a run judged what a part's name meant and not the code that its JVM had. -->

# Rung F of climb batch 46: the skeptic

Verdict: **approved**, with the repairs of section 3. The patch went on as the report says: `git diff 5cde83ba8e -- ProjectFortress Library default_repository/configuration` at the worker's head shows the worker's two declared files and nothing else.

The programs are mine. `SkHelper` imports a Java class and a part with a trait, two objects, a numeral coercion and a function. `SkPlain` has a generic object and a reduction over the same part. `SkOne`, on the one library, has an array, a parallel loop and a value object in its part. To see which build's classes a run loads, the second build's code generator wrote a mark into each class's `SourceFile`, and a Java agent read each class as the JVM got it.

## 1. What the section left to the skeptic

**Two builds back and forth, nothing emptied,** in a worktree that `seed-worktree.sh` made from this one. One method of `CodeGenClassWriter` changed, then taken back; the stamp came back too, `9da2a680ff`, `01059c5aa5`, `9da2a680ff`. On each of the two later builds, for each of the three programs:

| Step | What the run says |
|---|---|
| the program as it was linked over the other build | refused: "SkHelper, AnyType, CompilerAlgebra and 3 more were compiled by another build of Fortress than this one." |
| after a compile of its part alone | refused, the same |
| `SkHelper` compiled alone | refused: "AnyType, CompilerAlgebra, CompilerBuiltin, CompilerLibrary were compiled by another build ..." |
| after `fortress link` | runs: 42, 9, 3; 45, 6; 285, 13, 7/2, 2 |

No class of the other build was loaded in any run: 73, 98 and 529 classes of components with the mark and none without on the second build, as many without and none with it on the third, and the wrappers alike.

**The same with an api.** `CompilerAlgebra.fsi` got a comment and lost it again, and so did the programs' own apis, with a function changed. A linked program ran on with its parts. A compiled one was refused once a part was compiled against the other text ("SkPart was compiled for another CompilerAlgebra.fsi than CompilerAlgebra."), and ran after a link, or after the api's old text and a compile of the part.

**What a rung does to a tree.** Seeded, the compiler changed, `ant compileAll`:

- Without `library-build.sh`: `tests/ArrayScalarExtension.fss` of the gate's step 7 compiles, and its run is refused ("AnyType, FlatString, FortressBuiltin and 10 more were compiled by another build"). By `junit.sh`, `NumeralPlaceFilledBeforeRun`, which links, passes. `OneLibraryAsRR64Getter`, which compiles alone, fails with that same message.
- With it: all three pass.

**`library-build.sh` beside a link.** Three programs were linked while it ran, and it took 27 and 17 names away. All three ran, before it ended and after. Then its function `others` ran in a loop beside two links, 2,279 rounds. Both programs ran, and the one whose link my own limit had cut off was refused by name. `library-build.sh` then made in 57 s what was missing.

**`SlowPlace`** at four threads, limit 60 s: started, 514229, five of five on each library, and three of three after my repairs. On the base build it prints "started" and never ends (30 s). `FillFirst`: 1 on both libraries.

## 2. The questions of the role

- **Is it right?** With the repairs, yes. Also tried:
  - *Two components that import each other,* each with numerals whose coercions call the other's functions, and with coercions that fork: every place is filled before "started", at one thread and at four, and the values are walk's. A place that is read before its turn is filled at the read (`CodeGen.readPlace`). The program's own component comes first and the imported ones after it. No text of the specification gives an order among them (`initialization.tex:22-24`).
  - *The published headers against the class files.* For each class of the 5 prelude and 14 one-library components, and of seven components of mine: 357 classes of types, none differs from what its component publishes. Among mine are a type at a generic trait's instance, at a function type, a pair, `()`, another generic's instance, an operator and a size, a value object, a type whose name ends in a prime, and types whose parents stand in a third component.
  - *A class file whatever jars are there:* a program with joins in a branch, a loop, a `label`, a `typecase` and a generic function, over types of two components, compiled with no jar of them, with one and with both: 14 files, the same byte for byte. It prints what walk and the old code print.
- **Did the test come first?** Yes. The worker's transcript has "Expected failure: the program prints started, filled, three" in the command that first ran the test, the failing run on the base build, and the passing one after the last edit.
- **Does each test say what the specification says?** Yes: before `run`, in any order among components.
- **Is it complete?** No: findings 1 to 5.
- **Is it the smallest change?** The group `fields NAME` is published and nothing asks for it. It is the probe's, and the record says so. I left it.
- **Has a loud failure become a quiet value?** One could have: finding 3.
- **Is the record true?** Each text that `record.md` replaces stands once in FACTS.md, and the report's citations of the specification hold. Two sentences changed with my repairs, and the report's list of steps that counted on empty caches has a fourth.
- **The count and the distance:** the patch changes no rule of the checker, and the merge took both. My repairs touch no code of the compiler.

## 3. Findings and repairs

1. **A run judged another code than it ran.** `ProgramParts` followed the names in `bytecode_cache/` when it judged. The JVM had followed them before, as it started, and it reads the classes from the files that it found then (`strace`: it opens `analyzed_cache/FitMoves-<hash>.jar` once, some 200 ms before `.asked` is read). A compile of a part that ended in between let a program start with a part that does not fit. 60 runs beside a loop of real compiles of the part, with two interfaces in turn:

       worker's code:   38 refused, 18 ran, 4 "started 45 java.lang.NoSuchMethodError ... SkPart.answer"
       repaired:        39 refused, 21 ran

   With the name changed every 30 ms: 18 of 60 died, now none. The run now judges the jar in which the class loader finds the component's class. Commit `3cfa0a6108`. `ProgramPartsJUTest.testAPartThatIsCompiledWhileTheProgramStarts` changes the name from an agent, after the JVM has followed it. On the worker's code: "FitWaits whose part fits only since it started starts: started java.lang.NoSuchMethodError".
2. **A program that was compiled before its part was written was refused, and fits.** Against the api alone, the code asks for the part's classes and coercion, gets nothing, and rests on nothing. The part is written and compiled, and the run said "LateShape was compiled for another Square than LatePart has." So it was where the part did not pass its check while the program was compiled, though its last good code was there. The base build runs both programs (9 and 3). What settles it: "components never refer to other components directly; all external references are to apis" (`Specification/basic/components/overview.tex:27-28`), and `GraphRepository.ownFacts`, which says of a part that fails that it "is no matter of the reader's, which knows the component by its api alone". Such a fact is not judged now. It stays in the name of the code, so that a compile still gives what one from nothing gives. Commit `6008bbd643`, `testAPartThatCameLater`, red on the worker's code.
3. **A part that publishes nothing now was not judged.** `Part.published` took an empty list of facts for a missing one. So where a part whose only declaration is a function came to have a body outside the facts' language, no fact of it was compared. The run of a program made for the old body started. No wrong value can come of it today: a fold gives a constant only at the library's number types, and the library's components always publish something. The guard was open all the same. Commit `8db36b63b9`, `testAPartThatPublishesNothingNow`, red on the worker's code.
4. **A fourth step counted on empty caches: `seed-worktree.sh`.** It took a base for built where its library jars were there. After `ant compileAll` with a changed compiler they were missing before, and now they are another build's. Seeded from a tree in that state, the script gave a worktree without a word. Now: "is not built: CompilerSystem.jar is another build's; run library-build.sh there", exit 2. From this rung's tree, which is whole, it seeds. Commit `a0b4570f6c`.
5. **Two comments of `build.xml`** said that `compileAll` "keeps the caches unless the implementation changes". Commit `343d61595d`.

The report and the lines for the record follow: `f002189032`.

After the last edit of code, one build and `library-build.sh`: `ProgramPartsJUTest` OK (9 tests) on the prelude and on the one library, `RunTimeAloneJUTest` OK (3 tests), and `NumeralPlaceFilledBeforeRun`, `NumeralCoercionSpawnImported` and `NumeralCoercionSpawnCompiled` OK (6 tests) by `junit.sh`.

None is contested. The sources settle each, and the worker argued for none of what I changed.

## 4. Looked at and left

- **After a build of Fortress that failed** there is no stamp, and a run says nothing of builds: a program of the last good build ran over it. Before, the caches were empty by then. To refuse would also refuse whatever is compiled in that state, since each JVM then has a name of its own. The entry for FACTS says it now.
- **A run whose program is linked at the same time:** 40 of 40 ran.
- **The order among components.** When a numeral's conversion runs is with the curator already (climb batch 45's review, item 13).

## 5. Points to report

1. A program that is refused at its start and that ran before: as the report has it, less those of finding 2.
2. A step that counted on empty caches: four, all mended.
3. The two folders after three builds with both libraries and the unit tests: 144 and 286 MB.
