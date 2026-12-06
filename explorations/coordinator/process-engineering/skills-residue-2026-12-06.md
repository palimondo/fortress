<!-- Whether the skills hold residue of the FACTS consolidation since 2026-11-24, a passage that rests on an entry or a claim that the record removed as changing nothing, traced from every removed, merged and split entry to the skill passages that rest on it, with the passages grounded on closed ledger rows and the sizes of the `fortress-repo` parts against the orientation budget. -->

# Skills residue after the FACTS consolidation, 2026-12-06

The curator's question (2026-12-06): FACTS was consolidated, and entries and claims that change nothing for a worker or the coordinator were removed. Does a skill passage rest on a fact that the record removed as changing nothing, so that the passage likely changes nothing either?

Read on `main` at `19e47a1bb`. Reading only: no skill was edited and no program was run. The classes are those of the brief: (a) a candidate cut, (b) a rule of work whose home is the skill, (c) a merged or split entry whose passage stands and whose `sources.md` line needs a repoint, (d) a passage that still changes a decision though its entry went.

## The answer

No skill passage rests on an entry or a claim that the record removed as changing nothing. Candidate cuts of class (a): **0**.

- The removals since 2026-11-24 that a skill passage rests on are rules of work, whose home the skill already is (class b).
- The merges and splits left every passage standing. Seven `fortress-repo` `sources.md` lines still name the old entry for the claim (class c).
- So the residue is in `sources.md`, not in the parts' text. The one exception is not a removal: `compiler.md:78` states a refusal that the entry which now owns the claim, F-268, no longer states (section 4).

Counts, by passage:

| Class | Passages |
|---|---|
| (a) candidate cut | 0 |
| (b) keep, the skill is the rule's home | 11 |
| (c) stands; its `sources.md` line needs a repoint | 7 |
| (c) stands; its line already repointed (3) or still right (1) | 4 |
| (d) keep, still changes a decision | 1 |

## 1. The FACTS changes since 2026-11-24

Source: every block of `explorations/coordinator/FACTS-history.md` dated 2026-11-24 or later whose kind is `removed`, `merged into`, `added, split off` or `split off, rewritten`. A script read the provenance lines. Checked against `git log --since=2026-11-24 -- explorations/coordinator/FACTS.md` (73 commits) and the count of entries:

- 339 at `69750f4c2`.
- 306 during the five chunk consolidations of 2026-11-24.
- 339 again at their restore, `d52210a04`, which left no block in the history.
- 331 at `HEAD`.

The 32 numbers gone since `d52210a04` are the 27 merged and the 5 removed below. The eleven `rewritten: R-N split` blocks of 2026-12-02 and 2026-12-04 only repoint ledger rows, and no entry changed its subject, so they are left out.

### Removed (5)

| Entry, its title before removal | Date | The history's reason | Kind of reason |
|---|---|---|---|
| F-415, "Under walk a native array's subscript checks its bounds and raises the library's `FailCalled` …" | 2026-11-30 | The curator's ruling: R-932 was not a defect, because the unchecked subscript is the team's design. The fix and its test were removed. | False after a ruling |
| F-300, "The type group's POPL 2019 paper, its technical report and the report's LaTeX sources are in `Papers/Variance/`." | 2026-12-04 | Not about the tree. `Papers/Variance/README.md` holds it, and INDEX and `reviews/popl2019-rules-map.md` lead a worker there. | Changes nothing: not a fact of the tree |
| F-66, "The checker-count stage's table, `gate/checker-count.txt`, lands with every batch …" | 2026-12-04 | The gate's procedure, held word for word by `coordinator/climb-batch-workflow.md`. Its claim 5, the three faults that turn the gate red, moved to F-53. P-39, the coordinator skill's `sources.md` and review-queue item 403 were repointed. | A procedure held elsewhere, one claim moved |
| F-112, "The test corpora cite the specification by file and section, never by line." | 2026-12-04 | A rule of citing, cut by the curator's rule of 2026-12-04 21:3x. | Rule of work, the skill its home |
| F-162, "Citing `Specification/library/apis/*.tex` as an independent standard is circular." | 2026-12-04 | A rule of citing, cut by the same rule. | Rule of work, the skill its home |

### Merged (27)

Where the history says that a claim was cut, not moved, the third column says so.

| Merged entry | Into | Claims cut, as the history gives them |
|---|---|---|
| F-412 (11-30) | F-282 | none: a list of one rung's export fixes, moved |
| F-413 (11-30) | F-380 | none: it restated F-380's rule |
| F-359 | F-388 | the design's history, its commits and authors, cut to the history |
| F-361 | F-379 | the probe's measures, cut to the history |
| F-121 | F-62 | claim 3 as F-251's and F-146's; claim 7's open question, with its default |
| F-244 | F-250 | claim 1 as a summary; R-775 (fixed); claim 7, a pointer |
| F-175 | F-171 | none |
| F-56 | F-87 | none |
| F-220 | F-228 | claim 2, as a copied gate value |
| F-248 | F-242 | claim 3 as false (R-21 fixed); claim 4 as F-253's |
| F-243 | F-242 | none |
| F-74 | F-341 | claim 5, history |
| F-304 | F-340 | none (its walk half is F-79's) |
| F-387 | F-363 | none |
| F-398 | F-369 | none (claims 1 and 2 to F-363) |
| F-54 | F-53 | "F-53 gives the last gate's total" |
| F-254 | F-370 | the history of one error |
| F-289 | F-111 | none |
| F-94 | F-227 | claims 1 and 2 |
| F-159 | F-229 | the probes' own declarations, as detail |
| F-330 | F-332 | line citations only |
| F-40 | F-129 | claims 1, 4 and 6, measurements of designs that were not built; claim 5 as F-301's |
| F-353 | F-396 | claims 8 and 10 as repeats; claim 6 as false on `main` |
| F-352 | F-396 | repeats |
| F-245 | F-281 | claims 1, 3 and 4, one run's history |
| F-292 | F-296 | claims 1 to 3, history |
| F-55 | F-73 | claim 4 as F-137's verdict (claim 5 moved to F-78) |

### Split (9)

| Kept | New | What moved to the new entry |
|---|---|---|
| F-144 | F-422 | the lift to `Maybe[\R\]`; `simpleJoin` and `lift` at `R` |
| F-362 | F-424 | the tracked parsers regenerated after a grammar edit |
| F-416 | F-425 | a `dim` without its `default` clause |
| F-84 | F-426 | `MatchFailure` unchecked |
| F-299 | F-427 | the string natives over `FlatString` beside an overload over `String` |
| F-308 | F-428 | the count of the bindings of `NN32`, `NN64` and `Char`, and the walk guards |
| F-281 | F-429 | an import adds an api's declarations to the overload set |
| F-315 | F-431 | the `test` and `override` modifiers. Claim 6, the refusal at `Bottom`, `Self` or an abbreviated type, went to F-268. |
| F-375 | F-432 | walk's check of value types |

### Rules of work cut from entries that keep their facts (8)

2026-12-04 21:44Z, commit `5c2a79bbc`, by the curator's rule of 2026-12-04 21:3x: F-17, F-53, F-107, F-156, F-163, F-203, F-317 and F-424. Their homes are in class (b).

## 2. How the passages were found

- **By number in `sources.md`.** Every `F-N` on a line of the three skills' `references/sources.md` was checked against the live numbers of `FACTS.md`. Within the window, only F-74 (`fortress-repo` `sources.md:1191`) and F-412 (`:1739`) are gone. The split entries kept their numbers, so every line that names one was read too.
- **By title in `sources.md`.** That file names many entries by their bold title (its header says so). Each quoted title on a line that holds "FACTS" was matched against the live titles. Then it was matched against every earlier title, both in `FACTS-history.md` and in `a74f5a2b7:explorations/coordinator/FACTS-history.md`, which holds the texts from before the numbering. One hit is inside the window: `sources.md:427` quotes F-55's title from before the numbering.
- **By number in the skills' own text.** `git grep -n 'F-[0-9]' -- .claude/skills`, outside `sources.md`, gives F-32 (`interpreter.md:112`), F-321 (`compiler.md:123`), F-378 (`compiler.md:129`) and F-234 (coordinator `road.md:17`), and the format examples F-87, F-878 and F-59. All are live. None is among the changed entries, and each still states what its passage takes from it.
- **By substance.** I took the backticked names, test names and quoted messages of each removed and merged entry's last line. I did the same for every entry with history since 2026-11-24 (335), keeping only the tokens of its earlier line that no FACTS or POSITIONS entry and no ledger row still holds. I grepped each token in the skills' text. There were four hits, and none rests on a cut claim:
  - `isInfinite` (`compiler.md:138`, `revival-changes.md:95`): both statements hold in the tree. The prelude declares none, and `Library/FortressLibrary.fss` declares it as a getter (`:402`, `:641`, `:724`, `:758`).
  - `BooleanOps` (`worktrees.md:27`): an example program.
  - `climb-batch-workflow.js` (coordinator `batch.md`).
  - A fragment of backticks.

  A further grep of the skills' text for "900", "0.9 ns", "kilobyte", "191", "scratch tree", "became traits", "Unbox", `FailCalled`, `NativeArray` and `Papers/Variance` found no passage on a removed claim.

## 3. The passages, by class

### (a) Candidate cuts: none

- **F-300.** No part names `Papers/Variance/`. `exploring.md:22` and `:26` send a worker to `research/extracts/` for the POPL 2019 paper. That pointer is sourced by `sources.md:581` (the task of 2026-10-10), not by F-300.
- **F-66.** No `fortress-repo` passage rests on it. The coordinator's passage rests on its moved claim (class d).
- **F-415.** No part has a passage on a native array's subscript. It was removed as false after a ruling, not as changing nothing.
- **The claims cut as history in the merges.** No part restates one (section 2, "By substance").

### (b) Keep: rules of work whose home is the skill (11 passages)

| Rule cut from FACTS | Its home in the skill | Ground in `sources.md` |
|---|---|---|
| F-112 (removed) | `fortress-repo` `tests-writing.md:139`, "Names, comments, citations": "In a test, cite the specification by file and section or entry, never by line" | `:161`, `:241`, `:483`: commit `dc0eee2fe` and the grep over the test folders, the primary grounds that the removal named |
| F-112 (removed) | `specification.md:60-62`, "Citing it": "If your change renames or removes a section that a test names, update that citation in the same commit." | as above |
| F-162 (removed) | `specification.md:13`: "A listing shows the library itself, so it cannot justify a change of the library. Cite the `.fsi` file." | `:238`, `:401`: `Specification/library/structure.tex`, `default-libraries.tex` |
| F-17 | `build-and-caches.md:93-97`, "The library order": check the five jars before the first compiled run | `:47`, `:58`, `:1694` cite F-17's present title, which is a fact |
| F-53 | coordinator `batch.md:62`: "If a rung's test is the checker count or the distance, it takes the last landed gate's tables as its starting values." | coordinator `:48` |
| F-107 | `build-and-caches.md:152`, "Symptoms of a skipped step": measure a claim near a memory limit at 256 MB. The history names `interpreter.md` as the home, but the rule stands here. | the report beside the entry |
| F-156 | `library.md:32`: "Fix a gap in the library, not by a workaround in the program that meets it." | |
| F-163 | `specification.md:3-8`: the three folders and the role of each | POSITIONS "The S1 form" |
| F-203 | `build-and-caches.md:15`, "Setting up each call" | |
| F-317 | `SKILL.md:164`, "Rules for every task": cite a primary source for each claim | |
| F-424 | `toolchain.md:10-16`, "Generated sources": the parsers are committed generated sources | |

### (c) Merged or split, and the line needs a repoint (7)

Each passage still holds, and agrees with the surviving entry, except item 7.

1. **`revival-changes.md:97`**, "A numeral converts where it stands", third paragraph: "Elsewhere the numeral takes its default: `ZZ32`, or `ZZ64` or `ZZ` where its value does not fit, and `RR64` with a radix point."
   - Line: `sources.md:1191` lists "folded in: … F-74 …".
   - Repoint: F-74 was merged into F-341, which the line already names. Drop F-74, or write "F-74, merged into F-341".
2. **`revival-changes.md:103`**: "Promotion instantiates a generic declaration at the narrowest type into which all its arguments coerce (P-74)."
   - Line: `sources.md:427`, "Mixed number types", cites FACTS "Static arguments are inferred from the arguments alone, on both paths, and never through a coercion" (its team half). That is F-55's title from before the numbering (`a74f5a2b7`'s history, line 652), and a title that later texts call false.
   - Repoint: F-55's claims 1 and 2 are F-73's opening and first sentence, so cite F-73.
3. **`revival-changes.md:130`**: "A reduction without an identity lifts its elements to `Maybe[\R\]` inside the reduction. … whose `simpleJoin` takes and answers `R`. … Walk refuses at load a reduction without static parameters that declares `simpleJoin` at `Any` …"
   - Line: `sources.md:797` names F-144.
   - Repoint: add F-422 for the lift and `simpleJoin` at `R`. F-144 keeps walk's refusal at load and the escape of a generic one.
4. **`interpreter.md:135`**, "Natives": "Bind such a native over `FlatString`, and beside it an overload over `String` that passes `s.asFlatString`, as `printlnWithThread` does (`Library/FortressLibrary.fss:4640-4644`)."
   - Line: `sources.md:1052` cites "the library's form, a native over `FlatString` beside an overload over `String` … F-299, F-307".
   - Repoint: that form is now F-427's title, so cite F-427. The passage has also drifted (section 4).
5. **`interpreter.md:112`**, "Natives": "Most bindings name a helper. The others name a glue class. F-32 counts both kinds."
   - Line: `sources.md:1032` gives "the count of both kinds as F-299".
   - Repoint: F-299 holds no count now, and the text already says F-32, so cite F-32.
6. **`compiler.md:121`**, "Natives": "… test it on both paths at values where a signed and an unsigned reading differ …, as `compiler_tests/NativeHelperFamilyNN32Compiled.fss` and `tests/NativeHelperFamilyNN32Walk.fss` do."
   - Line: `sources.md:980` cites F-308 for these tests.
   - Repoint: add F-428, which now holds the walk guards and the count of the bindings. F-308 keeps the transfers and the compiled guards.
7. **`compiler.md:78`**, "What the compiled path cannot compile yet": "With `Bottom`, `Self` or an abbreviated type there, the code generator refuses the declaration. An abbreviated type is a short form, such as `RR64[3]` for an array type."
   - Line: `sources.md:1024` cites F-315 and F-268.
   - Repoint: the split moved this claim to F-268, so drop F-315.
   - F-268 states the claim differently, so this passage is also in section 4.

### (c) Merged or split, and the line is already right (4)

- **`library.md`, "Designing a change", the export check.** `sources.md:1739` reads "F-282, into which F-412 was merged".
- **`compiler.md`, "The checker's gaps", the `except` of an infix operator.** `sources.md:1002` cites F-429.
- **`compiler.md:78`, `test` among the admitted modifiers.** `sources.md:1008` cites F-431.
- **`interpreter.md`, "What walk checks", the load check's departures.** `sources.md:197` (by title) and `:1369` cite F-375, which keeps the load check; F-432 took only the value types. `:1369` also names R-550, now `FIXED`. The passage no longer lists R-550; it lists R-1044 and R-1049, both open.

### (d) Keep: still changes a decision (1)

- **Coordinator `batch.md:58-65`**, "The checker count and the distance": "Until the switch-over lands, the gate of every batch reports the checker count and the distance. Neither turns the gate red."
  - Its ground was F-66, which was removed. The claim moved to F-53, and coordinator `sources.md:48` already reads "F-53's clause".
  - What it changes: the coordinator does not call a gate red, or hold a batch, on the count or the distance alone. A rung measured by either starts from the last landed tables.

## 4. Closed ledger rows, and limits the tree no longer has

The search, in brief:

- **Rows cited in the skills' text.** Outside `sources.md`, the skills cite 141 distinct rows, 171 times in all. One of them is closed: R-417, which is `FIXED`.
- **Messages of closed rows.** I grepped the skills for each message that a closed row quotes and no open row shares. There were three hits, and all are false: `interpreter.md:57` quotes 'fails the Return Type Rule', walk's message for every such pair, and `compiler.md:156` quotes 'Not in the trait table', which is R-1087's, an open row.
- **Test names.** All 20 test names in the skills' text exist, `XXX` tests among them.
- **`sources.md` lines that cite a closed row.** There are 210. The recent ones that I read (`:1607` to `:1760`) record a passage that was cut or changed when the row was fixed. None of them leaves a workaround standing. I did not read all 210.

No passage teaches a way to live with a closed row. These four passages are the nearest:

1. **`compiler.md:78`: a limit that the record no longer states.**
   - The passage: "With `Bottom`, `Self` or an abbreviated type there, the code generator refuses the declaration. An abbreviated type is a short form, such as `RR64[3]` for an array type."
   - F-268, which owns the claim since the split of F-315, says otherwise. `Bottom`, `Self` and a type with a dimension or a unit are refused ("read in `CodeGen.generateTypeReference` and not run"). But "An array type there reaches the code generator as a trait type, such as `Array1`, since the checker normalizes it (`TypeNormalizer`); whether it compiles there is not run."
   - The code supports both readings. `CodeGen.java:6795-6816` throws 'Only handling some static args of generic types in extends clause' at an `AbbreviatedType`. But `compiler/typechecker/TypeNormalizer.java:26-33` first turns an array type of one to three dimensions into `Array1`, `Array2` or `Array3`.
   - So the skill's example, `RR64[3]`, likely never reaches the refusal. No run shows either reading.
   - A probe settles it: `fortress compile` of `trait Holder[\T\] end` with `object O extends Holder[\RR64[3]\] end`. Until then, the passage's example is unsupported.
2. **`interpreter.md:135`: a description that drifted from the library.**
   - The passage cites `Library/FortressLibrary.fss:4640-4644`. `printlnWithThread` is now at `:4919-4923`.
   - It says that the overload over `String` "passes `s.asFlatString`". The library's overload is a `typecase` on `a.asFlatString` whose `String` arm calls `fail` (`:4920-4922`). F-427 calls this "a default of the rung's judge that can be undone".
   - A worker who copies the skill writes a simpler overload than the library's. This is not a limit; it is a wrong model.
3. **`compiler.md:96`: a weak candidate by question 6, outside the four classes.**
   - The passage: "The revival has changed it for sizes, for the lock on a class's first load (ledger R-417), and to choose a call's opcode from the class file of the called method's class, without loading that class."
   - R-417 is `FIXED` (`fd5cb4864`). The clause teaches no workaround and states no limit. It is history.
   - `SKILL.md`, "The compiled runtime", already says that the class loader is code the revival changes, so a failure while a class loads can be its defect. The action is the next sentence: read R-408 and R-559, both open.
   - Cutting the list loses only where the changes were. Whether a worker who investigates a class-load failure needs that is the skill writer's call.
4. **`sources.md:1012`: a line whose passage is gone.** It sources "161 of the 449 bindings in use name a glue class and 288 a helper, F-299, F-32". No part states that count any more (a grep of 449, 373, 161 and 288). The line records a past state, and needs no repoint.

## 5. Sizes of the `fortress-repo` parts

Characters, counted as Unicode code points, on `19e47a1bb`:

| Part | Characters | Lines |
|---|---|---|
| `SKILL.md` | 23,241 | 206 |
| `references/compiler.md` | 44,186 | 274 |
| `references/revival-changes.md` | 34,184 | 138 |
| `references/interpreter.md` | 24,553 | 163 |
| `references/records.md` | 18,242 | 133 |
| `references/tests-writing.md` | 14,151 | 142 |
| `references/tests-running.md` | 13,169 | 150 |
| `references/build-and-caches.md` | 13,118 | 145 |
| `references/library.md` | 10,539 | 62 |
| `references/gate.md` | 8,213 | 81 |
| `references/worktrees.md` | 6,626 | 71 |
| `references/specification.md` | 5,364 | 63 |
| `references/session.md` | 5,160 | 69 |
| `references/exploring.md` | 4,915 | 60 |
| `references/committing.md` | 4,397 | 52 |
| `references/toolchain.md` | 1,977 | 23 |
| All of the above | 232,035 | |
| `references/sources.md` (maintainers only) | 394,496 | 1,765 |

**The orientation against its budget.**

- `revival-changes.md` is 34,184 characters. The budget of the orientation workflow is 8K to 12K characters (`explorations/coordinator/tools/orientation/README.md`, "update"; `outline.md`).
- So the part is 22,184 characters over the top of the budget, about 2.85 times it.
- Climb batch 37's judgement already recorded this as a size exception that remains: 34,481 characters before that update and 34,232 after (`compile-ladder/climb-batch-37/orientation/judgement.md`, "Size"). Since then the cold read of `ab40bfb7c` took off 48 more characters.
- The coordinator's `record.md`, "The consolidation tools", runs the consolidate mode when an update cannot keep the part within the budget. That condition holds.
- `compiler.md`, which no budget governs, is the largest part.

## Beside the question

- **`sources.md` lines that name entries gone before 2026-11-24 (55).**
  - 48 name the entries removed on 2026-10-13 as rules of work moved to the skills: `cloud-container` 33, coordinator 14, and `fortress-repo` `:629`. `cloud-container` `sources.md:80-107` is the table of where each of them now stands, which already serves as their repoint.
  - 7 `fortress-repo` lines name entries merged before the window:
    - F-238, merged into F-252: `:749`, `:793`.
    - F-241 and F-247, merged into F-263: `:760`, `:768`.
    - F-260, merged into F-264: `:762`, `:770`.
    - F-346, merged into F-366: `:1240`.
  - By title, `:155` names F-110, which was merged into F-103.
- **Two entries name a skill**, against the coordinator's `record.md`. F-299 says "The `fortress-repo` skill's `references/interpreter.md`, "Natives", gives the carriers …", and F-308 says "The `fortress-repo` skill's `references/compiler.md`, "Natives", names the transfers." `process-engineering/facts-rules-of-work-2026-12-04.md`, "For the skill writer, beside the above", already lists both.

## Defects

None measured. `compiler.md:78` against F-268 (section 4, item 1) is a disagreement between the skill and the record. No run shows which one holds.

## Decisions

- **Scope.** I traced the entries that were removed, merged or split since 2026-11-24, and the eight rules of work cut on 2026-12-04. The claims cut inside the other rewrites of the window (185 entries) I traced only by the token search of section 2, not sentence by sentence. No decision of the curator sets this scope. I read it from the brief's step 1.
- **Class of the coordinator's `batch.md:58-65`.** I put it in (d), not (c), because F-66 was removed, not merged; its line is already repointed.
- **`compiler.md:96`.** I listed it beside the classes, not as an (a) candidate, because it rests on a closed row, not on a removed entry.

## Questions for the curator

- **How to repoint a dated line of `sources.md`.** Much of that file is a log of dated updates, and the records part keeps a citation that records a past moment. The seven lines of class (c), and the seven pre-window lines above, can be:
  1. repointed to the surviving entry;
  2. annotated in place, as `:1739` does: "F-282, into which F-412 was merged";
  3. left as they stand.

  Default if not decided: 2, the form that the record already uses.
- **Whether to run the probe of section 4, item 1, before the skill writer touches `compiler.md:78`.** Alternatives:
  1. run the probe;
  2. cut "or an abbreviated type" and its example now, as F-268 no longer states the refusal;
  3. leave the passage.

  Default: 1, since the code reads both ways.

## For FACTS

None.

## Commands

- The history's changes in the window: a short Python script over `FACTS-history.md`. It tracks the `### F-N` heading, and keeps each provenance line dated 2026-11-24 or later whose kind holds `removed`, `merged` or `split`, with the entry line that follows the block.
- Gone entries named in `sources.md`: `git grep -n -o -E '\bF-[0-9]+\b' -- '.claude/skills/*/references/sources.md'`, compared with `grep -oE '^- F-[0-9]+' explorations/coordinator/FACTS.md`.
- Closed rows cited in the skills' text: `git grep -n -o -E '\bR-[0-9]+\b' -- .claude/skills ':!*/sources.md'`, joined with the status cell of each `| N |` line of `explorations/fortress-gap-ledger.md`.
