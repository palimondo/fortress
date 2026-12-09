<!-- The orientation workflow's admission, update mode, for climb batch 39b's landing (rungs S, N, B and W, its gate and its record landing): which of the landing's 32 FACTS and 9 POSITIONS entries change the fortress-repo skill's orientation (no correction and no silent defect's line is admitted; one passage is rewritten, the workaround cut from R-1008's line on F-228's ground), where each entry belongs instead, and the one-area passages that the landing makes false, for the skill writer. -->

# Admission: climb batch 39b

**Inputs**

- Base: `main` at `213d7617d4` (2026-12-09).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole (122 lines, 17,822 bytes), with the core, `SKILL.md`. It last changed at `657ea59a34` (2026-12-08), before this landing.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`: F-37, F-53, F-92, F-128, F-129, F-137, F-181, F-228, F-240, F-251, F-270, F-307, F-342, F-368, F-373, F-376, F-377, F-378, F-393, F-426, F-443, F-444, F-448, F-450, F-451, F-452, F-453, F-455, F-456, F-457, F-458, F-459, P-10, P-27, P-29, P-30, P-45, P-87, P-151, P-170 and P-173.
- What each entry changed: a word diff of each entry's line between `1f04cf24dd` (the record after climb batch 39's landing) and `HEAD`, on `FACTS.md` and `POSITIONS.md`. F-456, F-457, F-458 and F-459 are new (rungs S, N, B and W). The changes came in the rungs' commits (`c27be39363`, `ea661910b2`, `c156002034`, `0bd4e6a5ba`), the review's fold (`7a13764909`), the curator's word of 15:07 UTC (`a45196894e`: P-29, P-30, P-87) and the record landing (`25f3fe8263`). Every POSITIONS change leaves its decision unchanged: "three programs" for "two", P-30's two minutes, and a closed row's parenthesis cut (P-151's R-799, P-173's R-1151).
- The landing:
  - `compile-ladder/climb-batch-39b/RECORD.md`: "Rows opened" (R-1366 to R-1376), "Rows rewritten or noted", "Rows closed", "FACTS entries", "Revival changes, for the skill writer" and "The merged-diff review's corrections" (R-1377 to R-1380);
  - `climb-batch-39b/record-landing/entries-report.md`, "For the skill writer", and `owed.md`, C124 to C134;
  - `reviews/batch-39b-review.md`, Part 1, finding 5 (R-12 turned silent), and Part 3, "For the skill writer";
  - `compile-ladder/rung-walk-numeral-places/REPORT.md`, section 9, decisions 1 and 2.
- The rows read for status:
  - the 89 rows that the 41 entries cite: 81 open (78 `NEGATIVE-VERIFIED`, R-995 and R-1279 `NEGATIVE-BOUNDED`, R-682 `CONTESTED`) and 8 `FIXED`, cited as history or detail (R-718, R-857, R-946, R-1054, R-1173, R-1323, R-1332, R-1333). The orientation cites none of the eight;
  - the 35 rows that the batch closed (`c7ec795d3c`): the orientation cites none of them;
  - the orientation's own rows, R-405, R-416, R-609, R-774, R-777, R-893, R-918, R-923, R-1008, R-1017, R-1064 and R-1313: all open (`NEGATIVE-VERIFIED`, R-1064 `CONTESTED`).
- The orientation's citations: `git grep -n -w` for every entry, every row that an entry cites, and `row M` for each row. Hits:
  - `:15` (P-45);
  - `:34` (R-416, cited by F-129);
  - `:66` (P-151);
  - `:75` (R-774, cited by F-181 and P-151);
  - `:84` and `:92` (P-173);
  - `:98` (R-1017, cited by P-173);
  - `:114` (R-1008, cited by F-228).
- The orientation searched by subject, in the entries' own words: `typecase`, `array`, `literal`, `tuple`, `exit`, `label`, `catch`, `CastError`, `MatchFailure`, `unchecked`, `convert(s)`, `infinity`, `size(s)`, `descriptor`, `open(s)`, `desugar`, `assignment`, `AnyList`, `addLeft`, `List`, `pair(s)`, `triples`, `order(ed)`, `CMP`, `LEXICO`, `join`, `meet`, `narrowest`, `expected`, `bridge`, `dispatch`, `cover`, `api`, `char`, `signed`, `default`, `promotes`, `static`, `argument`, `where`, `comprises`, `folds`, `quotient`, `SUM`, `reduction`, `generic`, `instance`, `Index`, `subscript`, `IntegerOverflow`, `self`, `varargs`, `element(s)`, `binding`, `bound`, `selector`, `microGPT`, `minute`. New hits beyond the citations: `:7` (departures as defects), `:47` (a tuple of `Index` types as one index), `:56-58` (pairs and triples), `:62` (P-48, P-51), `:70` (`AnyList`), `:86-88` (places and defaults), `:96` (promotion), `:103` (`signed`).
- The evidence searched:
  - the regression quiz (`tools/orientation/regression/questions.md`, `key.md`): case 8 rests on `:114` (below); case 21's evidence names R-510, now `FIXED`; no other key names a row that the batch closed;
  - the pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`): `:162` (literals "coerce to the context's type"), `:168` (coercion "prefer[s] no coercion to coercion") and `:187` (array literals), each of which revived Fortress keeps. Nothing on `CastError`, `char`, a tuple assignment, a `label`, or a join of a numeral with a typed value.
- Prior judgements reused: climb batch 38b's and 38c's admissions on R-1296 (a silent `if` join of numerals, its shape in no program outside the audit's probes: no line); climb batch 39's on R-1358 (a silent walk dispatch met only by a rare form: no line); climb batches 37, 38b, 38c and 39 on `:114`'s workaround, left to the coordinator because no entry of their lists cited R-1008.
- Scans, no probe run:
  - R-1317's shape. `git grep -n -E '^\s*[A-Za-z_][A-Za-z0-9_]*\s*=\s*if\b.*\b(then|else)\s+-?[0-9][0-9.]*\b' -- '*.fss'` finds 34 lines outside `explorations/reviews/numeral-places-audit/`. Read one by one, two hold a numeral beside a value of a wider type: the team's demos `ProjectFortress/demos/BiCGSTAB.fss:254` and `BiCGSTAB2.fss:232`, `c3 = if (vv=0) AND (ev=0) then 1 else ev / vv end`, with `ev` and `vv` `RR64` dot products. There `c3` is used only in `c3 e[i]`, `c3 v[i]` and `c2 c3`, where the `ZZ32` 1 converts to the same value. The other lines are `ZZ32` contexts, the rule's own tests, or compiled. None is in microGPT's three programs or their vocabularies: there, each `if` with a numeral stands at a declared return type or a typed function's result.
  - R-12's shape. `git grep -F '[[\' -- '*.fss' '*.fsi'` finds 7 files. Six are in `not_working_static_tests/` or a parser test. In the seventh, `ProjectFortress/tests/explicitStaticArgsToAggregates.fss:19` and `:23`, the written argument is `ZZ32`, the numerals' default, so the unread argument changes nothing.

**The test.** The brief's three homes, in order:

1. A defect goes to its ledger row (P-180). The exception is a defect that a worker in any area can hit and that fails silently: one line, with its row and its effect, and no workaround.
2. A correction for one area goes to that area's part.
3. A correction of a model's picture of Fortress, for workers in every area, is admitted only with evidence of the mistake.

## Every entry, admitted or not

No correction is admitted, and no silent defect gets a new line. The batch builds on both paths rules that the orientation already states, or that a model already assumes: a numeral converting where it stands, promotion, a declared type fixing a call's instance, an array literal at its declared element type. Each of its open departures is a row. One entry, F-228, cites R-1008, whose orientation line ends in a workaround. That sentence is cut (section "Passages to remove or rewrite").

| Entry | Home | Admitted | Reason |
|---|---|---|---|
| F-37 | `compiler.md`, "Traps of the compiled path", the numerals bullet `:156` (owed C127); R-340 | no | Changed: a `typecase` that is a whole function body with numerals as its values compiles and runs, each numeral at the declared return type (`compiler_tests/TypecaseBodyCoerceRungG`). With a size it is not run (R-340, a crash, loud). One area: the code generator. |
| F-53 | `compiler.md`, the terms "count stage" and "distance stage" (`:3-6`); `gate.md`, "The steps" | no | Changed: climb batch 39b's gate, distance 0 and count 0. A measure of the compiled checker. |
| F-92 | `library.md`, "The curator's decisions on the library", `:29` (owed C132); R-1380 | no | Changed: under walk, numerals of two defaults at one position meet at the narrowest default, so `(1,2) < (1,2.5)` is `true` (R-1211 `FIXED`). The compiled checker refuses it under both libraries (R-1380), which is loud. A model expects `true`, so the landing brings walk to the default picture and no worker acts differently. `:58` (P-154) stays true. |
| F-128 | `interpreter.md`, "How walk evaluates a program", `:45` (owed C130) | no | Changed: walk converts a tuple element by element at an overloaded function's tuple parameter and at a tuple-typed field (R-395 `FIXED`). This builds `:96`'s rule under walk, a fact of one area. Its other limits (R-387, R-513, R-1083, R-1084) did not change in this landing. |
| F-129 | `compiler.md`, "The runtime" and "The checker's gaps", `:191` (owed C124) | no | Changed: a generic declaration called on a size that the checker opened runs, instantiated when the call runs (F-456; R-1173 `FIXED`). Compiled path, one area. `:34` cites R-416, which F-129 cites: R-416 is open, and F-129's sentence on it did not change. |
| F-137 | `interpreter.md`, "How walk evaluates a program", `:14` (owed C128) and `:45` (owed C130) | no | Changed: walk's inference reaches varargs and tuple elements (R-511, R-1249 `FIXED`). A static argument that the result mentions is fixed by the expected type at a typed binding, a top-level variable, a field, an assignment and a declared return (F-459; R-510 `FIXED`). Walk now builds `:62` (P-48) and `:96` (P-74) in more places. Java's target typing and Scala's expected type give the same instances, so no correction is needed. |
| F-181 | `compiler.md`, "What the compiled path cannot compile yet" (the contracts and `where` paragraph) and "The checker's gaps", `:191` | no | Changed: a compiled call that opens a `where`-clause size runs (F-456); the entry's pointer to the skill is cut. The code generator, one area. `:66-76` (P-151) is true, and `:75`'s R-774 is open. |
| F-228 | the core, "Static parameters", and `library.md`, `:26`, which state walk's instance already; rows R-1008, R-705, R-716, R-717 | ground of a rewrite: "Reductions and comprehensions", `:114` | Changed: walk's reason is now that it "does not read the checker's types (P-12)"; R-510 (`FIXED`) leaves its list; the empty instance's sentence is reworded. Not a correction: walk's instance of a reduction is one area's (interpreter), and `:114` already states where the paths differ (R-1008). F-228 cites R-1008, so `:114` rests on this landing. `:114` ends in R-1008's workaround, which goes by P-180 (passage 1, below). |
| F-240 | `compiler.md`, "The checker's time" | no | The count and distance stages' times at climb batch 39b's gate: a measure. |
| F-251 | `compiler.md`, "The checker's gaps", `:191`; `library.md`, "The curator's decisions on the library" (`addLeft` and `addRight` in `List`) | no | Changed: `addLeft` and `addRight` are `List`'s alone, at its element type, and walk refuses a foreign element at load (R-799 `FIXED`). The library's design under P-151. A worker who adds a foreign element meets a loud refusal, and none is on record. `:70` stays true. |
| F-270 | `compiler.md`, "The checker's gaps", `:191` (owed C124); R-1370 | no | Changed: the compiled call at the opened size runs (F-456). The checker refuses such a call as a juxtaposition operand (R-1370), which is loud. One area. |
| F-307 | `interpreter.md`, "Natives", and `compiler.md`, "Natives"; `library.md` for `char`'s range | no | Changed: `char` raises `IntegerOverflow` outside 0 to 1114111 on both paths (R-857 `FIXED`); `signed`, `codePoint` and `char` name transfer helpers. A worker who passes a code point out of range now gets an error. `:103` (`signed`) stays true. |
| F-342 | `compiler.md`, "Traps of the compiled path", `:153` and `:155` (owed C125, C126); `interpreter.md`, `:43` (owed C129) | no | Changed, on both paths: a radix-point numeral that rounds to an infinity at its default is refused (R-980 `FIXED`); a `typecase` selector takes its default (R-963 `FIXED`); an `if` or a `try` of numerals alone joins at the narrowest default (R-1296 `FIXED`). `:84-88` state the rule that both paths now build (the review, Part 3, "Sentences that hold"). |
| F-368 | `interpreter.md`, `:49` (owed C131); `compiler.md`, "What the compiled path cannot compile yet" (the array literal, R-1245) | no | Changed: walk builds an untyped literal at its elements' narrowest type (R-49 `FIXED`) and a literal assigned at an array type (R-1025 `FIXED`); the checker accepts a numerals' literal in a typed tuple (R-1334 `FIXED`). NumPy and Scala's `Array(1, 2.5)` give the same elements, so no worker acts differently. |
| F-373 | `compiler.md`, "Traps of the compiled path", `:156` (owed C127) and `:157` (R-1041, the entries report's "For the skill writer") | no | Changed: a `label` whose value joins a numeral with a number compiles and runs (R-340 narrowed); "No `catch` clause takes an exit" is now part of the specification's reading. Compiled path, one area. |
| F-376 | `compiler.md`, "What the code generator does"; R-1367, R-1366, R-307 | no | Changed: an arm's cast reads its trait's static parameters (R-1364 `FIXED`); arms with `bool` or `opr` parameters are reached by no run. R-1367 is silent under walk: a plain declaration runs over a more specific generic one in a `bool` or `opr` parameter. Only an overload set with such a generic member meets it, a rare form, as climb batch 39 judged R-1358's written static argument. So it gets no line, and `:15` stays the rule. |
| F-377 | `compiler.md`, "Traps of the compiled path" (`:164`) and "What the code generator does" | no | Changed: R-1173's mention became "read in the code; no run shows one". `:40-45` stay true. |
| F-378 | `compiler.md`, "Traps of the compiled path", `:144-146`; R-1368 | no | Changed: a trait whose `extends` fixes a supertrait at a tuple answers at the tuple's elements (R-1171 `FIXED`); R-1368 dies (loud). The compiled tuple convention, one area. |
| F-393 | `compiler.md`, "What the code generator does" | no | Changed: a name in a type names no variable, so no task captures one (R-983 `FIXED`). |
| F-426 | `library.md`, "Designing a change" (rung B's "Revival changes", `CastError`) | no | Changed: `CastError`, which the team's library declared a `CheckedException`, is unchecked beside `MatchFailure`. Java's `ClassCastException` is unchecked too, and a `catch` that names `CastError` is unaffected. No failure is on record and no quiz case touches it, so no worker would act differently. |
| F-443 | `compiler.md`, "What the compiled path cannot compile yet"; R-1378, R-1379, R-1380, R-996, R-1280 | no | Changed: "give another value"; R-1378 to R-1380 and R-996's draw added; R-1151 (`FIXED`) gone. R-1379 is silent: the `ZZ32` element of `tupS((z, w))` runs unconverted. But only a compiled run against the one library, at a generic tuple parameter of mixed widths, meets it, so it is not a defect of every area. R-1378 and R-1380 are refusals, and R-996 and R-1280 die on the failing draw: all loud. |
| F-444 | `compiler.md`, "What the code generator does"; `library.md`, `:46` (the cover) | no | Changed: a direct call at a generic declaration at the cover (R-1333 `FIXED`). The compiled dispatch, one area. |
| F-448 | `compiler.md`, "The checker's gaps"; "What the compiled path cannot compile yet" (R-1245) | no | Changed: the checker types a numerals' array literal at its expected element type, else by the meeting rule (R-1151, R-1295 `FIXED`); `fortress typecheck` folds numerals (R-1330 `FIXED`). This builds P-173, which a model already assumes (`g: RR64[3] = [0 1 3]` holds floats, as Java's `double[]` does). |
| F-450 | no part: a probe of model lines, whose diffs P-87 holds for the curator; rows R-1172, R-1337, R-767 | no | Changed: the walls stand one behind another; what stops a run behind R-1172 is not measured. No worker acts on it before the curator rules on the diffs. |
| F-451 | `compiler.md`, "What the compiled path cannot compile yet" and "The runtime" | no | Changed: the matrix read runs (R-1171 `FIXED`); R-1335 (`FIXED`) gone. Compiled path, one area. |
| F-452 | `compiler.md`, "The checker's gaps"; walk's half: `tests/XXXSubscriptAssignTupleIndexWalk.fss` | no | Changed: the desugaring runs under the compile command, under either library, and not under walk (F-458); the subscripts are retried as one tuple index. Where a fix belongs is the checker's (one area). Walk's internal error is loud. `:47` stays true. |
| F-453 | `compiler.md`, "Traps of the compiled path", `:144-146` | no | Changed: the library's matrices define a method at a tuple's elements (R-1171 `FIXED`). One area. |
| F-455 | `compiler.md`, "What the code generator does"; R-996, R-1280 | no | Changed: plain narrowing bridges; the identity-hash tie (R-996). Compiled only, and loud when it dies. |
| F-456 | `compiler.md`, "The checker's gaps", `:191` (owed C124), and "The runtime"; R-1369, R-1370, R-1371 | no | New: a compiled call that opens a value to its size instantiates the callee at run time. Its limits are loud rows. "The choice a later worker would get wrong" (`CONST.RTTI⟦E⟧`) concerns the code generator only. |
| F-457 | `compiler.md`, "The checker's gaps" and "Traps of the compiled path" (the numerals bullets); R-1373, R-1374 | no | New: the checker converts a numeral at the expected type, and else meets a join's, an array literal's or a type parameter's numerals and typed values at the narrowest type that holds them. This builds `:86-88` and `:96`. Scala's widening of `if` branches and of `Array(1, 2.5)` gives the same types, so no correction is needed. R-1373 and R-1374 are refusals, which are loud. |
| F-458 | `interpreter.md`, "Where a fix of walk belongs" (`:53-61`, which lists tuple assignment among the desugarings walk turns off, as F-458 says); `compiler.md`, "The checker's gaps"; R-1318 | no | New: the compiled path desugars a tuple assignment in `AssignmentAndSubscriptDesugarer`, and its numerals convert at their variables' types. Walk refuses `(c, d) := (1, 0.5)` for `var d: QQ` (R-1318, 'Type mismatch assigning'), which is loud. Where a fix belongs, past the dead `PreDisambiguationDesugaringVisitor` rewrite, is one area's. |
| F-459 | `interpreter.md`, "How walk evaluates a program", `:14` (owed C128), `:45` (owed C130) and `:49` (owed C131); R-1317, R-12, R-706 | no | New: under walk, a place's declared type reaches its call and its array literal, and the values at one type parameter or in one untyped aggregate meet by one rule. This builds `:62`, `:88` and `:96` under walk. Two of its limits are silent: R-1317 (`y = if c then 1 else k end` for `k: ZZ64` binds the `ZZ32` 1) and R-12 (`[[\RR64\] 1 2 3]` is a `ZZ32` array, silent since this landing). Neither gets a line. The scans above find R-1317's shape only in two team demos, where the value converts downstream, and R-12's only where the written argument is the default. No failure is on record. This follows climb batch 38b's and 38c's reading of R-1296. |
| P-10 | POSITIONS alone (the coordinator's); `interpreter.md`, "The model program", for the check | no | Changed: two minutes; the pointer to the skill cut. Not about the language. |
| P-27 | `library.md`, "Designing a change", `:33` | no | Changed: "the microGPT programs" for "both". The rule is the library's and is already in its part. |
| P-29 | the core and `interpreter.md`, "The model program" | no | Changed: three programs. A rule of judging performance, not a picture of the language. |
| P-30 | `interpreter.md`, "The model program" | no | Changed: two minutes for the three quick checks; the rung definition cut. No skill passage states the old minute. |
| P-45 | the orientation, `:15`, unchanged | no | Changed: "three programs". `:15` states the rule, which stays true. |
| P-87 | the core, "model program", and `interpreter.md`, "The model program" | no | Changed: three programs, C5's vocabulary named, "still open and" cut. The model and its vocabulary, not the language. |
| P-151 | the orientation, `:66-76`, unchanged | no | Changed: "(R-799)" became "(F-251 holds them there)". `:66-76` and `:70` stay true; R-774 is open. |
| P-170 | `library.md` and `interpreter.md`, "Natives" | no | Changed: "the microGPT programs" for "both". |
| P-173 | the orientation, `:84-98`, unchanged | no | Changed: "(the checker refuses both, R-1151)" cut, the row being `FIXED`. `:84-98` stay true; `:98`'s R-1017 is open. |

## Passages to remove or rewrite

### 1. "Reductions and comprehensions", `:114`, "**Silent defect (R-1008): at some declared types the two paths sum in different types.** …": cut its last sentence

- **Ground.** F-228, which cites R-1008, and P-180. R-1008 is open (`NEGATIVE-VERIFIED`); rung W kept its walk half (`compile-ladder/rung-walk-numeral-places/REPORT.md`, section 9, decision 2: "R-1008 stays as it is", fork X3 not taken). The passage rests on this landing through F-228's citation of R-1008. Climb batches 37, 38b, 38c and 39 left this sentence to the coordinator only because no entry of their lists cited R-1008.
- **The words removed:** "In a program for both paths, write the static argument there."
- **Why.** The sentence is R-1008's workaround (the row's notes: "Workaround: `SUM[\RR64\]`"), and it teaches a worker to live with the defect. P-180 bars it from the skill. Home 1's exception keeps a silent defect's line "with its row and its effect and no workaround". Climb batch 38c's admission cut `:62`'s R-705 workaround the same way (its passage 1).
- **New words:** none. The line keeps its four other sentences, each still true:

  > **Silent defect (R-1008): at some declared types the two paths sum in different types.** For `SUM`, `PROD`, `BIG MAX` and `BIG MIN` without a written static argument, the checker takes the expected type of the place (`library.md`). Walk takes only the declared type of a local variable or of a top-level or local function's return. So `meth(): RR64 = SUM[j <- 0#4] huge(j)` raises `IntegerOverflow` under walk only. A field, a top-level variable and an assignment differ in the same way.

- **The claims kept, and their homes.**
  - The line, with its row and effect: the orientation, by home 1's exception. R-1008 is silent on the compiled path, and any worker who writes a reduction at a method's return, a field, a top-level variable or an assignment can hit it. The line goes when R-1008 closes.
  - The checker's instance: `library.md`, `:26`, which states it too.
  - Walk's places: F-228, unchanged in substance by this landing.
- **Homes of the removed claim.**
  - The workaround: R-1008's notes, which already hold it.
  - The library's own practice of writing the argument: `library.md`, `:26` ("In the library, write it, as its own sites do"). That is the library's rule (P-78), not a workaround, and it stays.
  - The sentence's provenance, for the skill writer: `references/sources.md:1310` and `:1809` ("R-1008's remedy (R14)").
- **R-1008 is named for the next fix batch that works in walk's evaluator**: `Evaluator.unwrittenAtTail`, where rung W left the reduction (decision 2).

## Passages checked and kept

These were found by the citations and the subject search above.

- **`:7`, "A path that departs from a rule here has a defect"**. The batch's new departures are rows, each a defect by this sentence: R-1317, R-12, R-1318, R-1367 under walk; R-1373, R-1374, R-1378, R-1379, R-1380 in the checker.
- **`:15`, "Overloads may differ in their static parameters (P-45)"** (P-45, F-376). True. R-1367 departs from "The most specific declaration runs", silently, in a rare form (table, F-376).
- **`:34`, "Silent defect (R-416)"** (F-129). True. R-416 is open. The row's claim states the overloading half. F-44 (`FACTS.md:50`) states the half that `:34` gives: walk accepts a type that extends two instantiations.
- **`:47`, "An indexed type's index parameter is bounded by `Index` (P-156)"** (F-452). True: "a tuple of `Index` types is an `Index`, so `m[i, j]` passes one index" is what the checker's retry accepts.
- **`:56-58`, `SEQV` and "Pairs, triples and lists are ordered only where their element types are (P-154)"** (F-92). True.
- **`:62`, "A type parameter that a call does not fix takes its bound, narrowed by the call's expected type (P-48)"** (F-137, F-459). True. Walk now builds it at a typed binding, a top-level variable, a field, an assignment and a declared return. At a call's argument it does not (R-705), a loud refusal, 'got arg BoxT[\Any\]'.
- **`:66-76`, "Three `where` forms are built (P-151)"** (P-151, F-181, F-251, F-270). True. R-774, R-777 and R-1313 are open, and F-255 is unchanged.
- **`:84-92`, "A numeral converts where it stands" and "An expression of numerals alone folds exactly"** (P-173, F-342, F-448, F-457, F-459).
  - True, and now built on both paths. The review's Part 3 reads the same.
  - `:86`'s refusal of a numeral that rounds to an infinity now holds also at the default (F-342). `:86` does not deny it.
  - `:92`'s folded quotient that "converts as a numeral does at a number type" is the rule. At a parameter, both paths depart: R-1374 in the checker, a refusal, and `tests/XXXFoldedQuotientAtParameterWalk.fss` under walk.
- **`:96`, "Arguments convert by declared coercions, and a generic call promotes (P-59, P-74)"** (F-128, F-137, F-459). True. R-1379 is the compiled path's departure at a tuple parameter against the one library (table, F-443).
- **`:98`, "A numeral can run a more specific declaration … (P-46)"** (P-173). True. R-1017 is open.
- **`:103`, the low-bits functions** (F-307). True.
- **`:114`**: the rest of the line, as above.

## Outside the orientation, for the skill writer and the coordinator

None of these is this workflow's to change.

1. **One-area passages that the landing makes false.** Each is already in the record landing's list (`record-landing/entries-report.md`, "For the skill writer"; `owed.md`, C124 to C132; the review, Part 3, items 1 to 9):
   - `compiler.md:191` (R-1173, `FIXED`; F-456), C124;
   - `compiler.md:153` (R-980, `FIXED`; F-342), C125;
   - `compiler.md:155` (R-963, `FIXED`; F-342), C126;
   - `compiler.md:156` (R-340's numeral case; F-37, F-373), C127;
   - `interpreter.md:14` (F-137, F-459), C128;
   - `interpreter.md:43` (R-980), C129;
   - `interpreter.md:45` (R-395, R-511, R-1211, R-1249, all `FIXED`; F-128, F-137), C130;
   - `interpreter.md:49` (R-1025, `FIXED`; F-368), C131;
   - `library.md:29`'s R-1211 clause (F-92), C132.
   - Also `compiler.md:157`, the late exit, against F-373's reading of the specification (the entries report, "For the skill writer").
2. **P-180 workarounds in the area parts whose rows an entry of this list cites.** P-180 drops them from the skill. Each is one area's, and the curator decides any move:
   - `interpreter.md:44`, "Write the value at the declared type." (R-387; F-128);
   - `interpreter.md:46`, "Declare the function at the parameter's arrow type." (R-1083; F-128);
   - `compiler.md:168`, the same sentence (R-1084; F-128);
   - `compiler.md:145`, "Add a second value parameter beside the pair" (R-1055; F-378);
   - `compiler.md:146`, "Write no such call in a compiled program." (R-1056; F-378);
   - `compiler.md:147`, "So write no compiled program that relies on `finally` after an exception or an `exit` leaves the `try`." (R-890; F-373);
   - `compiler.md:149`, "Bind its value in a statement of its own." (R-322; F-373);
   - `compiler.md:154` and `interpreter.md:41`, "Assert no value for it in a test." (R-962; F-129).
3. **Not yet in any part**, each in the home that the table names: R-1367 (`interpreter.md`, "How walk evaluates a program", the overload choice at `:22-25`); R-1317 and R-12 (`interpreter.md`, the departures from "Numbers", `:39-49`); R-1379 (`compiler.md`, "Traps of the compiled path"); the checker's retry of a subscripted assignment at one tuple index, and that the Operators case is unreachable (F-452, `compiler.md`, "The checker's gaps"); the live and the dead tuple-assignment desugarings (F-458).
4. **R-1376**, a silent walk defect that the batch opened: a folded constant that rounds to an infinity at `RR64` is that infinity. No FACTS entry cites it, so this admission's list does not reach it. Judged by the same test, its shape, a constant beyond `RR64`'s range written in numerals, is rarer than R-1317's.
5. **The regression quiz.**
   - Case 8(b)'s "Expected" writes the static argument "because a method's return type directs the checker and not walk", and its "Skill" names `:114`. After the cut, `:114` still gives the difference, and the core's "Static parameters" gives walk's instance at a local variable's type, so both of the key's right answers stay derivable. The quiz author checks the case against the new text.
   - Case 21's "Evidence" lists R-510 as `NEGATIVE-VERIFIED`. It is `FIXED` (`0bd4e6a5ba`). The case's answer does not change: R-705, the call's argument, is open.

**Rows named for the next fix batch.**

- R-1008, the silent defect whose line `:114` keeps (walk's half, `Evaluator.unwrittenAtTail`).
- Not admitted, and named for the batch that works in walk's evaluator: R-1317 (its cell if.11 waits for P-12, by its notes), R-12 (the review's finding 5: run 4's rung H, else climb batch 40's walk line), R-1318 and R-1367.
