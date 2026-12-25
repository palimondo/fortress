<!-- Does a fact lack an end state, in which only its history keeps it, as a ledger row has one? Four facts traced, the link between a gap that closes and the facts beside it, and what the skills and the tools say. By a clone of the coordinator, 2026-12-25. Scripts: scripts/end-state-link.py, end-state-trace.py, end-state-flip.py. -->

# A fact has no end state

**Yes, it is missing.** The way out exists: `record.py remove` moves an entry to `FACTS-history.md` with the reason, and it has been used 36 times. It was never used because the thing was repaired and nothing surprising is left. No instruction asks that question when a gap closes.

## The gap ends, the fact begins there

- A ledger row ends by `ledger.py close`: one line stays, `FIXED`, with commit and test, and the full text goes to the ledger's history. 910 of 1,798 rows are closed so.
- Of the 110 facts that batches have brought in since 4 December and that still stand, **63 were born within two and a half days of the repair of a gap that they name.** So the defect was in the ledger, as it should be. The fact is the record of its repair, asked for by "the FACTS entry that the change earns" (`batch-roles/rung.md`).
- 25 of the 63 name no open row today.

## Four facts, traced

1. **F-482, a whole array prints.** The gap R-1434 ("a whole array printed dies") was found and repaired by one rung of climb batch 40b. The gather filed the row, closed, and the fact in the same two minutes (2026-12-11 04:58). The fact never was a defect. Its text was rewritten eight times since, six times only to move line numbers. No later work names it.
2. **F-414, a trait named twice in an `extends` clause.** Climb batch 37 brought six repairs in one fact. The landing split it on the same night, and the re-sort of 4 December cut it to one sentence: such an object loads. The row is closed, a test holds it. Every step asked where the sentence belongs, and none whether it is still needed.
3. **F-492, the checker's walk of `grammar` declarations.** It began as a defect, on 2026-12-11: "three of the walks enter" them. The next morning the repair turned the title round: the walks "leave" them. Rewritten eleven times since, nine times for moved lines alone.
4. **F-491, microGPT compiled.** It began as "none of microGPT's three programs runs its quick check" and became "run as written, 7 of 7 each". A decision rests on it (P-8, P-33, P-198), so this one earns its place after the turn.

So both ways occur. Turned from defect to repair, by their titles, are at least F-70, F-181, F-288, F-491, F-492 and F-603. The common way is the first.

## What the texts say

- **At a gap's close,** `ledger.py landing-check` looks whether a fact contradicts the row's new status. The landing's sorter reads each fact that names a closed row, and asks whether it is still true (`sort.md`). Neither asks whether it is still needed.
- **The rules of the re-sort say the opposite** (`record-clarity/resort.md`, "Defects and ledger rows"): "A closed row's number is cut, unless the row is the entry's evidence; the property that it carried stays."
- **The removal rule** asks each sentence whether somebody would act otherwise without it. It has no word on a repaired gap.
- **It works while the gap is open:** F-441 and F-494 were removed since their row held all that they said.

## What the curator said of it

- 2026-09-19: facts "no longer relevant for the new climbing run" should be pruned; "those historical footnotes can stay in the good record, but need no longer confuse the new coordinator and workers" (`df223602-b4d8`).
- 2026-11-24, on a fact that the work had passed: "I don't care about it anymore. It's behind us" (`2f56f145-9643`). `HIS-WORDS.md` holds the open question from it, 1-A: does an entry leave FACTS when the work has passed it, and who judges that? By a search of the coordinator's messages by words, it was never put to him.
- The same evening the coordinator's page on the method said: "An entry on the tree or its tools never leaves" as a whole. He answered with other ways out, merging and splitting (`3b9fbf41-8aee`).
- 2026-12-01: does provenance decide whether an entry "needs to be retired or reviewed"? (`6507002e-24fd`). The coordinator: yes, if a change of what an entry rests on flags it for review or retirement. It went to the held list and was not built as such.

## How much it would take out

Not much. By the titles of all 533 facts, read by one reader, some 33 say only that something works now, 44K characters. 18 of these name no open row: 21K characters, 2 % of the file. Of the 25 facts above, most still hold something: a rule that a model would get wrong (a trait's body names its own field through a receiver only), or the one place where a decision is made in the compiler. So a gap's close is the moment to ask, and not a reason to remove.
