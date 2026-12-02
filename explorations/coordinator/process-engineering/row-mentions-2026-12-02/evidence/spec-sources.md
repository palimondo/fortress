# Sources: the earliest commits that wrote a mention, and what told the workers to write them

Facts only; no judgement. Dates are UTC commit dates. `mentions.tsv` names, for each mention, the commit that last wrote its line (`git blame -w -M`); a line that a later commit reworded names the reworder, not the first writer. Section 1 below gives the first writers by `git log -G'rows?~[0-9]' -- Specification` in date order.

## 1. The first ten commits that wrote a mention (git log -G, date order)

| # | commit | date | message's first line | first added line with a mention |
|---|---|---|---|---|
| 1 | 3924e7ec3 | 2026-09-26T16:14Z | The specification states instantiation exclusion, and its refused examples take the library's shapes | `its comparison of \KWD{nat} and \KWD{int} arguments is row~402 of the` |
| 2 | 396ee649f | 2026-09-26T17:09Z | The review's repair: the specification states the checker's numeral case, rows 406 and 408 get their expected failures | `arguments (row~402 of the revival's gap ledger). It does not yet refuse` |
| 3 | d9c415395 | 2026-09-27T05:48Z | The specification's number chapters describe the flat library, and the old rational tower is kept as a superseded design | `the revival's worklist and row~404 of its gap ledger.}` |
| 4 | d8e0cd28e | 2026-09-28T14:58Z | The specification reads a comprises clause as the later Types chapter does, and a trait with static parameters may stand unlisted  | `not refused (row~487 of the revival's gap ledger). It compares the declarations it sees by their names: for a parameterized \VAR{T} its verdict can de` |
| 5 | f052e82f5 | 2026-09-28T15:58Z | Climb batch 7C: the review's repair, the Effect's sentence on row 490 made exact and row 492 gated on both paths | `not refused (row~487 of the revival's gap ledger). It compares the declarations it sees by their names: for a parameterized \VAR{T} its verdict can de` |
| 6 | 581356f32 | 2026-09-28T19:45Z | The specification states the integer rules of 2026-09-22 and 24, gives the coercion example its exclusions, and names the rational | `\EXP{\mathbb{Z}} nor \VAR{shift} (rows~381, 383 and~442 of the revival's gap ledger).` |
| 7 | f54ffac90 | 2026-09-29T06:28Z | The specification's type-inference chapter states the rule the compiled checker builds, and a size used as a range's component con | `declarations that a numeral left tied, and not always the same one (row~391 of` |
| 8 | 576b4c287 | 2026-09-30T07:19Z | The specification's overloading chapters state the 2011 model the checker runs: overloads may differ in static parameters, and a d | `subtype of another (row~492 of the revival's gap ledger).}` |
| 9 | 8f7e183d4 | 2026-09-30T07:27Z | Walk chooses between a generic declaration and a plain one on their declared domains, dispatches a converted call again, and loads | `declare, except generic dotted methods (row~21 of the revival's gap ledger), and` |
| 10 | f3032eed8 | 2026-10-02T19:04Z | The compiled checker binds a type parameter nothing at a call fixes to its bounds under the expected type, never BottomType, and t | `(row~508 of the revival's gap ledger); a call that the rule instantiates at the` |

The first, `3924e7ec3` (2026-09-26 16:14 UTC), is climb batch 5 rung S ("Specification, route A"): it wrote the Appendix I section "Changes Made by the 2026 Revival to the Working Draft" in `Specification/appendices/changes.tex` (402 lines changed) and the first ledger-row mentions, e.g. "its comparison of nat and int arguments is row~402 of the revival's gap ledger" and "(row~406)". No earlier commit touches `Specification/` with a row mention (`git log -S'gap ledger' -- Specification` has the same first commit). The skill `fortress-repo` did not exist until 2026-10-04 (`70736a81d`), so these first ten commits (2026-09-26 to 2026-09-30) were written under briefs and decision records only.

## 2. Passages that ask for, allow or show a row citation in the specification

Quoted from the commit named; `explorations/coordinator/CLIMB-BATCH-5.md` is the brief of rung S.

### 2.1 CLIMB-BATCH-5.md, rung S, "What it closes" (sentence first in `3d5be3142`, 2026-09-26 10:26 UTC, "Climb batch 5: decision record and manifest, a draft for review"; line 153 at `3924e7ec3`)

> **What it closes.** No ledger row. Notes appended: row 402, that the specification now states the rule over sizes (the checker's size case is rung Z's); row 331, that the specification's `Nothing` is the library's `Nothing[\T\]`; row 404, that the covariance callout points to it.

(Direction is ledger row to specification: notes appended to the rows. The same brief, line 118 at `3924e7ec3`, in the where-clause bullet: "its callout carries one sentence: that the type group's later design declares variance with a `covariant` modifier ..., that it is implemented on neither path, and a pointer to the decision record and ledger row 404." -- CLIMB-BATCH-5.md at `3924e7ec3`. That is an instruction to put a ledger row in a callout of the specification.)

### 2.2 rung-spec-route-a/decision-record.md (`explorations/compile-ladder/rung-spec-route-a/decision-record.md`, at `3924e7ec3`, 2026-09-26 16:14 UTC; first written the same commit)

Line 201, the callout sentence as fixed:

> and the callout, whose `covariant` sentence is: "The type group's later design declares variance instead with a covariant modifier on a static parameter (the team's later Types chapter, Luchangco, 2012), which is implemented on neither the interpreter nor the compiled path; the revival's decision record and row 404 of its gap ledger say what is known of it."

Line 523, among the rung's decisions:

> - The size-exclusion effect stated by the ledger row (row 402) rather than as done or not done, so that the text is true whether or not rung Z lands.

(Line 523 is the only place the decision record says how an Effect states a departure: by its ledger row.)

### 2.3 CLIMB-BATCH-6.md, rung for the number chapters (`73f8ccf9b`, 2026-09-26 19:34 UTC; "Climb batch 6's decision record and manifest, drafted for review")

> **What it closes.** No ledger row. Notes appended: row 404 and worklist item 12, that the superseded chapter's callout points to them; rows 424 and 425, that `reductions.tex` carries the note.

(The brief expects `reductions.tex` and a superseded-chapter callout to carry row numbers; the rows 424 and 425 mention first reaches the specification in `d9c415395`, 2026-09-27.)

### 2.4 `fortress-repo` references, specification part (`.claude/skills/fortress-repo/references/specification.md`; first as `area-specification.md` in `70736a81d`, 2026-10-04 10:34 UTC "The three project skills", renamed at `8de05ad84`, 2026-10-06)

`70736a81d`, in the section on a conflict between the text and the tree:

> Where the decisions on record settle it, fix the side they settle. Where they do not: the text stays as written, a ledger row records the departure, a gated `XXX` test asserts the text's answer on the path that departs (`tests-writing.md`), and the row is named among the departures in the passage's Appendix I entry, so that the text claims no more than holds.

`8de47c11c` (2026-10-05) turns it into a list:

> - Write a ledger row that records the departure.
> - Write a gated `XXX` test that asserts the text's answer on the path that departs (`tests-writing.md`).
> - If the passage has an Appendix I entry, name the row among the departures in that entry, so that the text claims no more than holds.

`ca492993f` (2026-10-07 04:15): "- If the passage has an Appendix I entry, add the conflict's ledger row to the departures that the entry lists. Then the text claims no more than holds."

`24af7743b` (2026-10-08 22:54): "... add the conflict's ledger row to the departures that its effect lists."

`9a9c30d95` (2026-10-08 23:30, "the cold reads' fixes"), in the list of what an Appendix I entry gives, and still at HEAD (lines 22 and 58):

> - the affected sections, the change, its rationale and its effect. The effect names each departure: each way in which walk or the compiled path does not do what the new text says, with its ledger row.
> - If the passage has an Appendix I entry, name the departure or the conflict in the entry's effect, with its ledger row. Then the text claims no more than holds.

`git log -p --follow` on the file shows no other passage with "row" or "ledger" about the specification; the passages in `be000aa07` and `333351df3` about "the row of its design area" are the design-area table of the exploring part, not ledger rows.

### 2.5 Appendix I's own instructions (`Specification/appendices/changes.tex`)

The section's introduction (lines 18-63 at HEAD, first in `3924e7ec3`) says "Each changed passage carries a box headed 'Revised by the 2026 revival' that points to its entry here" and "Each entry gives the affected sections, the change, its rationale, its effect, the original text, and what reversing to the alternative not taken would require." It says nothing about ledger rows; `git log -S'ledger' -- ` on lines 1-63 finds no instruction. The words "of the revival's gap ledger" are only in entries and boxes, never in the introduction.

### 2.6 Later batch briefs that name the specification's row mentions (all `explorations/coordinator/CLIMB-BATCH-*.md`)

These ask a rung to edit or to find specification sentences by their row numbers, i.e. they treat the mentions as existing:

- CLIMB-BATCH-10.md line 111 (batch 10, read at HEAD): "in `Specification/appendices/changes.tex`, the entry 'The inference of a call's static arguments', the sentences listed abo..." and line 156: "in that file's entry 'The traits that extend a closed trait', the checker's sentence for row 597's half".
- CLIMB-BATCH-11.md line 137: "A callout at `type-inference.tex:44-45` and an Appendix I entry, naming row 405 too."; line 235: "A grep of `Specification/` for these rows' numbers finds none."
- CLIMB-BATCH-14.md lines 164 and 237: "Specification/appendices/changes.tex (the entry 'The contexts that give a call an expected type', ... its sentence on row 455" and "(the entry 'When two sizes are the same', its Effect's last sentence ...), for row 676."
- CLIMB-BATCH-18.md line 212: "In Specification/appendices/changes.tex, the entry 'The traits that extend a closed trait', the clauses on row 771 ... and on row 753 ... become false as each row is repaired: edit them in the revision form".
- CLIMB-BATCH-19.md line 161: "No sentence of the specification names row 743, 726 or 585 but the Effect of 'Overloading with static parameters' (Specification/appendices/changes.tex:2838, row 726 ...".
- CLIMB-BATCH-24.md line 298: "the Appendix I entry's sentence on row 847 (changes.tex:4493-4498) becomes false, and the gather rewrites it".
- rung-spec-comprises/decision-record.md at `f54ffac90` (2026-09-29): table row 10, "Over the declarations it sees ... is not refused (row 487) | Appendix I Effect `changes.tex:1306-1309` | Y's new ledger row ...; the final row number written in", and "the Effect gained one sentence on the checker's comparison by names (rows 489 and 490, appended to `Specification/appendices/changes.tex:1309`, so that no line moves)".
- rung-spec-inference/decision-record.md at `f54ffac90`: "14. The first callout names the compiled path's own bound, `Object`, with row 412."

### 2.7 What was searched and found nothing

- `Specification/appendices/changes.tex` and `specification.md` contain no sentence that forbids a row citation in the specification.
- I searched the briefs as they stood at `3924e7ec3` for an instruction to cite a row in the specification and found only rung S's (2.1) and the decision record's (2.2); I did not read every brief of batches 1 to 4 whole.
- The commits `da53904cd` (2026-09-26 16:45) and `fe002948e` (16:58), which the search for the phrase "of the revival's gap ledger" in `explorations/` and `.claude/` finds, touch no file of `Specification/` (checked with `git show --stat`); they are records that quote the phrase.
DONE
