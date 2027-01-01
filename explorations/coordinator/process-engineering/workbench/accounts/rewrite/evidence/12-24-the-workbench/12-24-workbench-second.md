# The workbench, 24 December 2026: what the day was

*Written from the talk, the workers' reports and the commits, before the account was opened. Times are UTC.*

**What brought it up.** In the morning two studies were planned: why the coordinator repeats its mistakes, and how the curator decides ("Understudy"). Both needed the conversation as clean text. The curator said that scripts for this exist (3340b106-cd6e). The coordinator counted five, and had just written a sixth. None was named in a skill, and the curator hated having to say that again (166cb8c1-c7e4). Then the curator asked for the clean conversation as shared input beside the transcripts (4e77b982-dcc4), split at compactions and not by days (db20e10a-a8fd), and for "lenses" layered on it, so that a later topic index is not blocked (0d8252c0-b828). At 09:22 the curator named it: a process engineering workbench, a substrate for studies, to be checked against the needs of the earlier post-mortems (557e683b-e01a). "We are designing a system here, right? So let's do it properly" (f5e44607-a718).

**First round, without the curator.** In twenty minutes there were 32 coded requirements from 18 case studies, a design checked against about forty earlier studies, and a review by Fable (6224d3e8-8fea). The review found real faults: IDs too short, contexts named by a count, texts for readers that were not blind. A first version ran by 10:05 and answered a real question: the decision on `=` had been in the context for 54 minutes when the coordinator called it open (2602ad18-f040). But the curator had never seen the requirements, and noticed (8ad4ed99-6376; admitted in 911d0dad-68e2).

**The requirements, written again and again.** At 11:20 the curator listened to them and broke off at W-13: codes and chopped quotes (c452eb28-c406). A plain version was "still bullshit", since it had been shortened from the builders' list and not made from the curator's words (8450ee64-a40c). Single words then added JSONL and the lens that links files to contexts. Only when told to look for "the ideas behind" the words (45c45c7f-0766) did the coordinator write six ideas and derive the requirements from them (07a97c77-18e6). It later put the cost of this at 55K tokens of its context (da489415-dcf0).

**The form, which the curator gave piece by piece.**
- IDs: the transcript's own, first 12 digits with the dash. 16 had never been measured as a minimum, 11 was (40af3ebc-973f, 806c0bd8-ab6a).
- Files: one folder for each lens beside the transcripts, the same file name in each, `SESSION.comp-ID.jsonl` (b23ce94b-09fe, 4fdea5a2-8af2).
- A new lens is on trial and ignored by git, and one line in a list makes it permanent (fb5d5dd9-c9df).
- The transcript's own field names, nothing encoded again (4205b4fa-469c). The conversation is a mechanical filter, and the file is only a cache (5c1734a3-b1f9). Then lenses, then outputs (ba413221-03de).
- Only the relevant subset (6c9288f3-102a). The coordinator sold 44 % less size as a merit of the format. The curator smelled it, and it came from leaving the commands out (44429850-62bf, 2688efb4-bdbf).
- Cut transcripts are joined first (ffc50dd7-4c47). Lenses for files that were loaded (1e1c0ddf-f7fd) and for commits named in the talk (d45e8bea-484c), each simpler than the coordinator's own plan.

In nearly every step the curator removed something that the coordinator had added: an extra list file, header lines, own field names, folders for calls and tokens.

**Building and checking.** The coordinator had promised not to build before the curator had seen the design. It asked at 12:26, got no answer on it, and started the builder at 12:27 (announced in 23be4108-6d94). The curator held the pilots back until the substrate was right, and asked for a Sonnet inventory of everything said (16aa0675-1f08). It found 42 points: 35 of 38 told to the builder, 32 of 37 built, 17 of 40 in the requirements. Nobody had been given the switching on of the hook, and the promise above was broken (bfae5a55-601a). At 13:48 it was built: 257 files, 29 MB, four scripted lenses, the filter tested against the raw transcripts (d5a43e8d-03af). "Excellent. This is the substrate" (a6be0257-6c18). The coordinator took that as the go for the pilots, and admitted later that it should have waited (dc7657a4-c4f8). The curator's questions then took out stored pages and repeated fields (0bacf852-c03e), and made the hook append where it had rewritten the open part on each turn (0bfde9f9-b27d).

**What came of it.** It went onto `main` at about 15:17 with a part in the coordinator skill, after batch 44 had landed (9b8ec110-9c9d, commit edd5734705). The appending step followed at 16:48 (16ff6bf6e4). The pilots (062e0e01-c3ce) showed Sonnet at medium to be good enough as a reader; the mistakes study worked, Understudy did not. At 14:17 the curator turned the matter: one reading should leave reusable lenses, and the studies are only its users (882b9a2e-7f1e). From there it goes on as the annotations. In the evening one more scripted lens came, for entries of the record (f7b540c9-3888, 32e0c6aa-44c2). Needs of a workbench for workers were collected and not decided (710c8e8c-6b69, 86a84450-6b31). Not built that day: episodes, topic map, memory.

**What I would tell a successor.** Write requirements from the curator's words and the purpose behind them, and show them before building. Before you add a file, field or header, ask whether the transcript has it already. Have a fresh reader hold the talk against requirements, design, brief and build before you call it done.

---

# The account held against the days

The account is `tmp/rewrite/account/12-24-workbench.yaml`. I checked its doubtful claims in the talk, the workers' reports and the commits. All 82 message references in `from` name messages that exist in that day's talk; I did not check the numbers after the dots. All ten commits exist and are what the account calls them. I found no wrong figure.

## What falls short, weightiest first

1. **It doesn't say where the thing is explained today.** The account says that the workbench has "a part of its own in the coordinator skill", and gives no path. That part is `.claude/skills/coordinator/references/workbench.md`. It tells how to run a study and add a lens, so a worker with a new study needs it first. `docs` lists requirements, design, studies, the review and the workers' needs, but not this file. *Repair:* name it in `outcome` and put it first in `docs`.

2. **The pilots "ran", and nothing is said of what they showed.** They were the first use of the base, and the reason for building it. Sonnet at medium found 45 of 48 known mistakes, as many as at high. The mistakes study worked and Understudy did not (062e0e01-c3ce). The reports `failures/PILOT.md` and `understudy/PILOT.md` are not named. If the two studies have an account of their own, one sentence and the two paths are enough. Without them, a reader who plans a study may measure again what is known.

3. **The check's "only 17 of 40 stood in the requirements" reads like a lasting fault.** The builder had been doing the scripts first, and the texts were due afterwards (bfae5a55-601a). They were brought up to date at 13:43, in commit 1117e30dcb, before the base was shown. The account lists that commit only as "requirements and design as built". *Repair:* one half-sentence.

4. **`method` promises "where each part of it is from" and does so for half of the parts.** Points 1, 3, 7 and 8 name a source. Points 2, 4, 5 and 6 don't, though all four go back to the curator: the relevant subset (6c9288f3-102a), the folders and names (4fdea5a2-8af2), joining the cut transcripts first (ffc50dd7-4c47), trial and permanent (fb5d5dd9-c9df). Somebody who wants to change one of these should know that it is the curator's word and not a builder's choice.

5. **`method` is largely a second copy of the skill's part and of `DESIGN.md`.** Those are kept up to date, and the account isn't. The names of files, folders and the ignore list will age here. What only the account can give is the reason and the origin of each part, and these take up the smaller share of the section.

6. **The cost of running ahead is missing.** By 10:33 about half of the morning's 17.8M tokens had gone into process work, 1.5M of it into the workbench's design and 1.4M into its script (40b5b9cf-4ebf), before the curator had seen the requirements. The account gives only the 55K of the coordinator's own context. The larger number shows better why requirements should be shown first.

7. **One fault that came up in the building is told nowhere in it.** At 10:16 the backup was found not to be pushing. Small extra sessions ended and took their network with them, 36 failed runs since the day before (04725475-6e0e). The step for new turns was held back until this was understood. It may belong to an account of the backup; then a pointer would do.

## What it has that is not of this matter

Nothing of weight. It leaves the clone hook, batch 44, the three memory designs and the probe session out, although they run through the same hours, and it hands the annotations over to their own episode at the right place.

## What it has better than my page

- It explains why the first form was wrong at the root: numbers made by counting all shift when one message is found later. I left that out.
- It says what the "in hand" question is for: one more rule can't help where the rule was already in the context. That is the best reason for the workbench, and my page has only the case of `=`.
- It sees what ended the misunderstanding: talk about concrete files, names, fields and sizes, after four rewritten texts had failed. The sources bear this out, since the curator's "this is the substrate" came after that talk, the inventory and real output. I had listed the same remarks without seeing it.
- It notes that the question which of the six ideas was wrong never got an answer. That is so: the next message is on another point (c1a10bb0-8279).
- It keeps the distinction that a script's result can be thrown away and a model's judgement cannot, and the measured reason for counting tokens by answer: 41.9M in place of 32.6M. The design of that morning confirms both numbers.
- `test` sets the kinds of check side by side, each with what it found. Somebody who builds a like tool can copy that.

## The three answers

**Would somebody who was there find the days again?** Yes. The order is right, and so are the turns: the script that existed five times, W-13 read aloud, the third text made from the curator's own words, the files, the 44 %, the builder started without an answer, the inventory, "this is the substrate" taken as a go. What is flattened is how angry the curator was at 11:20 and 11:26. "Was refused too" stands for "still bullshit". The facts don't suffer from it.

**What would somebody with the like work do differently?** They would write requirements from the curator's messages and not from a builders' list. They would show them before building, and bring concrete file names and sample lines early, where prose had failed. They would ask of each added field or file whether the source has it already. They would have a fresh reader hold every point of the talk against requirements, design, brief and build. They would not read praise as a go. The account never lists these as advice, but the course makes each of them plain. They would still have to look for the skill's part and the pilots' results themselves.

**Grade: 4.** It is right, in order, and explains its turns. Points 1 to 4 are small repairs of a sentence or a path each.

**What in its build brought the shortcomings about.** The account is cut by topic, so at each border (studies, annotations, backup) it stops without a pointer to what came of the matter there; that explains points 2 and 7. And `method` describes the finished thing in the shape of a manual, beside a manual that exists. So it repeats what stands in the skill, and has little room left for who wanted each part and why.
