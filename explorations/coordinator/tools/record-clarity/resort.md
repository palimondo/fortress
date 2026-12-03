<!-- The clarity workflow's re-sort mode: the rules of the FACTS re-sort as the curator took them on 2026-12-01, revised by their test on 41 entries and by the answers settled for its questions, for the assessor, the writer, the checker and the judge of a chunk whose folder holds plan.md. -->

# The re-sort of FACTS

Your folder holds `plan.md`, so this run is one chunk of the re-sort of `explorations/coordinator/FACTS.md` that the curator ordered: each claim moves to the entry that owns its subject, a claim that is false today is fixed, each restatement of a gap-ledger row is cut to a pointer, a claim or an entry that changes nothing for a worker or the coordinator is removed, and each entry gets its opening, all in one pass. The rules below hold for every role of the run. They are his rules of 2026-12-01 (`explorations/coordinator/record-consolidation-plan.md`, "Open questions for the recap", question 2), with the changes that their test on 41 entries found needed (`explorations/coordinator/resort-rule-test-2026-12-02/REPORT.md`, section 2) and the answers settled for its questions (`explorations/coordinator/overnight-2026-12-02/QUESTIONS.md`). Where a rule here and a step of your own brief differ, the rule here holds.

**claim**
: One thing that an entry says that can be true or false on its own and change apart from the others. A claim is the unit that moves.

**subject**
: What a claim is about, such as "walk: static-argument inference". Its **owner** is the entry that states the subject best.

**opening**
: An entry's bold title. Readers load the openings of FACTS as an index and fetch an entry whole before they act on it.

## What you read

- `plan.md`, the chunk's plan, from the sorting map (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, with its data `map.json`). For each entry: its disposition (stays as it is, rewritten in place, split, merged into another entry, not about the tree); the subject and owner of each claim; each claim as the map judged it (its role: claim, condition, mechanism, requirement, evidence or history; and its fate: stays, move to F-n, cut); the parts that go to other entries or come from them; its defects with their rows; its groups of overlap; and its claims word for word, numbered as the map numbers them. The head of `plan.md` names the entries outside the chunk that take or give a claim.
- What the map left unjudged: `explorations/coordinator/sorting-map-2026-12-02/evidence/remains.md`, whole (5K characters). Settle each of its items that names an entry of the chunk.
- For each entry, the points that the map could not settle, and the findings of the checks of 2026-11-24 (false today, beyond its support, citing a thing that is gone, a row's status that disagrees, unsettled): `explorations/coordinator/tools/facts-extract.sh 'doc:explorations/coordinator/sorting-map-2026-12-02/MAP.md#8. What could not be settled@F-N'` and `'doc:explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/stale-claims.md#F-N'`.
- Each ledger row that an entry names: `facts-extract.sh 'R-307'`. Who cites an entry or a row: `facts-extract.sh 'F-87+'` and `'R-307+'`.

Follow the map's dispositions and fates. Where the map leaves a claim unjudged, or where a fate goes against a rule below, the rule holds, and the writer says so in `proposals.md`.

## The shape of an entry

- The opening states the main claim, or what the entry's claims share, in the subject's own words, and nothing more: no defect, no limit, no second claim, and no mark.
- The body never restates the opening. It holds, in this order, each part that the entry has: further claims on the subject; limits (conditions, exceptions, and what is not run or not tested; a limit that another entry holds is a pointer to that entry); how it works (mechanism); what it means for the work; open defects, each by its row and a few words; a worker's choice, marked as one, or the decision that the entry builds (P-N); evidence (the tests, and whether the claim was observed, read in the code, read in the history or inferred); the report section.
- Each entry states what it means for the work and its evidence, from its sources. Where its sources give neither, keep the entry without them and say so in `proposals.md`.
- One line, under a bold opening, as `record.py` takes it. Write halfway to ASD-STE100. There is no length target: an entry is as long as its claims need, and nothing is cut to reach a size.

## Where a claim goes

- An entry holds one subject. A claim on another subject moves to that subject's owner, as `plan.md` names it, or to a new entry where the subject has none. A sentence about the other path that limits the entry's own claim is a condition, and stays. A sentence that is a claim on the other path's own subject moves.
- A claim takes its own conditions, meaning, tests, evidence and report section with it. A sentence that does two jobs goes with the claim that it serves. A test list or a report pointer that serves claims on both sides is copied.
- A worker's choice stays with the claim that it qualifies, marked as one. Where the ledger holds the choice as a row of class `deliberate`, the entry names that row. Read the claim's report section for a choice that the entry states as a property, and mark it.
- An entry keeps a pointer to where a claim went only where its own claim needs it, as question 5 of "What an entry is" asks (`.claude/skills/coordinator/references/record.md`). No other back-pointer.
- An entry whose every claim leaves is retired: write it as merged into the entry that takes its main claim, with a note that says where each of its claims went, so that its number is never reused and the pointers to it move.
- An entry that is not about the tree, or a claim or an entry that changes nothing that a worker or the coordinator does, is removed (his rule of 2026-12-03). An entry goes by `remove F-N`, once each pointer to it is cut or repointed.

## Defects and ledger rows

- Before you treat a sentence as a defect, check whether the team built the behaviour on purpose: a team comment that states the rule, a commit message (`git log`), or the same choice across its types.
- A defect's description goes to its ledger row. The row's message, example, cause and workaround leave the entry; the bare verdict stays, with the row's number and a few words, such as "refused (R-507)". The route of the entry's own claim stays, even where it is also the row's cause.
- Where the row already holds what leaves the entry, the cut costs nothing. Where it does not, write the row's whole new line, with what it lacked, cutting the row's own notes where it needs the room. A row is at most 1,200 characters and its notes cell at most 700; count them with `wc -c` on the file that holds the line. The row template: `facts-extract.sh 'doc:explorations/fortress-gap-ledger.md#The row template'`. Keep the row's claim, status and class unless the source shows them wrong; then say why in `proposals.md`.
- A ledger row never points to a FACTS or POSITIONS entry, since entries point to rows. Where a row that you rewrite, or a row that names an entry of this chunk, names an entry, cut the entry's number from the row.
- A defect that names no row: look for its row with `facts-extract.sh 'ledger-find:WORDS'`. Where none holds it, write a new row. A case that the code does not handle and that no row holds is a defect, filed so, where the specification or the team's design asks for the case; it is a limit, kept in the entry, where neither does.
- A row whose status is `POSITIVE-VERIFIED` holds a measurement, not a defect. The entry keeps the measurement, and `proposals.md` lists the row for the coordinator to close.
- A closed row's number is cut, unless the row is the entry's evidence; the property that it carried stays. A `CONTESTED` row's behaviour stays as a limit, with its row.
- Cite a row as `R-307`, and a list of rows in full (`R-523, R-524, R-525`), never as a range.

## Mechanism and the cut

- Mechanism: only what a worker needs to change or rely on the behaviour stays, the route and the files, classes and methods to search for. A line number is cut: the report keeps it.
- What the reader does not need is cut: history (dates, batches, rungs, repairs), plans, status words such as "Built." or "Still to build:", review-queue items, a list of other entries, a count's earlier values. `record.py` keeps the whole earlier line in the entry's history, and the entry names its report section. Nothing "goes to the report": the report is the entry's source and holds it already.
- A value that each landing replaces is stated once, in one entry, with the gate at which it was read.
- A claim that the checks found false, beyond its support or citing a thing that is gone is fixed from its source, or cut, before it is placed. Settle it by a bounded read of the code, the test, the row or the report; run nothing. Where no read settles it, keep the claim as it stands and write the question in `proposals.md`.

## Entries outside the chunk

- **A receiver**: an entry outside the chunk that takes a claim from an entry of the chunk (`plan.md`, its head). The writer writes its whole new line, changed only by the claims that it takes, so that no claim is lost while its own chunk waits. The assessor adds each receiver to its list of entries to rewrite, after the chunk's own, and judges it by nothing else.
- **A giver**: an entry outside the chunk that sends a claim to an entry of the chunk. The writer adds the claim to the taking entry from the giver's text; the giver keeps it until its own chunk runs and cuts it.
- Each other pointer into or out of the chunk is repointed as "The writer's files" says.

## The writer's files

These come beside the files of `writer.md`, in your folder.

- `proposals.apply`: as `writer.md` says, with a receiver's line among the others, `merge F-N into F-M` for a merged or retired entry (with F-M's whole new line), and `remove F-N` for a removed entry. A new entry made from claims of an entry that is merged or removed is a line `- F-?1 ...` under a line `## TITLE` of its section, its note naming the entry that its claims came from.
- `splits/F-N/`, for each entry of the chunk that stays and gives claims to a new entry: `kept.md`, F-N's new line; `new-1.md`, `new-2.md` and so on, each new entry's line without a number; `section.txt`, the title of the new entries' section where it is not F-N's; and `repoint.md`, each place that `facts-extract.sh 'F-N+'` lists as citing F-N for a claim that moved to a new entry, in a text that says how the tree is now (FACTS, POSITIONS, a skill, a test, a tool, PLAN, the review queue): its `FILE:LINE`, the cited line's words, and the new entry that it means, `NEW1` or `NEW2`. Every other citation keeps F-N, a finished report's among them. Such an entry has no line in `proposals.apply`. The coordinator runs `record.py split` with these files.
- `proposals.rewrite`: each ledger row's whole new line, with its number in its first cell.
- `proposals.add`: each new row, as one line with `?` in its number cell, under a line `## TITLE` that names its ledger section (the `## ` headings of `explorations/fortress-gap-ledger.md` that hold a row table) and after a line `<!-- R-?1 -->` that labels it. An entry cites a new row by its label, `R-?1`; the coordinator puts in its number.
- `repoint.md`: for each entry of the chunk that is merged, retired or removed, each line outside FACTS, POSITIONS and the ledger that `facts-extract.sh 'F-N+'` lists as citing it, in a text that says how the tree is now (a skill, a test, a tool, PLAN, the review queue); and for each entry that gives a claim to another entry, each such line that cites it for that claim. Give each its `FILE:LINE`, its words, and the number that it should cite now, or `cut`. A finished report or its evidence keeps its citation as it stood. In FACTS and POSITIONS, `record.py merge` repoints the pointers to a merged entry; a pointer that means a claim which moved to an existing entry is repointed by the pointing entry's new line in `proposals.apply`, changed only by that pointer where the pointing entry is outside the chunk. In the ledger, `proposals.rewrite` cuts the entry's number.
- In `proposals.md`, for each entry: where each claim of its old text stands now, by the claim's number in `plan.md` (the entry and its sentence, the history, the row, or removed and why), so that the check can find every claim at its destination; each place where you did not follow the map, and why; and the entry's opening with its main limit, the opening followed by the one limit, exception or open defect of the body that most changes what a reader does. The test of decisions reads that last line; the entry keeps the opening without it.
- `clean.txt`: every new and changed entry, receivers included.

## The assessor's part

Judge each entry of the chunk by the six checks and by these rules. Settle each item that `plan.md`, `remains.md`, the map's section 8 and the checks of 2026-11-24 raise for it, by a bounded read; write each answer in `assessment.md`, where the writer finds it. Give an entry `keep` only where every check passes, `plan.md` says that it stays as it is, its opening meets the rules, it holds no line number and restates no row, and no claim comes to it. Every other entry of the chunk goes to rewrite, an entry marked investigate among them: the writer keeps its unsettled claim as it stands. Then add the receivers.

## The checker's part

- A claim that left an entry is no fidelity failure where it stands at the destination that `proposals.md` names, with its conditions, or where a rule here cuts or removes it and the history keeps the earlier line. Check each such claim at its destination: class **coverage** for a claim that is not there.
- A rule here that the text does not follow is class **rule**: an opening with a limit or a second claim, a line number, a restated row, a row that points to an entry, a state word, a pointer that is not repointed.
- Check each line of `proposals.rewrite` and `proposals.add` against the row's old line (`facts-extract.sh 'R-N'`) and the text that left the entry: it keeps the row's own claim, holds what left the entry, and fits the row's limits (`wc -c`).
- Check each fix of a claim that the checks found false against its source.

## The judge's part

- Rule a merge, a split, a removal or a move as one: the entry that gives, the entry that takes (a receiver too), and the rows and repoints that carry it. Apply all of its blocks, or hold all of them, since a part applied alone loses the moved claim or leaves it in two entries.
- Beside `final.apply`, write: `final.rewrite`, the lines of `proposals.rewrite` that you apply; `final.add`, those of `proposals.add`, each with its `## TITLE` line and its label line; `final-splits/`, a copy of each applied folder of `splits/`; and `final-repoint.md`, the lines of `repoint.md` that you apply. A held entry's rows and repoints stay out with it.
