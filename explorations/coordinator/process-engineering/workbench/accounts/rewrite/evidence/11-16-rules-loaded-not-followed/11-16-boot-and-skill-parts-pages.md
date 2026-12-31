# The boot and the skills' parts, 16 to 17 November

## The days, before the account was opened

**What brought it up.** At 00:22 UTC on 16 November the coordinator (Fable 5.2) took a "light boot" at the curator's word: PLAN's head, the boot note, the held list, both skills' cores, and two parts, `batch.md` and `delegating.md`. FACTS, POSITIONS and INDEX stayed unread, with the rule to search them before each claim. In the next hour it put a settled matter to him as open (the number types), told him wrongly that he had never ordered it, and left his decision "They go." on the held list for a later writer. At 01:38 he asked which parts of the coordinator skill were loaded (3cb017cc-01ff), and at 01:40 whether it felt no need to load others by the skills' routers (bea4ee25-e19b). It had not noticed. It then read `road.md`, `record.md`, `analysis.md`, `stops.md`, `committing.md` and `records.md`, and at once found the rule it had broken: a decision goes into POSITIONS in the next commit. P-178 was written within minutes (ecf526db-6aab). He called the two unloaded record parts "critical errors" and ordered the moment kept for analysis (aad78ff5-e937). At 01:48 he added a second question: do the coordinator's briefs suppress the worker skill's own loading of parts (51976f3f-56f4)?

**It did not end with the loading.** At 02:03, with the parts now in context, the coordinator made a statement on strings without searching INDEX, where six reports lay (29a7a508-7ca6, 04bf2911-6140). Asked what was wrong with it, it said that the record was right and that it had not read it; it then read POSITIONS whole (3be592a4-11ab). He ordered a post-mortem, to become a skill update before the next batch (94e7d955-1a3b).

**The full boot failed too.** At 12:29 it booted in full, on its own advice. That cost about 430K tokens, and by 13:20 the context stood at 679K (c5778954-2a17, 9f7f0ced-8587). He doubted that stricter wording would help and suspected the model (ec84a2d4-4bb8). He had the analysis run on Fable (276c9297-0365).

**What the analysis found** (`postmortem-2026-11-16-light-boot/ANALYSIS.md`; told at 6f3d05db-2fb7, and again in plain language at b57b31b8-2abe after "Try again"):

- No model loads parts reliably when their work begins: Opus 5.5 33 of 192, Fable 5.1 24 of 101, Fable 5.2 15 of 46.
- What a fixed step names is loaded: `delegating.md` 12 of 28 before the boot named it, 22 of 25 after; both cores 41 of 41 since the compaction hook asks for them.
- That night the router was in context, but the boot note held a closed list naming two parts, and the list won. The coordinator's other guess, that the summary carried old loads as done, was wrong.
- Corrections that a search would have settled: 19 in 398 of his messages with FACTS and POSITIONS unread, 2 in 202 with both read.
- Briefs: a named part is read in 68 of 100 cases. A needed part that is not named is read in 21 of 100 when others are named, and in 30 of 100 when none is. So his suspicion holds in part, and a worker left alone also reads under half of what it needs. The two groups had different tasks, so it is no clean test.

**What he decided.** The coordinator proposed four hooks. At 20:41 he refused: the hook after the compaction is enough, "You must use the router from the skill" (806253a9-ca86). It answered that it could not promise this, since the instruction had failed in two of three cases; what holds is a step that the boot names (a85cc7cc-8c2e). His complaint that everything grows led to the held list being cut from 143K to 63K characters (148f86d0-c6b3). At 22:47 he gave the form himself: the record part of both skills, the delegating part, POSITIONS, and a search for the rest (4398634f-0793). At 22:49 he asked whether the harness had put back cut or old copies of parts. It had: the `cloud-container` core was an older version (0335994b-12d3, f814f5c5-9f04). At 22:53 he took "option 1", this boot as the default (e94cf1b6-3b62).

**What came of it.** The section "The boot" was rewritten (`8b16560989`, `a0535eb9a8`): POSITIONS whole, three parts as fixed steps, FACTS whole only at a landing, INDEX never whole, a full boot only at his word, a copy from before a compaction counts as not loaded. The hook's message names no files any more (`0294473cf8`). The boot note stopped listing what a boot reads. The next morning he commented that the positions now stood without the facts they refer to, and asked for a script that prints those facts first (d6c8d9a7-1b08). `positions-facts.sh` was built (47 facts, about 29K tokens) and became step 1 (`7546299f04`, `3acbb2cce2`; 55bc63be-4c19). In the same reading he had the balance between `SKILL.md` and the parts put on the held list (16dc25c8-106b).

**What stayed open.** The finding on briefs got no decision and changed no rule: `delegating.md` had said since 2 November to leave the choice of parts to the worker, and briefs had named parts all the same. After the analysis two briefs of 17 November, 06:41, name parts again. At 09:02 that day he asked whether they "fell prey to lighter boot": item 513 had been put to him as open. The cause was a stale line in PLAN, which the boot reads, and again no search before the claim (441e68d1-31d7, 43633a0b-9cb1). So the new boot cured neither. On 24 November the coordinator skipped the facts step, because its own summary described the light boot without it (378b48f0-ef07, a2649160-16e8): the fault of 16 November once more.

**For whoever takes this over.** Put what must be loaded into a numbered step of the boot. Keep no second list of it in a note or a summary. A loaded part does not make the coordinator search before it speaks.

---

# The accounts held against the days

Three files tell these days: `11-16-skill-parts-not-loaded` (below: "parts"), `11-16-parts-named-in-briefs` ("briefs") and `11-16-boot-with-positions` ("boot"). I checked their figures against `ANALYSIS.md`, and found no wrong count. I also checked with `workbench.py --hand` what "parts" says of 17 November: the three parts were read in all four stretches, the part on commits in none, the part on check-ins in one. That holds.

## What they lack or have wrong, the weightiest first

1. **A loaded part did not stop the errors, and none of the three says so.** By 01:44 the coordinator had read six more parts, `record.md` and `records.md` among them. The statement on file streams and array stores came at 01:55 and the plan to probe strings stood in the same message (b6a12182-2dda), both after that. `ANALYSIS.md`, section 4, says it outright: for these kinds of failure "the rule was in context and loaded, and was not followed". "Parts" ends the night at the moment when the parts are read and P-178 is written. "Boot" tells the strings and the streams, but not that the parts were loaded by then. This is what stood between the two files. A reader of "parts" alone will take a fixed step for the cure of the whole night. It cures the loading, and nothing more.

2. **"Boot" blames the light boot for more than it did.** Its headline says that after a light boot "settled matters were put to the curator as open". The first and gravest of these, the second names of the number types, did not come from the light boot. The line was written on 15 November, before it, and the record had lost the curator's words of 6 November, so no search of POSITIONS could have found them. `ANALYSIS.md` says of it: "The light boot did not cause it." The account names neither this matter nor this limit. The reader who was not there will expect a fuller boot to prevent such a case. The reader who was there misses the matter over which the night began ("WTF?", "They go."). A file `11-16-agreement-lost-in-recap` stands beside these three and probably tells it, but "boot" does not point there.

3. **"Briefs" stops a day too early.** It says that from 12:30 on briefs named parts "in one sentence with the free choice". On 17 November at 06:41 the brief for a base build (worker a147ce37bd11712ab) names three parts and says nothing of a choice, which is the old form again. So the coordinator's change of habit was gone within a day. That is the useful end of the story, and it fits what "parts" says about general rules.

4. **None says that the curator made the skill update a condition of the next batch** (94e7d955-1a3b; repeated by the coordinator at f0414565-59db and 1e793b9c-7113). It explains why the analysis, the decision on the boot and the change of the skill all fell into one day, and why climb batch 31 started only that night. Somebody who was there remembers the day by it.

5. **Two of the curator's own doubts are missing.** He asked whether stricter wording helps at all, and was "very skeptical" (ec84a2d4-4bb8). "Parts" gives the refusal of sharper words as if it came from the counts alone. And on 17 November he had it noted that the instructions may be badly divided between `SKILL.md` and its parts (16dc25c8-106b). That bears on "parts" directly, since a rule kept in the core is always loaded and one kept in a part mostly is not. It belongs under "open".

6. **Two small inaccuracies in "boot".** The full boot is said to have cost "more than twice what the coordinator had guessed". That repeats the coordinator's words of 13:21. The figure that it had given the curator that night was about 270K (7de14a54-9e86), so 430K is 1.6 times as much. And "had searched for the very answer that was then corrected" says more than the source: the script counted a search of the record in the same exchange, and the analysis warns that it cannot see whether the search was on the subject.

## What they have that changes little

In "parts", point 5 of the method (the wrong reading of "skip step 1") is a detail of one draft sentence. Only its first sentence, that a reader without the conversation says step by step what it would do, is of use again.

## What they have better than my page

- "Parts" follows the matter through 17 November by what was really read, and shows that naming a part in the boot note was not enough either: of the parts named there, one was read in time. My page has nothing of this, and my advice was less exact for it.
- "Parts" has the second case, of 07:16 on 16 November, where a yes to landed work was nearly written into POSITIONS. I had left it out.
- "Parts" measures the hook that existed before new ones are built. "Boot" gives the options that were refused, with the reasons.
- "Briefs" has the batch workers, who read 91 percent of what they need when each part is named in the step that needs it. That is the most useful number of the study for whoever writes a brief, and I had missed it. The account also names the question that nobody asked.
- "Boot" has the evening of 17 November, when a search of INDEX showed only the first dozen hits, and the landing at which the reading of FACTS was put off.

## The three questions

**Would somebody who was there find the days again?** Mostly. The question about the loaded parts, the 430K boot, the refusal of the hooks, "option 1" and the script for the facts are all there and in the right order. What is missing is the course of the night: that one matter set it off, that reading the parts did not end it, and that the next batch waited for the outcome. Split over three files, the night reads as three separate faults.

**What would somebody with the like work do differently?** They would put a reading that must happen into a numbered step of the boot, keep no second list of it in a note, and not trust a sharper sentence or a reminder at every write. They would name a part in the step of a brief that needs it. They would keep POSITIONS in the context and still search. From "parts" alone they could expect too much of the loading, and from "boot" alone too much of the reading.

**Grade: 4** for the three together. "Parts" 4, "briefs" 4, "boot" 3.

**What in the way they are built brought the faults about.** The night was cut by remedy (load parts, write briefs, read POSITIONS), and each file tells only the failures that its own remedy answers. The finding that lies across them, that a rule can be loaded and still not be followed, answers to no remedy and so fell between the files. For the same reason "boot" did not notice that its first example had another cause. Two sentences would mend most of it: one in "parts" ("the parts were read by 01:44, and the statements on streams and strings came after that"), and one in "boot" ("the question of the number types was not the light boot's doing: the record had lost their words"), with a pointer to the account of the lost agreement. "Briefs" needs one sentence on 17 November.
