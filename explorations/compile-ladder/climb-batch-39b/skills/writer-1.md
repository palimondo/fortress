I brought the `fortress-repo` skill in line with climb batch 39b's landing in two commits. Both pass the skills lint, and nothing is pushed.

## Commits

- `315cf2f857`: the orientation update is installed into `revival-changes.md`, with its lines in `sources.md`.
- `e494283fee`: the compiler, interpreter, library and records parts are corrected, with their lines in `sources.md`.

## Orientation sections installed

- **Six sections installed:** the opening, "Dispatch and overloading", "Traits and objects", "Numbers", "Reductions and comprehensions" and "Implementation limits".
- **One section held:** "Static parameters, `where` clauses and sizes" keeps its old text, as the judge decided. The judge held it because the new sentence on R-705 led a test reader to bring back a workaround that an earlier batch had cut.
- **Size:** the file went from 17,816 to 18,285 characters. It is still over the budget, and the judge accepted that.
- **Two changes beyond a word-for-word copy.** The judge's install conditions asked for both:
  - In "Numbers", I put back P-174's words "in that radix" after "the digits read as one integer". The new text had dropped them, so the sentence read two ways for a numeral in another radix.
  - I reworded five sentences to clear the lint, with no change of meaning. Three long sentences and one sentence with a semicolon are each split in two. The R-1008 example no longer opens with "So": it now reads "For `meth(): RR64 = …`, over `ZZ32` elements of 2^30, walk raises `IntegerOverflow`, and the checker sums in `RR64`."

## Sentences changed in the other parts

Each change says what the text said, why that was false, and what it says now.

**`compiler.md`, "Traps of the compiled path":**
- **Infinity numeral (R-980):** it said that a radix-point numeral that rounds to infinity gives `Infinity`. Both paths now refuse it, so I cut the bullet. Ground: R-980 is fixed; F-342; `RadixNumeralInfinityRefused`.
- **`typecase` selector (R-963):** it said that a numeral as the selector keeps its own type, with a workaround. The selector now takes its default, so I cut that half. The other half stays: "The checker refuses as unreachable a `typecase` clause at a type that the selector's static type excludes…" (R-1081). Ground: R-963 is fixed; `NumeralTypecaseSelector`.
- **`label` block that ends in a numeral (R-340):** it said that the code generator stops. It now compiles and runs, so I cut the bullet. Ground: F-373; `LabelNumeralValueCompiled`.

**`compiler.md`, "The checker's gaps", the `comprises` paragraph:** it said that a compiled call that passes such a value fails the JVM's verification (R-1173). That row is fixed, so I cut the sentence. Ground: F-456; `NatOpenRun`.

**`interpreter.md`:**
- **Expected type, "How walk evaluates a program":** it said that walk fixes no static argument by an expected type. It now reads "by the expected type of a call's argument". Since the landing, a typed binding, a field, an assignment and a declared return type do fix it. Ground: F-459; R-705.
- **Infinity numeral (R-980):** I cut the bullet, which said "on both paths, no error". Ground: F-342.
- **Join of tuple or varargs elements:** it said that walk does not promote the elements and takes their join. The four rows are fixed, so I cut the bullet. Ground: R-395, R-511, R-1211 and R-1249; F-459.
- **'Ambiguous coercion':** the bullet named no ledger row, so it now cites R-1359. To fit the lint, I also dropped "at the call", which changes nothing.
- **Array literal assigned to an array variable:** it said that walk does not build the array. It does now, so I cut the paragraph. Ground: R-1025; `ArrayLiteralAssigned.fss`.

**`library.md`, the order on pairs:** it said that walk refuses `(1,2) < (1,2.5)`. Walk now gives `true`. The text now reads "Walk departs in one way: it orders every list (ledger R-774)." Ground: R-1211; `TupleOrderMixedWalk.fss`.

**`records.md`, "To add a row", step 2:** I added "Cite no FACTS or POSITIONS entry in the row. State in words each decision that it needs." Ground: the coordinator skill's `record.md`, "What an entry is". The landing listed this as a note for the worker skill.

## Already true, or no change needed

- **The changed curator decisions:** no sentence in the skill rests on the old words. The skill already says "three programs", and it states no check limit of one minute. I made no change.
- **`compiler.md`, R-1041** (an exit after its label block has completed): I left "the rules do not settle which is right". F-373 says that the specification settles it in favour of `LabelException`. However, `Specification/basic/expressions/label.tex:39-78` does not name this case, and the landing did not change the tree here. To change it, the coordinator would choose between:
  - keeping the sentence;
  - adopting F-373's reading: "by the rules it throws `LabelException`, as under walk".

## Decisions not taken

- **Install word for word or apply the judge's conditions:** I applied the conditions (P-174's words and the lint rewords). The other choice was a strict copy that leaves five lint hits.
- **The join with no narrowest type:** after the four fixes, walk keeps the join only where no type is narrowest (F-459). I read that as no departure from the rules and cut the bullet. The other choice was a reworded bullet. I could not tell from the record whether this case is a defect.

## For the coordinator

- **Defects with no sentence in the skill.** I added none, so that the skill does not teach a workaround in place of a fix:
  - R-1369: a value that a call returns at an opened size dies at a later use.
  - R-1371: an array of a tuple type at a size computed at run time dies.
  - R-1376: walk gives `Infinity` for a folded constant that rounds to infinity.
  - R-1380: the compiled checker refuses `(1,2) < (1,2.5)`.
  - R-340: it now holds a tuple clause spread into a call.
- **The held section:** its R-705 sentence is in the orientation folder's `queue.md`. The judge suggests running key case 21 before it goes in.
- **The core, `SKILL.md` step 4:** it does not mention P-171's folding of string concatenation. The judge flagged this, and it is outside this task.
- **The size:** the orientation is 18,285 characters, over its 12,000 cap. Only a consolidation run can bring it down.
- **Uncommitted files not mine:** `regression/key.md` is modified and not committed, as is `BOOT.md`. Neither was touched by me; the judge says to commit `key.md` with the orientation folder.
---
session 687d891f-270d-49c6-b1e2-3b9f992222f7 turns 56 cache writes 92340 reads 2898063 output 19304 labels {'ephemeral_1h_input_tokens': 92276, 'ephemeral_5m_input_tokens': 0}
