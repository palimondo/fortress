# PLAN's consolidation, 14 to 16 October 2026

## The days, before the account was opened

**What brought it up.** On 14 October at 12:40 UTC the curator noticed by himself that `PLAN.md` was huge, and asked how we work with it, whether it is part of the record, and whether the boot reads only a part (1ea54a49-d7e6). The coordinator answered (8dab8264-6eaf): 510K characters, about 130K tokens, 829 lines. The boot reads only its first section. Nobody reads it whole: briefs name sections, and the rest is found by search. Half of it was "Off the path, parked", with ten lists "listed for his review", one for each landed batch. The coordinator proposed to treat it as FACTS had been treated the day before: closed items to a history file, and one home for the review lists. The week's budget stood near 87 %, so this was to wait for Friday's reset.

**The cause.** The curator held it for Friday, asked for a cheap map of sections and duplicates first, and asked whether the skills or an unexamined process were at fault (0b90cddc-cdeb). The coordinator's first look (3d1df76d-b48f): several lines of the coordinator skill and the batch manual send text into PLAN at each landing, and no line takes any out. PLAN's size had been measured on 10 October and nothing had followed. `review-queue.md`, made that day from PLAN's lists, had added a second home and replaced nothing. The curator corrected the blame: the coordinator skill was written only the day before, so the cause lay in its predecessors and a process that had grown by itself (ef81b7c2-2532).

**The map.** One Sonnet worker, read-only, 22 minutes (`process-engineering/plan-map.md`, 6a3e207839; 40db6851-9ac9). 54 % of the text was closed (answered, built or stale), and 68 % also stood in another home, mostly the review queue and the ledger. 92 % of the growth had come at landings. It found no instruction that takes an item out. It estimated 56K to 85K if only open items, pointers and rules stayed. It also named what makes removal costly: 229 line-number citations in the review queue, 313 in other files, and headings that the batch script reads.

**The order of the work.** At 16:51 the coordinator showed that 9 % of the week would be lost at the reset, and offered the consolidation now, batch 16's preparation now, or both with the consolidation first, so that the next planner reads a clean PLAN (1af5260f-ab74). The curator took both, after a compaction (24ade711-dd2d). Batch 15's routing had been held back, so that it could go straight into the new form (69d103a9-115a). After the compaction the curator wrote "Held fix first" (5108864c-f0d4.1, 18:39), but the coordinator, in the middle of its boot, saw this only at 18:46 and had already started the worker at 18:43. It stopped the worker before it edited anything, at 275K tokens written (1e555569-6dfe). The same worker was resumed at 00:15, when the fix had landed, with a message on what had changed since (77bbd1fd-87a4).

**What came of it.** Commit ad56edb62f, 15 October 00:45 UTC.
- PLAN went from 519K to 115K characters. Closed items moved word for word, by script, into the new `PLAN-history.md` (472K). An open item whose text stands elsewhere became one line: what is asked, its default, its home.
- It came out above the map's estimate, because batch 14's open entries had no other home and batch 15's list was new.
- The queue's 229 citations now name a heading and an item, not a line. The 313 in other files were left, and PLAN's header names the commit that they read from. 17 lines that nobody could judge went under "Not classified, to check".
- The coordinator checked afterwards, against the map's per-line statuses, that no open item had been lost: 203 lines that the map called open had gone to history, and it looked for each in PLAN, the queue or the ledger (1001f937-632a, 86dedbed-7ca5, c85ba9e4-d0f7).
- The way out was written down: the manual's routing step 2, and the coordinator skill's landing step 5 (401d81de15). Each landing now moves out what the batch built or answered.
- The cost was about 0.72M tokens, by the boot note.

**To the last message.** The curator got the result in the morning report (f82b3268-efc3). On 16 October at 13:04 the curator asked whether the plan had ever been cleaned up, or whether that had been forgotten (d8df11a0-5203). The coordinator gave the figures, and said that about half of the 117K left was the review lists (ed32d19b-dc80). Batch 16's landing that evening was the first under the new step: it moved items out (6df3e18920), and PLAN still grew to 125K.

**What I would tell a successor.** The pass was sound: a cheap map first, the history moved by script, a check for lost items. The lasting part is the exit rule, since a file that every landing writes to and nothing empties grows again. The rule alone did not hold the size: PLAN stood at 148K on 18 October, 248K on 1 November, and was cut again on 3 November (sizes from git, after these days). Open review lists, which only the curator can close, were what remained.

## The account held against the days

I checked its figures, its steps and its order against the talk, the brief of the consolidation worker, its report, and PLAN at each commit. Nearly all of it is right. These points remain, the weightiest first.

**1. The account lets the cure look better proven than it is.** It says that batch 16 "had added 12K to PLAN, and the step took 4K out again". The 4K is the net change of one commit, which also wrote new entries: PLAN went from 129.0K to 124.6K, while `PLAN-history.md` grew by 24K (6df3e18920). So the step moved out far more than 4K, and PLAN still ended that landing 7K larger than before the batch. The second half is what a reader needs: with the new step carried out as written, PLAN grew. The account gives the 125K but does not say that it is growth.

**2. It does not say that the size came back.** Git shows PLAN at 148K bytes on 18 October, 212K on 25 October and 248K on 1 November. On 3 November a pass that its commit calls "PLAN's third consolidation" took it from 251K to 186K characters (40826f3553). This lies outside the days, and another account may tell it. But a reader who was not there, with a swollen file before them, takes from this account that a written exit step is the remedy. The account's last sentence, that only the written step keeps PLAN small, points at the danger and leaves out that it came true. One sentence with a pointer would do.

**3. It leaves out that the size had been measured before, and nothing followed.** The curator asked whether the matter had already been looked at in a post-mortem or a process study. The account gives the curator's question about the cause, but not this one. The answer (3d1df76d-b48f) was that the map of the coordinator's records had measured PLAN at 467K on 10 October, and had noted repeats without counting them. The pass on FACTS and POSITIONS three days later passed PLAN by. Somebody who was there would remember this, and the lesson is a plain one: a measurement with no owner changes nothing.

**4. It leaves out that batch 15's routing was held back on purpose.** At 16:21 the coordinator kept 13 new ledger rows and 14 review items out of PLAN, so that they could go straight into the new form (69d103a9-115a). The account mentions only that new entries "belonged in PLAN". This is a choice that a successor can copy, and it explains why one worker did both jobs.

**5. Two smaller inaccuracies.**
- The section "open" says that the items of batches 14 and 15 stood nowhere else. The worker said this of batch 14 only. Batch 15's list was built from its review, its record and its gather, and its introduction names them.
- The consolidation is put at about 1M tokens. The boot note of that night says 0.72M "in all". The worker's row in the workbench gives 0.98M of input written to the cache. The two were counted in different ways, and I did not settle which is right. The account should say which count it uses, or give the one that the coordinator had.

**What it has that is not of these days' matter.** Nothing that disturbs. The cold reader's findings on the skill's sentence belong to it, since they show what the first wording of the exit step would have broken.

**What it has better than my page.**
- The check. I wrote that the coordinator looked for each line. The account says how: by item number, row or a few words, eight without a match, most of those looked up, all in about a minute. It adds that this is no reading of the items and rests on the map's statuses. The raw calls bear this out. The coordinator told the curator "I checked that no open item was lost", which is more than the check shows, so the account is more honest than the days were.
- The correction of the skill's sentence after the cold read (11fb10c643): text was lost where the other home held only a part, and references broke. I had missed it, and it is the most useful detail for somebody who writes such a step.
- The method, in six steps that can be followed. They agree with the worker's brief, down to the size that was "no cap".
- The reason why the same item stood twice: a second home was made where one was to replace the other.

## Three things at the end

**Would somebody who was there find the days again?** Yes. The curator's surprise, the correction about whose fault it was, the map parked for Friday, the 9 % that would have been lost, the worker stopped after a few minutes and woken at night, and the curator's question two days later are all there, in the right order. They would miss points 3 and 4.

**What would somebody with the like work do differently because of it?** They would have a cheap worker map the file first, with a status and a source for each line and the other homes. They would ask which written rule fills the file and which one empties it. They would move text by script, keep numbers and headings that others cite, move the rest of a text before cutting it to a pointer, and not take a word match for a reading. They would probably also trust the exit step too much, and not plan to measure the file again after some landings.

**Grade: 4.** It is accurate and usable as it stands. Points 1 and 2 should be mended, in two or three sentences; the others are small.

**What in its build brought the shortfalls about.** The account ends with its days, so the outcome is judged on the evening of the first landing, when the step had run once. Its parts are also cut by kind (course, method, check, outcome, open). The growth after the step stands under "outcome" and the warning under "open", so nothing joins them into the one sentence that a reader needs: the step was carried out, and the file grew all the same.
