# What the revival changed in Fortress, and where a worker learns of it (2026-10-08)

## The days, as I found them (written before the account was opened)

**What brought it up.** At 05:42 the curator, reviewing the `fortress-repo` skill, asked for a description of Fortress as a language that corrects what an agent wrongly assumes from its training, and proposed to quiz a worker (`94389008-f490`). The quiz ran, was graded against the tree, and the section "Fortress as a language" with eleven points went into `SKILL.md`. At 09:25, while answering a question on the gap ledger, he voiced a suspicion: some of the "misconceptions" of the quiz came from changes that the revival itself had made to the library. He asked for a chronology of the changes and a retelling of the batches, for his own learning and to improve the skill, and "I don't want a report for report's sake" (`3d8e05a6-be59`). The coordinator at once found one case: the skill described the flat number types as if they were the team's Fortress (`aefe7449-da71`).

**The sources.** A worker went through the 122 commits that touched the team's tree since `a874948ac` (`fortress-changes-chronology.md`). A writer made the story from it, `revival-story.md`, published as the page "Fortress Revival So Far" (`ce069272-5105`, 10:26). Of the eleven points, five were the team's, one was the team's with a revival part, five were mixed. The team's walk had nested number types, wrapped on overflow and converted nothing, so the training was right about the team's walk and wrong only about this tree.

**The first correction was of substance.** The coordinator called the flat types "ours". The curator objected: the change was no whim, the team had done the same in the compiler's library, and the revival resolves contradictions that the team left open (`34c750ab-bb65`, 11:05). The coordinator agreed, and gave as the team's reason the checker's rule against two instantiations of one trait (`53c2e1cb-30ee`). It took that back at 11:55: the compiler's library was flat by 2009, the rule came in 2010, so the rule needs the flat shape but is not shown to be the team's reason (`023baf13-9d35`). The coordinator had also started a skill writer on marking the points, too early; he had it stopped at once (`0aaa1ac9-17d2`).

**He read the page from 11:32 to 12:52, and his comments made its form.** Some were about reading aloud on the phone: Select buttons, evidence at the bottom, a glossary without "the". The ones that matter here are about part 6, "The team's Fortress or ours":
- it was dense shorthand (`a54b3ada-5a76`), and its point numbers came from nowhere (`f6e3a262-dd0c`);
- point 8, loops and reductions, was listed as if the revival had changed it; only `SUM`'s declaration had changed, as a result of the number types (`1f1a2eb0-9c38`);
- without reasons it read as if somebody ignorant had changed things "willy-nilly" (`3e0bfaff-16ca`);
- he disliked "ours" and "the team's": each item should start with the contradiction in the original, then the revival's resolution and the reason (`f2e5ad02-8adc`);
- the bare "Reason: specification" lines were unreadable; the reason belongs in the resolution, in full sentences (`ae9c6470-84c1`).

Version 13 had that form. It opens with the principle: the revival changes the language only where two of the team's sources contradict each other or a program fails, and then follows the team's latest word that works.

**Where a worker learns of it.** He asked when a worker would need this (`a54b512e-de2b`). The coordinator proposed a short mark at each point in `SKILL.md` and the full form in a part (`13684109-580f`). He found that excessive for the preamble. This is the delta from the original to the revival, a living document that each batch changes, while the skill should be timeless and only point to it with the right trigger; some of it must be preloaded, and he did not know how to resolve that (`5729896e-20ec`). At 12:48 he settled it: a separate part of the skill, loaded on demand and updated continually, its origins in `sources.md`, and `SKILL.md` not rewritten for it (`8f20f72b-bf69`). The page's part 7, six edits to `SKILL.md`, was deleted as obsolete, and the decision went into POSITIONS, now P-131 in the history (`87129138-1a52`, commit `bb4dc760f9`).

**What came of it.** At 15:04 he approved "Fortress as a language" (`2ed595db-7b2c`). At 15:07 he asked what had become of "revival changes" (`c8d2a228-f8bd`), and the outline placed it (`3b54b13f-7799`). The rewrite that night created `references/revival-changes.md` (`24af7743b6`, 22:54): 15 changes as original, resolution and reason, with one line in `SKILL.md`: load it when a team source, an old note or your training disagrees with this skill. Changes without a contradiction or a failure behind them, such as exact `QQ`, stayed out by a default. Updating it at each landing became the coordinator's duty, and batch 11 added the first entries on 10-09.

**What stayed open or went wrong later.** "Loaded on demand" depends on the worker noticing a disagreement, and a worker whose training is wrong does not notice. By 10-21 the part had grown from 8K to 74K characters, and no agent of batches 14 to 20 read it whole (`reviews/revival-part-use-2026-10-21.md`). Today `SKILL.md` orders it read whole before any work on the original tree. The batches also folded in their own question numbers and "not answered yet" (`reviews/skills-agenda-audit.md`, 10-10). One side result: reading point 7 he reopened the pinning of the suites to one thread, whose reason, comparing output, he had ruled out (`4ff6ad33-32f3`); the suites were pinned at four threads the same day.

## The account held against the days

I read `tmp/rewrite/account/10-08-revival-changes-part.yaml` after the page above was saved. It tells the same episode in the same order, and nearly all that I checked in it is right: the counts (122 commits, 70 changes, 5, 1 and 5 points, 15 entries, 8.1K characters), the stopped writer, the reason that the coordinator took back, the outline that the curator never read, and the batch script's line "Revival change: none".

### What it has wrong

1. **"Nobody had come back to what a worker must know beforehand" (`open`) is not true.** At 18:56 the curator came back to it: one of the largest parts of the outline would be to decide which knowledge every worker must have, and which can be loaded when its work calls for it (`29347461-39f6`). The coordinator answered with a test: if a worker in any area would go wrong without a piece of knowledge, that piece belongs in `SKILL.md` (`7feec5dc-79f9`). At 20:10 it called this the test that the curator had agreed to (`0efeb8db-ceea`). At 20:21 it reported that the outline now opened with a list of what `SKILL.md` preloads, built by that test (`c1679e31-50fd`, commit `3aa24ae254`). What did stay open is narrower: the list names the section "Fortress as a language" as a whole and does not ask which of its points hold only since the revival. This is the weightiest fault. My own page missed this exchange too; I found it only when I checked the account's sentence. Somebody who was there remembers the test. Somebody who was not would work out anew a question that has an answer, and would miss the one sentence of the day that helps most with the next such choice.

2. **The passage in which the curator "put the matter itself right" contradicts the first paragraph of `course`.** It states as settled that models "had learned the specification, which was never what this tree implements". That was the curator's view at 11:05. The tracing found something else for the main cases: the nested number types, the wrapping and the missing conversion were the team's interpreter and its library, and on overflow the specification said the opposite. Only a few answers, such as `Monoid` and `fortress run Foo.fss`, came from the specification. Somebody new to this cannot tell which of the two holds, although this is the very question of the episode. The sentence should be given as his view, beside what the tracing showed. What he did put right, and what stands, is that the flat shape is the team's own and that the revival resolves contradictions.

### What it lacks

3. **It does not say that the curator approved "Fortress as a language" unmarked, at 15:04 (`2ed595db-7b2c`), two hours after the decision.** `open` says that the points still did not tell which of them hold only since the revival. Without the approval this looks like something forgotten. It was the text that he had read, and after his decision only the new part was to carry the marks.

4. **It does not say whether the part worked.** Batch 11 landed the next morning with the first five entries, and the cold read of them reworded 14 lines. By 10-21 the part had grown to 74K characters, and no agent of batches 14 to 20 read it whole. Today `SKILL.md` has it read whole before any work on the original tree. This lies after the account's day, so it is no error. But the account ends on the exact weakness, "only if it notices a disagreement by itself", and one sentence or a pointer to `reviews/revival-part-use-2026-10-21.md` would turn that doubt into a finding for somebody who plans another part loaded on demand.

### What it has that is not of this matter

5. The paragraph on the three rules for pages (Select buttons, evidence at the end, glossary without articles) belongs to an account of how pages are made for the curator. Here it costs a few lines and misleads nobody. The sentence on the one-thread suites is a fair pointer, but it does not say what came of it: the suites were pinned at four threads the same day.

### What it has better than my page

- `tracing` gives the method in a form that can be used again: a verdict names which of the team's three sources it is true of, and whoever calls something the team's has read it in the last commit or the untouched specification. My page has only the result.
- `entry` shows the form by one example, overflow, and says what stays out and why.
- It tells how a batch keeps the part current: each worker writes an entry or "none" with the reason, and a reviewer and a fresh reader check it. I had only said that it became a duty.
- It noticed that the part went back to a separate line for the reason, against the curator's comment of 12:38, and that the curator had not seen this.
- It says that the first worker had already reported the flat types as the team's, so the word "ours" was the coordinator's slip and not a gap in the evidence.

## Verdict

**Would somebody who was there find the days again?** Yes. The suspicion, the page, the quarrel over "ours", the stopped writer, the contradiction-first form and the separate part are all there, in order and with their reasons. They would object to point 1, and would take point 2 for their own words put down as fact.

**What would somebody with the like work do differently because of it?** They would trace each change to one of the team's three sources before calling anything the team's or the revival's. They would write each change as contradiction, resolution and full reason, and never as "ours". They would put what changes with every batch into a part of its own, and keep the text that everybody loads free of it. They would also distrust a part that is loaded only on a noticed disagreement. Because of point 1 they would not know the test for what everybody must have beforehand.

**Grade: 4.** It needs the sentence in `open` corrected, the curator's view marked as a view, and little else.

**What in its build brought the faults about.** The account follows the matter to the page's end at 12:52 and then jumps to the outline and the night. The afternoon's talk on what `SKILL.md` must hold ran under another topic, the testing parts and the architecture section, so its answer to this account's open question was not seen: an `open` field needs a search of the rest of the day for each item before it says "nobody". The second fault comes from telling the curator's message in the narrator's own voice, without holding it against the findings told a few paragraphs earlier.
