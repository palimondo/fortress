# What the batches write into the workers' skill, and who keeps it: 10 October 2026

## The day, from its sources (written before the account was opened)

**Before the day.** On 8 October the curator agreed that `fortress-repo` gets a part of its own on what the revival changed in Fortress, `references/revival-changes.md`, renewed after every batch, so that the next batch's workers read the fresh version (8f20f72b-bf69; POSITIONS, "The delta from the original Fortress is a part of the skill, kept current."). His decision named no writer for it. The redesign of the batch workflow of the same day gave the writing to the batch itself: each rung's worker wrote an entry, the gather put it into the skill word for word, and a cold reader read it beside the gate. All other skill text already had a writer of its own. The curator had also decided that `fortress-repo` carries no batch structure and no authority that a worker cannot act on.

**What brought it up.** On 10 October the skill writer moved the passage on the team's late papers, at the curator's go. The coordinator's report on this said in passing that the writer would also mend a stale sentence: "the skill says you haven't answered Q49, but you have" (25560889-e7d0, 06:15). The coordinator took it for a sentence out of date. He had in fact answered Q49 the afternoon before (a3cbbcfa-2d05). At 06:35 the curator quoted those words and was furious (3e3db9cc-6f77): this was the coordinator's agenda leaking into the workers' skill. He restated what he took the batch's phase to be for: to keep every worker's in-context learning current with a moving target, our changes to the repository. But writing a skill is a special task with a dedicated writer, and it is verified by cold readers. "All hands on deck."

**The cause.** The coordinator gave it a minute later from git (d3eff67f-ec0e), its own part included, and an Opus audit confirmed it (`explorations/reviews/skills-agenda-audit.md`, commit 4098211a68).
- A rung's brief opens with the answers that the rung follows, with question numbers and their state. Nothing told the worker to leave these out of the entry, and the gather copied it.
- The cold reader was to mend "a reference made exact" and not to touch a reason. So it met "Q49's default, and his answer is pending" and made it findable: it added the path of the batch record. Batch 13's cold reader even changed "item 45" to "Q45", to match the entries already there.
- That morning the coordinator asked the writer to "state the present" of Q49. The writer, whose brief already kept provenance out of the parts, wrote "This is the curator's decision: POSITIONS, …" (1794398ebe). The status had become provenance, and the agenda stayed.
- So three pairs of eyes passed over it, each doing what its brief said. None had been told that such a sentence is to be deleted.

The audit found 19 places, 6 of them severe: 18 in `fortress-repo`, 1 in `coordinator`, none in `cloud-container`. Five of the severe ones came in through the batches' gather. Many of the small ones came from writers and from the coordinator, so the batch was not the only door.

**The mending.** The coordinator had promised to bring the fix after the audit. After a compaction at 06:47 it carried the fix out at once and told him (662de4ce-bb1c). By 07:19 it was done and pushed (530605e7-82b4):
- The batch writes no skill text. A rung's record gives its change in two parts, the change with its evidence and, apart from it, the provenance. The gather files both in the batch's `RECORD.md` under "Revival changes, for the skill writer". The commit stage reports any path under `.claude/`; it does not hold the push (05c254085d, 24e220b592).
- After each landing and before the next launch, the skill writer gets one task: that section, and the sentences of the skill that the batch made false, which the post-batch review lists. A cold read follows, then the writer mends the flags, then the push (98af7d5ff0).
- An answer that confirms a landed default changes no skill text. One that reverses it changes the code in a batch, and the skill after that batch.
- The writer's brief says: state each rule as the tree holds it, name no question, batch or record as its source, and no decision's status (581effd2ad). The new brief for the cold read says of such a name: propose deletion, never make it exact (55005e7ca8).
- `tools/skills-lint.py` finds all 19 in the old text.
- The gate's shell functions got a file of their own, so that the skill no longer cuts them out of the batch script.

The cold read of the mended parts found 17 passages, none of them agenda. The weightiest were in the new routine itself: it did not say what the cold reader is to be handed, and it relied on a list of false sentences that no reviewer had been asked to make. The coordinator settled three points: the mended flags are not read cold again; a task that rewrites a part or a section gets a cold read, a mended sentence only the lint; the review lists the false sentences (bda03645-d8ca).

**How it ended.** The curator did not comment on the fix. At 07:33 he answered only the question put under it, on rewriting the `coordinator` skill, and the talk went over to that (b262eef1-0187).

**What came of it.** The rule went into the coordinator skill, the batch manual and the two briefs; I found no entry for it in POSITIONS that day. After batch 14 the writer updated the skill (01ff2e0990, 2b88307877), and I found no cold read of it. After batch 15 the whole routine ran, with 39 flags (f4237f83-c8cf). On 14 October a sibling of the fault showed: the writer had made a standing rule in the coordinator skill out of the curator's word for one night, and the lint cannot see that (833d60fa-fba6).

---

# The account held against the day

Held against `episodes/10-10-agenda-in-skills.yaml`. I checked its figures, commits, quotations and the order of events against the sources, and found them right except for the points below.

## Where it falls short, the weightiest first

1. **Its headline blames the batch for what mostly others wrote, and misstates what the 19 places are.** The line `episode` says: "question numbers such as Q49 in 19 places, since the climb batch pasted its notes into fortress-repo". By the audit, only 5 of the 19 came in through a batch (RC2 to RC6). The other 14 were written by the skill writer, by earlier writing agents, by the skills-rewrite workflow and by the coordinator. And only 4 of the 19 hold a process handle at all; the commonest kinds are a decision's status or its decider, and text that goes stale. The section `why` tells only the batch's way in, and `method` step 1 supports it with "17 of the 58 commits", which counts commits and not faults. A reader takes from this that the fault is cured once only the writer writes. The day says otherwise: the five worst came through the batch, but the writer makes the same fault when nobody has told it, and so its brief and the search script matter as much as the closed way in. The account needs one sentence that gives the split of 5 and 14, and a headline that says "who decided, whether it is answered, question numbers".

2. **It leaves out half of what the writer does after a landing.** Step 3 names only the turning of the batch's notes into rules. The routine has a second half: the post-batch review lists the sentences of the skill that the batch made false, and the writer corrects them in the same task. The cold read found this very gap, since the routine relied on a list that no reviewer had been asked to make, and the coordinator then added that check to the review (bda03645-d8ca). The topic is who keeps the skill up to date. Somebody who sets up the like routine from this account would add new entries and leave the old ones to go false.

3. **The curator's own reasoning is thin.** The account gives his objection as "open questions are the coordinator's agenda". He also said what the batch's phase was for, to keep every worker's in-context learning current with a moving target, and that writing a skill is a special task with a dedicated writer, verified by cold readers (3e3db9cc-6f77). That is the principle which the whole mending carries out. In the account the writer appears as a circumstance under `matter`, and the mending as the coordinator's own design. The next sentences there, that a worker cannot act on such a sentence and that it goes false, read as his words too; they come from an earlier decision of his and from the audit.

4. **`open` stops at the evening of the day and is out of date for its reader.** It says that the changed batch script had been tried only with invented answers. The records of batches 14 to 18 all carry the section "Revival changes, for the skill writer", so that part held from the next batch on. For the skill update after batch 14 I found no cold read; after batch 15 the whole routine ran, with 39 flags. A reader months later wants to know that the batch's part held at once and that the cold read was the step that slipped.

Smaller: it does not say that the last stage of the batch only reports a changed skill file and does not hold the push. "Lists it for the coordinator" leaves this to be guessed.

## What it has better than my page

- **The four steps of `why`.** Its sentence "a check for clarity made a wrong sentence more exact" is the lesson of the day in one line, clearer than mine.
- **What the audit asked of each find,** above all which commit brought it in and who made that commit. This can be used again as it stands.
- **How the search script was accepted:** it had to report every known place in the old text, and the places that are right are let through by wording and not by line number.
- **What became of the sentences:** four of the six severe ones simply went, with one example before and after. My page does not have this.
- It explains its terms, so that somebody who was not there can follow it.

Nothing in it belongs to another topic.

## Verdict

**Would somebody who was there find the day again?** Yes. The trigger, the objection, the cause, the audit, the mending and the cold read are all there and in order. They would miss the curator's reason for a dedicated writer, and they would object to the headline.

**What would somebody with the like work do differently because of it?** They would keep the text of a batch out of a skill, have a change and its provenance written apart, tell a checker to delete such words and not to clarify them, ask an audit who brought each fault in, and test a search script against the known faults. They would probably not think of the sentences that a batch makes false, and they would trust too much that a single writer is the cure.

**Grade: 4.** Its method is right and usable. The headline and the cause need correcting, and the false sentences need a place in step 3.

**What in the way it is built brought this about.** The headline has to hold the fault, the cause and the cure in one sentence, and so it joined the count of all the finds to the cause of the worst five. The section `why` follows the one sentence on Q49, which is the best story of the day, and that story runs wholly through the batch; no part of the form asks how many of the finds the told cause explains. The curator's words have no place of their own in the form, so they were spread over `matter` and `wrong`. And `open` was written from the day alone, with nobody asked to look at how the next landings went.
