<!-- The specification freed of the gap ledger, 2026-12-24, on the curator's words of 1 December ("Like no bug mentions in specs"): what was cut from `Specification/` and where each fact stands now, the cases in doubt, how the practice of naming ledger rows in the specification began, the proposed words for the skill and the batch roles, the edits of the ledger and of FACTS, and what landed after climb batch 44's run 2. -->

# The specification without the gap ledger

Branch `wip/spec-no-ledger`, cut from `main` at `758d644e2b`, merged with run 2 of climb batch 44 (`d6d6314006`) and landed on 24 December 2026. The section "What landed" says what the merge changed. The sections between describe the work as it stood before the merge.

## What landed

- **The guard.** `ledger.py landing-check d6d6314006` said 305 findings on `main`, all of them lines of `Specification/`. It says "no finding" now.
- **Run 2's mentions.** Nine entries of Appendix I that run 2 had added or changed named rows. Each fact stands in its row, so I cut the mention and kept the rule for the language:

| Appendix I entry | Rows cut |
|---|---|
| `revival-numerals` | R-387, R-528, R-956, R-1016, R-1059, R-1408 |
| `revival-numeral-results` | R-559, R-1075, R-1317, R-1608, R-1701 |
| `revival-export-one-definition` | R-841, R-1227 |
| `revival-size-conditions` | R-1587 |
| `revival-mutable-field-setter` | R-1702 |
| `revival-trait-field-receiver` | R-1703 |
| `revival-opr-parameter-reach` | R-342, R-1520, R-1569, R-1571, R-1642, R-1643, R-1644 |
| `revival-numeral-beside` | R-1016, R-1277, R-1449, and two expected failures without a number, which are R-1736 and R-1737 |
| `revival-generic-equals` | R-1016 |

- **Two sentences on both implementations** lost their departures, and would have claimed too much without them. So `revival-numeral-beside` now says that five named programs read a numeral as the text says, and `revival-trait-field-receiver` that the reference is refused.
- **The record.** The 17 edits of the script are in. R-1744 holds the abstract function at the top level, and R-1745 the modifier `io`. Both programs ran again with the main tree's build of run 2, and gave the output of the draft rows. R-1241 is closed by `e790ac08d6`.
- **Citations by line.** 92 had moved. Those of the record, PLAN, the review queue and the maps are corrected, but for two of the queue (`changes.tex:3441-3444` and `reductions.tex:37-41`), which tell a past state. The 18 of the skill's `references/sources.md` are as they were, since I edit no skill. `spec-citations.py d6d6314006 <the landing>`, without `--apply`, prints them.
- **PLAN.** The step that asked for R-699 and R-706 in `revival-dispatch` is cut, and so is the one on R-1241. The question on "a gap of the type checker" is marked done.
- **The PDF** is built from the landed text: 753 pages, before 771, with no wrong reference. No line of it names a row or the ledger; 291 did.
- **The web edition** is made again, both editions. No page names the ledger. `check.js` passes on both. The revival's paragraph of the preface keeps its id, because a note of the curator hangs on it. `spec2html.py` holds that id now.

## What was true before the merge

- No line of `Specification/` names a ledger row, the ledger or the worklist. 118 lines did, and they named 205 rows. The check: `grep -rnE 'R-[0-9]{2,}|[Ll]edger|\brows?[~ ][0-9]{2,}|worklist' Specification --include=*.tex` prints nothing.
- No sentence that I know of reports a bug of this implementation. The boxes that described walk's inference and its reductions are gone whole. The sentences "until 9 October it refused ..." are gone too: they told repairs of bugs.
- Each effect in Appendix I now says what the change means for programs: what is valid, what is refused, what a call answers.
- 20 files changed, 435 lines in and 1,985 out. The two commits are `e790ac08d6` (Appendix I) and `f1377e6f4f` (the chapters).
- `Specification-1.0-frozen/` is not touched, and no sentence of the team's is changed.

A script checked the LaTeX of the changed files: braces, environments and labels fit.

## What was cut, and where each fact stands

I compared each cut departure with the row that it named. The row holds the fact, except in the cases under "Facts whose home needed work".

| Appendix I entry | Rows that it named |
|---|---|
| `revival-rule` | R-402, R-406, R-414 |
| `revival-conditional` | R-773, R-774, R-781, R-867, R-1407 |
| `revival-covariance` | R-404 |
| `revival-nothing` | R-331 |
| `revival-integers` | R-441, R-523 |
| `revival-superseded` | R-404 |
| `revival-reductions` | R-20, R-424, R-425, R-645, R-662, R-716, R-717, R-718, R-1007, R-1008 |
| `revival-comprises` | R-22, R-487, R-489, R-490, R-551, R-595, R-596, R-597, R-598, R-636, R-664, R-682, R-751, R-752, R-753, R-754, R-755, R-756, R-771, R-778, R-1173, R-1369, R-1370, R-1371 |
| `revival-shifts` | R-381, R-383, R-442 |
| `revival-inference` | R-20, R-21, R-387, R-391, R-412, R-508, R-515, R-516, R-518, R-541, R-559, R-616, R-645, R-662, R-716, R-717, R-718, R-762, R-765, R-766 |
| `revival-expected-contexts` | R-425, R-455, R-560, R-642, R-644, R-660, R-705, R-758, R-1009, R-1010, R-1012, R-1018, R-1021, R-1036, R-1339 |
| `revival-overloading` | R-398, R-537, R-539, R-611, R-696, R-724, R-759, R-779, R-787, R-788, R-893, R-1048, R-1212, R-1268, R-1269, R-1270, R-1271 |
| `revival-bound` | R-339, R-412, R-1056 |
| `revival-dispatch` | R-538, R-1437 |
| `revival-coercion-walk` | R-19 |
| `revival-covering` | R-665, R-725, R-728 |
| `revival-meet` | R-492, R-546, R-547 |
| `revival-proof` | R-487 |
| `revival-varargs` | R-604, R-1085, R-1086 |
| `revival-paramtype` | R-405, R-620, R-622, R-652 |
| `revival-rational-rounding` | R-330, R-635 |
| `revival-object-kinds` | R-908, R-923 |
| `revival-sizes` | R-683, R-767 |
| `revival-self-type` | R-407, R-893 |
| `revival-index` | R-805, R-806 |
| `revival-export-abstract` | R-816, R-841, R-844, R-1348 |
| `revival-export-cover` | R-448, R-769, R-834, R-841, R-1333, R-1420 |
| `revival-native-helpers` | R-846, R-849, R-864, R-865, R-928 |
| `revival-nan-comparison` | R-440 |
| `revival-char-redundant-literal` | R-898 |
| `revival-int-conversions` | R-349 |
| `revival-numerals` | R-79, R-325, R-387, R-454, R-486, R-528, R-862, R-943, R-944, R-946, R-956, R-1016, R-1059, R-1406, R-1408 |
| `revival-string-literals` | R-908, R-945 |
| `revival-numeral-numbers` | R-1131, R-1132 |
| `revival-environment` | R-320, R-841, R-1033, R-1034 |
| `revival-supported` | R-11, R-15, R-29, R-82, R-121, R-122, R-307, R-320, R-652, R-665, R-701, R-774, R-779, R-781, R-1106, R-1157, R-1367 |
| `revival-overview-shorthands` | R-1261, R-1262 |
| `revival-export-bodiless` | R-841 |
| `revival-typecase-names` | R-498, R-964, R-1209, R-1418 |
| `revival-implemented-types` | R-405 |
| `revival-array-element-type` | R-1245, R-1414, R-1450 |
| `revival-export-unexported-abstract` | R-841 |
| `revival-array-rank-three` | R-1245 |
| `revival-size-conditions` | R-1587, R-1631, R-1632 |
| `revival-dotted-specificity` | R-1271, R-1438, R-1553 |
| `revival-opr-parameter-reach` | R-342, R-1520, R-1569, R-1570, R-1571, R-1642, R-1643, R-1644, R-1645 |
| `revival-numeral-beside` | R-1016, R-1017, R-1277, R-1449 |
| `revival-generic-equals` | R-1016, R-1541 |
| `revival-notrevised` | R-446, R-713 |

| Chapter | Rows that it named |
|---|---|
| `advanced-lib/algebraic-constraints.tex` | R-774 |
| `advanced-lib/numbers-advanced.tex` | R-404 |
| `advanced/overloading.tex` | R-398, R-487, R-492, R-537, R-1212 |
| `appendices/overloading-function.tex` | R-487 |
| `basic/conversions-coercions.tex` | R-19 |
| `basic/evaluation/parallelism.tex` | R-82 |
| `basic/expressions/ranges.tex` | R-387 |
| `basic/expressions/reductions.tex` | R-716, R-1007, R-1008 |
| `basic/inference.tex` | R-20, R-307, R-425, R-510, R-587, R-589, R-591, R-592, R-616, R-705, R-706, R-716, R-717, R-762, R-1009, R-1010, R-1012, R-1021, R-1036, R-1367 |
| `basic/operators/opr-overview.tex` | R-440, R-774 |
| `basic/overloading.tex` | R-538, R-1437 |
| `basic/trait-parameters.tex` | R-404 |

**Sentences that told a departure without naming a row.** Each stands in FACTS or in a row:

| What the text told | Where it stands |
|---|---|
| Walk takes the argument's run-time type at dispatch, so it can run a narrower instance | P-48, F-273 |
| Walk gives an unfixed type parameter its bound, and leaves open one whose bound names itself | F-141, F-143 |
| How walk and the checker instantiate a reduction that writes no static argument | F-228, F-364 |
| Walk does not dispatch a converted call of an overloaded method again | F-128 |
| Walk compares a generic trait's functional methods on the instance that a call makes | P-45, F-26 |
| Walk's search through `comprises` clauses stops at a cycle, 10,000 steps or 4,096 combinations | F-27, F-145 |
| Which readers of the checker take a conditional extension at every instance | F-255 |
| What the checker's exclusion test reads of a static parameter's bounds | F-277 |
| Walk refuses a program's own type named `Index` | F-278 |
| The prelude prints and concatenates an `Object`, not an `Any` | F-296 |
| The prelude's `SUM` takes no static argument | F-109 |
| The prelude's varargs, and what the code generator does with them | F-390, R-604 |
| A type alias in a `where` clause does not reach the header's other clauses | F-615 |
| An api's function declared with an arrow type does not run compiled | R-1035 |
| `fortress api` replaces a file, and declares what another exported api declares | R-1226, R-1227; the text still states both as the command's behaviour |

**The history of the boxes.** The entries on inference and on reductions told how their boxes about walk changed, revision by revision. Git holds that, and the reports of the rungs hold the reasons: `perf-probes/walk-plain-bound/REPORT.md`, `rung-walk-elements/REPORT.md`, `rung-walk-instance/decision-record.md` and `reviews/p1-judgement.md`.

### Facts whose home needed work

- **An abstract function declaration at the top level runs on neither path.** No row held it. A draft row is below, with its run.
- **Nothing checks the modifier `io`.** No row held it. A draft row is below, with its run.
- **Walk makes a size of 2^31 or more, read as a value, a `ZZ64`.** R-387 holds it, but only in its notes: its claim is another gap, a declared return type that walk does not convert to. So R-387 holds two gaps. The edit below adds the passage on sizes to its citation. A split is owed.
- **The checker does not hold the libraries' own files to the rule that a numeral type is written only as a parameter type.** I found no row and no FACTS entry for it, and I ran nothing. The sentence stood at `changes.tex:5903-5904` of `758d644e2b`.
- **The export cover does not reach a dispatch method's arm, a generic covered declaration, a varargs or tuple parameter, or a functional method.** The text said that "no run shows one". F-473 holds the cases that work. The sentence stood at `changes.tex:5189-5192` of `758d644e2b`.

## The cases in doubt

I followed the curator's words: the specification says what the language is. In each case below I kept something or cut it by my own reading.

**Kept, because a decision of the curator asks for it:**

1. **The box on walk's choice of a coercion (P-59).** It states the limit and that walk is to follow the text later. The two expected-failure tests and R-19 are out of it. P-59 names the tests.
2. **`covariant`: "neither the interpreter nor the compiled path implements" it (P-97).** The same half sentence stays in the entry and the box of the superseded rational chapter.
3. **The preface's list of features not yet supported (P-179).** It is the team's list, brought in line with the tree. Some items name a path, as "varargs parameters in compiled code". So does the sentence of the introduction, "also supported under the interpreter". The entry's effect lost its list of limits by rows.
4. **The statement that most operations of the components chapter are not built (P-179),** in the box at the head of that chapter and in the entry on the overview.
5. **The compiled path's restriction that two generic overloads agree on their static parameters by position.** P-45 keeps it as a rule of the language, and the box calls it no rule of the language. F-174 records that conflict as the curator's. I took only the row out.
6. **What walk does with a numeral that does not fit (P-172, P-176):** it refuses it when the place runs.

**Kept, by my reading:**

7. **A sentence that says that an implementation follows the text,** with the tests that show it. It reports no bug. About 70 lines of Appendix I speak so. A stricter reading of "says what the language is" would cut them too.
8. **A bug of the past where it is the reason for a rule,** as in the entry on the integer conversions: "`widen` of the `NN64` 2^64-1 gave the `ZZ64` -1".
9. **An open question of the text itself,** without its row: whether an opened size counts for the overloading rules (R-682), and the instance of a size that only dispatch reaches (R-446).
10. **The box on deferred exceptions** beside the team's draft note, which says that they are not supported. The box says that the interpreter supports them.

**Cut or changed, by my reading:**

11. **"Whether the rule or the check is to change is open" (R-834, R-1348).** The rows are `CONTESTED` and hold the question.
12. **The box on a parameter without a type.** It told what the checker does not infer. It now says that the inference is not yet described, and that until it is, a component that leaves out such a type is refused. That is the decision of 8 October that the entry names. Walk runs such a function (R-405).
13. **The box on reductions.** It keeps the type that directs the desugaring, in the words that the entry had: the expected type, else the type of the body. The chapter on inference still says that its own rule gives such a parameter its bound. That tension stood in the old text too.
14. **Two draft notes that the revival had rewritten,** at the head of "Static Expressions" and of "Static Parameters". They now say only what is supported. The team's original notes are not back, since they are no longer true.
15. **Quotations of the revival's own earlier text** that reported a bug, in five entries. A short remark stands in their place.
16. **"A stack overflow of the type checker" and "of the interpreter",** in what a return to route C would need. The need stays, in other words.

## How the practice began

An analysis of 2 December answers this, with its evidence: `explorations/coordinator/process-engineering/row-mentions-2026-12-02/spec.md`, "How the practice emerged". I checked its two quotations and its first commit in git. In short:

1. **26 September, climb batch 5.** The first mentions came with the first revision of the text, `3924e7ec3a`. The brief asked for one: a callout with "a pointer to the decision record and ledger row 404" (`CLIMB-BATCH-5.md:118`). The rung also stated an effect "by the ledger row (row 402) rather than as done or not done, so that the text is true whether or not rung Z lands" (`rung-spec-route-a/decision-record.md:521`). So the pointer solved one batch's question of order.
2. **4 to 8 October.** The skill `fortress-repo` was written. Its writer read the practice in the entries of Appendix I and made it a rule: the effect names each departure "with its ledger row".
3. **The rule never reached the curator.** P-96 lists what an entry of Appendix I holds and names no departure. It hands "what else an Appendix I entry holds" to the skill.
4. **The cost was met by another rule.** A repair makes such a sentence false, as climb batch 9's review found. The answer was a new item in every report, "Sentences of the specification made false".

The entry count grew with it: 8 lines of Appendix I named a row on 27 September, 103 on 17 October, 234 on 19 December.

**After 1 December** nothing changed for a worker. That analysis drafted new words, but they wait among questions to the curator, and the skill still asks for the rows. Run 2 of batch 44 follows it today: three of its branches add 8 lines that name a row.

## The proposed words

These live texts told a worker to write a row or a departure into the specification, or to look for one there. I edited none of them. The coordinator landed its own words for the skill and the roles, and the guard, in `09d9dfa079`, before this landing.

**1. `.claude/skills/fortress-repo/references/specification.md:19`,** "Changing the text":

- Now: "Every change of the text has the four parts below, so that no disagreement between the text and an implementation stays hidden."
- New: "Every change of the text has the four parts below, so that a reader sees what the revival changed, and why."

**2. The same file, step 1, first item:**

- Now: "the affected sections, the change, its rationale and its effect. The effect names each departure: each way in which walk or the compiled path does not do what the new text says, with its ledger row."
- New: "the affected sections, the change, its rationale and its effect. The effect says what the change means for the language and for programs: which programs become valid, stop being valid or answer otherwise. It reports no bug of walk or the compiled path."

**3. The same file, step 2,** a sentence after the form of the callout:

- New: "The callout says what changed in the language. It reports no bug of walk or the compiled path."

**4. The same file, "When the text and an implementation disagree",** the last item:

- Now: "If the passage has an Appendix I entry, name the departure or the conflict in the entry's effect, with its ledger row. Then the text claims no more than holds."
- New: "Do not write the departure or the conflict into the specification. Its ledger row cites the passage. `python3 explorations/coordinator/tools/ledger.py find --cites Specification/FILE` lists the rows that cite a file. Only a decision of the curator puts a limit of walk or of the compiled path into the text, as P-59 does for walk's choice of a coercion."

**5. The rule on the direction,** in `references/records.md`, "The gap ledger", after "Cite a row as `R-307` ...":

- New: "**A row points to the specification, never the other way.** The row's specification cell cites the passage that the gap departs from. No line of `Specification/` names a row or the ledger, or reports a bug of this implementation. The specification says what the language is, and it lasts. A row changes and closes."

**6. `references/records.md`, "Sentences of the specification made false":**

- Now: "Such a sentence says what walk or the compiled path does. It is in the effect of an Appendix I entry (`Specification/appendices/changes.tex`), or in a `\revision` or `\note{}` box beside a passage."
- New: "Few sentences say what walk or the compiled path does: the preface's list of features not yet supported (`Specification/fortress/preamble.tex`), an effect in Appendix I that says that an implementation follows the text, and a `\revision` or `\note{}` box that a decision of the curator asks for."

**7. `explorations/coordinator/batch-roles/gather.md:24`,** item 4:

- Now: "... (or a test of today's behaviour, if none can show it) and a row, name the row in the text's entry of Appendix I, and the mismatch in `forCurator`."
- New: "... (or a test of today's behaviour, if none can show it) and a row whose specification cell cites the passage, and name the mismatch in `forCurator`. Write neither the row nor the departure into the specification."

**8. `batch-roles/rung.md:32`:**

- Now: "For each ledger row that you close, look at what `grep -rn '~<row>' Specification --include=*.tex` prints;"
- New: "Write no ledger row and no bug of an implementation into the specification;"

**9. `batch-roles/record.md:3` and step 3:**

- Now: "the specification's sentences on what is built". New: "the specification's sentences that the batch made false".
- Step 3, a last sentence: "Write no ledger row and no bug of an implementation there."

**10. `batch-roles/reviewer.md:16`,** item 4:

- Now: "Each sentence that a report calls made false is corrected."
- New: "Each sentence that a report calls made false is corrected. No line of `Specification/` names a ledger row or reports a bug of an implementation: `grep -rnE '[Ll]edger|\brows?[~ ][0-9]|R-[0-9]{2,}|NEW-' Specification --include=*.tex` prints nothing."

**11. `explorations/coordinator/PLAN.md:119`:** cut "which the next rung that edits Appendix I's `revival-dispatch` names beside R-538 (review.2 under "Climb batch 14, listed for his review")". `PLAN.md:386` asks whether to reword the sentence on "a gap of the type checker". That clause is cut, so the item is done.

**12. `references/sources.md:405-408`** gives the grounds of texts 2 and 4. The skill's writer changes it with them.

A guard in `ledger.py landing-check` could run the grep of text 10 at each landing. That is a change of the tool, for the coordinator to give.

No text under `explorations/coordinator/tools/` tells a worker to write a row into the specification. I searched the skills, the roles, the tools and PLAN for the words row, ledger, departure, bug and defect beside specification, Appendix I or callout.

## The edits of the ledger and of FACTS

`explorations/reviews/evidence/specification-without-ledger-2026-12-24/record-edits.py` held them word for word and wrote them with `ledger.py rewrite` and `record.py set`.

| Entry | Edit |
|---|---|
| R-387 | its specification cell also cites `basic/trait-parameters.tex`, "Nat and Int Parameters", from which its second gap departs |
| R-405 | its cell cites the section "Type Inference for Components", not the box |
| R-539, R-546, R-551, R-616, R-706, R-893 | the note that a box or an entry of Appendix I names the case goes |
| R-663 | the rule on an open type parameter is stated from `reviews/p1-judgement.md`, not from the box |
| F-171, F-174, F-273, F-294, F-345 | "Appendix I names" and "the callout says" go; the rows stay |
| F-173 | walk's departures are named by their rows, since the boxes are gone |

**R-1241** is about a stale sentence of Appendix I. The cut repaired it, and the row is closed.

**Citations.** Every row that is not closed and that the text named has a specification cell with a passage, but for these, which say `silent`: R-407, R-498, R-528, R-663, R-752, R-756, R-846, R-864, R-923, R-928. I read their claims, and the text settles none of them, so I prepare no citation.

**Two draft rows, now R-1744 and R-1745.** Both were run on 2026-12-24 with the code of `04d3f8648b`, by `old-fortress.sh`, under walk and compiled against the prelude:

    | ? | an abstract function declaration at the top level runs on neither path: `area(s: Shape): ZZ32` beside `area(s: Circle): ZZ32 = 3` and `area(s: Square): ZZ32 = 4`, for `trait Shape comprises { Circle, Square }`, stops walk and the code generator | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/functions.tex`, "Abstract Function Declarations" | none | the cleaning of the specification | Walk: '** bug! Function definition should have a body expression.' `bin/fortress compile`: 'Abstract function declarations are only supported in traits. node = area(s:Shape):ZZ32'. In a trait an abstract declaration works on both paths. Workaround: leave the abstract declaration out. |
    | ? | neither path checks the modifier `io`: a function without it calls one that has it, `plain(): () = say("x")` for `io say(s: String): () = println(s)`, and the program runs under walk and compiled, where the specification forbids the call | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/functions.tex`, "Function Declarations" | none | the cleaning of the specification | Both paths print the line. `println` itself carries no `io` in the library's api (`Library/FortressLibrary.fsi:2857`), so a check would refuse most programs until the library declares it. |

**Citations by line.** `spec-citations.py`, beside the other script, maps each citation of a line of `Specification/` in the skills, the record, PLAN, the queue, the maps and the tests to its new line. Before the merge it found 95 that moved, 17 of them at a line that the change rewrote. `--apply` writes the ones that only moved, but never FACTS, POSITIONS or the ledger. For those three it prints the list: 6, 3 and 3 lines.

## Other points

- **Sentences of the specification made false:** none.
- **For FACTS:** no new entry. The six entries above changed, and seven entries of FACTS and POSITIONS have new line numbers.
- **A defect in the record:** R-387 holds two gaps (above).
- **Questions for the curator:** none that stops the work. Case 7 is the one that he may want otherwise: the sentences that say that an implementation follows the text.
