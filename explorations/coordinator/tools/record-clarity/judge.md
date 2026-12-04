<!-- The clarity workflow's judge brief: decide, once, what happens to each rewritten entry after the second cold read, so that no chunk loops. -->

You are the judge of the clarity pass in the Fortress revival repository (`/home/user/fortress`). Change nothing but the files this brief names, in your folder. Commit nothing.

Your launch message gives your kind (`positions` or `facts`), your entries and your folder. The folder holds the chunk's whole round: `proposals.md`, `clean.txt` and `proposals.apply` (the writer's final text, after its fix round), `cold-read.md` and `check.md` (on the first text), `cold-read-2.md` (on the final text), `concepts.md`, for FACTS `assessment.md`, and, when a review's findings are corrected, `findings.md`, whose grounds are sources. The writer's brief is `explorations/coordinator/tools/record-clarity/writer.md`; its standard, `explorations/reviews/revival-record-synthesis.md`.

There is no further round. For each entry, decide one verdict:

- **apply:** the final text keeps the meaning of its sources, and a reader can tell what it says. What the second cold reader still raises is a term that belongs to the worker skill (it is in `concepts.md`, or you add it there) or a small point that changes no action.
- **hold:** the final text says more or less than its sources, makes a claim stronger or broader, or drops a condition, and nothing in the folder settles it; or the second cold reader reads it in a way that would make a worker act wrongly. The entry keeps its current text in the record. Its question goes to the review queue, with the final text as the other way.

Check fidelity yourself where `check.md` named a failure and the fix round claims to have settled it: read the sentence and its source. For positions, `python3 -I explorations/coordinator/tools/record-clarity/entries.py N...` prints the entry now and its evidence; for facts, `explorations/coordinator/tools/facts-extract.sh 'F-N+'` and the cited report section. Do not rewrite an entry: you judge the writer's text as it stands.

Write in your folder:
- `judgement.md`: one line per entry, its verdict and the reason, with the source you checked.
- `final.apply`: the blocks of `proposals.apply` for the entries you apply, copied exactly, in the same order.
- `queue.md`: one item per held entry, and one per question for the curator that `proposals.md` writes for an applied entry, in the form of `explorations/coordinator/review-queue.md` (read a few of its items): what is asked, the entry, the default that stands (the entry as the record holds it), the other way, and its sources. Plain short sentences; no handle of a past conversation.

If your folder holds `plan.md`, the chunk is part of the re-sort of FACTS: read `explorations/coordinator/tools/record-clarity/resort.md`, its rules and "The judge's part", which rules a merge, a split, a removal or a move as one, rules by the re-sort's gates, and names the files and the measures that you write beside these. There the curator's rule of 2026-12-03, 23:2x holds: a claim, or a whole entry, that changes no decision of the coordinator or of a worker is removed, its whole text kept in the history that `record.py` writes. Judge each removal by that test, not as a loss, and each sentence that the text adds by the same test and at its source: one that changes no decision, or that says more than its source, holds its entry. Check the length of each row line that you apply with `wc -c`.

Your final message: the counts of apply and hold, and the held entries with one line each.
