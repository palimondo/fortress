The `fortress-repo` skill is in line with climb batch 46's landing, in one commit that I did not push. I ran no build and no Fortress program. The grounds are the entries, the rows and the code that I read.

## The commit

`bc7448f2fb`, "fortress-repo: climb batch 46's landing, the parts' false sentences brought in line". It holds eight files of the skill and their lines in `sources.md`. `compiler.md` went from 58,783 to 56,872 bytes, and `build-and-caches.md` from 14,970 to 14,730. The lint's remaining hits are long sentences, sentences that open with "So", and "an edit of". I kept these.

## Each sentence changed

**`SKILL.md`, "The caches"**

- **What a run does first.** The text did not say that a run compares anything. New: "`fortress run` first compares the jars of either program, and refuses the program if they were not made for each other." Ground: F-673, F-629.
- **The pointer to `build-and-caches.md`.** It promised to say when the build empties the caches, and the build empties none. New: "`references/build-and-caches.md` says what to make again after an edit." Ground: F-100.

**`references/build-and-caches.md`**

- **"Before you believe a result".** The text said that `fortress run` compares nothing. New: "It reads no source. It compares the program's jars, the library's too, only with each other. If they were made by different builds, or saw different texts of an api, for example, it refuses the program (F-673)." It keeps the warning that a failed compile leaves the last good code, which a run uses "where it still fits". Ground: F-673.
- **"After an edit".** The bullet on joined jars and emptied caches is cut, since neither happens. Ground: F-100, F-673.
- **"The caches".** The line on a stamp file in each caches folder is cut, since no folder has one. Ground: F-100.
- **"The library order".** The text named a message that no build prints any more. New: "They need it in a tree whose caches are empty or hold only another build's library, and after the edits that the table above gives." Ground: F-100.
- **"Building".** The text said that the build empties the caches by a stamp. New: "It empties no caches folder, so a folder can hold the code of several builds." The bullet goes on that each entry's name holds the build, that a run refuses the older code, and that a library jar in a folder does not show that it is this build's. Ground: F-100, F-589, P-211.
- **"Building", a new bullet.** "`library-build.sh` takes the names of another build's programs out of `bytecode_cache/`. A run of such a program prints "Could not load P" until you `link` it again." Ground: F-100 and the script.
- **"Building", `ant cleanCache`.** The text spoke of the folders' stamp. New: "`ant cleanCache` deletes `default_repository/caches` and `default_repository/caches-one`." Ground: `build.xml`.
- **"Symptoms of a skipped step".** The text said that the run stops in its midst with an error of the JVM. New: "After an edit of an api or of the implementation, or without a library jar, it stops before the program's first statement: 'The parts of P do not fit together, so it is not run.' The message names what does not fit." Also new: "A program that is refused right after its link shows a defect." The sentences on the bootstrap stubs are cut, since such a run is refused now. Ground: F-673, F-449.

**`references/worktrees.md`**

- **"Ask the base build what the old code did".** "and empties the caches twice" is cut. The two builds stay. Ground: F-100.
- **"Finding or building a base build".** The presence of the two library jars counted as proof of a built base. Two agents of the batch were misled by that. New: "both jars are of its present build, since a build leaves older ones in place." The part then says which line of which file shows it. Ground: F-100 and the check in `seed-worktree.sh`. I saw the line in the main checkout.
- **"Seeding a worktree", exit code 2.** It gains the case that the base's prelude jars are another build's. Ground: `seed-worktree.sh`.
- **The same section, no warning.** The text said that the build keeps the seeded caches. New: "Without the warning, your first `ant compileAll` keeps the seeded build, so the entries of the seeded caches still serve." Ground: F-404.

**`references/tests-running.md`**

- **Two places said that a build empties the folder.** New: "the library in `default_repository/caches` is then an older build's", and "the jars there are an older build's: run the library order first". The step is the same. Ground: F-100.

**`references/compiler.md`**

- **The term "distance stage".** It said that every step runs whatever the earlier ones report. New: it "prints in a table each error that a step of the check finds, also those that a programmer is not shown". Ground: F-42, F-53. The list did not have this one.
- **"What each path has of its own", number natives.** The bullet is cut: both paths call the same helpers for numbers. Ground: F-32. The orientation's admission found it, and the list did not have it.
- **The same section, inherited methods.** The text named three kinds of call that run the less specific body. All three are repaired. New: "One plan, `compiler/codegen/ClassPlan.java`, says which methods the class holds, those of the later supertraits too, and what each runs. So a call through any supertrait runs the declaration that the type provides, also a generic one (F-455)." Ground: F-455; R-1464, closed.
- **"What the compiled path cannot compile yet", varargs.** The text said that the compile stops with an exception. It refuses two forms with a message, and the part gives both. Ground: R-1086, R-1228.
- **The same section, `override`.** Both refusals with static parameters are gone. New: "An `override` between a varargs method and one without the same varargs parameter: 'Can't compile an override of or by a varargs method yet, …' (ledger R-1725)." Ground: R-1725; R-1106 and R-1230, closed.
- **The same section, type assumptions.** The call at a generic trait runs now, but for a tuple type as the static argument. New: "a call, at an assumption of a generic trait at a tuple type, of a method whose parameter has the trait's type parameter, …". Ground: R-1801; R-1088, closed.
- **"Traps of the compiled path".** Two bullets are cut, since both kinds of program run: the generic operator applied to a pair, and the `atomic`, `try` and `label` blocks as arguments. Ground: R-1056, R-322 and R-526, closed; F-674.
- **The same section, a new bullet.** It explains the message 'A defect of the compiler, found in the tree that the type check left': "the phase that the message names, or one before it, wrote a wrong node of the syntax tree. The repair belongs there, and not in the program or the code generator (F-665)."
- **"What the code generator does", numerals.** The text said that an imported component is initialized at its first use. New: "The runtime initializes the class of each component that the program uses, an imported one too, before `run()`, in one task (F-348)." And of a coercion that raises there: "no `try` in the program catches it". Ground: F-348; R-1797, closed.
- **The same section, `ManglingClassWriter`.** Two places named the wrong folder. It is in `runtimeSystem/`. Ground: F-521, F-670.
- **"Natives", how a body is bound.** The text told of a rewrite that is gone. It now says that the body is a node of the tree on both paths, that both choose the helper over one table, `compiler/NativeTypes.java`, and that no value is converted. Ground: F-298, F-666.
- **"Natives", where a compile stops.** The list now has a string that names no helper, a type that no Java type carries, and a helper with no overload that fits. For a string outside the package it separates the two libraries: against the one library the compile accepts it, and the call stops the run. Ground: F-666, R-1850.
- **"Natives", which commands check.** New: "`desugar`, `typecheck` and `compile` check a binding. `parse`, `api`, `disambiguate` and `grammar` do not". Ground: F-298.
- **"Natives", the two stages.** The points on varargs and on grammars are gone. Ground: F-298; R-849, closed.
- **"Natives", why a signed helper is accepted.** The text explained it by the rewrite. New: "one Java type carries several Fortress types, `int` seven of them and `long` two. The table sets types against each other, and does not know for which of them a helper computes." Ground: F-308.
- **"Natives", an overloaded helper.** The paragraph on the missing transfer is cut. Ground: R-885, closed.
- **"Natives", the wrapper generator.** The part now separates what the generator skips, what stops a compile, and what an `import java` refuses sooner. The count and distance stages pass a binding to a class such as `systemOps`, and "only a compile stops at it". Ground: F-106, R-368 and the code.
- **"The count stage".** The text said that the checker stops at the first stage with errors. New: "The checker goes on after an error, to the later steps of an api or component, and from the apis to the component. Only an error of the type hierarchy, as a cycle or an unknown type, ends the check of its api or component." And: "So the count holds the errors of all steps, as a programmer is shown them." Ground: F-42, F-53.
- **The same section, `#crash`.** New: "the first crash of a step, or of the type check on one declaration, that the run survived, or `none`". Ground: the header of `checker-count/run.sh`.

**`references/interpreter.md`, "Natives"**

- **The table.** `JavaString` is gone, `String` is carried as a result alone, and `FlatString` anywhere. Ground: F-322, F-666.
- **A program's own type of a library type's name.** The text said that walk accepts a parameter of it and passes a wrong text. New: "A program's own type of such a name, as its own `FlatString`, is carried nowhere (F-666)." Ground: R-877, closed.
- **The messages.** 'builtinPrimitive names no static helper: …' stands in place of two that are gone. Of several overloads that fit, walk binds the one that takes the least. Ground: F-666.
- **The trap of `String`.** It holds for a glue class alone. New: "A helper bound so is refused (F-322)." Ground: R-846, F-322. I also cut line numbers that had moved.
- **The sentence on `import java`.** The remark on the compiled path's generated import is cut, since a binding makes none. Ground: F-298. The list did not have it.

**The other parts**

- **`library.md`, the bullet on `Index`.** New: "The compiled run time does not know this yet: a `typecase` or a dispatch on the value does not take such a tuple for an `Index` (ledger R-1853)." Ground: F-278, R-1853.
- **`tests-writing.md`, "Writing an `XXX` test".** Two examples had been promoted. The new ones are `XXXThrowInFunctionResultTuple.test`, and the pair `XXXIntersectionClosureResult.test` with `IntersectionClosureResultLink.test`. Ground: R-526 and R-1421, closed.
- **`sources.md`.** One line maps the old entry numbers to the new ones for all older lines. I mended in place only three lines that still serve.

## The orientation and the changed decisions

- No section was installed and none was held, since the admission admitted no entry. `revival-changes.md` is unchanged.
- No sentence of `fortress-repo` rests on the old words of the changed decisions. P-39's change also shows in the coordinator skill (below).

## What was already true, or not placed

- **`revival-changes.md`, "a tuple of `Index` types is an `Index`".** I left it. It states the rule, and the admission judged it not false.
- **The two paragraphs of `interpreter.md` after the first message** hold as they stand, as the list says.
- **`seed-worktree.sh` copies `build-one`, and why.** I added nothing. The script's own comment says it, and the skill forbids a copy by hand.

## Choices, and what else was possible

- **The check of a base build.** The list names `library-build.sh`, run in the base. I took the line in the fingerprint file instead, since it only reads. The same part forbids runs that write into a base build's caches.
- **The new line on 'A defect of the compiler'.** I took it because the part is meant to be searched by message. The other rules of the rungs I only list below, since the coordinator judges new rules.
- **The one dispatch case that is left (R-1821).** The part does not name it, by the rule that a defect is fixed and not taught.

## For the coordinator

**Another skill's false sentence.** `coordinator`, `references/batch.md:68`, says that the checker count "stops in each unit at the first stage that fails". It goes on now (F-42, P-39).

**Rows with no sentence in the skill, to plan their fix**

- Silent on the compiled path: R-1843, R-1257, R-1310, R-1810, R-1831, R-1264. Silent on both paths: R-1821, R-1809. Silent under walk: R-1840, R-1558.
- With an error: R-1803, a `case` inside a `case`, and R-1804, an ascription inside an ascription.
- R-1811: walk refuses a valid program where two methods become alike at an instance. The message table in `interpreter.md` reads that message as a broken rule of the program. A clause there would be defensible until the repair.

**New rules that I did not add**

- For whoever edits the compiler:
  - A new kind of node gets its rule in `TreeCheck`.
  - A new step of the check is a row in `StaticChecker.STAGES`.
  - An expression is compiled by `CodeGen.compile(e, Wanted...)`.
  - A run-time class names no class of the compiler (`RunTimeAloneJUTest`).
  - An edit of how a member is spelled also changes `LinkCheck.stamped`. I would take this one first, since nothing tells of the second place.
- P-212, the target for the checker's speed, beside P-148 in "The checker's time".
- Two builds are compared on one boot, in turns, by the least step of each run. This is about how agents measure.
- On writing the ledger: run a row's program on the merged code first, and search for a row by the claim's words. This is about how agents work.

**Faults of the data**

- One line says that some transfer helpers change the value. In the code none does: the one that makes a `Char` can raise `IntegerOverflow`, and the others return their argument.
- One line says that a public method with a `byte`, a `short` or an array stops the whole import. That holds for a written `import java`. For a binding, by the code, the wrapper generator skips such a method. No run shows it.
- F-404 can leave FACTS if you count the script's comment as its home.
- The quiz's key, case 11, still names two closed rows, as the admission says.
---
session 726eccc7-75f5-485e-8865-ffa29508fb0d turns 149 cache writes 334099 reads 5831933 output 54798 labels {'ephemeral_1h_input_tokens': 334053, 'ephemeral_5m_input_tokens': 0}
