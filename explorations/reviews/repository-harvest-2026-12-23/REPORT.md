<!-- What the Fortress team was building around its repository of components (Eric Allen's compound apis, `HygienicRenamer` and `JavaDBRepository` of 2009; David Chase's caches of 2008 to 2009; Jean-Baptiste Tristan's component system in scripts and the linker of 2012), beside what the revival plans: first the disk caches, the team's way against the revival's own repair, for the curator's choice between the two; then the idea and who built what, each piece apart, and what it would take to finish. Written 2026-12-23 by an Opus worker, for P-210. Java and Scala paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The team's repository, and what the revival makes of it

## Where it stands, 2026-12-23

- **The curator's decision** after reading this: the revival is the custodian of the team's work, and none of its pieces goes because it is unfinished or unused (P-210). So `HygienicRenamer`, `JavaDBRepository`, `CompoundApiChecker`, the linker and `bin/comp` stay.
- **The store was then built**, at the curator's question why the repair of the caches had not started from the team's design: one probe finished its first part as six patches with 18 tests (`../component-store-design-2026-12-23/NOTES.md`). It ends the same eleven faults as our repair. The sizes below, "2 to 3 after our repair", were wrong: it needs nothing of our repair.
- **Open:** which of the two lands. The comparison is being written (`../cache-designs-compared-2026-12-23/`), and the curator leans to the team's. Ways A and B of section 1.8 are answered by that choice.
- **A later part,** not planned: an api linked to a component of another name (R-320), components made of components with clean names, a database under the store.
- "Our repair" is what the plan of climb batch 43 called rung S (`../../perf-probes/disk-cache-record/`). The file beside an entry is a **fingerprint**, the curator's word; the code of the patches still says "record".
- In the record since: F-627 (what `bin/comp/` holds) and F-628 (`HygienicRenamer` renames nothing).

**The idea.** The team wanted a store of finished components, called a *fortress*.

- A **component** is a file of code. An **api** is its interface. Code names only apis, never the component behind one.
- In the store, components never change. A name points to one.
- `link` makes a new component, Gary, out of two, Ralph and Blargh. Gary keeps its own copies.
- A newer Ralph does not touch Gary, until you say `upgrade`.

**Who built what**

- **David Chase**, 2008 to 2009: the caches, on Jon Rafkind's graph. In use to this day.
- **Eric Allen**, summer of 2009: one api made of several. It works today. Then one component made of several, which stopped part way; and a database.
- **Guy Steele, Chase, Allen and others**, a paper in our tree since 2011: how to link, also when a call chooses among functions of several components.
- **Jean-Baptiste Tristan**, January 2012: the store itself, as small scripts in `bin/comp`. Two of our notes list them by name; none says what they are.

**One vase still stands.** With three small repairs, Tristan's scripts run on today's compiler:

    flink Gary Ralph Blargh
    frun Gary      Ralph says hello
    (a new Ralph is compiled)
    frun Gary      Ralph says hello
    fupgrade Gary2 Gary Ralph Ralph
    frun Gary2     The new Ralph says hello

**What it lacks is what Allen began.** Put two versions of Ralph into one program. The store keeps both, but the program runs only one. `HygienicRenamer` was to give each part a name by its place, such as `Gary?Ralph?helper`. "Hygienic" means that two names can never clash.

**Your two pieces**

- `HygienicRenamer` is a sketch, not a finished tool. It works out the new names and never puts them in. Its idea stands nowhere else in the code.
- `JavaDBRepository` opens a database and closes it. I ran it, and it still does. It stores nothing. Its idea, a store that can be exchanged, lives in the team's interface `FortressRepository`.

**The caches (part 1).** Our repair gives each entry a fingerprint, a small file of what it was made from. That is Chase's own second idea, carried through. Of the four files that it deletes, the ideas of three live on, improved. The fourth, `IO`, lives on one floor higher. Nothing in the rung blocks the store.

**To finish it** (a rung is one piece of work; sizes are my judgement)

- Link an api to a component of another name: 1. Functions work today with the team's linker. Types do not.
- Components made of components, with clean names: 1.5 more.
- A store whose entries never change: 2 to 3, after our repair.
- A database under it: 1 to 1.5. It gives the least.

**What it would give us.** Two versions of a library side by side. Two implementations of one api, compared by the same program. One library build shared by many test runs; that part needs the store, not the linking.

**What must stay possible**

- Every class name starts with its component's name.
- One component asks about another only through the repository.
- The pieces stay in the tree, `bin/comp` too.

What I would do: our repair, with a line in its code that says whose idea the fingerprint is; then the first of the four.

---

## 1. The disk caches: the team's way beside our repair's

This part came first, since the curator judges run 2 by it. Its marks: **[code]** read in the code, **[text]** read in the specification or a comment, **[git]** seen in the history, **[run]** run for this report or for the two reports that it names, **[inferred]** a conclusion of mine.

### 1.1 In short

- **The caches folder** keeps what a compile made, so that the next command need not make it again. An **entry** is what it keeps for one source file: a **tree**, which is the checked program, and for a component also a **jar**, which is the code that runs.
- **The question is always the same: may I use this entry, or must I make it again?** The team and our repair answer it in two ways.
- **The team's way: by dates.** If the entry is younger than every source under it, use it. David Chase wrote the rule in December 2008, on the graph of dependences that Jon Rafkind had built in May.
- **Our repair's way: by a fingerprint.** Beside each entry lies a small text file that says what the entry was made from, by content. If a line of it is no longer true, make the entry again.
- **The fingerprint is the team's own second idea, carried through.** In January 2009 Chase met a case where dates did not work, the Java classes that a program calls. Chase's code there writes down a hash of what was read, and compares it the next time. Our repair does so for everything.

**A small example.** `Step.fss` prints "before the edit". It is compiled. Then the text is changed to "after the edit":

    fortress typecheck Step.fss
    fortress compile Step.fss
    fortress run Step
    the team's way:  before the edit
    our repair:      after the edit

`typecheck` wrote a young tree. `compile` saw the young tree, took it for finished work and stopped. The old jar lay there still, and it ran. No command said a word. [run: `evidence/two-ways.sh`, on `main` and on `main` with our repair's patches]

### 1.2 How each decides that an entry counts

**The team's way has three tests and one gap** [code, git]:

- *A tree of a program or an api:* no source that it rests on is younger than the entry's file, through all the imports (`GraphRepository.java:614`; Chase, `82f112c50e`, 2008-12-10; the next day the committer "black" put the comparison the right way round, `dc7261220e`).
- *A Java class that a program calls:* the hash of its public methods is the one written down in `analyzed_cache/depends/` (`ForeignJava.java:419`, `:644`; Chase, `6491c6b529`, 2009-01-27). The comment there: "Dates are not available for foreign imports. Therefore, keep track of a hashcode of the last-seen build, and if it does not match, then assume stale."
- *Walk's last tree of a component:* its file is no older than the tree that it was made from (`DerivedFiles.java:35`; Chase, `a8fc54d31d`, 2008-10-06).
- *The gap:* nobody asks about the jar.

**Our repair has one test**, `GraphRepository.counts`: each line of the entry's fingerprint holds now. The lines: the build of the compiler; the library; the phases that the tree has been through; the source and every api under it, by content; each Java class, by its methods; the jar; the tree's size. The second half of the rung adds a line for each fact that the code took from another component. [code: `explorations/perf-probes/disk-cache-record/patches/0001`, `s2/0001`]

To save time, a file with the same size and the same date is taken as the same, as git does. Only otherwise is it read and hashed. So the date still helps; it no longer decides.

### 1.3 The defects, each on its small case

What the team's way does, then our repair. The first four I ran on both; the others are the repair's own tests, `CacheRecordsJUTest`, which I ran on today's `main` with the patches: 12 of 12 pass. That each fails on the team's way is shown in section 2 of `explorations/perf-probes/disk-cache-record/REPORT.md`.

- **R-757**, the example above. *Repair:* the tree that `typecheck` left has no line for a jar, so `compile` works.
- **R-1612**, two programs named `Twin` in two folders, compiled a, b, a: `run` prints "the program of folder b". *Repair:* folder a's. The jar there is not the one that a's fingerprint names.
- **R-1613**, a file put back from an old copy: `run` prints "the newer text". *Repair:* "the older text". The content decides, not the date.
- **R-1616**, a tree cut in half by a killed run: "bug! Error reading node type", at each later compile, until someone deletes the file by hand. *Repair:* it is made again; and a file now appears whole or not at all.
- **R-1614**, a tree left by the earlier phase `disambiguate`: a valid component is refused. *Repair:* the fingerprint says how far the tree got.
- **R-1615**, a name removed from an api that the library's own first apis import: the compile passes. *Repair:* it is refused, as from an empty folder. Eric Allen switched this dependence off on 2009-07-14, among other edits (`f86b10acf5`) [git]. Four of Allen's commits of the day before speak of hunting a "performance bug". No reason is written; that it was the speed is my guess.
- **R-1617**, a Java method renamed: the compile passes, the run dies. *Repair:* the hash takes the names too.
- **R-1618**, the folder's place worked out in Java and again in two scripts, which disagree. *Repair:* one rule.
- **R-1619**, one folder used with both libraries keeps the wrong library's jar. *Repair:* the fingerprint names the library.
- **R-1611 and R-1576**, the second half: a program keeps a constant that it took from the library after the library changed. *Repair:* what was taken is a line of the fingerprint.

### 1.4 The four files, and where their ideas live on

All four are David Chase's. Three were written on one day, 2008-10-06, so that walk could keep one more kind of tree. Walk's last tree is still their only use. [git, code]

- **`PathTaggedApiName.java`** (February 2009). *The idea:* a component is known by its name **and** its source's place, so two of one name do not mix. *Lives on:* yes. The entry's file name holds both, by the team's own function `NamingCzar.deCaseName`, and our repair uses that file name as the key. *Improved:* the fingerprint also holds the source's content, so a clash of two short path hashes is seen. *Not reached by either way:* the jar is still named by the component alone, so of two `Twin`s one jar is kept, and the other is made again when it is asked for.
- **`IOAst.java`.** *The idea:* one place that reads and writes a tree's file. *Lives on:* yes, in `CacheBasedRepository.getTree` and `write`. *Improved:* a tree is written whole or not at all, and one that cannot be read counts as missing.
- **`DerivedFiles.java`.** *The idea:* a memory in front of the disk, for anything made from a source, with one question at the door: is it young enough? *Lives on:* yes, in `CacheBasedRepository.entries`, `GraphRepository.getRewritten` and `counts`. *Improved:* one question for all kinds of entry. *A little lost:* the class was generic, `DerivedFiles<T>`; the new code holds trees, and facts beside them.
- **`IO.java`.** *The idea:* an interface of three verbs, `read`, `write`, `lastModified`. Whoever uses it does not know where the data lies: files today, something else tomorrow. *Lives on:* **not at this level.** Our repair has one class for the disk and no interface in front of it. The same idea stands one floor higher, in the team's `FortressRepository`, which stays. Its comment, of 2007: "May be based on a file system, database, transient memory, etc." It is the interface that Allen's `JavaDBRepository` was to fill.

**More than the four files goes** [code, by the patches]. Run 2's section in `CLIMB-BATCH-43.md` names only the files; the probe's report names the rest in its section 3: inside `GraphRepository.java` Chase's judge by dates, `OutOfDateVisitor`, about 130 lines; inside `ForeignJava.java` Chase's `depends/` files, about 140. The first idea is replaced by the fingerprint; the second **is** the record. Rafkind's small interface `GraphVisitor` stays, with nobody left who calls it.

### 1.5 What each can do that the other cannot

**Only the team's way:**

- `touch` forces a compile. With our repair the text must change, or the fingerprint be deleted.
- It reads nothing but dates to judge an entry. Our repair reads one small file for each: six files, 4.5 KB, for a small program.
- A folder of one's own stays in use after the compiler was built again. That is quick, and it is also a way to run code of a compiler that is gone. Our repair makes such entries again.

**Only our repair's:**

- Each case of 1.3.
- A file whose date changed and whose text did not costs no compile: a branch switched to and back, a copy.
- It can say why: `-debug repository 1` names the line that no longer holds.
- The fingerprint names no place on the disk. A later step needs that, to share one compiled library among many work folders. (The trees, and the entries' file names, still hold the place.)

### 1.6 Better, only different, or a loss

- **Better:** the test itself. The new one asks what the old one meant to ask, "would I make the same again?", where a date only hints at it. One place asks it, where eight do today.
- **Only different:** the four classes' work done by `CacheBasedRepository` and three small new classes; the text file in place of the `depends/` files; `touch`.
- **A loss, small:** the interface `IO`. Nothing uses it but one class, and no defect needs it gone. It goes because its only user goes. Whoever later puts another store under the caches writes such an interface again. The step is short: after our repair, one class, `CacheBasedRepository`, and three lines of `GraphRepository` know that the trees and records are files [code].

### 1.7 Would a store like Allen's, or the specification's, cure the same defects?

**Allen's database, as it was begun.** It opens and closes a connection, and stores nothing yet, so this is inferred. A database writes a thing whole or not at all, which ends R-1616. The others are not about where a thing lies, but about whether it is still true. A database would still need the record, as a row.

**The specification's store.** There a component never changes once it is made, and a name points to the newest one [text: `basic/components/overview.tex:67-68`]. By the text:

- *Cured by the idea itself:* R-757, since a component is installed whole; R-1612, since the first `Twin` still exists behind the second; R-1613, since `compile` always makes a new component and compares no dates [text: `basic/components/basic.tex`, "Compile"]; R-1614, since nothing unfinished is installed.
- *Not touched by it:* R-1617 and R-1618, since the text does not speak of Java classes or of folders; R-1611 and R-1576, since the text lets no compile look into another component.
- *Left open by the text:* R-1615, what becomes of a component when an api under it is replaced; and R-1619, unless the library is linked in as one of the parts.
- *The price:* the user says when to compile. The team gave that up in version 1.0, for "a hidden persistent cache". A cache that refreshes itself must judge, and to judge it needs a fingerprint.

**So they answer two questions.** The store says what a name means. The fingerprint says whether an entry is still what its source gives. A finished repository needs both.

**Does our repair lead there, or away?** [inferred, from the code]

- *Towards:* an entry now says what it was made from, by content and with no path. The hash of those lines, the dates left out, could be the name of an entry that never changes. The trees' files are behind one class. The code generator asks the repository, through the team's interface, and opens no tree's file itself. One reader still goes around it, for other components' jars (R-1610).
- *Unchanged:* an entry is still overwritten in place, and the linker still rewrites a jar in place.
- *Left outside:* the linker keeps notes of its own on what each jar went through, in `global.map`, and nothing clears them. A program linked to a component of another name, then edited and linked again, dies at the run, with our repair as without it (draft row 2 of part 5) [run]. That file also holds the user's own choice of who implements what. It lies in the caches folder, and the build empties that folder. So there, deleting an entry does change a result.
- *One thing to know:* the second half lets a program's code rest on facts of the component behind an api. The specification chooses that component later, at `link`. So whoever links another one must compile the program again. This is so today, in silence. Our repair writes it down, and then does it.
- Nothing in our repair must be taken out to build the store.

### 1.8 The ways, with what each keeps of the team's

- **A. Our repair as it is planned.** Keeps the graph, the dependences on apis alone, the names of the entries, the tree's text form, the hash of Java classes, and the interface `FortressRepository`. The four files go; the ideas of three live on, improved, and that of `IO` one floor up.
- **B. Our repair, with the store behind an interface.** `IO.java` stays, or grows into the interface that `CacheBasedRepository` fills. Keeps the fourth idea in the code too. About a quarter of a rung more [my judgement]. Nothing needs it now.
- **C. The team's dates, each fault mended where it is.** Keeps all their code. Ends the faults one by one, but an older file stays unseen for as long as dates decide, and the next reader that goes around the repository brings the same faults again. The caches review priced it at about one rung, as much as A's first half.
- **D. First the store.** Three to four rungs by that review's guess, and it needs a fingerprint all the same. (Built since as six patches of one probe: "Where it stands".)

**For run 2, a practical matter.** The nineteen files are back, and with them two lines that the patch `patches/0004` expects gone. It no longer applies to `ProjectProperties.java`. The mend is to delete the three `depends` lines by hand. With that, all seven patches go onto `main` at `54323c51ee`, `ant clean` and `ant compileAll` succeed, and `CacheRecordsJUTest` passes, 12 of 12 [run]. `ComponentFactsJUTest`, `NumeralCoercionFoldJUTest` and the suites I did not run.

## 2. The idea, and who built what

Marks as in part 1.

### 2.1 What the store was to be

By the text, unchanged in idea from 2006 to 2011 [text; the editions are in `explorations/reviews/fortresses-intent-2026-11-16.md`]:

- "[E]very component is installed in a persistent database on the system", which is called a fortress. "Components and APIs are immutable objects. A fortress maps names to components" (`Specification/basic/components/overview.tex:55-70`).
- The commands change the mapping, never a component: compile, link, run, upgrade, extract, install, remove, hide, constrain.
- Two ways to build it are named: a running process, or "a persistent object database stored in a file system, with fortress operations being implemented as scripts that manipulate this database" (`:73-78`). The team tried parts of the second: Allen a database, Tristan the scripts.
- Its aim: "the stability benefits of static linking with the sharing and upgrading benefits of dynamic linking" (`intro.tex`).

### 2.2 The dates [git]

- **March 2005.** Allen, Victor Luchangco and Sam Tobin-Hochstadt write "Encapsulated Upgradable Components". The chapter rests on it. We do not hold it.
- **2007-03-07.** David Chase, `e96cd8e2e7`: "Potemkin linker implementation. This 'linker' expects to find that Foo.fsi is exported by Foo.fss". The rule that an api is looked for under its own name starts here, as a stand-in, and still holds.
- **2007-08-03 or before.** The interface `FortressRepository`, "May be based on a file system, database, transient memory, etc.", first seen in a commit of Dan Smith's (`de42022544`).
- **2007-10.** Allen's first store of trees in files (`1575965224`).
- **2008-01 to 2009-05.** Chase's caches take its place. Jon Rafkind's graph of dependences comes in May 2008 (`955d73c3e9`) and has from the start a switch `link`, which also pulls in the components behind the apis. Sukyoung Ryu moves it all into `repository/` in June. Then Chase's dates, derived files and Java hashes (part 1).
- **2009-06-08.** Allen's mail to the team, "Proposal: Compound APIs"; the specification notes it (`Specification/basic/components/intro.tex:37`).
- **2009-06-12.** Ryu puts the syntax into the parser, for apis **and for components**: `component Gary comprises { Ralph, Blargh } end` (`f051639e92`).
- **2009-06-16.** Allen, `JavaDBRepository` (`2071877f3e`).
- **2009-06-19 to 07-20.** Allen, compound apis: `CompoundApiChecker`, `ApiLinker`, `ExportExpander`. The last message on them: "Threaded through dependencies properly, so that compound APIs work as advertised. Finally!" (`80bd349a2a`).
- **2009-08-14.** Allen, `HygienicRenamer` (`824569ffb8`).
- **2009-09-01.** Allen's last step: a method of the graph that would add a compound component's parts (`fbeca1a030`). Nothing calls it.
- **2009-11-09.** Ryu's list of what is not yet done names "compound APIs check" and "components linking" (`61e28a78c4`).
- **2011-04-07.** The paper "Implementing Fully Modular, Statically Typed, Symmetric Multimethod Dispatch" enters the tree, by Steele, Chase, Allen, Luchangco and Ryu. It has a section "Linking and Final Assembly".
- **2012-01-19.** Jean-Baptiste Tristan, "Experimental prototype for a component system" (`8267d2d088`): twelve scripts in `bin/comp/`, a block in the code generation phase that fills the store, and a class that changes names in class files. Three hours later the block is a comment (`22a5f0ca9b`).
- **2012-01-27 to 02-03.** The commits signed "Tristan King" build the linker of today, `linker/`: a table of which component implements which api. It ends with "TODO: generation of aliases".

**Two names, perhaps one person** [inferred]. "Tristan King" commits on the evening of 19 January "Removed the code **I** added to the Instantiating class loader". Jean-Baptiste Tristan had added that code the same afternoon. The commits under the second name begin where those under the first end. `research/authorship.md` holds them as two.

**What stopped it.** No commit says why. Allen's work turned to tests of the new compiler from September 2009 on, and to the coercions between number types in January 2010. The linker of 2012 came half a year before the project ended. That the compiler itself took the time is my inference.

### 2.3 The pieces together

One idea runs through three of the pieces, made by different hands in different years. *Until the link, code speaks of the api. At the link, the api's name gives way to the name of the component that implements it.*

- **2009, on the program's tree:** `HygienicRenamer` turns `Greeter.greet` into `Gary?Greeter?greet`.
- **2011, on paper:** each name of the form `$A$...`, A an api, becomes `D$...`, D "the implementing component" (`Papers/Dispatch/body.tick`, "Linking and Final Assembly").
- **2012, on class files:** `ClassRewriter` replaces the string `Greeter` by `Ralph`.

So the whole had these parts:

1. a language for apis made of apis: **there, and works**;
2. a language for components made of components: **the syntax is there**, with nothing behind it;
3. names that cannot clash inside a compound component: **sketched**;
4. the merge of the parts into one component: **never written**;
5. a link that chooses the implementation: **there, for functions**;
6. a store of components that do not change: **a prototype in scripts**;
7. a database under the store: **the door only**;
8. `hide`, a check that an upgrade is allowed, export to a file, and an api by which a program handles components: **text only**.

**New since the review of 2026-11-16.** It says that no source of the team tells how multiple dispatch crosses a link. The dispatch paper does: each component is compiled alone, from apis; the link then renames, and gives each object a copy of the method bodies that it inherits, "even if that inherited definition is in another component". The paper leaves out only the bundling: "mechanisms for bundling a set of components into a single larger component ... recursively", "beyond the scope of this paper" (`body.tick`, section "Components and APIs"). The review also misses the syntax of `f051639e92` and the scripts of `bin/comp/`.

**A later relative**, from general knowledge and not from this tree: Scott Kilpatrick, who worked on the Fortress type checker, later designed Backpack for Haskell, with Derek Dreyer, Simon Peyton Jones and Simon Marlow (2014). There, packages with holes, described by interfaces, are joined by a link step. It is close to what Fortress wanted.

## 3. Each piece apart

### 3.1 `HygienicRenamer.scala` (Allen, 2009-08-14, 293 lines)

- **The idea.** Take one part of a compound component. Give each of its names a new one that says where it stands. Then all parts can be poured into one component, and two private `helper`s do not clash.
- **The rule**, by its code: a name that Gary exports stays. A name that one part gives to another becomes `Gary?Greeter?greet`. A private name becomes `Gary?Ralph?helper`.
- **How far it got** [run: `evidence/renamer.txt`]. Asked for one name at a time, it gives the right one where a name is *used*. Where the name is *declared*, it leaves it alone, so the two would no longer match. Operators are "TODO". And its walk over the program never asks for a new name at all: the tree that comes out is the tree that went in. About 170 of its lines are a generated copy of the general walk, laid out, it seems, for the calls to be put in [inferred]. In 2011 Justin Hilburn wrote: "I conjecture HygenicRenamer is wrong but I can't tell" (`c29c1bf6e1`).
- **Elsewhere in the tree?** No. Tristan's store has no such step, and fails for the lack of it (3.6).
- **Our map says "finished, unwired"** (`coordinator/map/dormant-code.md:232`). That is wrong: it is a sketch with a good rule in it.

### 3.2 `JavaDBRepository.java` (Allen, 2009-06-16, 246 lines)

- **The idea.** Another store behind the same interface: a database in place of files. The comments call it "the resident fortress", the specification's own words.
- **How far it got** [run: `evidence/javadb.txt`]. It connects, makes a database folder of 1.8 MB, and disconnects, on today's Java, with the Derby database that the team keeps in `third_party/javadb/`. Every question about apis or components throws "not supported". The interface stands in it as comments, beside a piece of a tutorial on wish lists. There is no table, so nothing says how a component was to lie in it.
- **Elsewhere?** The idea that the store can be exchanged stands in `FortressRepository`. That it be a database stands nowhere else.

### 3.3 `CompoundApiChecker`, `ApiLinker`, `ExportExpander` (Allen, June and July 2009)

- **The idea.** One big api made of small ones: `api A1 comprises { A2, A3 } end`. A program imports the big one. A component that exports the big one exports the small ones too, and the other way round.
- **How far they got.** They are in use: called by the index builder, the checker and the name binder. The team's test `compiler_tests/Compiled5.ar.test` uses them. I linked and ran it: it prints 1 [run].
- **Small loose ends** [code]. The checker tests only that the parts exist. `ExportExpander` works out a list without duplicates and then does not use it.
- **Elsewhere?** This is the living copy.

### 3.4 `linker/` (signed Tristan King, January and February 2012)

- **The idea.** The user says which component implements an api, for everybody (`alink`) or for one component (`clink`). The link writes the choice into the class files.
- **It works, for functions** [run: `evidence/linker.txt`, 2 and 3]. `Blargh` got its greeting from Ralph and `Second` from Rita, two implementations of one api side by side in one folder, with no change to a source.
- **Where it stops** [run]:
  - an object or a trait of the api is not renamed: `NoClassDefFoundError: Colors$Red`;
  - a program edited and linked a second time loses its link.
- **Elsewhere?** This is the living copy. It is also the start on R-320, an api implemented by a component of another name.

### 3.5 The syntax `component Gary comprises { ... }` (Ryu, 2009-06-12)

The parser takes it. `fortress compile Gary.fss` then exits 0 and writes an empty class. It looks for none of the parts: `comprises { Nobody, Nowhere }` passes too. With an `export` in it, the compile stops, since the first reading of the file drops the exports [run: `evidence/linker.txt`, 6].

### 3.6 `bin/comp/`: the store of January 2012

- **The idea.** Each component is a folder: its code, its imports, its exports, its constituents, its links, and the commands that made it. A compound component's folder holds its parts' folders. No command changes a component that is there, but for `frun`, which writes the chosen names into its code.
- **How far it got.** With three small changes it runs on today's compiler (`evidence/component-system.patch`): the block that fills the folders is no comment any more; one script names a class by its name of today; one script leaves a loop in a way that today's shell takes.
- **What ran** [run: `evidence/component-system.txt`], beside the specification's own example:
  - `fcompile`: a second compile under a taken name is refused.
  - `flink`: Gary, with its own copies. Two parts that export the same api are refused, as the text asks [the refusal: code].
  - `frun`: a component that still imports something does not run.
  - `fupgrade`: it makes a new component with another Ralph, or with Rita. The old Gary still runs as before.
  - `fextract`: it takes a part out again.
  - `fconstrain`: the component stops exporting an api.
  - `fhide` is an empty file.
- **What it lacks** [run]. Mona is linked with the old Ralph, Lisa with a new one, and both go into one program. By the text, each keeps its own. The store does hold both. But the folder with the code to run has room for one file `Ralph.class`, and the later copy wins: both print "The new Ralph says". **This is the exact gap that Allen's names were to close.**
- **Elsewhere?** No. `linker/`, two weeks later, took over the renaming of class files and the table. The compound component, the copies and the upgrade were left behind. So by P-210 the scripts are not a draft whose idea lives on.

### 3.7 The four files of our repair

Part 1.4.

## 4. What it would mean to finish

Sizes are rungs and my judgement; nothing was built to test them. Part 2.3 lists the parts.

**A. An api implemented by a component of another name (R-320): 1.**

- *Needs:* the types renamed as the functions are, in every string of a class file that holds the api's name; the linker's notes on a jar moved into our repair's fingerprint; and a search for the component that exports an api. If exactly one does, take it. If two do, ask, or go by an order of preference, as the text has it (`basic.tex`, "a list of components that implements it, in order of preference").
- *Gives a program:* it may name its files as it likes, as in the team's own paper, where `QuuxGeometry` exports `Geometry`.
- *Gives us:* one program run with two implementations of an api, with no change to the program. That is a clean way to compare two array stores, or a mock beside the real thing.
- The table of who implements what must leave the caches folder, which the build empties.

**B. Components made of components: 1.5 more.** Three ways, by where the names change:

- *B1. In the class files (Tristan's way).* Each class name starts with its component's name, so only that beginning must change, `Ralph` to `Gary?Ralph` [seen in the class files of a small program]. The long names of generic instances hold such names inside them, and must follow. No component is compiled again. The parts stay apart, so the compiler learns nothing across them.
- *B2. In the program's tree (Allen's way).* All parts become one component, which is then checked and compiled. It costs a compile at each link. It gives the most: the compiler sees all the code, so a value's layout and a small function's body can cross what were borders. It needs the rule for declarations, operators, types, the calls put into the walk, and the merge that was never written. 2 to 3, not 1.5.
- *B3. While the classes load.* Nothing on the disk changes, and a compound component is a short list of its parts. The class loader is ours to change, and already makes classes from templates by putting names in. Tristan wrote a first line of this, "Renaming on the fly :-)", and took it out the same evening. It fits best with components that never change [inferred].
- Allen's **rule** for the names serves all three. The **tool** serves B2.
- *Gives a program:* the specification's `link` and `upgrade`, and a library that two parts of one program use in two versions.

**C. A store whose entries never change: 2 to 3, after our repair.**

- *Needs:* trees that hold no place on the disk (S5 of the caches review, 1.5); an entry named by the hash of its fingerprint; a table from names to entries; an entry removed when nothing names it.
- *Gives us:* the part that the daily work would feel. One gate builds the same library thirteen times today, by the caches review's count. That review reckons that sharing one library folder spares about eight of these, already with S5.
- It does not need A or B.

**D. A database under it: 1 to 1.5.**

- *Needs:* the interface that part 1.4 speaks of under `IO`; tables for components, apis, parts and names; and code that the JVM loads out of the database, or a copy of it in files, since `run` hands the JVM a list of jars.
- *Gives:* several things stored in one step, and questions such as "who exports `Greeter`?". Files with fingerprints and renames give the first already, and a small index gives the second.
- *A price:* Derby inside a program lets one JVM at a time open a database [general knowledge, not tried]. Our gate runs several at once.

**E. The other commands: 1 to 1.5, after B.** `hide`, `extract` to a file, `install`, and `Upgradable`, by which a component says which upgrades it takes. The conditions are written out in the text.

**What the work of today must not foreclose**

- *Class names keep the component's name at the front*, made in one place, `NamingCzar`. The unboxing work will make new names; they must follow.
- *One component learns about another only through the repository*, which asks the linker who implements an api. Our repair's second half does this. Each such fact is recorded, so choosing another implementation leads to a new compile and not to a wrong program.
- *Checking a component needs apis alone.* This holds today (F-588). It is what makes a late choice possible at all.
- *A fingerprint names no place on the disk.* Our repair keeps to that.
- *The user's choices are not kept among things that may be deleted.*
- *The pieces stay:* `bin/comp/`, `linker_tests/`, the commented block in `CodeGenerationPhase.java`, `addComponentComprisesDependencies`, the syntax. At the switch-over the script `finit` must name the one library.

**The ways, with what each keeps of the team's**

- *Leave it as it is, for now.* All pieces stay. Keep the list above in view.
- *A alone.* Keeps and finishes `linker/`.
- *A, then B1 or B3.* Keeps Tristan's store and Allen's rule for the names. Allen's walk is not used.
- *A, then B2.* Keeps Allen's plan whole, and the compiler gains most.
- *C first.* Serves the gate. Keeps the specification's idea of entries that never change, and Chase's hash of what was read as their name.
- *D.* Finishes Allen's door. It can come last, under any of these, if the store has an interface.

## 5. Hand-overs

**What was run.** Two worktrees of mine, both at `54323c51ee`: `/home/user/fortress-harvest`, with our repair's seven patches, and `/home/user/fortress-vase`, with `evidence/component-system.patch`. No suite. My first linker runs, about two minutes, wrote into the main tree's own caches folder by mistake, through a symbolic link. I put the folder back to its state of before, file by file, and compared it with a copy made earlier: no difference.

**Defects.** Three draft rows, `evidence/draft-rows.txt`, each shown by a run; `ledger.py check` names only the missing number:

1. a compound component compiles to nothing, exit 0, its parts not looked for (3. Traits, objects and components, beside R-1225);
2. a program linked through the table, edited and linked again, dies at the run (beside R-320; with our repair's patches too);
3. the linker renames functions alone, not an api's objects and traits (beside R-320).

Read in the code, and no run shows it: `ClassRewriter.UTF16toMUTF8` masks with `0x70c` where the form of two bytes needs `0x7c0` (`linker/ClassRewriter.java`), so a component's name with a letter such as "é" would be written wrong.

For run 2: `patches/0004` does not apply on `main` any more (part 1.8).

**Entries and rows that this changes**

- R-1225 says that no class builds a compound component. True of the classes; `bin/comp/flink` builds one, and does not run today without the patch above. R-1033, R-1223 and R-1224 want the same sibling: `fupgrade`, `fextract`, `fconstrain`.
- F-22 and R-320: `alink` and `clink` do link an api to a component of another name, for functions, and not for objects and traits.
- `coordinator/map/dormant-code.md`: line 232, "finished, unwired", is wrong (3.1). The scripts of `bin/comp/` have no line there; they are a sketch that runs, whose idea lives nowhere else.
- `reviews/fortresses-intent-2026-11-16.md`, "What no source of the team in this repository describes": the dispatch paper describes how dispatch crosses a link (2.3).
- `research/authorship.md`: Jean-Baptiste Tristan and Tristan King (2.2).
- `reviews/architecture-debt-2026-12-22/RANKED.md:327` lists `HygienicRenamer` and `JavaDBRepository` as code to delete. It was written before P-210.

**Decisions**, mine: I read "the pieces together" to take in `bin/comp/` and the paper's section, which the brief does not name, since the pieces make no whole without them. I committed the two worktrees' changes nowhere.

**For FACTS**

1. *The scripts of `bin/comp/` hold a working prototype of the specification's store: compile, link into a compound component, run, upgrade, extract, constrain.* Limits: only with `component-system.patch`; simple components with functions; two versions of one component in one program clash. The choice that a worker would get wrong: that nothing of the store was ever built, or that `linker/` took its place. Evidence: `evidence/component-system.sh`, run at `54323c51ee`. Detail: 3.6.
2. *`HygienicRenamer.walk` returns the tree that it was given.* The choice: taking it for a finished tool that only needs a caller. Evidence: `evidence/renamer.txt`. Detail: 3.1.
3. *`tlink alink` and `clink` link functions of an api to a component of another name, on the compiled path; types are not renamed.* It belongs to F-22. Evidence: `evidence/linker.sh`. Detail: 3.4.

**Sentences of the specification made false:** none.

**Commands.** `T=<built tree> X=<scratch folder> evidence/linker.sh`, and `component-system.sh` in the same way; both write into that tree's own caches. `evidence/two-ways.sh TREE CACHES` keeps to a private folder. `contents-by-date.sh PATH` and `string-by-date.sh PATH STRING` find who wrote something, past the cut links of the history.

**Rule for the skills.** A scratch `FORTRESS_HOME` made of symbolic links does not keep a run out of the linked tree's caches: Java follows the links. Set `FORTRESS_CACHES` too.

**Questions for the curator:** none that must be answered now. The choice among the ways of part 4 is theirs, with no date. For run 2, the choice is part 1.8.
