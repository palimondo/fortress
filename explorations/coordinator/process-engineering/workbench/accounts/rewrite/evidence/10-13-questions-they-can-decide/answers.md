<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 10-13-questions-they-can-decide

## 10-13-asks-without-a-choice

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/10-13-asks-without-a-choice.yaml`. `episode.py` calls it sound, apart from its question about the length. It runs to some 1,300 words of text and is not cut yet. Nothing is committed.

**What changed against the old account**
- It tells the evening in the order of time, from the curator's offer to unlock the batch to the change of the skill.
- **First ask:** the weighing of the options and the curator's earlier decisions had been on file since 9 October, in Fable's judgement. The ask took over only the options from that judgement's short summary. I saw this by comparing the two texts; nobody in the talk says it.
- **The first choice:** the curator was still unclear on the consequences when they chose. The old account reads as if the comparison had solved the problem.
- **`body(i)`:** this question, which an earlier decision had already answered, now stands as a failure in the first use of the new rule. Before, it stood under "worked".
- **Names:** P-146, P-147, P-48, item 51, `comprises`, `Containment` and `Pairs` are named. So are the two points that the skill kept beside the agreed three.

**What I left out that somebody may still look for**
- The counts of the cold read: 31 remarks, 29 followed.
- The wording of the two old lines in the skill's list, "answers a cross-area question" and "chooses among ways that the record does not settle".
- The full wording of the line that was put into the skill and taken out again.
- The six tests that a fix for `body(i)` had to keep passing.

**For `later.yaml`**
- **2026-10-16:** asks on `where` clauses were put in the new form, with a primer and a part on how the options weigh (`bce59b60-cb49`). The episode map says that asks 1 and 2 were later withdrawn (`fa00097a-f265.14`); I did not read that talk.
- **2026-10-23:** a Fable judgement on all the type decisions found that P-146 bends the designers' intent in one place. It uses the self type only in method bodies and not in the overload check, and both recorded reasons for that limit fell (`7b86ae9c-94d8`; also `70a92b85-bc0e`). P-157 followed from it.
- **2026-10-29:** the reason given in P-146, the comparison with P-44, was replaced in a rewrite, since it had been the coordinator's reason and not the curator's (`d5ea4696-0d97`).
- **2026-12-31:** the skill now counts as consequential what adds to the language or bends what the team specified (`96a5cd7be2`). That answers the account's open point on changes against the specification.

The cut: fits

**cut.** The account now has 1,109 words in its fields of text, down from 1,570, and `episode.py` calls it sound; nothing is committed.
I mended what the reader found: the false statement before the "1", the second of the two items, where the "worded" rule came from, and a title that fits all three asks.
I would have liked to keep why the first ask was not quite empty (it bent a reading on record), and the fall of the errors from 85 to 54.
I also gave up the 2012 sources for item 51, what Fable's review of the widened rule found, and that this rule still waited on the review list.
I left out the reader's point on specification readings that the curator had not seen, since I did not check it and the reader weighed it least.

## 10-14-old-skill-copy

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/10-14-old-skill-copy.yaml`. `episode.py` calls it sound, and nothing is committed. Its text fields hold about 650 words.

**What changed against the old account**
- It is now told as a course of events. It starts on 13 October, when the skill was written anew and the first boot failed.
- New is the role of the hook's own wording. The old copy was already in the context at the compaction of 13 October, 19:47. It did no harm there, because the hook still named a file to read. The boots failed only after the hook said "load the coordinator skill".
- New is why the trial boot of 13 October missed the fault: it ran in an empty context and loaded the skill with the Skill tool.
- New is that the coordinator went round the error at each boot and did not report it.
- "The third boot since the rewriting, and all three had begun in this way" was not quite right. The boot of 13 October, 19:48, came before those three and went well.
- `open` now gives the hint that these days hold: the new file was read from disk in two boots, and the copy that came back was still the old one.

**What I left out**
- The search command that the old account quotes, `workbench.py --calls 'Read(*boot.md*)'`. Without a span it did not end within 90 seconds. With a span of one day it takes about six seconds.
- The curator's order of the same minutes, that the held fix goes before PLAN's consolidation. It belongs to phase 49.

**For `later.yaml`**
- **2026-10-16:** the boot at 19:27 tried to read `references/boot.md` again, in the same step as the new `SKILL.md` (ab170142-12da, b6a92525-2bbd).
- **2026-10-19:** the same happened at 16:44 (4936976e-83e5) and at 21:15 (9248fb6c-1638, 2bd046e7-7cfa).
- **2026-10-22:** the curator asked for the root cause (1915a740-1e1c), and the coordinator found it (fdcde563-76a8). Claude Code puts back the text that the Skill tool last loaded, and a read with the Read tool does not renew it. The hook now has both project skills loaded with the Skill tool (commit `4f22574857`), which was tried in a headless boot first.
- **2026-10-23:** a scout's report on how the copies come back is in `coordinator/process-engineering/skill-reattach-archaeology.md` (commit `3a7adac8f2`).
- **2026-12-31:** the coordinator reported that 39 of the 56 copies put back since 14 December were older than their file (82d17be7-123b).

The cut: fits

**cut.** The account now has 718 words, up from 691, and `episode.py` calls it sound.
I corrected the reason for the hook's change: the boot now had its home in the new skill, and the README's boot order was not being retired. `open` now says outright that reading the file had not renewed the old copy, and that loading the skill again with the Skill tool was not tried.
I would have liked to keep what became of the repair: three more failed boots up to 19 October, and the real cause found on 22 October. The brief ends the account with its days, so this is only in my notes for `later.yaml`, and without it a reader could still take the warning in the hook for the cure.
I also left out that the curator's messages waited until 18:46 while work they had put second went on, since that belongs to phase 49.

## 10-14-plan-consolidation

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-14-plan-consolidation.yaml`, and `episode.py` finds it sound. It runs to some 1,300 words, so the later cut still has work to do. I committed nothing.

**What changed against the old account**
- It now tells the days in order:
  - the curator corrected the coordinator on why PLAN had grown;
  - the consolidation moved from Friday to the night because unused tokens would have been lost;
  - the worker was stopped for the held repair and later resumed with a list of what had changed.
- The check has its own field, which says how it was done and that it was a match by number or words, not a reading.
- It adds the pointer repairs afterwards and what a fresh reader found missing in the skill's new step.
- The claim "since then each landing moves closed items" is gone. In its place stands the one landing inside these days: batch 16 added 12K to PLAN, and the step took 4K out.
- My page was wrong on one point. The coordinator did not start the consolidation against the curator's word: "Held fix first" was typed at 18:39 UTC but only read at 18:46.

**What I left out that somebody may still look for**
- The review queue grew from 99K to 125K characters.
- The lists of ten batches took 197K of the old PLAN.
- FACTS and POSITIONS had a regular pass and PLAN had none.

**Later days, for `later.yaml`**
- **2026-10-30:** PLAN was consolidated a second time, after phase 3 closed (`19cc0223f9`).
- **2026-11-02 to 2026-11-03:** The curator asked why PLAN's consolidation, on the held list, was missing from the next moves (`b7832878-216f.1,2`). The third consolidation took PLAN from 251K to 186K (`76c2b140-1973.1,2`, `156ef75b5e`, `40826f3553`).
- **2026-12-07:** PLAN was back at 293K.
  - The landing workflow only listed stale lines and moved none (`2ca59526-1bab.1,2`, `08fd9238-276c.2`).
  - The curator asked that every landing consolidate PLAN (`a83d47e3-b85e.1,5`).
  - The fourth consolidation brought it to 151K, and a landing's check now fails if a finished line stays behind (`4dd9cdfa-13c6.1,3`, `394fac7795`).

The cut: fits

**cut.** The account now has 1,088 words, down from 1,400, and `episode.py` finds it sound.
Mended from the report: the 24K that batch 16's landing moved out while PLAN still grew, the measurement of 10 October that nothing followed, batch 15's entries held back on purpose, and the false claim that its items stood nowhere else.
Given up, though I'd have liked to keep them: the shrinkage by section (the current phase from 92K to 10K), both token costs (the two counts for the consolidation disagree), and the curator's question on 16 October whether PLAN had ever been cleaned up.
That PLAN grew back in later weeks is not in the account, since it ends with its days; it is in my last message, for `later.yaml`.

## 10-14-second-plan-review

**anew.** The new account is written and `episode.py` calls it sound: `/home/user/fortress/tmp/rewrite/episodes/10-14-second-plan-review.yaml`. It has some 1,450 words, since length was to wait. Nothing is committed.

**What changed against the old account**
- It tells how the curator's remark became a rule. The held note lost "tonight", the skill writer made a general line of it, and the coordinator closed the note unchecked and then acted on the line. The line directly above it in the skill still gave the plan reviews to Fable.
- The costs are corrected. 306K of batch 15's 722K and 256K of batch 16's 676K were context written a second time after the cache ran out. Without such steps, Fable alone has a median of about 440K, and after Opus it wrote 385K and 416K. The old conclusion stands, but 722K is no longer "far above".
- It says that neither change of the practice was announced to the curator as a change.
- It adds what each review found, and a false statement in batch 16's Fable review that a probe caught on 15 October.
- `when` now begins on 13 October, because the remark and batch 14's Opus review fall on that day. The file name still says 10-14.

**What I left out that somebody may look for**
- Batch 14's total of about 9M tokens: run 4.8M, plan with its reviews 2.7M, landing 1.45M. It answers another question of the curator's (`6f4f21e8-8f34`, `b80883e7-df6b.7,8`). I did not find it in the files of these days that I read, but I did not search them all.

**About later days, for `later.yaml`**
- 2026-10-16: the probe's three corrections went into batch 16's plan before its start (`2e70473ca0`, `1c86df66-5e4f.2`). The curator asked again whether the Fable review was done (`b9d8690d-65cd.3`, answered in `a6f1f2d3-5b38.2`).
- 2026-10-18: the curator gave the go for batch 18 on condition of a Fable review. There was none yet, and it was run before the launch (`1fbdf9c2-f462`, `d4cab983-e2ef`, `33325103-782b`).
- 2026-10-19: the costs of batches 14 to 18 were tallied. The Fable reviews of batches 16 to 18 are given there as 0.42M, 0.37M and 0.31M (`5bef46d644`). The 0.42M leaves out the rewritten context.
- 2026-11-16: the line with the review costs left the held list (`1732c36710`). I found no answer to whether Opus could do the review alone.
- 2026-12-24: the curator made a Fable review a standing order for large, expensive runs (`125b7eef-5e28`).

The cut: fits. The origin of the line on Opus also stands in `10-12-coordinator-skill-written`, under `outcome` and `open`, as the end of that story, and is needed in both.

**cut.** The account now has 1,096 words in its fields of text, down from 1,463, and `episode.py` calls it sound; nothing is committed.
I mended the title, batch 16's corrected cost (421K), the cached reads behind "a third of the cost", and the question to the curator whose deciding fact was missing. On that last point the reader is not quite right: the review did note that the fact was unknown, and left it to a later run.
I would have liked to keep three things: the coordinator's own account of the two oversteps, the 608K of the Opus worker's second look, and the raw 722K and 676K.
I also gave up two findings: the typed parameter that the interpreter refuses in list comprehensions, and the batch 16 test that went against two of the team's tests.

## 10-15-ask-before-the-deciding-fact

**anew.** That was the slow lookup of message points for 16 October, now finished. I had already taken those points from the stored files directly, so the account doesn't depend on it and nothing changes: the file is written, and `episode.py` calls it sound.

**cut.** The account is cut from 1,627 to 1,142 words and `episode.py` calls it sound; it stays a little over 1,000 because I added the reader's missing points.
Added or corrected: the `where` label behind the failed ask, that this ask was not idle, the ask that went well, and the curator's objection to the coordinator changing its own rules.
Given up, though I'd have liked to keep them: where the pull toward Scala's way came from (the two paths disagreed, and one of the team's own checks accepts the pattern), how the 1.7M tokens were spent, the nine steps, and that two of the evening's four reports came after the rules were in the main file.

## 10-16-checker-timing

**anew.** The slow background lookup of message points has finished. I had already got the same points from a faster search, so the account stays as it is: sound, in `/home/user/fortress/tmp/rewrite/episodes/10-16-checker-timing.yaml`, and ready for the fresh reader.

**cut.** The account now has 1,039 words with its first line, or 998 without it, and `episode.py` calls it sound.
From the reader: `nice -n 19` is now only what the coordinator expected and nobody measured, the lesson on effect size closes the course, and a clause points to the talk on skill changes.
Left out as later than these days: P-206 (20 December), the `nice` measurement (23 December) and the reviewer's single look (31 December). `later.yaml` should have the last two if it lacks them; I did not check.
Given up, though I would have kept them: that the refused rule stood in the skill three minutes after it was called a proposal, and that the allowance for reordered lines was dropped the same evening.
Also given up: the fourth probe, and the coordinator still writing of "a few" runs after the curator's explanation.

## 10-16-curator-profile

**anew.** That was a leftover lookup of message points. I had already got the same points a faster way, so the account doesn't change. It is finished at `/home/user/fortress/tmp/rewrite/episodes/10-16-curator-profile.yaml`, and my last message with the changes and `The cut: fits` still holds.

**cut.** 1,069 words now, and `episode.py` calls the file sound.
From the reader's report, the title no longer claims that the graded list is proven. The evening's case is now told as showing nothing either way, and the curator's objection to the skill edit and the unchecked levels are in.
I would have liked to keep the example of a gap that closed (bytecode in August, the JIT in September), which topics stand at which level, and that page comments are why the worker found no order for the profile. That last point is now only implied.
The cut: fits. The objection to the skill edit has one sentence here, since `10-16-own-skill-changes` tells it in full.

## 10-16-own-skill-changes

**anew.** That background lookup was the slow version of a search I had already redone another way, so nothing changes. The account at `/home/user/fortress/tmp/rewrite/episodes/10-16-own-skill-changes.yaml` stands as I reported it.

**cut.** The account now has 1,122 words (it had 1,411) and is sound by `episode.py`. I stopped there because further cuts would have taken steps out of the course.
Mended from the reader's report: the skill itself ordered the curator's own rules to go in, the yes covered an earlier version of the text, and the changed principles stood in the diff that the curator read.
Not taken over: more of the curator's words, and where the rule stands today, since `write.md` rules out both.
Given up, though I would have liked to keep them: what the new rules on questions say, and that the change to the principles was presented as only making sentences agree.
Also given up: that the coordinator answered only on two of the places that the curator had named for the new rule.

## 10-16-resident-compiler

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-16-resident-compiler.yaml`, and `episode.py` calls it sound. It has about 1,300 words, so the cut still has some 300 to take out.

**What changed against the old account**
- **Scope of the study:** the old account said that only a faster checker helps in suites, builds and long runs. The coordinator said that only of the count run and the distance run. `open` now says that the inside of suites and builds was not examined, that the report left this to the curator, and that the coordinator did not pass it on.
- **JVM starts:** the run step of a compiled test also starts a JVM of its own, which the old account denied. It is there now, with the two dead ends for sharing one JVM.
- **The curator's second question:** whether the checker's memos should be kept on disk, and why the coordinator saw no gain in it.
- **Whose words:** the condition in P-150 is marked as the coordinator's, apart from the curator's "unless something significant changes".
- **Method:** it is now in steps. It adds the waits that could be tied to no run, and why the 1.8 percent is a high estimate.

**What I left out**
- The old account left out nothing else that somebody may look for. From the report I left out the shares by role of worker and the tables by kind of command.
- Rung H, the stable hashes, came up in the same answer on memos, but it belongs to the checker's speed.

**For `later.yaml`**
- **2026-10-21:** P-150's 1.8 percent was found to cover the start alone, while the cap for a warm process is 6.4 percent. The numbers left the entry, and its condition became the curator's own words. `2d57393b-eaf6.3 d9817389-b01c.2,3,8 00fc395b-1c03.1 5010d815-519f.2`
- **2026-10-22:** a new sentence in P-150, that the inside of suites and builds was never measured, was dropped again. The reason given was that the curator had never been told it and that it could invite a new measurement. `1f5a781a-7dc0.2`
- **2026-12-23:** the gate's last step, in place since 24 November, compiled about 500 programs, each in a fresh Java, which took 39 minutes.
  - The curator recognised the resident compiler in the cure, and the coordinator said what the October count had left out. `cd193339-5e07.1 f5a746f8-a822.1,2,3,4,5`
  - The curator agreed to one Java for all compiles of that step. `05432759-284c.3,5,7 fbee70bd-2f80.1`
  - Two faults in what the compiler remembers between programs were to be repaired, not worked around. `a07ed4a6-bab7.3,4,5,7,8`
- **2026-12-24:** P-150 got its exception for that step, in commit `04d3f8648b`.

The cut: fits

**cut.** The account now has 1,073 words, down from 1,312, and `episode.py` calls it sound.
From the reader's report I added why the changing hash numbers also stood against memos on disk, put the decision in the past tense, and said at the start of `open` that only typed commands were counted.
I did not add what became of P-150 in October and December, since nothing may look beyond the days; that stands in my last answer for `later.yaml`.
I would have liked to keep that "only a faster checker helps" was said of the count and distance runs alone, 9 h 40 min of 21 h 32 min, and that the measurement ran early because Sonnet still had budget before the weekly reset.

## 10-16-where-clauses-label

**anew.** The last leftover background lookup has finished. I had already got the same points another way, so nothing changes: the account at `/home/user/fortress/tmp/rewrite/episodes/10-16-where-clauses-label.yaml` stands as reported, sound and uncommitted.

**cut.** The account is cut from 1,894 to 1,131 words and sound by `episode.py`; nothing is committed.
Mended from the reader: the 36 errors that remain with conditional extension, that the chosen mixture was never counted as a whole, and that only two of the skill's rules come from this day. P-151's missing second ground now stands as how the entry was first written. What later batches built stays out, by `write.md`.
I would have liked to keep the matrices talk, the vectors example, how the `NatParam` clause works, the coordinator's rule for single cases, why two of the fusion's errors need more than a condition, and the code generator's failure past its guard.

## 10-20-landing-around-a-held-push

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/10-20-landing-around-a-held-push.yaml`. `episode.py` calls it sound, and nothing is committed. It is long, as the brief allows this time.

**What changed against the old account**
- **The demo question is told:** a third demo was rewritten as a default against the curator's word, and the curator was asked only 16 minutes after the launch.
- **The cause goes deeper:**
  - Each check-in armed the next and wrote its ID into the tracked boot note, so every look at the run ended in a commit and a push.
  - The rules against the slip already stood: the boot note, the commit command in `fortress-repo`, and two skills on check-ins.
  - The gather also broke the commit rule.
- **Corrected:**
  - The gather noticed the slip, not the batch script.
  - Both rungs went out before the gate, not one.
  - It is known only that the curator saw no notification.
- **The delay:** it now says that the curator's questions brought it to light.
- **`open`:** it now names the gather's staging and committing in two commands. The lost check-in IDs moved to `outcome`, since a remedy was written the same day.

**Left out that somebody may look for**
- That the forced push would also have rewritten the two branches kept equal to `main`.
- That the curator took `-a` for the fault. Only the coordinator's correction remains.
- The symbolic operators (P-155), answered in the same message.

**Later days, for `later.yaml`**
- **2026-11-07, main checkout:** the ban for the whole run was narrowed. Commits go on as usual until the gather starts, and nothing changes there from then until the push. IDs `7cf1b19c-ee45`, `bf983fad-814a`, `0b9c5fee-c80b`; commit `bd7efb95b0`.
- **2026-11-07, held push:** after batch 27 (`d5bd2251-3591`), a held push goes out without a new go if the review finds nothing against it. Steps that cannot be undone and changes against the curator's word still wait. IDs `8405e135-8831`, `51bb6d2f-51be`; commit `c612214922`.
- **Still so on 2027-01-01:** `batch-roles/gather.md` applies each rung with `git apply --3way --index`. I did not look for a decision on the review's proposal.

The cut: fits, but one neighbour seems to be missing: the curator's question about `immutableArray` of rank 2 and 3 and the probe that followed (from `27394624-19e6` on, 20 October, 13:05). A word search found no account of it from these days, and here it has only a few sentences.

**cut.** 1,052 words in the fields of text, down from 1,275; `episode.py` calls the file sound, and nothing is committed.
Mended from the reader's report: the push is now told as a fault of its own, P-153 and P-79 are named, and the `immutableArray` paragraph is out. The later narrowing of the rules stays out, since the account ends with its day, and belongs in `later.yaml`: besides 7 November, the reader names 28 December, when holding a push was dropped (`sources.md`), which I have not checked.
Given up, though I would have liked to keep it: the full commit command from the workers' skill, the path of the check-in file, and how the third demo's conflict came to light.
The cut: fits, but `immutableArray` of rank 2 and 3 (from `27394624-19e6` on) is a talk of its own, and I found no account of it from these days.

## 10-20-review-queue

**anew.** That was the slow message-ID lookup I had already replaced with a faster one, so its result changes nothing. The account at `/home/user/fortress/tmp/rewrite/episodes/10-20-review-queue.yaml` stands as I reported it: `episode.py` calls it sound, and nothing is committed.

**cut.** The account now has 1,099 words, down from 1,430, and `episode.py` calls it sound.
From the reader's report I added the changed question on the array errors, the answer on operators such as `+`, the numbers P-40, P-153, P-154, P-155 and P-86, and a link to `item31-drafts.md`. I also corrected the sentence on the demo programs.
I would have liked to keep the curator's wish for no list that nobody looks at, the proposal of a page per phase for the "never" items, and the new point of each of the seven items.
I left out the reader's sentence on the queue's later growth, since it lies after the day; it belongs in `later.yaml`.

## 10-20-unclear-ask-three-writers

**anew.** That was a leftover lookup of the message points. I had already read them directly from the stored files, so its result changes nothing. The account in `/home/user/fortress/tmp/rewrite/episodes/10-20-unclear-ask-three-writers.yaml` stands as reported.

**cut.** The account now has 1,099 words, down from 1,629, and `episode.py` calls it sound.
Mended from the reader's report: what the blind test showed, what the curator did and did not refuse, their question of 16 October, their taking unclear texts on trust, and the date of 30 September.
Not taken: the settling of item 31 on 8 December, which lies after these days. It is in my last message for `later.yaml`.
Given up, though I would have liked to keep them: the error counts on which the drafts differed (15, 23 and 25), the exception that belonged in the boot note and not in the skill, and the method's own `where` clause as the second way.
Also gone: that the informed Opus had read the whole review and still did not name the copying functions.

## 10-20-what-fills-the-context

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/10-20-what-fills-the-context.yaml`. `episode.py` calls it sound. Its text fields come to about 1,560 words, left for the cut, and nothing is committed.

**What changed against the old accounts**
- One account now starts from the question both old ones came from: why the coordinator's context fills so quickly. It gives all three parts of the answer; the coordinator's own work, about 100K tokens, stood in neither.
- The curator's demand for a remedy at the root is in. It is what led to the finding that the list had been emptied once before.
- The size of the reminders is corrected. The old text could be read as a ninth of the context. The new one gives the study's 5.5K to 7.5K tokens a copy.
- "Not used once", of the INDEX search, now says what the study counted: none of 31 calls of the record tool searched INDEX.
- New are how the INDEX result was to be read, agreed before the count, that singly launched workers have no such list, and the one light boot of that evening.

**What I left out that somebody may look for**
- INDEX as 13.5 percent of all that the coordinator's calls read in 13 days.
- The split of the 587 pairs of boot and note.
- The coordinator's idea of an archive file for the lines of superseded notes.

All three are in the two study reports or the talk (`a915ef3c-73d5.14`).

**For `later.yaml`**
- 2026-10-22 and 10-23: the coordinator named the INDEX question as still open (`8b1203e0-c714.3`, `883c1fc6-aba2.5,6`). On the 22nd it misquoted the count, saying that nearly all the used notes stood in the last 60 lines, where it was about half.
- 2026-11-02: it proposed to take INDEX out of the boot altogether and only search it (`9f0266fe-5438.6`).
- 2026-11-16: the curator ordered a boot with POSITIONS only, with FACTS and INDEX searched (`4398634f-0793.2,3`). "option 1." (`e94cf1b6-3b62`) made it the default (`8b16560989`).
- 2026-11-30: `sweep-tasks.py` now reads the conversation's ID from the environment, since a `/clear` changes it (`270b4c5439`).
- `later.yaml` already has entries for 10-23 and 11-16 under `10-20-index-read-whole`, which need the new name. The 10-23 entry cites `8b16560989`, a commit of 16 November.

The cut: fits

**cut.** The account is cut and sound by `episode.py`; nothing is committed. It now has 1,107 words, down from 1,564.
I mended what the reader found: the search alone against the 60 lines (24 against 25 of 31 cases), the search words chosen afterwards by the worker, the misleading size of the reminders (removed), and the curator's reason for the light boot.
I left the later settlement on INDEX out, since nothing may look beyond the days.
I would have liked to keep the restart, where new agents ticked off old items and redid the steps anyway, and the curator's question about retiring old notes with its answer.
Also given up: the warning that the long lists were those of the later batches (now only "it seems"), and the wording "Sure. Go ahead.".
