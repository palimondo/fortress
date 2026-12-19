<!-- The orientation workflow's admission, update mode, for climb batch 42's run 1 landing (rungs H, A, C, Z, F, D, L, T, E, U and W1, and the record landing): which of the landing's 55 FACTS and 4 POSITIONS entries change the fortress-repo skill's orientation (no new correction and no new silent-defect line; two passages rewritten by the fewest words: P-151 and F-547 make "Three `where` forms are built" false, and F-433, F-446 and F-547 make "walk runs a dotted call that breaks a method's condition" false for size conditions), where each other entry belongs, and the notes outside the orientation for the skill writer and the quiz author. -->

# Admission: climb batch 42, run 1

**Inputs**

- Base: `main` at `d581c06e08` (2026-12-19), after the record landing (`b0a65d68c1`) and its routing (`d581c06e08`).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole (122 lines, 21,297 bytes), with the core, `SKILL.md`. It last changed at `009b9596fa` (2026-12-14), before every change below.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`: F-53, F-119, F-133, F-140, F-146, F-181, F-182, F-222, F-240, F-257, F-264, F-294, F-297, F-333, F-347, F-354, F-356, F-370, F-373, F-377, F-386, F-406, F-433, F-435, F-446, F-451, F-456, F-479, F-482, F-483, F-490, F-492, F-493, F-502, F-503, F-507, F-512, F-516, F-521, F-523, F-525, F-532, F-536, F-537, F-547 to F-551, F-553, F-556 to F-560; P-102, P-151, P-199, P-200.
- What each entry changed: a word diff of each entry's line in `FACTS.md` and `POSITIONS.md` between `8e19610239` (`main` before the batch's first rung, the gather's start) and `HEAD`. New: F-548 to F-551, F-553, F-556 to F-560 (F-552, F-554 and F-555 merged into F-549, F-521 and F-483 by the record landing). Changed only in a citation's lines: F-119, F-264, F-333, F-356, F-373, F-451, F-456, F-479, F-482, F-490, F-492, F-493, F-503, F-512, F-516, F-523. The landing's own account: `compile-ladder/climb-batch-42/RECORD.md`, "Rows opened", "Rows closed", "FACTS entries", "The skill's sentences that the rungs' records name" (rung Z's two orientation lines, `:335-336`) and "Revival changes, for the skill writer"; `record-landing/entries-report.md`, "The changes" and "For the skill writer" (`:231`, the orientation's `:68`).
- The rows read for status (`ledger.py heads`):
  - the orientation's own rows: R-14, R-342, R-405, R-416, R-774, R-777, R-893, R-918, R-923, R-1008, R-1017, R-1313, R-1418 and R-1425, all open (`NEGATIVE-VERIFIED`); R-1313 gained this landing's note "The factory now decides size conditions, not trait constraints";
  - the 90 rows that the entries cite: 18 closed (`FIXED`: R-290, R-291, R-627, R-744, R-957, R-996, R-1063, R-1173, R-1202, R-1358, R-1382, R-1391, R-1434, R-1436, R-1477, R-1484, R-1487, R-1488), none of them cited by the orientation; the rest open, among them this landing's R-1535 to R-1539, R-1543, R-1544, R-1550 and R-1552;
  - the rows the batch closed (R-18, R-444, R-675, R-1073, R-1113, R-1440, R-1477, R-1490, R-1493, R-1496, R-1497, R-1499, R-1500, R-1515, R-1517, R-1518, R-1521 to R-1525, R-1531, R-1534): the orientation cites none.
- The orientation's citations: `git grep -n -w` for each of the 59 entries, each of the 90 rows and `row M` for each. Hits: `:32` (R-918, cited by F-354 and F-479), `:68` (P-151), `:77` (R-774, cited by F-181 and P-151), `:78` (R-777 and R-1313, cited by F-433 and F-446), `:122` (R-405, cited by F-370). No FACTS entry is cited.
- The orientation searched by subject, in the entries' own words: `alias(es)`, `double-struck`, `ℤ32`, `class-file`, `version`, `verifier`, `frame(s)`, `final`, `numeral`, `place`, `size(s)`, `kind`, `condition(s)`, `equation`, `where`, `exponent`, `bool`, `getter`, `setter`, `dotted`, `task`, `main`, `run`, `entry`, `coerce`, `coercion(s)`, `refusal`, `refuses`, `varargs`, `tuple`, `export`, `api(s)`, `case`, `Contains`, `test`, `property`, `cache`, `jar`, `label`, `exit`, `self`, `cast`, `intersection`, `Vector`, `Matrix`, `range`, `strided`, `offset`, `unbox`, `array`, `grain`, `distance`, `gate`, `XXX`, `loader`. Hits beyond the citations: `:11` (the prelude's gaps), `:15` (the most specific declaration runs), `:62-78` (static parameters, `where` and sizes: `:66` sizes, `:70-72` the forms), `:84-110` (numbers, numerals, coercions, the fold, getters `asZZ32`), `:47` (self-typed, cast), `:102` (getters). No passage names a type alias, a double-struck name, a class-file version, a verifier, a task class, an entry point, a lifted coercion's name, a getter's or setter's checking, or the load check's order.
- The evidence searched:
  - the pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`): "Extra constraints go in `where { ... }` clauses" **[sure]**, and they "can also introduce additional type variables" **[likely]** (`:56`); "`ZZ32` renders as ℤ32", "You can type the Unicode characters directly instead" **[sure]** (`:112-113`); "The main program exports `Executable` and defines `run()`" **[sure]** (`:214`); `Any` taken to exclude tuples **[guess]** (`:66`), which the core corrects;
  - the regression quiz (`tools/orientation/regression/key.md`): case 22 (`:333-348`) rests on `:68` ("Three `where` forms are built (P-151)", its "checked at the call") and `:78` (R-777, R-1313); no other case rests on a passage or row of this landing;
  - the record's failures: climb batch 24's admission, F-181's evidence (b) (`compile-ladder/climb-batch-24/orientation/admission.md:34`): rung G's worker wrote that every declaration with its own `where` clause "compiles and runs", where one that introduces a `where`-clause variable dies (R-867); none for any other entry's correction of every area.
- Two probes, run by me under walk on the landed code: the main tree's build (`ProjectFortress/build/implementation.stamp` written 2026-12-18 22:39:56Z, after `5456aba7eb`, 21:44:44Z, the last change of `ProjectFortress/src`, `Library` or `LibraryBuiltin`), JDK 25, `FORTRESS_THREADS=1`, programs in the session's scratchpad run with `bin/fortress` and a private `FORTRESS_CACHES` folder there, nothing written to the tree:

        # DottedSizeCondProbe.fss: object Holder with m[\nat k\](x: ZZ32): ZZ32 where { k > 1 } = x + k;
        # run prints Holder.m[\2\](5), then Holder.m[\1\](5)
        k = 2: 7
        ...DottedSizeCondProbe.fss:10:21-35:
        Method m is not applicable: its where clause requires 1 > 1.

        # DottedTraitCondProbe.fss: object Holder with m[\T\](x: T): ZZ32 where { T extends A } = 1,
        # object Ob extends B; run prints Holder.m(Ob)
        trait constraint broken: 1

  The first is R-1313's shape at a size condition, refused at the call; the second is R-1313's own case, run clean. R-777's shape at a size condition is gated by `tests/SizeConditionMethodRefusedWalk.fss` ('Method lowHalf is not applicable: its where clause requires 0 > 0.'), one of the 42 walk tests that passed on the merged tree (`RECORD.md`, "The tests on the merged tree").
- Prior judgements reused: climb batch 41's on R-1467 and 40b's on R-470's walk half (a written static argument outside its bound, silent on one path: no line) for R-1539; 38b's, 38c's and 40b's on R-1257 (a silent compiled dispatch met by one shape: no line); 41's on F-53 and F-240 (measures); 38c's on `:78` (R-777 and R-1313 earn the silent-defect line).
- The size: 21,297 bytes against the workflow's budget of 8K to 12K characters (`tools/orientation/README.md:8`). The two rewrites below add about 95 bytes.

**The test.** The brief's three homes, in order:

1. A defect goes to its ledger row (P-180). The exception is a defect that a worker in any area can hit and that fails silently: one line, with its row and its effect, and no workaround.
2. A correction for one area goes to that area's part.
3. A correction of a model's picture of Fortress, for workers in every area, is admitted only with evidence of the mistake.

## Every entry, admitted or not

No new correction is admitted and no new silent-defect line is added. Four entries ground two rewrites in "Static parameters, `where` clauses and sizes". P-151 now names four `where` forms built, the fourth "a size condition or equation where its sizes are numerals", and F-547 states it built on both paths ("It builds P-151, the `where` forms built"), so `:68`'s "Three" is false (passage 1). F-433, F-446 and F-547 state that walk now decides a method's size condition at a dotted call and at an instance, leaving only its trait constraint unread (R-1313's note), so `:78`'s "a method's condition" is false for size conditions (passage 2). Every other entry is one area's, a measure, the compiled path's class files, a citation moved, a rule of work, or brings a path to what a model already expects (type aliases, `ℤ32`, `run()` as the entry point, the class loader's refusal of a size outside its kind); each open departure is a row, and the silent ones are one path's rare shapes.

| Entry | Home | Admitted | Reason |
|---|---|---|---|
| F-53 | `compiler.md`, "The checker's time"; `gate.md`, "What it writes" | no | Climb batch 42's gate: distance 0, count 0. A measure. `:11` stays true. |
| F-119 | `library.md`, "The curator's decisions on the library" | no | A citation's lines only (`FortressLibrary.fsi:1802-1803`). |
| F-133 | `library.md`, "The curator's decisions on the library" (the ranges bullet, P-77); R-1474, R-661, R-514, R-479, R-481 | no | A citation's lines, and R-480's `case` sentence moved to F-560. One area. |
| F-140 | `compiler.md`, "The runtime" (the class loader) and "The checker's gaps" ("Sizes:"); P-40 | no | Changed: the compiled class loader refuses to make a class at a size outside its parameter's kind (R-675 `FIXED`). The compiled path now does what walk and P-40 do, and what a model expects of a size outside its range. `:66` stays true. |
| F-146 | `compiler.md`, "The checker's gaps" ("Sizes:") | no | Changed: the same refusal of a computed size. One area; `:66` (P-55) stays true. |
| F-181 | `compiler.md`, "What the compiled path cannot compile yet" (`:92`, made false: "Outside the orientation", item 2); R-701, R-781, R-774, R-867 | no | Changed: the code generator emits a trait's or object's size conditions into the template's translation data for the class loader. The code generator, one area. `:77` stays true (R-774 open). |
| F-182 | the core, "Specified, but not built" (`property` declarations); R-121, R-122 | no | Changed: the type alias leaves the index builder's refusals (R-18 `FIXED`). No passage of the orientation called aliases unbuilt; the core's `property` stays true. |
| F-222 | `compiler.md`, "The checker's gaps" ("Sizes:") | no | Changed: the loader refuses a computed size outside its kind; what a negative exponent does there is not run. One area. |
| F-240 | `compiler.md`, "The checker's time" | no | Climb batch 42's gate: 90 s and 172 s on a 2.10 GHz host. A measure. |
| F-257 | `interpreter.md`, "What walk checks" (`:72-75`, made false: "Outside the orientation", item 6) | no | Changed: walk compares two varargs declarations at their expansions, and reads an own generic of one parameter beside a plain declaration of two or more at their tuple, 'fails the Return Type Rule' (R-1515, R-1518 `FIXED`). Walk's load check, one area; it brings walk to the rules that the core states. |
| F-264 | `library.md`, "Designing a change" | no | A citation's lines only. |
| F-294 | `library.md`, "Designing a change" (the export check); `interpreter.md`, "What walk checks" (`:118`, made false: item 5); R-841, R-838, R-844, R-1348 | no | Changed: walk compares a component's type aliases with its api's, and no other member (F-550). The export check, one area per path; R-841 open and loud on the compiled path. |
| F-297 | the same | no | The same change. |
| F-333 | `compiler.md`, "What the code generator does"; `library.md`, "Designing a change"; P-84, P-192 | no | A citation's lines only. |
| F-347 | `compiler.md`, "What the code generator does" (the numeral-place bullet) | no | Changed: the place's field is `static final`, written in `<clinit>` alone through `numeral$early$N`; the fold's method is `coerce✎T№natural`. The code generator's representation; P-176's one value per place stands. |
| F-354 | `compiler.md`, "Testing an edit here" and "Running" (`:216`, made false: item 4); R-918 | no | Changed: the fixed exceptions' history cut; the task classes' names; the stamped counts at version 50 and 69. The compiler's determinism, one area. `:32` stays true (R-918 open). |
| F-356 | `compiler.md`, "The runtime" | no | A citation's lines. A Java model's measure. |
| F-370 | `compiler.md`, "The checker's gaps"; `interpreter.md`, "What walk checks" (`:118`, item 5); R-405, R-841, R-1032 | no | Changed: R-841's sentence, as F-294's. `:122` stays true (R-405 open; its last sentence, the return type from the api, unchanged). |
| F-373 | `compiler.md`, "What the code generator does" | no | A citation's lines only. |
| F-377 | `compiler.md`, "What the code generator does" | no | A pointer moved to F-553. |
| F-386 | `compiler.md`, "What the code generator does" | no | Changed: a getter's or setter's call compiles as every dotted call (F-553). One area. |
| F-406 | `compiler.md`, "What the code generator does" | no | Changed: its setter half moves to F-553; its opening had been false since rung C. One area. |
| **F-433** | **the orientation, `:78` (passage 2), with F-446 and F-547**; `compiler.md`, "The checker's gaps"; `interpreter.md`, "How walk evaluates a program"; R-1257, R-1290, R-1313, R-1466, R-1467 | **ground of a passage rewritten** | Changed: "walk's dotted call does not read a method's own `where` clause there" became "does not read a method's own trait constraint there, only its size conditions (R-1313)", the record landing's C64, "made false". `:78` says the same of walk without the narrowing (passage 2). Its other departures did not change: R-1257 (silent compiled, one shape, judged by 38b, 38c and 40b), R-1290 and R-1467 (silent walk, written static arguments, judged by 40b and 41), R-1466 (a refusal). |
| F-435 | `interpreter.md`, "What walk checks" (`:75`, made false: item 6); R-1289, R-1268, R-1269, R-1270, R-735, R-1550, R-1552, R-1271 | no | Changed: walk's load check compares an object's dotted methods with their receivers, as the Meet Rule for dotted methods reads them (R-444 `FIXED`). It brings walk to the core's rules. R-1550 (walk's choice at a call between a subtrait's varargs method and an inherited plain one follows the overloads' order) is silent, met by one shape; R-1552 is a trait that no object extends, which runs nothing. |
| **F-446** | **the orientation, `:78` (passage 2), with F-433 and F-547**; `interpreter.md`, "What walk checks"; R-1313, R-777, R-1393 | **ground of a passage rewritten** | Changed: R-1313's limit narrowed to "a dotted generic method's own trait constraint (R-1313; its size conditions are decided, `GenericMethod.Factory.make`)". My first probe shows the size half refused at the call, the second the trait half run clean. |
| F-451 | `compiler.md`, "The runtime" | no | A citation's lines only. |
| F-456 | `compiler.md`, "The runtime" | no | A citation's lines only. |
| F-479 | `library.md`, "Designing a change"; R-918 | no | A citation's lines only. `:32` stays true. |
| F-482 | `compiler.md`, "What the code generator does" | no | A citation's lines only. |
| F-483 | `compiler.md`, "The checker's gaps" (the "Overloads:" bullet); R-1438, R-1439, R-1543, R-1544, R-1048 | no | Changed: the checker reads `m(x: T)` of `object Q[\T\]` beside `m(a: ZZ32, b: ZZ32)` with the other's parameters as one tuple and refuses the pair where `T`'s bound admits it (R-1497, R-1440 `FIXED`). The rule follows from what the core states ("an unbounded type parameter is bounded by `Any`, which holds tuples"; the overloading rule), and no worker failure is on record: the count of parameters was the team's checker's mistake, a defect now fixed. R-1543 is a loud refusal; R-1544 (both paths load a pair that the Return Type Rule refuses at a tuple instance) waits on R-1048's repair and is one shape. |
| F-490 | `compiler.md`, "What the two paths share" | no | A citation's lines only. |
| F-492 | `compiler.md`, "What the compiled path cannot compile yet" | no | A citation's lines only. |
| F-493 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1468 | no | A citation's lines only. |
| F-502 | `compiler.md`, "What the code generator does" | no | Changed: the optimizer's failure bounded to its one run at version 50. The team's traces of unboxing, one area. |
| F-503 | `compiler.md`, "The checker's gaps" | no | A citation's lines only. |
| F-507 | `compiler.md`, "The runtime" | no | Changed: a task class is named `$task@N` (F-557). One area. |
| F-512 | `compiler.md`, "The runtime"; `interpreter.md`, "The model program" | no | A citation's lines only. A measure. |
| F-516 | the same | no | A citation's lines only. A measure. |
| F-521 | `compiler.md`, "What the code generator does" (`:102`, made false: item 1); R-1483 | no | Changed, with F-539, F-540 and F-554 merged in: every compiled class at class-file version 69, frames from a registry that loads no class, no verifier fall-back (R-1477, R-1531 `FIXED`). The compiled path's class files; no program observes them (rung F's "Revival change: none", `RECORD.md`). |
| F-523 | `specification.md`, "When the text and an implementation disagree"; R-1478 | no | A citation's lines only. |
| F-525 | `compiler.md`, "Natives" | no | Changed: a native wrapper takes its helper's class-file version. One area. |
| F-532 | `compiler.md`, "What the code generator does" | no | Changed: the classes are now at 69 before a conversion. A probe's measure. |
| F-536 | the same | no | Changed: bounded to the probe's scratch patch; the seven classes named. A measure. |
| F-537 | the same; P-200 | no | Changed: the registry built on the prototype landed. A measure of the prototype. |
| **F-547** | **the orientation, `:68-72` (passage 1) and `:78` (passage 2)**; `compiler.md`, "The checker's gaps" ("A `where` clause's constraint:", `:177`, made false: item 3; "Sizes:") and "The runtime" (the loader's refusal); `interpreter.md`, "What walk checks"; R-1538, R-1539 | **ground of two passages rewritten** | Replaced: each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals, by the checker, walk and the class loader; "It builds P-151, the `where` forms built" (passage 1), and walk "forms no member whose condition fails there" (passage 2). Its detail (where each path decides, an open condition met only where a clause around it states the same, the loader's `java.lang.Error`, the ASCII `<=` and the bracketed exponent) is each path's, and matches what a model expects of a `where` constraint: not admitted. R-1538 (a constraint on a `bool` parameter decided by neither path) is silent on both, a departure from `:71`'s rule (its own notes); of `Library/`, the suites and the model programs, only `tests/conditionalExtension.fss` writes such constraints (`:30`, `:32`), on a trait that the program never instantiates ('Conditional extension with where clauses can be parsed.'), so no line. R-1539 (the checker leaves a function's size condition undecided at written static arguments; walk refuses) is silent compiled at a written static argument, R-1467's shape: no line. |
| F-548 | `compiler.md`, "The runtime" | no | New: the compiled caches of generic instances check each hit (R-1490, R-1496 `FIXED`). The run time, one area. |
| F-549 | `compiler.md`, "What the two paths share"; the core, "The phases" (no step names the pre-type-checking desugaring: item 10); R-1537, R-763, R-764 | no | New: type aliases expand once before the checker, on both paths (R-18 `FIXED`). The Working Draft defines them; a model expects them to work, and they now do. No passage said otherwise. R-1537 (an alias in a `where` clause) is a refusal. |
| F-550 | `library.md`, "Designing a change" (the export check's list, `:48-52`: item 8); `interpreter.md`, "What walk checks" (`:118`: item 5); R-1536, R-841 | no | New: both paths refuse a component whose aliases differ from its api's, before the checker. The export check, one area per path. R-1536 accepts a component that the export rule refuses, two alias texts with one expansion: one shape, and nothing runs otherwise. |
| F-551 | `library.md`, "The curator's decisions on the library" (P-197: item 9); `compiler.md`, "The compiler's prelude, until the switch-over" | no | New: the one library spells each number type also double-struck. The pretraining quiz's default (`:112-113`, the Unicode spelling usable directly **[sure]**) now holds on walk and the one library; the prelude refuses it loudly, 'ℤ32 is undefined.', one of `:11`'s "some rules", which `compiler.md` lists. |
| F-553 | `compiler.md`, "The checker's gaps" and "What the code generator does"; R-1071, R-1535, R-735 | no | New: the checker judges a getter read and a setter assignment as dotted calls (R-1113, R-1073, R-1534, R-1524 `FIXED`). The checker, one area; it brings the checker to the core's rules. R-1535 (a dotted call through two unrelated bounds accepted) is one shape. |
| F-556 | `compiler.md`, "What the two paths share"; `build-and-caches.md`, "Symptoms of a skipped step" (`:133`, made false: item 7) | no | New: a lifted coercion is named `coerce✎T`, so a program's own `coerce_X` is a plain function (R-1500 `FIXED`). A model gives `coerce_X` no meaning, which is now true. |
| F-557 | `compiler.md`, "The runtime" and "Running" | no | New: a compiled task class is `<component>$task@<N>` (R-1499 `FIXED`). One area. |
| F-558 | `compiler.md`, "Running" | no | New: a compiled program starts at the springboard, which calls `run`; a program's own `main()` is a plain function (R-1493 `FIXED`). The pretraining quiz's default (`:214`, `run()` **[sure]**) is now true compiled. |
| F-559 | `tests-writing.md`, "Where a test goes, and how it passes" (a refusal at load: item 9); `interpreter.md`, "What walk checks" | no | New: walk's load check stops at its first refusal, in its own order within one name. A rule for writing walk's refusal tests, one area; the entries report names it for the skill writer. |
| F-560 | `compiler.md`, "The checker's gaps"; R-480 | no | New, split from F-133 unchanged in meaning: compiled on the one library, a `case` without a comparison operator never matches where its clauses' values are typed by a type variable bounded by a `Contains` type. Silent on one path, met by one shape, and judged with F-133 by climb batch 41 as one area: no line. |
| P-102 | the core, "Rules for every task" (test first); `tests-writing.md`, "The order: the test, its failure, the fix, the pass" | no | Changed: its pointer to `tests-writing.md` cut. A rule of work, not of Fortress; the core states it since `138ab709b4`. |
| **P-151** | **the orientation, `:68-72` (passage 1)** | **ground of a passage rewritten** | Changed: its title names a fourth form built, "a size condition or equation where its sizes are numerals" (the curator's word of 2026-12-18 04:59 UTC, "I guess we should build this"; the entries report's question to him on the wording stands). `:68`'s "Three" and its list of three are false against it. |
| P-199 | `compiler.md`, "What the code generator does" (`:102`: item 1) | no | Changed: put in the past where the tree moved. The compiled path's class-file version; no program observes it. |
| P-200 | the same | no | Changed: the same. The class writers' answer to a join, one area. |

## Passages to remove or rewrite

### 1. "Static parameters, `where` clauses and sizes", `:68-72`, "**Three `where` forms are built (P-151):**": rewrite

- **Ground.** P-151, whose title now reads "Only the `where`-clause forms that the team wrote down are built: conditional extension, a function's or a method's condition, `AnyList`'s `comprises` clause, and a size condition or equation where its sizes are numerals"; F-547 ("It builds P-151, the `where` forms built"). Rung Z's record and the entries report name the same line (`RECORD.md:335`; `record-landing/entries-report.md:231`).
- **The false words.** "Three", and the list's end at the `comprises` form: the passage states P-151's forms, and a reader takes its list, as P-151's "Only" does, for all the forms built, so a size condition reads as not built.
- **New words** (the first two bullets unchanged):

  > **Four `where` forms are built (P-151):**
  >
  > - conditional extension: … (unchanged);
  > - a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call;
  > - a `where`-clause variable in a `comprises` clause, as `E` in `AnyList comprises List[\E\] where [\E\]`;
  > - a size condition or equation, decided wherever its sizes are numerals.

- **Its claims, and their homes.**
  - "Four `where` forms are built (P-151)", with the list: the orientation. It is the passage's correction as climb batches 24, 38c, 39b, 39c and 39d kept it, with P-151's fourth form. **Default:** every `where` form of the specification holds wherever the program runs: "Extra constraints go in `where { ... }` clauses" **[sure]**, and they introduce type variables **[likely]** (the pretraining quiz, `:56`). **Correction:** P-151's four forms are built, and only they. **Mistake it prevents:** a `where` clause of a form outside the list taken to work: a function's own clause that introduces a variable dies compiled (R-867), and a constraint on a `bool` parameter is decided by neither path (R-1538). **Evidence:** rung G's worker, who wrote that every declaration with its own clause "compiles and runs" (climb batch 24's admission, F-181's evidence (b)); the regression quiz's case 22, whose answer rests on this passage.
  - The fourth bullet, "a size condition or equation, decided wherever its sizes are numerals": P-151's words, with F-547's verb. By itself it corrects nothing in a model's picture (a model expects a `where` constraint to hold), and it is in the list only because the list states the forms built and is false without it. It carries no more: the cut of "Three" alone, to "These `where` forms are built", is the way not taken, since the list would still read as P-151's whole and teach that a size condition is not built.
  - Not admitted, with their homes: where each path decides a size condition (the checker at a call whose static arguments it infers, at a type's use and at a coercion; walk at each instance, forming no member whose condition fails; the class loader at a type's instance), the open condition met only where a clause around it states the same, the loader's `java.lang.Error`, the ASCII `<=` and `>=` and a bracketed exponent: `compiler.md`, "The checker's gaps" ("A `where` clause's constraint:" and "Sizes:") and "The runtime"; `interpreter.md`, "What walk checks"; the defaults' choices, the curator's review-queue items 682, 683, 685 and 701. R-1538 and R-1539: their rows (no line; the table, F-547).
  - The provenance line for the skill writer: `sources.md:988`, to which P-151's new title and F-547 are added.

### 2. "Static parameters, `where` clauses and sizes", `:78`, "- walk runs a dotted call that breaks a method's condition (R-777, R-1313).": rewrite

- **Ground.** F-433 ("walk's dotted call does not read a method's own trait constraint there, only its size conditions (R-1313)"), F-446 ("a dotted generic method's own trait constraint (R-1313; its size conditions are decided, `GenericMethod.Factory.make`)"), F-547 (walk "forms no member whose condition fails there"); R-1313's note, "The factory now decides size conditions, not trait constraints". Observed: my first probe, R-1313's shape at a size condition, 'Method m is not applicable: its where clause requires 1 > 1.'; `tests/SizeConditionMethodRefusedWalk.fss`, R-777's shape at a size condition, 'Method lowHalf is not applicable: its where clause requires 0 > 0.'. Rung Z's record names the line (`RECORD.md:336`).
- **The false words.** "a method's condition": walk refuses a dotted call that breaks a method's size condition, on both rows' shapes.
- **New words:**

  > - walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313).

  `:70` gives the constraint's form, "constraints of the form `T extends SomeTrait`"; the record's own term is "trait constraint" (F-433, F-446, R-1313's note, `PLAN.md:88`), which the orientation does not define.
- **Its claim, and the claim's home.** "Walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint" is the silent defect that the line already carried (climb batch 38c's admission, "Passages to remove or rewrite", 2), narrowed to what stays true: my second probe prints 'trait constraint broken: 1'. Its home is the orientation, by home 1's exception, and the line goes when both rows close. Named for the next fix batch: R-1313, whose site `GenericMethod.Factory.make` now decides size conditions and reads no trait constraint (`PLAN.md:88`); R-777, in PLAN's `where`-clause line (`PLAN.md:318`).
- The provenance line for the skill writer: `sources.md:1870`, to which F-433, F-547 and R-1313's note are added.

## Passages checked and kept

Found by the citations and the subject search above. None rests on a closed row, and no entry of the list makes any of them false.

- **`:11`, the prelude's gaps** (F-551): "The prelude lacks some rules", with its examples; the double-struck aliases are one more gap, which `compiler.md` lists (item 9).
- **`:15`, "The most specific declaration runs"** (F-483, F-490): true as a rule. Departures are rows (`:7`): R-1544, and R-1547 beside the admission (below).
- **`:32`, R-918's silent defect** (F-354, F-479): R-918 open; F-479's sentence agrees.
- **`:66`, sizes compared by their written form (P-55)** (F-140, F-146, F-222): unchanged; the class loader's refusal of a size outside its kind is the compiled path's, one area.
- **`:70-71`, conditional extension and a function's or method's condition** (F-547, R-1538): true as rules; R-1538's notes name `:71`'s rule, and its departure is its row.
- **`:76-77`, F-255 and R-774** (F-181, P-151): F-255 is not in the list and did not change; R-774 is open.
- **`:92`, a numeral coercion's `where` clause** (F-547): F-547 once said that only these comparisons were checked; `:92` says only that the clause bounds the numerals that the type takes, which stays true.
- **`:122`, "Write every parameter type"** (F-370): R-405 open; the return type from the single api declaration unchanged.

## Outside the orientation

For the skill writer, the area parts' sentences that entries of this list make false, each with the entry and the words that the rungs' records give (`RECORD.md`, "The skill's sentences that the rungs' records name"):

1. `compiler.md`, "What the code generator does", `:102`, "The class loader rewrites a template's bytes with ASM. Every class file is version 50 …": false against F-521, P-199 and P-200 (version 69, frames from a registry that loads no class, no fall-back; R-1477 `FIXED`). Rung F's record gives the words.
2. `compiler.md`, "What the compiled path cannot compile yet", `:92`, "… and emits nothing for the clause": false against F-181 (a trait's or object's size conditions go into the template's translation data for the class loader).
3. `compiler.md`, "The checker's gaps", `:177`, "A trait's or object's own constraint … only the checker reads it, and the compiled code does not check it": false against F-547 and F-181 for a size condition, which the class loader decides. Rung Z's record gives the words.
4. `compiler.md`, "Running", `:216`, "Each class's `SourceFile` attribute holds the absolute path of its source file": false against F-354 (the source's base name, `ManglingClassWriter.visitSource`). The entries report found it (`:232`).
5. `interpreter.md`, "What walk checks", `:118`, "Walk compares no component with the apis that it exports": false against F-294, F-297, F-370 and F-550 (walk compares the type aliases). Rung A's record gives the words.
6. `interpreter.md`, "What walk checks", `:72-75`: false against F-257 and F-435 (varargs read at their expansions; an own generic of one parameter read at the tuple instance; an object's dotted methods compared with their receivers). Rung W1's record, items 1 and 2, gives the words; rung U's names walk's third varargs message, which the list lacks.
7. `build-and-caches.md`, "Symptoms of a skipped step", `:133`, the example `coerce_ZZ32`: no jar holds the name since F-556 (`coerce✎ZZ32`). Rung L's record.
8. `library.md`, "Designing a change", the export check's list (`:48-52`): it lacks a type alias (F-550). Rung A's record gives the line.
9. `library.md`, "The curator's decisions on the library": the double-struck aliases of P-197 (F-551); `compiler.md`, "The compiler's prelude, until the switch-over": the prelude declares none. `tests-writing.md`, "Where a test goes, and how it passes": F-559's rule that a refusal family's pairs take names of their own (the entries report, `:233`).
10. The core, `SKILL.md`, "The phases": no step names the pre-type-checking desugaring, where every alias expands (F-549). Rung A's record gives the step's words. The core is the skill writer's, not this workflow's.

For the quiz author: case 22's **Skill** line names the bold rule "Three `where` forms are built (P-151)" and the line "walk runs a dotted call that breaks a method's condition (R-777, R-1313)"; once the rewrites install, both read as above. The case's three programs use the constraint `T extends …` alone, so its answers do not change.

## Beside the admission

- R-1547, opened by this landing and cited by no entry of the list: on the compiled path `m(1, 2)` runs `m[\U\](x: U)` over the more specific `m(a: ZZ32, b: ZZ32)`, silently, where walk runs `m(a, b)`. A departure from `:15`, met by one shape (numerals at a generic of one parameter beside a declaration of their default types), as 38b, 38c and 40b judged R-1257: no line, and no change here.
