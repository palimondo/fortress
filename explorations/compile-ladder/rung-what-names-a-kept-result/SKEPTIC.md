# Rung C, attacked

Climb batch 45, run 1. The worker's head is `81f0c13d3f`. Repairs: `8e8f9cb446` and `f6d8db61dc`. The verdict: **approved**, with these two.

## Findings

**1. Walk's names kept the whole path in a folder whose name holds a comma or a brace** (`compiler/WellKnownNames.java:172`, `place`, at the worker's head). It went through `Naming.withoutFolders`, whose pattern (`Naming.java:293`) stops at the signs that part the names in a name made of several. My program `SkNames.fss`, with a tuple of names, four `_` and three object expressions, walked in the folders `plain`, `one, two`, `a|b` and `c{d}`: the first and third gave `*underscore_SkNames.fss:12:3`, the second and fourth `*underscore_|home|user|...|one, twoSkNames.fss:12:3`, and so for all eight names. The section settles it: "the name has the file's name and no folder". Mended in `f6d8db61dc`: the name takes what follows the last slash, which is also less code.

**2. The same fault on the compiled path** (`nodes_util/NodeFactory.java:442`, `uaName`; there before the rung). A generic function's table field is named by its place: `\=SkFolder\,fss\!5\!1-64?table` in the class file from `plain`, and `\=|home|user|...|one,twoSkFolder\,fss\!5\!1-64?table` from `one,two` (base's code, `old-fortress.sh`, `javap -v`). The two jars have one name in the store, `SkFolder-50e3c0f75e82c73d1766.jar`, and other bytes. So an entry held something that its name does not say, which is the rung's own rule, and F-354 says "wherever the source sits". Mended in `f6d8db61dc`: `uaName` writes a bar for such a sign, as it does for the slash. No other rung of the run edits `NodeFactory.java`.

**3. A Java source that uses what an edited Scala source no longer declares was not compiled again** (`useful/BuildSweep.java:49-53` at the worker's head). The sweep took out the edited source's classes, and the users of a deleted source's classes alone. In a copy of the tree, `ProbeS.scala` lost the function `two` and the object `ProbeDropped`, which `ProbeUserA.java` and `ProbeUserB.java` call: `4 classes removed`, `BUILD SUCCESSFUL`, and `java ... ProbeUserA` gives `NoSuchMethodError: 'int ...ProbeS.two()'`. For the dropped object the sweep made it worse: before the rung its class stayed, now the user names a class that is gone. A build from nothing refuses both, so P-211 settles it. Mended in `8e8f9cb446`: the users of both kinds go. The same probe then stops at `ProbeUserA.java:4: error: cannot find symbol`.

The sweep also moves behind ant's `depend`. Before it, the wider rule would have been dear: `depend` removes, at any depth, what rests on a source without a class. An added comment in `STypesUtil.scala` had 1,687 Java sources compiled again (javac 116 s at a load of 23), and with the sweep after `depend` 7 (20 s).

## Tests of the repairs, first on the code before them

    Expected failure: BuildSweepJUTest.testAnEditedSourceAndWhatUsesItsClassesAreCompiledAgain, a/User is left; SiblingFolderJUTest.testTheNamesThatWalkGivesHoldNoFolder, a *tuple_ name of the tree beside holds the folder
    1) testAnEditedSource...: the classes left, with [a/Dropped, a/Edited] removed expected:<[a/Other]> but was:<[a/Other, a/User]>        Tests run: 6,  Failures: 1
    1) testTheNamesThatWalkGives...: line 45 ... but was:<...|home|user|fortress-what-names-a-kept-result-SiblingFolderJUTest-119572041905030,{2}...>        Tests run: 2,  Failures: 1
    Expected failure: SiblingFolderJUTest.testAFolderBesideTheTreeWithItsNameAtTheStart, the bytes of SiblingFolder.class differ, since a field's name holds the folder
    1) testAFolderBesideTheTree...: the bytes of SiblingFolder.class        Tests run: 2,  Failures: 1

After the repairs, on the last build: `SiblingFolderJUTest` `OK (2 tests)`, `BuildSweepJUTest` `OK (6 tests)`, `TreeReadBackJUTest` `OK (1 test)`, and 18 walk programs of `tests/` with the three constructs, by `harness-one.sh`, `OK (18 tests)`. The worker's test of the edited source asserted that its Java user stays; it now asserts that the user goes and a user of the user stays.

## The questions

- **Is it right?** Step 1: the 41 names that `getBoolean` is called with are the 41 of the two lists (a script over the Java and the Scala sources), and no other branch of the run reads a new one. A switch gives a name of its own by a property, by an environment variable (`FORTRESS_ANALYZER_ANSWERS_CACHE=false`) and by a `.fortress/configuration` beside the program: 1, 2, 3 and 4 trees after four typechecks, each with its line `settings`. The options of `-debug` print and change no class (`CodeGenMethodVisitor.java:116`, read). Step 3: an incremental build of the branch in the worktree and `ant clean` with `ant compileAll` in a copy give the same set of class files, byte for byte, in `build` and `build-one`; so the target works from nothing too. A second `ant compileAll` takes 6 s and sweeps nothing. Step 4: `run.sh` on five programs of the list, two of which import `System` and are linked, with a limit of 2 s: five `JVM-ENDED`, `FAIL 5`, and the step goes on in the one folder and ends. On the same work folder without the limit: `PASS 5`, one JVM, both links made at one time by the two runners. The links and entries are written beside their place and moved there (`ComponentCode.java`, `bind`), so a run beside a link finds the old or the new one. Two programs that import other functions of one Java class run from one folder, each after the other's compile.
- **Did the test come first?** Yes for steps 1 and 2: the lines `Expected failure:` and the failing runs stand in the worker's transcript at 18:29 and 18:34. Step 3 shows the build before and after; `BuildSweepJUTest` tests a class that the base does not have. Step 4's goal is that nothing changes.
- **Does each test say what the specification says?** `XXXArrowDomainInferenceCompiled`: `types-vals-vars.tex:457`, arrow types are "contravariant in their parameter type", so a `Shape -> ZZ32` fits `T -> ZZ32` at `T = Circle`. The checker accepts the program, walk prints `PASS`, the compiled run `FAIL:  2 =/= 1`, and the harness reports `OK (2 tests)` for the two files.
- **The smallest change, and its cost?** The sweep takes 0.8 s of processor time where nothing goes and 1.9 s where 2,880 of 4,255 classes go. The names of the entries read 30 switches once for each unit.
- **A loud failure become quiet?** None. An unlisted switch became loud.
- **Is the record true?** Corrected in `REPORT.md` and `record.md`: the rule and place of the sweep, its cost, F-623's and F-354's words, walk's names. `suite-compiled/README.md` now says that two programs of one name, from two folders, cannot stand on one library's list, since a name means the code that was compiled last; the gate's list takes `tests/` alone, so it has none.
- **Checker count and distance:** none was asked for, and no rule of the checker changed.

## Left as it is

- `fortress.bytecode.verify` stays out of the names, so a compile that finds its entry verifies nothing and says nothing. It prints and never fails, and the record keeps the switches that change no result out. F-589's new words say it of the switches that print.
- A switch that `CompileProperties` reads stands in a name twice where it is set, by its field and by its property. One compile more, no wrong answer.
- A Java class that reaches an edited Scala class only through a Java class below it is not compiled again. Only `WalkerJUTest`'s two anonymous classes stand below a Scala class. `record.md` gives it as F-623's limit.

## Points to report

- `fortress.disable.contravariance` was in no name and changes a result, as the report says.
- Beyond the section: `NodeFactory.uaName` (finding 2) and the users of an edited source's classes (finding 3).
- No program of step 7 changes its verdict: the worker's run of the whole list stands, since no repair touches the step's code or, for a folder without these signs, a class file.
