# The days: PLAN, its size, what stood in it, and the pass over it (2026-10-14 to 2026-10-16)

Written from the talk, the commits and the workers' reports, before the account was opened.

**What brought it up.** On 14 October, while batch 15 ran, the curator saw PLAN.md and asked: it is huge, how are we working with it, is it part of the record, do you read only a part at boot (`1ea54a49`, 12:40 UTC). The coordinator measured it: 510K characters, about 130K tokens. At boot it read only the first section, about 1K characters. Nobody read the file whole; briefs named sections, and the rest was found by search. Every landing appended a review list and routing lines, and answered items stayed. FACTS and POSITIONS had been consolidated the day before, PLAN never (`8dab8264`).

**What he asked.** He suspected "a huge overlap". He put the consolidation off to Friday, after the weekly reset, and asked for a cheap worker (Sonnet or Haiku) to map the sections now and to find what has another home. He also asked why the file accumulates: the skills, or an unexamined part of the process (`0b90cddc`). The coordinator blamed the coordinator skill and the batch manual: several lines send content in, and none takes any out (`3d1df76d`). He corrected the origin: that skill was written only the day before, so the cause lies in its predecessors and a process that grew. The map was to be finished and parked on the held list (`ef81b7c2`; the coordinator agreed, `c3c0f584`).

**The map** (Sonnet worker `a438e94fca106d105`, about 22 minutes, read-only; now `explorations/coordinator/evidence/plan-map.md`). Its shares are estimates. 54% of the text was closed (answered 9%, built 35%, stale 10%) and 41% open. 68% also stood in another home, mostly the review queue (230K) and ledger rows (80K). 92.5% of the growth came on landing days, about half from the gather and half from the routing. Of everything ever added, half had later been rewritten away. It found no instruction that takes an item out. With open items and pointers only, 56K would remain, or 85K with the rules and the undecided lines. Removal was costly because 229 homes in the review queue and 313 citations elsewhere named PLAN by line number, and the batch script reads two of its headings.

**Why it ran before Friday.** At 16:51 about 9% of the weekly limit was left and would expire on Friday. The coordinator offered the consolidation, batch 16's preparation, or both with the consolidation first, so that the next planner reads a clean PLAN (`1af5260f`). He agreed to both (`24ade711`, 17:02). After the compaction the worker started at 18:43. But he had written "Held fix first" at 18:39 and then said outright that the consolidation comes after the held fix (`5108864c-f0d4.3`, 18:45). The worker was stopped before it had edited anything, with 275K tokens written (`c1ba142f`). Going to sleep, he told the coordinator to use the remaining budget (`288b0914`), which put the consolidation second in the order (`f2724649`). Once the fix had landed, the same worker was resumed at 00:15 on the 15th with a message that said what had changed since.

**How it was done** (Opus worker `af7ca90cb0740688f`, commit `ad56edb62f`, 00:45 UTC; 0.72M tokens in all).
- Closed items moved word for word, extracted by a script and not retyped, into a new `PLAN-history.md`, under the headings they had stood under.
- An open item whose text stands in another home became one line: what is asked, its default, and a pointer. What the other home lacked was to be moved there first.
- Item numbers, and the headings that the script and the briefs read, stayed. The review queue's 229 homes now name a heading and an item instead of a line. The 313 citations elsewhere were left, and PLAN's header names the commit from which they read.
- 17 workflow measures that nobody could classify were kept as one line each under "Not classified, to check".
- The routing of batches 15 and 15b went in with the same pass.
- A script checked that every old line stands in PLAN or in the history. PLAN went from 519K to 115K characters, above the map's estimate, because batch 14's open entries had no other home and batch 15's list was new.
- The worker reported every status it had judged without a source, and every pointer outside its files that was now out of date.

**The coordinator's check** (00:47, about a minute). It matched the map's open lines against the new PLAN by item number, row or words. Eight did not match. It looked up their rows: some were fixed in the ledger, the others stood in PLAN or the queue after all. It then repaired pointers in FACTS, HELD and INDEX (`e2906af776`). It told him that no open item was lost (`f82b3268`); the basis is this heuristic match, not a reading.

**What was to keep it small.** The manual's routing step now moves closed items out at each landing (in `ad56edb62f`), and the coordinator skill's landing step 5 says the same (`401d81de15`). A cold read made that step say who makes the moves, what "stale" means, and that citations are repointed (`11fb10c643`). It was followed: item 55 moved out when he answered it (`6b1e1b1b2e`), and batch 16's routing moved its closed items out (`6df3e18920`).

**The last word.** On 16 October he asked whether the plan had been cleaned up or he had forgotten (`d8df11a0`). The answer: yes, on the 15th; now 117K, about half of it lists waiting for his review (`ed32d19b`). By that evening it was 125K.

**Afterwards, outside these days.** It grew back. It was 293K on 7 December, after another consolidation on 3 November, and he was angry that landings did not move finished lines out as a matter of course (`2ca59526`, `a83d47e3`). By then a landing workflow did this work; it only listed stale lines and moved none. The December repair made its check fail if a finished line stays behind (`4dd9cdfa`).

**For a colleague.** Map first with a cheap worker, and measure where the growth comes from. Move by script, and check that no line is lost. Keep the numbers and headings that others cite. Put the removal into the step that adds, with a check that fails, since a sentence alone did not survive the next change of the landing process.

---

# The account held against the days

Read after the page above was saved: `episodes/10-14-plan-consolidation.yaml`.

**Two corrections to my own page.** The consolidation worker wrote 0.98M tokens by the count of `workbench.py --workers`, so the account's "about 1M" is right, and the 0.72M that I took from the boot note is too low. Of the eight open lines that did not match, the coordinator looked up six rows and one wording; it did not look up rows 686 and 688 in that call.

**What the account lacks or has wrong, the weightiest first.**

1. **It presents the remedy as if it had held.** Its first field ends: "since then each landing moves closed items to PLAN-history". Landings did move items, as the commits on `PLAN-history.md` show. But PLAN still grew: about 150K on 20 October, 248K on 2 November, 293K on 7 December. It was consolidated again on 30 October (`19cc0223f9`), on 3 November (`40826f3553`) and on 7 December (`394fac7795`, "PLAN's fourth consolidation"). On 7 December the coordinator found that the landing workflow of that time only listed stale lines and moved none (`2ca59526`, `08fd9238`), and that its brief had kept every landed batch's line because another script read them there. The repair made the landing's check fail when a finished line stays behind (`4dd9cdfa`). This lies outside the episode's days, but the account itself speaks of the time since. A reader with the same work would copy step 4, a sentence in the rules, and believe that it is enough. This is the one place where the account could lead somebody wrong.

2. **The curator's part ends after his first question.** Three of his turns are missing:
   - He corrected the blame. The coordinator named its skill and the manual as the cause. He answered that the skill was written only the day before, and that the cause lies in its predecessors and a process that grew (`ef81b7c2`). The account's `why` gives the lines of the skill and the manual as the cause, without this.
   - He put the work off to Friday, and it ran on Wednesday night all the same. The reason was that the rest of the weekly limit would expire, and that the next planner would read a clean PLAN (`1af5260f`, `24ade711`). The account says only "in the night after".
   - He set the held fix before it, and the worker was stopped after writing 275K, before any edit, and resumed five hours later with a message on what had changed (`5108864c-f0d4.3`, `c1ba142f`, `f381b05f`). The coordinator had begun the consolidation although his message "Held fix first" had been sent at the boot.
   Somebody who was there remembers these turns. Somebody who was not loses a useful practice: stop such a worker before it edits, and resume it with the list of changes.

3. **"The check found no open item lost" says more than the check did.** The coordinator matched the map's open lines against the new PLAN by item number, row number or a few words, in about a minute. That is a good quick check, but not a reading. The account should say how it was done, since the next person will want to repeat it and to know its limit.

4. **It leaves out the repairs after the consolidation.** The worker listed the pointers outside its files that were now wrong, and the coordinator repaired FACTS, HELD and INDEX (`e2906af776`). The cold read of the skill's new step then made it say who makes the moves, what "stale" means and that citations are repointed (`11fb10c643`). Both are part of the method, and a reader who follows the five steps would miss them.

5. **The end is thin.** He asked on 16 October whether the plan had been cleaned up or he had forgotten (`d8df11a0`). The account gives only the size of that day. This matters little for the work, but it is how the topic closed.

**What is not of these days' matter.** Nothing of weight.

**What it has better than my page.** The method is clearer and can be followed step by step. It explains the gather, the boot and the skill writer in passing, so that a stranger can read it. It names the contrast with FACTS and POSITIONS, which had a history file and a regular pass. It says that the review queue had been filled four days before without the lists leaving PLAN, which is the best single example of the fault. It gives the cost of the map (0.45M), the growth of the review queue, and the reasons why PLAN stayed above the estimate. The figures that I checked are right.

**Would somebody who was there find the days again?** In part. They would know the matter, the figures and the worker's rules at once. They would not find the talk: the correction of the blame, the move from Friday to the night, and the stop and resumption of the worker.

**What would somebody with the like work do differently because of it?** They would map first with a cheap model, move text by script, keep the numbers and headings that others cite, put a pointer in place of a duplicate, and add a step that removes. That is most of what the episode has to teach. They would also trust a written step to keep the file small, and the later weeks show that it did not.

**Grade: 3.** The method is good and sound, but the lasting lesson is stated wrongly and the course of the days is missing.

**What in the way it is built brought this about.** The fields (`wrong`, `why`, `method`, `worked`, `open`) describe a fault and its repair. They have no place for the order of events or for what the curator said in between, so his turns fell out. The `worked` field invites a result at the moment of landing. Nobody had to ask whether it still held later, yet the headline speaks of "since then". The `from` list shows the same: after the curator's message of 12:46 it cites only the coordinator's own reports, and not his messages of 12:53, 17:02, 18:39 and 18:45.
