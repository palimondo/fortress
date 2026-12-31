<!-- Where the two sentences come from that put a batch's prompt above the worker's skill, "It is the whole of what is asked" (2 October) and "Where they differ from the fortress-repo skill, they hold" (8 October): workers of the coordinator typed both, no word of the curator's is under the second, his words on the first were about reading less, and nobody put either to him before 30 December 2026. Their course until the rewrite of 23 December, which widened both, and the harm that the second did. A search by a fresh worker that was not told the curator's bet, though it met it in the talk. -->

# The two sentences that put the prompt above the skill

**Neither sentence rests on words of the curator.** Workers typed both. The coordinator put neither to him in chat before 30 Dec. On 23 Dec both were kept, and both were widened. Times are UTC.

## 1. "It is the whole of what is asked"
- **27 Sep, his ask.** `4cf7ddcb-0b70`, on what a worker's reading costs: "Give the workers just a relevant extract from those maps indices… that's what should go into the batch manifest". `68c9b12f-01d3`: "Okay, this is a solid plan", to a briefing that is "Not the whole shared map". That limits reading, not work.
- **2 Oct, 18:26, `3a4d69a9-b9d7`.** He asks why skeptics cost so much: "you have expanded the scope of their responsibilities far beyond what I requested". At 18:42 (`50940962-57f5`) he asks for Fable's view.
- **18:58, Fable** (`a07cf961766c0d9bb`, `skeptic-scope-judgement.md`, section 5, item 4). Skeptics read the batch record (7K–15K tokens each), because their prompt says it carries the rung's section and it doesn't. Remedy: "The skeptic's brief carries the one paragraph it needs". It measured skeptics, not rung workers.
- **18:58, the coordinator tells him** (`68ab8387-2f5b`), garbled: "its brief says the record carries the rung's section and it doesn't". He agrees to "the three small wastes" (`8ce7c488-4731`) at 19:07: "Fuck yes." (`d4aef4b6-3318`).
- **20:36, the coordinator briefs the batch 9 planner** (Opus, `a97ab1ee45703a9e3`): "write the record so a rung's section is what its tail carries".
- **21:14:42, the planner types it** into `gen9.py` (its record `ca2a297c-d6f6`; `256df07e50`), citing Fable's item 4: "so that no agent opens the record for it". It replaced "The decisions it builds are listed in section 2 of the record… read them there."
  - **Here the meaning changed:** a repair for skeptics became a sentence for rung workers, and "you need not read on" became "this is all".
  - The planner's report doesn't name the sentence. The commit message does.
- **8 Oct, 22:03, the redesign's worker** (below) drops "so you need not open the record", which was its purpose. No reason found.
- **23 and 24 Nov, he points the other way:** "clean up as we go… Don't just document and swipe issues under carpet" (`10c1b14a-8cc2`); "by file in hand should be the standing rule" (`c7bf1876-9895`). This became P-180. The sentence stayed as it was.
- **23 Dec:** see section 3.
- **28 Dec, `af119126ac`:** P-180 enters the role files, so the sentence becomes "Your section and that file together are the whole of what is asked."

## 2. "Where they differ from the skill, they hold"
- **5 Oct, `19b8cd96-b350`.** Batch roles stay out of the skill, as "something that the coordinator or whoever writes the batch instructions instructs". A division of subject, not a rank.
- **6 Oct, two page comments.**
  - `432f1567-948f`: drop "the curator decides what is committed", as confusing.
  - `b2568c52-3ea4`, on the entry "Your brief": "Are we giving anywhere instructions that should not be followed. I feel like this is not needed."
  - The coordinator answers the first with "I made the brief the only authority" on committing and pushing (`30e35446-1495`). POSITIONS then says "An agent acts on its brief alone" (`4ae14d1ba2`). That goes beyond his words.
- **7 Oct.** The coordinator drafts "If your brief gives different instructions for an open question, obey your brief" (`5b1d9bca-603f`) and has "Its brief comes first" written into the skill's `exploring.md` (`ca492993f7`).
- **7 Oct, 04:55, `79d3f415-83dc`,** on "If your brief or this skill says how to do a thing, do it that way": "writing a rule that changes nothing is pure waste of context token". Dropped (`991eb60051`).
- **8 Oct, 20:51, `f033fa0a-e960`.** He asks for batches "without excessive waste from the skeptic loop", and for good skills so that workers don't derail. At 21:41 (`552f1ab2-e723`): "2-4 yes", so Fable reviews in his place.
- **The coordinator's brief to the designer** (Opus, `aaa2dacc2aafa7d42`): prompts "give each role its job and point to the skill for how, and stop restating what the skill says". No word on which wins.
- **22:03:38, the designer types it** (its record `764af7ac-84b3`; `e020159857`): "…the brief holds, and it says so where it does." It is new text.
  - I found no reason in its transcript, its commit message or `batch-redesign.md`. It isn't among the choices the designer listed for checking.
  - At 21:42:59 it had read "An agent acts on its brief alone" in POSITIONS. That this was the model is my guess.
- **22:55, the Fable review** (`a42a1fee687547224`) meets its harm: the prompt forbade a suite that the skill asks for, "and the brief holds over the skill", so the worker "would have skipped the suite". It mends that one case, not the sentence.
- **26 to 28 Oct, a twin fails.** The coordinator's brief for another workflow said "Where they differ, this brief wins" (its hook: `bedc80b01`). It told him that this "replaced the workflow's own rules" (`857f2123-1005`), and a post-mortem followed. I found nobody who tied it to the batch sentence.
- **16 Nov, `51976f3f-56f4`.** He asks whether briefs "override and suppress fortress-repo's skill router". Answer: "Noted", on the held list, without naming the sentence.
- **19 Dec, 09:57 and 10:13.** Two linked reports quote it (`test-rules-map-2026-12-19.md`, `process-map-2026-12-19.md`); the chat doesn't. At 10:34, `ac255df2-8712`: "you are suppressing the correct working of the skills… if you make a mistake in your brief, the skills are unable to compensate. This is my hypothesis."
- **22 Dec, 13:59, `281a4e34d1`.** To restore his rule on suites, the skill has to say it holds "also if the brief says that it holds over the skill". That worker's report named the sentence to the coordinator. I found no chat message that told him.
- **It worked in practice.** Five rung reports, 24 Oct to 17 Nov, set a line of the skill aside with "the brief holds", e.g. `rung-natives-walk` and `rung-bound-any`.

## 3. The rewrite of 23 December
- **His words before it:** prompts in files, to change them during a run (22 Dec, `f3407786-bef9`); "allow the judge to apply common sense reasoning… such a stupid lawyerly shit… extract all these instructions" (17:03, `95bddde2-18ce`).
- **Who typed it:** an Opus worker (`ac7a3651bcab55185`), at 17:23:38 and 17:24:12; `e26f6a9bd4`. The coordinator's brief said to cut each text and lose no must. It named neither sentence, nor his words of 19 Dec, which I didn't find in that worker's transcript either.
- **What changed, unmarked in its list of old sentences:**
  - "of what the record asks of this rung" became "of what is asked".
  - "and it says so where it does" went, so a prompt no longer has to flag where it departs from the skill.
- **Used at once:** its `NOTES.md` drops a restored rule "since the section is the whole of what is asked".
- **What he was asked:** only whether four other sentences may go. "Yes, those four can go" (19:01, `d0b2b2bd-1a13`).

## Findings
1. **"The whole of what is asked": it says something else than he did.** He wanted less reading and a stop to one waste of the skeptics. The planner, on the coordinator's brief, made it a limit on the work, and the rewrite widened it. The real fault was skeptics reading the record. I found no fault of rung workers that did too much. About 95% sure.
2. **"They hold": no word of his is under it,** and the nearest ones point the other way. I found no fault it was meant to stop. It did harm within the hour and again by 22 Dec. About 95% sure that he never said it, 85% that no reason was written down.
3. **His bet:** right that it wasn't him. For the first, his words were bent. For the second, nothing was bent, because there was nothing to bend.
4. **To correct:** the coordinator told him today that "The brief holds" is "mine" (`259dbe40-fabb`). A worker typed it. The coordinator's part is the brief, landing it, and not telling him.

**Not found, and where I looked:** a message of his that ranks brief and skill, or calls a section all that is asked. I searched his messages from 15 Sep to 23 Dec by word patterns, and read the nearest ones whole or in long part. Earlier ones I know only from this morning's report `his-words-on-briefs.md`. Two linked files show he could have met the second sentence on 19 Dec, but not whether he read it. I read the workers' transcripts by search and by their own texts, not whole.
