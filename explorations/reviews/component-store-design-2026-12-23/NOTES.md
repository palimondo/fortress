<!-- The disk caches designed from the original team's own design, a store of components that never change (the specification's "fortress"): each choice with its place in the team's code or text, the gaps and what is put there, the ways to finish it, and its first part as patches with tests. Working notes for whoever compares this with the revival's repair (`perf-probes/disk-cache-record/`), written 2026-12-23 by an Opus worker, for P-210. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# A store of components, finished from the team's design: working notes

"Entry": what the store keeps for one unit, its tree and, for a component, its code (a jar). "Fingerprint": the file beside an entry that lists what the entry was made from. "Frozen": `Specification-1.0-frozen/`, the team's last text; chapter 2 of `Specification/` was cut where the tree does not do what it says (P-179), and the cut sentences hold half of the store's rules. The two earlier reports cite the revised chapter 2, not the frozen one.

## 1. The team's design

| the question | the team's answer | where |
|---|---|---|
| what is an entry | a component or an api. "Components and APIs are immutable objects." "they are stateless; once constructed, they are never modified" | `Specification/basic/components/overview.tex:67`; frozen `preliminaries/overview.tex:404-405` |
| what does it hold | its imports, exports, constituents, links, the commands that made it, its code | the block "John Experiment", `compiler/phases/CodeGenerationPhase.java:124-176`; `bin/comp/flink` |
| | taken out to a file, "all the APIs it refers to (and, transitively, all APIs they refer to) and all constituent components" | `basic.tex:455-459` |
| | its source, if wanted, "without the possibility that source code would not be synchronized with compiled code, as can happen in conventional programming models where compiled code is stored in nonencapsulated object files" | `advanced-lib/components.tex:49-56` |
| how is it named | a name, a vendor, "the name of the fortress it is compiled on", and a time stamp; "Every timestamp issued by a fortress must be unique" | `apis.tex:216-226` |
| what does a name mean | "A fortress maps names to components". A new component of the same name "shadows the old one" | `overview.tex:68`; frozen `overview.tex:169-170` |
| when is a new one made | at each `compile`, which "produces a new component object". No date is asked. The script does the same: `touch $1 ; fortress compile $1` | `basic.tex:33-36`; `bin/comp/fcompile` |
| | `run FILE`: "If the source file is newer, the program is recompiled before execution" | frozen `overview.tex:132-134` |
| what does a check read | "only information in that API or component plus information imported from APIs" | `Papers/Dispatch/body.tick:2093-2096`; `GraphRepository.java:673` |
| when do parts meet | at the link, "a linking step that binds multiple components into a single program"; "verifying that every API used by the program has an implementing component" | `body.tick:2097`, `:721-724` |
| what does a changed part do to a linked program | nothing. "Conceptually, Gary contains its own copies ... not corrupted by actions on other components." `upgrade` makes a new one | frozen `overview.tex:380-390`, `:392-409`; `basic.tex:401-410` |
| are the copies shared | "implementations are expected to share common constituents when possible". "Because components are immutable, these two interpretations are semantically indistinguishable" | `overview.tex:52-53`; `basic.tex:409-410` |
| who uses one store | "a single fortress holds all the components of a user, or group of users sharing programs and libraries" | frozen `overview.tex:92-93` |
| an api that changes | "API compilation does not shadow existing elements". A second api of a name is an error; first remove every component that refers to it, then `removeApi` | frozen `overview.tex:285-292`, Eric Allen's note at `:27` |
| | `installAPI` over an api that is there: "the definitions must match exactly, or an exception is thrown" | `basic.tex:553-556` |
| what is it built on | "a persistent object database stored in a file system, with fortress operations being implemented as scripts that manipulate this database" | `overview.tex:76-78` |
| where does the code ask | one interface, "May be based on a file system, database, transient memory, etc." | `repository/FortressRepository.java` |

In the code there is a second design, the caches (Chase, on Rafkind's graph): a memory in front of the disk (`DerivedFiles`), a way to read and write that says nothing of files (`IO`), a unit known by its name and one thing more (`PathTaggedApiName`), and, where a date says nothing, "a hashcode of the last-seen build, and if it does not match, then assume stale" (`GraphRepository.java`, `OutOfDateVisitor`).

**Where the team changed its mind**

- 1.0 (2008) cut the store down to "a hidden persistent cache"; the draft of 2009 has both texts side by side.
- Two components of one name: forbidden (`apis.tex:210`, and `fcompile` refuses), or the new one shadows (frozen `overview.tex:169`). Chapter 2 is the later and the more used rule. Taken: shadows.
- The linker of 2012 writes the choice of a part into the jar in place and keeps a history of what it replaced (`linker/Linker.java:213-269`); two weeks before, `flink` made a new component. Taken: a new one.

## 2. The gaps, and what is put there

1. **The unique time stamp becomes the hash of the fingerprint.** The team names an entry by when and where it was made. The hash of all that it was made from says the same thing and one more: two compiles of the same text against the same apis give the same component, so nothing is compiled twice and nothing has to be judged. This is what lets "implementations share common constituents". The "name of the fortress it is compiled on" is in the hash as the compiler's stamp, the library and the switches.
2. **When is a `compile` needless?** Never, by the text; the caches were made to spare it. Put there: if the store holds an entry of that name, that is the component. There is no question "is it still good?" any more: an entry is there or it is not.
3. **What is put into the store?** The text knows only finished components. Taken literally: a command that stops at an earlier phase (`typecheck`, `disambiguate`, `grammar`, `desugar`) puts nothing there. It may use what is there.
4. **An edited api.** The team's rule, error until every user is removed, cannot be lived with while a library is written. Put there: the new api is another entry, beside the old. Whoever is compiled now is compiled against the new one; whoever was linked before keeps the old one with its code. The team's own condition, that the definitions of one api "match exactly" in one program, then belongs to the link. A `link` makes that so by itself, since it takes every part from the sources as they are.
5. **A killed run.** The text is silent, and the scripts leave half a folder, whose name `fcompile` then refuses for ever. Put there: an entry is written under another name and renamed.
6. **Java classes** are outside the text. Chase's hash of a class's public methods goes into the fingerprint, with the methods' names, which it left out.
7. **Facts of another component's inside** (the numerals; later native operations and value layouts). By the team's text no compile sees them, and the only place for them is behind the link: hiding an api permits "significant cross-component optimization" (`advanced.tex:26`). Today's code generator takes them at the compile. See section 3, way C.
8. **What goes away.** "uninstall ... removes the top-level binding"; the text does not say when an entry that nothing names is deleted. Put there: a new entry of a unit drops that unit's older ones, but for the last few and for the parts of a linked program.
9. **How a running program finds its parts.** The text: a reference goes to the enclosing component. Put there: a list of the parts' entries, which becomes the class path.

## 3. The ways to finish it, small to large

**A. The store under today's commands.** `compile`, `link`, `run` and `walk` stay as they are typed. Entries never change and are named by content; the folder `bytecode_cache` becomes the map from names to code; a program that was linked keeps its parts.
- *The user sees:* `compile` makes what `run` runs, whatever happened before. A text changed back costs nothing. A linked program goes on running when a library changes under it, until it is linked again. `touch` compiles nothing.
- *Of the team's code:* the graph, the interface `FortressRepository`, Chase's `DerivedFiles`, `IO`, `IOAst` and the tagged name stay and serve every kind of entry; his Java hash is finished; the linker makes a new component instead of changing one. What goes is the judging by dates (`OutOfDateVisitor`) and the files `depends/`, whose idea is the fingerprint.
- *Size:* built here; section 5.

**B. The store with its own commands**, after A: `link Gary from Ralph with Blargh`, `upgrade`, `remove`, `extract`, `constrain`, `hide`. Tristan's scripts are finished on A's entries: a compound component is a list of parts, as A's linked program already is, with a name of its own.
- *Needs:* the types of an api renamed with its functions (R-1685); Allen's rule for names, `Gary?Ralph?helper`, so that two versions of one component fit into one program; the conditions of `upgrade` (`basic.tex:344-398`).
- *Size:* 1 + 1.5 + 1, as `repository-harvest-2026-12-23/REPORT.md`, part 4, counts A, B and E. Nothing here changes that count but one thing: the copies need no merge, since the parts are already separate entries.

**C. Code made at the link**, after A, before or without B: `compile` checks and publishes; `link` makes the code, with the parts' insides in sight, and names it by its parts.
- *It is the team's text taken whole* (gap 7), and the one way in which a fact of another component can never be older than the component: they are chosen together.
- *Needs:* the check and the code generation as two commands inside one (the facts series already splits the phases there); `run` of a program that was only compiled links it first; the library linked once, as one entry.
- *Size:* 1.5 to 2, my judgement. Its cost at work: code is made again for each program after any edit of the library's bodies, not only after one that changes a fact; the check is not.

**Picked: A.** It works by itself, it ends the faults, B and C both start from its entries, and neither has to undo any of it.

## 4. The two later needs

**One library for many work folders.** Two things kept an entry in its folder: its name held the source's path, and its tree held the path in each position. The name is by content now. The tree writes a file of its own checkout by its place in it (`$TREE/Library/...`), in one line of `nodes_util/Span.java` and one of `Unprinter.java`. Run: a second worktree with a build of its own from the same sources has the same stamp, and over the first one's folder it compiled, linked and walked a program with nothing of the library made again (section 6). Entries that differ lie side by side, so work folders with different libraries do not disturb each other. *Not built:* a map of names for each work folder over one common store; today both share the map, so two folders that compile programs of one name shadow each other, as the text says. And a common store needs to know every map before it drops an entry.

**Facts of one component in the code of another (the unboxing).** In A they are asked and answered by the facts series that exists already (`perf-probes/component-summary/`), and each answer goes into the name of the code: another answer, another entry. A linked program runs with the very parts that its code was made against, so a layout and its library cannot part. A program that was only compiled runs with what the names mean now, as today; there a changed layout must be refused or linked anew before the run. That check is not built. C ends it.
