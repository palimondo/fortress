<!-- Brief F's report: the pilot's 49 entries written as index lines (`index.apply` beside this file), from the entry-by-entry review's verdicts; the sizes before and after, the entries where more was kept than the review said, and the homes that did not hold what a review said. -->

# The pilot's entries as index lines: sizes, what was kept, and the homes checked

The apply file is `index.apply` in this folder: one `set` for each of the 49 entries, none merged or removed. It is applied, not committed, in the work tree `/home/user/rec-index`, made with `git worktree add --detach /home/user/rec-index HEAD` at `21084d3113`.

```
$ python3 explorations/coordinator/tools/record.py apply <this folder>/index.apply --root /home/user/rec-index --note 'probe: index lines'
F-351: rewritten ... F-300: rewritten            (49 lines)
$ python3 explorations/coordinator/tools/record.py check --base HEAD --root /home/user/rec-index
record.py check: FACTS.md 339 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2
```

The 34 "from" reports are older history lines that existed before this probe. An earlier run also reported three `.tex` paragraphs that I had cited as headings. I reworded those three, reset the work tree's two record files, and applied the file again. Every pointer to a decision (P-46, P-48, P-49, P-50, P-51, P-74, P-76, P-78, P-103, P-124, P-151, P-173) is kept in each entry that had it. A script compared the P-numbers of each old and new line and found none missing.

## 1. Sizes

What was measured: the characters of each entry's line without the leading "- ". The old texts are `FACTS.md` at `HEAD`, and the new ones are the work tree's `FACTS.md` after the apply.

| Entry | Before | After | | Entry | Before | After |
|---|---:|---:|---|---|---:|---:|
| F-351 | 1,898 | 613 | | F-59 | 1,580 | 548 |
| F-279 | 764 | 732 | | F-60 | 695 | 404 |
| F-157 | 1,115 | 711 | | F-73 | 1,450 | 712 |
| F-63 | 1,263 | 519 | | F-78 | 1,260 | 726 |
| F-286 | 1,144 | 606 | | F-85 | 1,351 | 536 |
| F-297 | 1,678 | 665 | | F-87 | 1,226 | 599 |
| F-64 | 846 | 427 | | F-220 | 491 | 280 |
| F-374 | 1,768 | 646 | | F-221 | 858 | 530 |
| F-171 | 1,184 | 560 | | F-242 | 1,054 | 511 |
| F-240 | 2,199 | 590 | | F-243 | 1,157 | 323 |
| F-111 | 1,362 | 750 | | F-285 | 1,681 | 691 |
| F-43 | 703 | 700 | | F-344 | 848 | 360 |
| F-179 | 280 | 366 | | F-364 | 2,100 | 863 |
| F-102 | 781 | 404 | | F-365 | 2,421 | 689 |
| F-103 | 747 | 529 | | F-114 | 533 | 510 |
| F-104 | 911 | 445 | | F-137 | 1,447 | 693 |
| F-383 | 585 | 514 | | F-141 | 2,280 | 716 |
| F-108 | 710 | 448 | | F-143 | 1,849 | 752 |
| F-98 | 496 | 437 | | F-144 | 1,410 | 513 |
| F-28 | 411 | 321 | | F-228 | 2,328 | 818 |
| F-51 | 621 | 460 | | F-248 | 743 | 386 |
| F-55 | 954 | 488 | | F-367 | 1,955 | 602 |
| F-56 | 582 | 480 | | F-173 | 1,716 | 528 |
| | | | | F-271 | 732 | 408 |
| | | | | F-273 | 1,322 | 442 |
| | | | | F-300 | 863 | 202 |

**Total: 58,352 characters before, 26,753 after, 45.8 %.**

The new text splits into three parts, measured by splitting each line at its bold title and at "Held in: ":

- the titles: 9,069;
- the kept sentences: 3,133;
- the "Held in" sentences: 14,551.

What I infer: the reviews' verdicts kept about 3,000 characters of claims, and the index form keeps close to that, 3,133. The pointers cost more than four times what they point past. An index line saves about half of the old text, not the 90 % or more that the verdicts' "leaves FACTS" counts suggest. The pointer sentences are what keep it near 550 characters an entry. A test of decisions that reads these lines therefore tests what a reader gets from a title and a map of homes. It does not test a record of the size that the verdicts promise. A bare title with one home would be about 250 characters an entry, about 12K for the 49, but it would drop which home holds what.

One entry grew. F-179 went from 280 to 366 characters, because its one-line claim was already short and its homes are named in full.

## 2. Entries where I kept more than the review said, and why

- **F-279.** The review's verdict keeps 0 characters. I kept one sentence: a plain subscript of a shifted `Array2` reads the right element, and only range subscripts go wrong. The review found row 808's claim too broad, since the row says every subscript is wrong (`e-part1.md`, "Is it news?"). No home holds the narrower claim, so the line also says that the row is too broad.
- **F-157.** I kept the review's two sentences, as it said to, and added "needs no api line". The old entry has this half-clause, and the review's own section says it (`e-part1.md`, "The curator's question", second bullet).
- **F-374.** The review's verdict keeps 0, and its home for the cell is the skill's compiled-runtime part. The brief does not allow a skill as a home. I kept the claim in the title, named the rung's report, and kept one sentence: the planner chose the cell, and the curator has not decided it. The review calls that a decision not taken (`e-part2-round1.md`, F-374, point 5).
- **F-240.** The review's homes for the load rule are the skill's parts. I kept the rule as one sentence and named its evidence, `reviews/batch-16-review.md`, section 2.
- **F-111.** The review's verdict keeps 0. I kept one sentence: an edit of the stages' own tool folders, or of a compiled native helper, can move the counts, and the batch script's list does not except the two tool folders. The review found the last part as a fault with no row (`e-part2-round1.md`, F-111, point 3). The script's list reads `const STAGE_BLIND = ['explorations/', ...` (`explorations/coordinator/climb-batch-workflow.js:545`), so no home holds the exception.
- **F-43.** I kept the review's two interim sentences, with the title corrected to them. The old title says that the memo hides errors, which is no longer true.
- **F-179, F-102, F-103, F-104, F-383.** The review's only home for each is a part of the `fortress-repo` skill. Following the brief, I kept the claim in one or two sentences and named the code or the report: `FileTests.java` for F-102 and F-383, the rung reports for F-103, F-104 and F-383, and the map's "B.11 The runtime" for F-179.
- **F-98.** I kept the sentence on the misspelt key. The review found it to be a defect with no ledger row (`e-part2-round1.md`, F-98, point 3).
- **F-114.** The review's home is the skill's part on running tests. I kept the claim and one sentence: the five examples of `library/` never run, and under walk four of them fail. That sentence is the review's own measurement (`e-part2-round2b.md`, F-114, point 2), and no home holds it. I corrected the count: the old title says that `library/` holds 3 of 133 examples, and it holds 5 of 135. I dropped the old claim that five examples pass only because walk leaves a parameter open, because the review calls it unsettled.
- **F-78, F-137, F-141, F-143, F-364, F-228.** For each, I kept the review's proposed sentences, which it gave as the entry's shrunk form. I did not keep more.

## 3. Homes that did not hold what a review said

What was checked: for each home, a bounded read, `grep` or `sed` of the cited lines, or a heading listing. Every ledger row cited by the 49 lines exists, and the first 230 characters of each row were printed and read. Every report section cited exists, checked by listing its headings. Four homes did not hold the claim as the review said:

1. **F-374: the atomic expression.** The review's home is "the entry on compiled transactions" (F-351), but F-351 at `HEAD` says nothing of the atomic expression. Only the pilot's hand rewrite moved it there (`evidence/pilot-2/round-1.apply`, F-351). I named the rung's report, rows 322 and 1043, and the test instead.
2. **F-111: the exception for the stages' own folders.** The review's home is the batch script's list and its comment. The list holds all of `explorations/` (`climb-batch-workflow.js:545`), and its comment cites the old entry by its title (`:543-544`). So the home does not hold the entry's exception. I kept that sentence.
3. **F-367: the `pick(twice)` choice.** The review says that no other home holds it. The rung's report does, in its last section, "After this report: the skeptic's fix" (`compile-ladder/rung-generic-function-value/REPORT.md:156`): "`pick(twice)` ... ran the `Any` declaration on the base's code and runs the arrow-typed one now". I named that section as the home and kept no sentence.
4. **F-143: the open type in the specification.** The review says that the revision box on inference describes the open type. The box at `inference.tex:285-347` does not contain "open"; the box at `:448-512` does (`:474`, `:486`). I cited `:448-512`.

Two small departures from the old texts, found while checking and noted here, though no review named them as a home failure:

- **F-240.** The review and the old entry give the count stage's time as 65 s. The batch 36 review says "about 66 s by the log's file times" (`reviews/batch-36-review.md`, section 6). I wrote 66 s.
- **F-157.** `reviews/c4-flatarrays-review.md`, section 1, the old entry's home for the idiom, is an inventory of `FlatArrays.fsi`. It names views, but the word `TransposedMatrix` appears in the file only once. I kept it as a home, because it is the old entry's own citation. The library's view itself is at `Library/FortressLibrary.fss:3198` and `:3210`.

**Count of entries whose home failed the check: 4** (F-374, F-111, F-367, F-143).

## Findings for the curator's question

- **Measured.** Index lines of the brief's form, made from the reviews' verdicts, bring the 49 entries from 58,352 to 26,753 characters, 45.8 %. Of the new text, 54 % is the "Held in" sentences.
- **Inferred.** If the test of decisions finds readers of these lines as good as readers of the old entries, the body was a copy, as the reviews say. The record would then still be half its size in pointers, unless the pointers shrink to one home each. If readers do worse, the loss is in the claims that the reviews moved to homes that a reader does not open.

## The points that every report holds

- **Defects.** None new. Section 3 lists four review claims that did not hold. One more is the F-111 fault that the review already found: the batch script's list holds all of `explorations/` (`climb-batch-workflow.js:545`), the stages' tool folders with it. It has no ledger row. I wrote none, because the brief lets me write only this report and the apply file.
- **Sentences of the specification made false.** None: I changed no code or text of the specification.
- **Decisions.**
  - I wrote 66 s for F-240, from the batch 36 review, in place of 65 s.
  - I corrected F-114's count to 135 and dropped its unsettled claim.
  - I named the F-entries that a review gave as homes (F-73, F-121, F-137, F-228, F-242, F-264, F-298, F-299, F-364) as pointers. The brief asks only that pointers to decisions stay.
  - No decision of the curator covers these choices. I acted on the brief's form.
- **For FACTS.** None: the probe writes nothing that lands.
- **Commands.** `python3 explorations/coordinator/tools/record.py apply FILE --root DIR --note WHY` and `record.py check --base HEAD --root DIR`, as the brief gives them. A `from:` heading in an apply file is matched as a prefix, so "F-28" also matched "F-285"; "F-28, walk" resolved it.
- **Questions for the curator.** None of my own. The decision not taken that the reviews name, a home for the planner's choice of the cell (F-374), stays a sentence of the line.
