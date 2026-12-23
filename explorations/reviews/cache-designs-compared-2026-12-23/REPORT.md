<!-- What our repair of the disk caches does that the team's store of components does not yet, and the faults that both have, for the launch of climb batch 44: both designs, built as patches on one `main`, run on the same small cases, with the outputs side by side. The curator chose the store while this was written, so it gives no verdict. It compares the store's first six patches; 0007 and 0008, written since, take over items 1 and 2 of the list, and I did not run them. The store lands with climb batch 44, rung C (`coordinator/CLIMB-BATCH-44.md`); our repair is dropped. Written 2026-12-23 by a worker who wrote neither design. Our repair: `perf-probes/disk-cache-record/`. The store: `reviews/component-store-design-2026-12-23/`. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The team's store beside our repair: what is still missing

**The folder.** Fortress keeps what a compile made, so that the next command need not make it again. For each source file it keeps an **entry**: the checked program, called a **tree**, and for compiled code a **jar**, its class files. `compile` makes the entry of one file, `link` those of a program and of every library under it. `run` runs the jars.

**The problem, in one case.** `Step` prints "before". I compile it, change it to print "after", and type `typecheck`, `compile`, `run`. It prints "before". `typecheck` had left a new tree, `compile` saw by its date that it was newer than the source and stopped, and the old jar ran. Eleven faults of this kind were known.

**Our repair** puts a small text file beside each entry, its **fingerprint**. It lists what the entry was made from, each source by a hash of its content. The next command compares, and makes the entry again if a line is wrong.

**The team's store** makes the hash of such a list the entry's name, as Git names a commit. Nothing is compared and nothing written over. A second folder says which entry the name `Step` means now, as a Git branch points to a commit.

**What my runs show**

- Both end all eleven faults. In the case above both print "after".
- The store does more. A text or a branch that comes back is not compiled again. Two worktrees of the same content share one library. A library compile that is killed leaves the old code in place, where ours leaves none. An edit made while a compile runs is not lost, where ours can lose it.

**What our repair does and the store did not**

1. It notices when something writes over a jar. The store that I ran went on with the wrong code.
2. A second `typecheck` of an unchanged file does nothing. The store that I ran checked again.

Both are mended since, in two more patches of the store. Their author ran my two cases on them, and both came out right. I did not run them myself.

**What the store has to mend by itself**

3. It keeps four old entries for each name. With six variants of one name, each is made again every time. This is due when many worktrees share a folder.
4. The jars now lie among the trees. Delete the folder of the trees, and no program runs until it is linked again.
5. One new test and one script of ours expected the old folder. The rehearsal of climb batch 44 has mended both.

**What neither does**

6. `run` checks nothing. If an interface changed under a program that was only compiled, the program dies. After a branch is switched back, `main`'s program can run with the branch's library. After the compiler itself is rebuilt, a program that is compiled again still meets the old library and dies; only `link` puts it right. So the build must go on emptying the folder, against your decision that no step rests on that. One check in `run` would close it.
7. Three older faults remain, where a program is refused or accepted by what lies in the folder. Until they are mended, the test suites must start from empty folders.

**A choice that you should know of.** You link a program, then mend its library and compile the library. Does the program run with the old library or with the mended one? Today, the mended one. In the store, the old one, until you link again, and nothing says so. Climb batch 44 builds it so, by the team's text. But the text says it of another command, `link Gary from Ralph with Blargh`, which gives the result a name of its own. If you want it otherwise, the three ways are in section 4.

**What I did not run:** any whole suite, the runs at four threads, microGPT, and time and disk use.

---

## 1. What was tried

- **Our repair:** `/home/user/fortress-cmprep`, `main` at `79a67c3b7c` with the four patches of `perf-probes/disk-cache-record/patches/` and the two of `s2/`. One mend: the fourth patch no longer applies, since the nineteen files are back. I took its three lines out of `repository/ProjectProperties.java` by hand.
- **The store:** `/home/user/fortress-cmpstore`, the same `main` with the store's first six patches, as of commit `902913cfd2`. They apply as they are.
- **Today:** `/home/user/fortress-base43b`, whose code is `main`'s but for those nineteen unused files.
- Each of the two was built by `ant compileAll` and has the stamp of its author's tree, `b779580a...` (`fortress-harvest`) and `8d17a129...` (`fortress-store2` as it was then). `fortress-harvest` holds both halves of our repair, not the first alone. The branch `probe/disk-caches` holds the review alone, no code of the repair.
- Each command ran in a JVM of its own over a private caches folder. What it wrote was counted from the files before and after. The scripts and every output are in `evidence/`, the outputs in `evidence/out/`; a case is run by `ONLY="name" T=TREE X=SCRATCH evidence/more.sh`, or `everyday.sh`.

## 2. The results side by side

### 2.1 The eleven known faults (`faults.sh`, and `more.sh` for the kills)

| the case | today | our repair | the store |
|---|---|---|---|
| R-757: compile, edit, `typecheck`, `compile`, `run` | "before the edit" | "after the edit" | "after the edit" |
| R-1612: `Twin` in folders a and b, compiled a, b, a, then `run` | b's program | a's, made again | a's, nothing made |
| R-1613: an older file put over the source by `cp -p` | "the new text" | "the old text" | "the old text" |
| R-1614: `disambiguate`, then `compile` | refused, "does not define all declarations" | 42 | 42 |
| R-1615: a name gone from an api that the library's first apis import | exit 0 | refused | refused |
| R-1616: a compile killed at 16 moments, then `compile` | not run so; 12 earlier kills came before any tree was written | 0 of 16 fail | 0 of 16 fail |
| the same, a tree cut to 900 bytes by hand | "Error reading node type ArrowType", exit 255 | made again | made again, after three stack traces |
| R-1617: a Java helper's method renamed, then `compile` | exit 0, and the run dies | refused | refused |
| R-1618: the folder named by a property alone | "Could not load Step" | "found" | "found" |
| R-1619: one folder, two libraries | the other library's code | right | right |
| R-1576: a numeral with and without the library's tree in the folder | a constant, then none | a constant both times | a constant both times |
| R-1611: the library's conversion of numerals edited and compiled, then the program | 7.0 | 0.7 | 0.7 |

### 2.2 The everyday cases (`everyday.sh`, `more.sh`; the case's name in brackets)

| the case | today | our repair | the store |
|---|---|---|---|
| `touch` of a program, of a library api [touch] | compiled again | nothing made | nothing made |
| an edit of equal length whose date is put back [same] | not seen | **not seen** | seen |
| 24 edits while a compile runs, 12 of a new program, 12 of a known one [lost] | not run so; 1 of 4 lost in [during] | **4 of the 12 of a new program lost** | none lost; 12 of the compiles refused |
| a branch with another library component, there, back and there, by `link` [branch] | made at each switch | made at each switch | no tree and no jar from the first return on |
| back on `main`, by `compile` alone [branch] | the branch's library runs | **the branch's library runs** | **the branch's library runs** |
| one name in six folders, compiled in turn, twice [twins] | nothing made the second time (R-1612) | made each time | **made each time** |
| a body changed under a compiled program [under, library] | the new one runs | the new one | the new one |
| the same under a linked program | the new one | the new one | the old one |
| an api changed under a compiled program [under] | `NoSuchMethodError` | **`NoSuchMethodError`** | **`NoSuchMethodError`** |
| the same under a linked program | `NoSuchMethodError` | `NoSuchMethodError` | 42, as it was linked |
| a compile of `CompilerLibrary` killed while it writes code, then its callers [killed] | the jar is empty; the callers not run | **`NoClassDefFoundError`**, also after a `compile` of the caller | they run, with the old library |
| refused by the code generator, then `run` [refused] | "Could not load Step" | "Could not load Step" | the old program |
| another jar written over `Step.jar`, then `compile`, `run` [tamper] | not run | "two", right | **"one", wrong** |
| `typecheck` twice [twice] | not run | nothing the second time | **writes nothing, so checks each time** |
| `rm -r analyzed_cache`, then `run` [emptied] | not run | runs | **"Could not load UseShapes"** |
| linked to a component of another name, edited, linked again [relink], R-1684 | dies, by the row | `NoClassDefFoundError: Greeter` | "Ralph says hello" |
| the library's source edited and not compiled, then the program compiled [ahead] | not run | 0.7, the source's | 0.7, the source's |
| walk of `Coins.fss`, twice from an empty folder [verdict], R-342 | by the row, as beside | refused, then prints 3 | refused, then prints 3 |
| two programs of one form with one grammar [grammar], R-1468 | by the row, as beside | the second exits 255 | the second exits 255 |
| `CrateOfAnother`, compiled, then again with a comment added [crate], R-1604 | by the row, as beside | accepted, then refused | accepted, then refused |

### 2.3 Two worktrees over one folder (`sharing.sh`: `cmprep` with `fortress-harvest`, `cmpstore` with `fortress-store2`)

| | our repair | the store |
|---|---|---|
| the second links a program after the first linked another | the whole library again, 5 jars | its own program, 1 jar |
| the first links again, nothing changed | 4 jars | nothing made |
| a program `Both` in each; the first runs it after the second linked its own | the second's program | the second's program |
| the second's library is changed and linked; the first runs a program that it only compiled | the second's library | the second's library |
| the same, a program that the first had linked | the second's library | its own library |
| both link at one moment from an empty folder | both end, both run | both end, both run |

### 2.4 The compiler rebuilt, and many compiles in one JVM

**The compiler rebuilt over a folder that nobody emptied** (`rebuilt.sh`, run on the store alone). The change: the compiler adds a "!" to each text of a program, and the Java helper under `println` has a new name, in the library too.

| the command, after the build | the store |
|---|---|
| `run` of a program that was compiled before, or linked before | `NoSuchMethodError` |
| `compile Step`, exit 0, then `run` | `NoSuchMethodError`: new program, old library |
| `walk Step` | right; its trees made again |
| `link Step`, then `run` | right, "Step!"; the library made again |
| then `run` of the program that was compiled before | "Other", the old compiler's code, with no word |
| then `run` of the program that was linked before | `NoSuchMethodError`: its old library, and the new wrapper of the Java helper |
| the change taken back and built, `link Step`, `run` | right, and no tree or jar made: the old entries are still there |
| in the tree's own folder, which the build emptied: `run Step` | "Could not load Step" |

Our repair was not run on this. By its code `run` asks nothing there either, and its report says so.

**Many compiles in one JVM** (`memory.sh`, run on the store alone). Fifteen commands in one JVM, each beside the same one in a new JVM: an api of one name in two folders, an edited text, an edited api and back, an edited library fact, opened types, a `typecheck` before a `compile`. Fourteen give the same messages and the same class files. So the api that was remembered by its name alone is cured in memory too. The one that differs is a sound program compiled after a refused one: it gets the other's error, "declared to be covariant". That is the checker's own memory, not the store's; commit `70d6c559d0` of `wip/step7-one-jvm` mends it.

## 3. The list

Where a size stands, it is my estimate.

**What our repair does and the store of six patches does not, or does wrong**

1. **A jar changed from outside** [tamper]. The write goes through the link in `bytecode_cache` into the entry, and `ComponentCode.has` only opens the jar. *Ours closes it:* the line `jar HASH SIZE DATE` with `FileState`, written beside the entry by `ComponentCode.keep` and compared in `has`. **Patch 0007 takes it over:** the jar's fingerprint ends with the hash of its content, and each compile and link compares it.
2. **Unfinished work is not kept** [twice]. *Ours closes it:* the line of the phases (`PhaseOrder.treePhases`) in the fingerprint. A `typecheck`'s tree then has a name of its own, which no `compile` can take for a finished one. **Patch 0008 takes it over,** with a line `until TYPECHECK`.
3. **Four old entries for a name** (`StoreSweep.KEPT`) [twins]. Ours makes them again too, so nothing is lost against it, but it bounds what a shared folder saves: with six library variants, each `link` would make the library again. Close: count for each place, or by the last use.
4. **The jars lie in `analyzed_cache`** [emptied]. After that folder is emptied, `run` finds no code. A linked program's old parts cannot be made again once their source has changed. So it keeps its library until `build.xml` empties the folder, or the compiler changes under it (2.4).
5. **Callers of the old folder**, read and not run. `NeighbourCompilesJUTest` on `wip/step7-one-jvm`, lines 72 and 206, calls `NamingCzar.cachedPathNameForCompAst`, which the store deletes. `run-subset.sh`'s `prune_cache` looks for files alone and would leave dead links. Both are mended on `wip/rehearsal-44`, read there at `affe864fca`. The commits of `wip/step7-one-jvm`, without its small cure `2ddf71234a`, pass `git apply --check` on both trees.
6. **A test of an entry made by another build.** The store's tests take eleven of our twelve methods; `testAnEntryCountsOnlyWithAWholeRecordOfThisBuild` has no counterpart. `rebuilt.sh` shows that the store is right there for `compile`, `walk` and `link`.

By my reading of the diff of the two trees, the rest of ours is in the store: the facts, the fixed order of the compiles, the numbers of opened types, the helper's names, the whole files, the root apis' edges and the one rule for the folder.

**What both have**

7. **`run` judges nothing** [under, branch]. *Close:* compare the compiler's line and each api's hash across the program's parts. The fingerprints of both designs hold both. `evidence/judge_run.py` does it in 40 lines, from outside. On the store it passes the good folders and names the fault in each bad one that I gave it: "UseShapes and Shapes were made against two contents of Shapes.fsi", "CompilerLibrary was made by another compiler" (`judged-store.txt`, `rebuilt-store.txt`). On our repair I saw it pass one good folder only.
8. **R-342, R-1468 and R-1604** [verdict, grammar, crate]. The fingerprint is true, and the tree read back or its order differs. The repairs are those that the rows name.
9. **A fact is taken from the library's source, not from its jar** [ahead]. For a numeral it is harmless; for a value's layout the two would not fit. The check of item 7 could compare the facts too.
10. **R-1610**, read and not run: what the code generator reads from another component's jar is in no fingerprint.

**Not to copy from ours:** the lost edit (`GraphRepository.load` first looks at a new program's source when the compile ends), the jar that goes when the code generator starts, and R-1684.

**What can be emptied no more, by P-211.** The macros of `build.xml` can go once item 7 is closed, in either design. The suites' empty folders can go once item 8 is closed as well. The byte oracle and the stages that build from nothing for a comparison stay: they are the other side of the check that P-211 asks for.

## 4. A linked program and a newer library

The case, by [under]: `UseShapes` prints `double(21)`, 42. It is linked. The body of `double` gets `+ 1000`, and `Shapes` is compiled. `run UseShapes`: today and ours 1042, the store 42. A `compile UseShapes` that makes nothing still switches the store's program to the new library [library].

- *The frozen draft* says of Gary, linked out of Ralph and Blargh: "if Blargh or Ralph is recompiled, deleted, or otherwise updated, there is no effect on Gary" (`Specification-1.0-frozen/preliminaries/overview.tex:380-382`).
- *The revised chapter 2* has no Gary (P-179). But the revised chapter on components keeps the rule: "components are encapsulated so that an upgrade to one component does not affect any other component on the system" (`Specification/basic/components/basic.tex:403-405`). The store's notes say that the revised chapter 2 does not hold it, which is so; the text as a whole does.
- *What the text leaves open:* its `link` makes a new component with a name of its own. `fortress link P.fss` takes a file and names nothing.

The ways: (a) as built, `link` keeps the old parts and `compile` does not; (b) both take the new ones, as today, one call less in `GraphRepository.getLinkedComponent`; (c) `link P.fss` as today, and the old parts are kept by `link Gary from ...` once it is built. With (a), `run` should print a line when newer parts are there.

## 5. Hand-overs

- **Two claims checked by reading, not run.** *The field `BUILD`:* `FileTests.standardCompilerTests` has "build" among its commands and runs each whose property is set, and `StringMap.FromReflection` finds the field `ProjectProperties.BUILD` for it. `Shell` runs `build` as `link`. So the claim holds by the code; the store's field is `IMPLEMENTATION_STAMP`. *The class files are `main`'s but for numerals and numbers of opened types:* not checked again; both authors' reports give their comparison.
- **Defects,** none in the ledger yet, all in patches: items 3 and 4, and the lost edit and the lost jar of our repair.
- **The scratch trees** `/home/user/fortress-cmprep` and `/home/user/fortress-cmpstore` can go.
- **A citation to mend:** `reviews/component-store-design-2026-12-23/NOTES.md`, section 6, names this folder's `scripts/more.sh`; the scripts are now in `evidence/`.
- **For FACTS, rules for the skills, sentences of the specification made false:** none.
- **Decisions, mine:** the kills and the edits are at moments spread over the time of a compile, so another run hits others; nothing was measured in time, since the machine was full.
