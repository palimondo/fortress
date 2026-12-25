<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: where does the instruction stand that has each piece of a batch hand in a fact, what was it for, whose words are they, and how did the workers read "earns"? By a copy of the coordinating session. Script: scripts/entry-it-earns.py. -->

## Where it stands

- `explorations/coordinator/batch-roles/rung.md`, under `record.md`, the lines that a rung hands in: "The FACTS entry that the change earns: the fact, its source and its test, in a few lines."
- `batch-roles/record.md`, for the writer who files it: "The rung's entry goes under its area". It asks of each sentence whether a worker would act otherwise without it, and not of the entry whether it is needed.

## How it came about

1. **15 September 2026.** The curator asked for a knowledge base of "these base facts that we have established", so that the coordinator survives a compaction (`7ca6ac37-3ed6`). He gave no rule for what enters. The coordinator wrote one: "a fact enters `FACTS.md` when it is established with a source …, in the commit that establishes it" (`8ab10d9de3`, README).
2. **17 September, 02:06.** The coordinator's plan for the autonomous climb: "Then one commit: the edit, the test, the FACTS line, the handover state line, and a note on the ledger row it closes" (`94cbbb9f33`, PLAN.md). Here the fact becomes a part of every change. The message to the curator says "failing test first, smallest edit, new test plus full suite green plus the ladder subset moved, one commit" and names no FACTS line (`235eac1d-717c`).
3. **17 September, afternoon.** For batches in parallel, a review found that 28 of 28 pairs of rung commits collide in FACTS. So a rung no longer writes it, and hands in its lines in `record.md` (`batched-climb-plan.md`, `3cbcfffb6f`).
4. **18 September.** The words "the FACTS.md line or lines this rung earns" stand in the batch script for the first time (committed in `4aae6fdf5e`). Their purpose there is the hand-over without a collision: "which is the whole reason the record leaves you and is folded centrally".
5. **2 October.** "Line or lines" became "the FACTS.md entry this rung earns … a few hundred bytes" (`6a9661477e`), on the curator's choice "FACTS option 2 now". He was asked how long a rung's entry may be. The ask took for granted that each rung has one (`083ff15d-78fe`). The limit went on 8 October, the singular stayed.
6. **24 November.** The trace of F-63 named the instruction as a cause (`dd4efa73-b675`). The curator agreed that a finding can also end in the ledger, in the history or nowhere. It became a task of the landing, and the brief stayed.
7. **23 December.** The rewrite of the roles carried it over as "the FACTS entry that the change earns" (`e26f6a9bd4`).

So the words are the coordinator's at each step. What the curator said on what a fact is for (12 October: "something that can influence your or workers' decisions"; 24 November: "If we change something, you need to learn it in context") never reached this line.

## How the workers read it

The `record.md` of 288 rungs from October to 25 December, on their branches:

- **None hands in nothing.** Each has a new entry or the new text of an old one.
- **8 say "no new entry",** and each gives as the reason that an entry on the subject stands already, which it then rewrites. None says that the change needs none.
- **At least 14 head their entry "the entry the rung earns",** as the name of a thing that is due.
- Climb batch 46: eight of nine rungs hand in one to three new entries, the ninth writes three old ones anew.

The words can be read as "if it earns one". Nobody read them so. Until 25 December, 02:24, no text for a rung said that "none" is an answer (`91fccf8516`, the worker skill's `records.md`).

## Did the curator ask about "earns" before?

Not found. All 4,397 messages of his in the workbench's conversation, page comments that were sent among them, were searched for "earn", and for what dictation could make of it. Before today the word stands in a message about something else on 30 November ("it earns the partial verdict", `17642261-4666`). The coordinator quoted the phrase to him on 24 November at 14:11, and he answered on the matter, not on the word. Comments that he did not send, and talk with the probe session, are not in this search.
