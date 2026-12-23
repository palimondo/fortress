<!-- What the Fortress team was building around its repository of components (Eric Allen's compound apis, `HygienicRenamer` and `JavaDBRepository` of 2009; David Chase's caches of 2008 to 2009; Jean-Baptiste Tristan's component system in scripts and the linker of 2012), beside what the revival plans: first the disk caches, the team's way against rung S of climb batch 43, for the curator's judgement of run 2. Written 2026-12-23 by an Opus worker, for P-210. Java and Scala paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. The first page and the parts on the idea, the pieces and what finishing would mean follow part 1. -->

# The team's repository, and what the revival makes of it

## 1. The disk caches: the team's way beside rung S's

This part came first, since the curator judges run 2 by it. Its marks: **[code]** read in the code, **[text]** read in the specification or a comment, **[git]** seen in the history, **[run]** run for this report or for the two reports that it names, **[inferred]** a conclusion of mine.

### 1.1 In short

- **The caches folder** keeps what a compile made, so that the next command need not make it again. An **entry** is what it keeps for one source file: a **tree**, which is the checked program, and for a component also a **jar**, which is the code that runs.
- **The question is always the same: may I use this entry, or must I make it again?** The team and rung S answer it in two ways.
- **The team's way: by dates.** If the entry is younger than every source under it, use it. David Chase wrote the rule in December 2008, on the graph of dependences that Jon Rafkind had built in May.
- **Rung S's way: by a record.** Beside each entry lies a small text file that says what the entry was made from, by content. If a line of it is no longer true, make the entry again.
- **The record is the team's own second idea, carried through.** In January 2009 Chase met a case where dates did not work, the Java classes that a program calls. There he wrote down a hash of what was read, and compared it the next time. Rung S does so for everything.

**A small example.** `Step.fss` prints "before the edit". It is compiled. Then the text is changed to "after the edit":

    fortress typecheck Step.fss
    fortress compile Step.fss
    fortress run Step
    the team's way:  before the edit
    rung S:          after the edit

`typecheck` wrote a young tree. `compile` saw the young tree, took it for finished work and stopped. The old jar lay there still, and it ran. No command said a word. [run: `evidence/two-ways.sh`, on `main` and on `main` with rung S's patches]

### 1.2 How each decides that an entry counts

**The team's way has three tests and one gap** [code, git]:

- *A tree of a program or an api:* no source that it rests on is younger than the entry's file, through all the imports (`GraphRepository.java:614`; Chase, `82f112c50e`, 2008-12-10; the next day the committer "black" put the comparison the right way round, `dc7261220e`).
- *A Java class that a program calls:* the hash of its public methods is the one written down in `analyzed_cache/depends/` (`ForeignJava.java:419`, `:644`; Chase, `6491c6b529`, 2009-01-27). His comment: "Dates are not available for foreign imports. Therefore, keep track of a hashcode of the last-seen build, and if it does not match, then assume stale."
- *Walk's last tree of a component:* its file is no older than the tree that it was made from (`DerivedFiles.java:35`; Chase, `a8fc54d31d`, 2008-10-06).
- *The gap:* nobody asks about the jar.

**Rung S has one test**, `GraphRepository.counts`: each line of the entry's record holds now. The lines: the build of the compiler; the library; the phases that the tree has been through; the source and every api under it, by content; each Java class, by its methods; the jar; the tree's size. The second half of the rung adds a line for each fact that the code took from another component. [code: `explorations/perf-probes/disk-cache-record/patches/0001`, `s2/0001`]

To save time, a file with the same size and the same date is taken as the same, as git does. Only otherwise is it read and hashed. So the date still helps; it no longer decides.

### 1.3 The defects, each on its small case

What the team's way does, then rung S. The first four I ran on both; the others are the rung's own tests, `CacheRecordsJUTest`, which I ran on today's `main` with the patches: 12 of 12 pass. That each fails on the team's way is shown in that report's section 2.

- **R-757**, the example above. *S:* the tree that `typecheck` left has no line for a jar, so `compile` works.
- **R-1612**, two programs named `Twin` in two folders, compiled a, b, a: `run` prints "the program of folder b". *S:* folder a's. The jar there is not the one that a's record names.
- **R-1613**, a file put back from an old copy: `run` prints "the newer text". *S:* "the older text". The content decides, not the date.
- **R-1616**, a tree cut in half by a killed run: "bug! Error reading node type", at each later compile, until someone deletes the file by hand. *S:* it is made again; and a file now appears whole or not at all.
- **R-1614**, a tree left by the earlier phase `disambiguate`: a valid component is refused. *S:* the record says how far the tree got.
- **R-1615**, a name removed from an api that the library's own first apis import: the compile passes. *S:* it is refused, as from an empty folder. Eric Allen switched this dependence off on 2009-07-14, among other edits (`f86b10acf5`) [git]. Four commits of his the day before speak of a "performance bug" that he was hunting. He wrote no reason; that it was the speed is my guess.
- **R-1617**, a Java method renamed: the compile passes, the run dies. *S:* the hash takes the names too.
- **R-1618**, the folder's place worked out in Java and again in two scripts, which disagree. *S:* one rule.
- **R-1619**, one folder used with both libraries keeps the wrong library's jar. *S:* the record names the library.
- **R-1611 and R-1576**, the second half: a program keeps a constant that it took from the library after the library changed. *S:* what was taken is a line of the record.

### 1.4 The four files, and where their ideas live on

All four are David Chase's. Three were written on one day, 2008-10-06, so that walk could keep one more kind of tree. Walk's last tree is still their only use. [git, code]

- **`PathTaggedApiName.java`** (February 2009). *The idea:* a component is known by its name **and** its source's place, so two of one name do not mix. *Lives on:* yes. The entry's file name holds both, by the team's own function `NamingCzar.deCaseName`, and rung S uses that file name as the key. *Improved:* the record also holds the source's content, so a clash of two short path hashes is seen. *Not reached by either way:* the jar is still named by the component alone, so of two `Twin`s one jar is kept, and the other is made again when it is asked for.
- **`IOAst.java`.** *The idea:* one place that reads and writes a tree's file. *Lives on:* yes, in `CacheBasedRepository.getTree` and `write`. *Improved:* a tree is written whole or not at all, and one that cannot be read counts as missing.
- **`DerivedFiles.java`.** *The idea:* a memory in front of the disk, for anything made from a source, with one question at the door: is it young enough? *Lives on:* yes, in `CacheBasedRepository.entries`, `GraphRepository.getRewritten` and `counts`. *Improved:* one question for all kinds of entry. *A little lost:* his class was generic, `DerivedFiles<T>`; the new code holds trees, and facts beside them.
- **`IO.java`.** *The idea:* an interface of three verbs, `read`, `write`, `lastModified`. Whoever uses it does not know where the data lies: files today, something else tomorrow. *Lives on:* **not at this level.** Rung S has one class for the disk and no interface in front of it. The same idea stands one floor higher, in the team's `FortressRepository`, which stays. Its comment, of 2007: "May be based on a file system, database, transient memory, etc." It is the interface that Allen's `JavaDBRepository` was to fill.

**More than the four files goes**, and the brief of run 2 names only the files [code, by the patches]: inside `GraphRepository.java` Chase's judge by dates, `OutOfDateVisitor`, about 130 lines; inside `ForeignJava.java` his `depends/` files, about 140. The first idea is replaced by the record; the second **is** the record. Rafkind's small interface `GraphVisitor` stays, with nobody left who calls it.

### 1.5 What each can do that the other cannot

**Only the team's way:**

- `touch` forces a compile. With rung S the text must change, or the record be deleted.
- It reads nothing but dates to judge an entry. Rung S reads one small file for each: six files, 4.5 KB, for a small program.
- A folder of one's own stays in use after the compiler was built again. That is quick, and it is also a way to run code of a compiler that is gone. Rung S makes such entries again.

**Only rung S's:**

- Each case of 1.3.
- A file whose date changed and whose text did not costs no compile: a branch switched to and back, a copy.
- It can say why: `-debug repository 1` names the line that no longer holds.
- The record names no place on the disk. A later step needs that, to share one compiled library among many work folders. (The trees, and the entries' file names, still hold the place.)

### 1.6 Better, only different, or a loss

- **Better:** the test itself. The new one asks what the old one meant to ask, "would I make the same again?", where a date only hints at it. One place asks it, where eight do today.
- **Only different:** the four classes' work done by `CacheBasedRepository` and three small new classes; the text file in place of the `depends/` files; `touch`.
- **A loss, small:** the interface `IO`. Nothing uses it but one class, and no defect needs it gone. It goes because its only user goes. Whoever later puts another store under the caches writes such an interface again. The step is short: after rung S, one class, `CacheBasedRepository`, and three lines of `GraphRepository` know that the trees and records are files [code].

### 1.7 Would a store like Allen's, or the specification's, cure the same defects?

**Allen's database, as he began it.** It opens and closes a connection, and stores nothing yet, so this is inferred. A database writes a thing whole or not at all, which ends R-1616. The others are not about where a thing lies, but about whether it is still true. A database would still need the record, as a row.

**The specification's store.** There a component never changes once it is made, and a name points to the newest one [text: `basic/components/overview.tex:67-68`]. By the text:

- *Cured by the idea itself:* R-757, since a component is installed whole; R-1612, since the first `Twin` still exists behind the second; R-1613, since `compile` always makes a new component and compares no dates [text: `basic/components/basic.tex`, "Compile"]; R-1614, since nothing unfinished is installed.
- *Not touched by it:* R-1617 and R-1618, since the text does not speak of Java classes or of folders; R-1611 and R-1576, since the text lets no compile look into another component.
- *The price:* the user says when to compile. The team gave that up in version 1.0, for "a hidden persistent cache". A cache that refreshes itself must judge, and to judge it needs a record.

**So they answer two questions.** The store says what a name means. The record says whether an entry is still what its source gives. A finished repository needs both.

**Does rung S lead there, or away?** [inferred, from the code]

- *Towards:* an entry now says what it was made from, by content and with no path. The hash of those lines, the dates left out, could be the name of an entry that never changes. The trees' files are behind one class. The code generator asks the repository, through the team's interface, and opens no tree's file itself. One reader still goes around it, for other components' jars (R-1610).
- *Unchanged:* an entry is still overwritten in place, and the linker still rewrites a jar in place.
- *One thing to know:* the second half lets a program's code rest on facts of the component behind an api. The specification chooses that component later, at `link`. So whoever links another one must compile the program again. This is so today, in silence. Rung S writes it down, and then does it.
- Nothing in rung S must be taken out to build the store.

### 1.8 The ways, with what each keeps of the team's

- **A. Rung S as planned.** Keeps the graph, the dependences on apis alone, the names of the entries, the tree's text form, the hash of Java classes, and the interface `FortressRepository`. The four files go; the ideas of three live on, improved, and that of `IO` one floor up.
- **B. Rung S, with the store behind an interface.** `IO.java` stays, or grows into the interface that `CacheBasedRepository` fills. Keeps the fourth idea in the code too. About a quarter of a rung more [my judgement]. Nothing needs it now.
- **C. The team's dates, each fault mended where it is.** Keeps all their code. Ends the faults one by one, but an older file stays unseen for as long as dates decide, and the next reader that goes around the repository brings the same faults again. The caches review priced it at about one rung, as much as A's first half.
- **D. First the store.** Three to four rungs by that review's guess, and it needs the record all the same.

**For run 2, a practical matter.** The nineteen files are back, and with them two lines that the patch `patches/0004` expects gone. It no longer applies to `ProjectProperties.java`. The mend is to delete the three `depends` lines by hand. With that, all seven patches go onto `main` at `54323c51ee`, `ant clean` and `ant compileAll` succeed, and `CacheRecordsJUTest` passes, 12 of 12 [run]. `ComponentFactsJUTest`, `NumeralCoercionFoldJUTest` and the suites I did not run.

What I would do: A, and write into the new class's comment whose idea the record is.
