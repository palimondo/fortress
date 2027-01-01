<!-- Orders and rules when their texts are written anew: what the arc (`first/arc.yaml`, its part `known`) says we know, claim by claim, with what each stands on, what is in force today, and where two points pull apart. No control sample was named. Checked on 1 January 2027 at commit 640c96e8de; the talk was searched up to 2026-12-31T16:00 UTC. -->

# Rewritten texts: what the arc says we know, and what it stands on

The name in code style is the point in the arc. Times are UTC. K is a thousand characters. These short names stand for paths:

- `PE/` is `explorations/coordinator/process-engineering/`.
- `LADDER/` is `explorations/compile-ladder/`.
- `roles/` is `explorations/coordinator/batch-roles/`.
- `skill-rewrite.md` is `.claude/skills/coordinator/references/skill-rewrite.md`.
- "Episode" and a name is a file of `PE/workbench/accounts/episodes/`.

**What I counted or looked up myself:**
- the comparisons at the landings of the batches;
- where each of the eight lost rules stood in the old text;
- the sizes of both skills;
- the order of the commits on whole suites;
- each quotation in the fields `today` that is in quotation marks. All nine stand where the arc says.

The rest I read in the report, the commit or the message that is named. I did not recount it.

## In short

- **The best remedy is better shown than the arc says.** A comparison with the old text has run at 29 landings of batches, and not only twice. It found something at 25 of them (claim 1).
- **Today's instruction no longer asks for that comparison in most cases.** Since 31 December it asks for another question in its place. The arc names the sentence and does not say that it pulls against its own first point (claims 1 and 3).
- **Three points would mislead somebody as they stand:**
  - `listed-losses-brought-back` is wrong. It has been done three times (claim 9).
  - `lost-rule-back-as-a-clause` is too wide. Lost conditions of a fact have to come back word for word (claim 4).
  - `list-as-the-check` is too hard on lists. On 31 December a list brought three cuts back (claim 2).
- **Two points marked "works" rest on very little:** `one-home-and-the-skill-first` on six agents (claim 5), and `exact-words-with-their-occasion` on two sentences (claim 7).
- **The method of 31 December is untried as a whole,** as the arc says. I found no batch after climb batch 46, in the tree or in the log of any branch.

## The claims, those first on which most would be built

### 1. Somebody else holds the draft against the full old text, and asks for lost conditions

**The point:** `another-reader-with-the-full-old-text`, "works".

**Shown, and for more than it says.** Four cases are the arc's:

| When | Text | Passed before | Found by the comparison | Stands on |
|---|---|---|---|---|
| 13 October | coordinator's skill | the list of 40 rules, all there | 7 losses, 10 changes of meaning, 8 small ones | report of `a3b680abef7bedc00`; mended in `f6bc1aa753` |
| 21 October | orientation (`revival-changes.md`) | 20 questions, all answered right | 22 faults | episode `10-21-revival-part-rebuilt`; `explorations/coordinator/consolidation-2026-10-22/evidence/orientation/preserve.md` |
| 6 December | orientation | its table of places | 18 faults in 37 rows | `explorations/coordinator/orientation-2026-12-06/evidence/preserve.md` |
| 23 December | role files | a list of 790 sentences | 6 conditions, then some twenty | `b9a9881afb` |

**What the arc lacks:** the same check is a stage of the orientation's update after each landing (`explorations/coordinator/tools/orientation/orientation.js`, mode `update`). There are 29 reports of it, from climb batch 24 to 44b (`LADDER/climb-batch-*/orientation/preserve.md`). Four found nothing: 35b, 39b, 41 and 42c. The other 25 list more than 75 faults together. Many are lost conditions, and many others are sentences that say more than their source. These are small changes of one part. So the step "twice" in `one-part-with-the-comparison-built-in` is wrong.

**Shown for less in two ways:**
- **It does not find everything.** On 25 December checkers held both skills against the old texts, and eight rules still got lost. Two of these eight lay in files that had been compared: the leftover that is the curator's to decide, and the order to open `records.md`. The checkers' brief told them that "a case that a principle covers is not lost" (`PE/skill-principles/rewrite-workflow.js`, the function `check`). Whether that sentence let the two through, nobody has looked.
- **It finds only what the old text still had.** The arc says this.

**A number to correct:** the arc says that five of the eight came from the trial part, `delegating.md`. I find six there in the text of `8ba00e9c91`: lines 32, 77, 79, 83, 102 and 140. The number five is from the episode. The conclusion gets stronger: where nobody compared, most was lost.

**Today:**
- For the orientation it is a step of a workflow, and in force.
- For every other text it is a sentence, and narrowed to one case: "If he had approved the old part, a Fable reader sets the two side by side." It has a go in advance (`.claude/skills/coordinator/references/delegating.md:62`).
- The sentence "a worker checks the draft against it", the list, stood in the text of `91fccf8516` and went out with `4652d9800e` on 31 December.

**Passed over:** yes. On 8 October three of sixteen files were compared. On 25 December `delegating.md` was not. On 31 December the words that were mended after the readers had no second reader (report of `abfd7681d6b247855`).

**What the curator said last:** on 27 September they refused the clause, as a "specific instance" (`6f04d211-13e1`). On 29 December they ordered the thing itself: "check which processual parts were dropped during the principled rewrite. And restore them" (`2c9c421a-c3f5`). On 25 December they allowed Fable's judgement for it, "if its words aren't applied verbatim" (`d26918b6-5100`). So the practice is wanted. The arc has only the refusal of September.

### 2. A list of what must survive does not work as the check

**The point:** `list-as-the-check`, "does not work".

**Shown for three rewritings, and not for four.** On 13 October, 23 December and 25 December losses came through although a list had been used. On 27 September nobody had checked the list: the coordinator looked only whether five moved sentences had landed (`3051cf56-2d6c`). The arc's own step says so.

**Too wide.** Two cases speak for a list:
- On 31 December the writer listed each struck sentence with what covers it now. By that list three cuts came back (`2db9fdf896`; episode `12-29-skills-and-the-curators-words`).
- The comparison of the orientation goes row by row through a table of the old entries, and asks of each row whether every condition is kept (`explorations/coordinator/tools/orientation/preserve.md`).

So what fails is a list of short names or of sentences that is ticked off. A list that sends the reader to both full texts works. It is the same remedy as in claim 1.

**Today: the field is wrong.** It says "nowhere". Two lists are in force: the table of the orientation, which the arc itself names under claim 1, and the list of what must survive as the writer's task (`skill-rewrite.md`, "Writing a part or a skill anew").

### 3. The orders are gathered first, and the draft is asked what its reader would do

**The points:** `check-against-the-orders`, "works", and `rewriting-from-the-orders`, "nobody looked".

**The check of a standing text: shown, with limits that the arc leaves out.**
- On 25 December a clone and Fable found the same two lost orders first. The clone alone found the fault in the boot (episode `12-25-orders-lost-from-the-texts`).
- On 31 December a worker found seven departures on who decides what (`PE/next-steps-2026-12-31/evidence/who-decides-what-finds.md`).
- **"The widened ban" is not a find of this check.** Both readers missed it. The curator doubted the coordinator's account and ordered the search (episode `12-25-push-ban`). The arc's own step says that neither found it.
- **Fable passed the boot as sound,** and it was not.
- **The tool for it is weak.** Its first reader named 5 of 8 known breaks. The second reader threw out 3 of these 5. Of 26 finds in the texts of that day, 8 held (`PE/question-walkthrough-2026-12-25/evidence/22-where-his-word-gets-lost.md`, section 3). One text costs 2 to 5 dollars. The arc mentions the tool and none of these numbers.

**Writing from the orders: the state "nobody looked" is right.** What there is so far: three fresh readers acted out some eight moments each, and did nearly always what the curator had ordered. I did not find out who chose the moments.

**Today:** one sentence each in `skill-rewrite.md`, since `4652d9800e`. The tool has no moment at which it runs (`explorations/coordinator/HELD.md:123`). `explorations/coordinator/PLAN.md`, "The way to the next batch", step 2, names a proposal of 1 January 2027: a rewritten instruction is held against the marked orders before it lands. That is later than the talk that I may use, and it is a proposal.

### 4. A lost rule does not come back as a clause

**The point:** `lost-rule-back-as-a-clause`, "does not work".

**Shown that the curator refuses it:** on 25 December (`f9ab9616-7180`), on 29 December ("Write motivation and process. No, if this, then that.", `2c9c421a-c3f5`) and on 31 December (`2492abf6-17f6`). That is ground enough for a rule of conduct.

**Only said: that it does harm.** The clauses of 25 December stood for about three and a half hours, from `e3ddbf0aab` to `b4a64dc1b4`. Nobody has measured anything on them.

**Shown for less, and dangerous as it stands.** The point speaks of every lost rule. Three cases go the other way:
- **Conditions of a fact come back as they were.** The orientation's checks have put them back since October. Fable's review of the plan of 25 December asked for the same: a condition that a tool, the tree or a decision sets is a fact (`PE/skill-principles/evidence/fable-review-2.md`, point 3). Some 45 lost facts came back that night.
- **On 23 December each of some twenty conditions was weighed,** and less than half stayed as sentences (`bdae203f2c`).
- **In September the curator praised the form of the lost rules.** "They are not written in that overly specific way" and "I think that works better" (`6f04d211-13e1`).

What was refused is the chain of cases and exemptions, and not a plain sentence.

**Today:** "Meet it with a clearer purpose, or by a cut", in `skill-rewrite.md`. The sentence "Facts are another matter" stands in the same paragraph. It was passed over on 25 December, one minute after the coordinator had opened the part (`63156bf5-835f`).

### 5. One home for a rule, and the skill is corrected first

**The point:** `one-home-and-the-skill-first`, "works".

**Shown for six agents, and not for 49.**
- The count is right: none of 49 workers and skeptics of batches ran a whole suite after the correction (`PE/workbench/evidence/worker-requirements.md`, line 106). Climb batch 46 had none either (`explorations/reviews/batch-46-review.md`, section 10).
- **But the prompts had changed too.** The batch script stopped asking for suites with `0e0d126e3e`, which went in at 19:12 on 22 December, after that day's batch. Only the six skeptics that started before that had a prompt which still asked for suites and a skill which forbade them. None of the six ran one (episode `12-22-whole-suites-in-rungs`).
- So it is shown that a skill which says by name that it stands above the brief wins over the brief, in six cases. What the skill does alone for the other 43, nobody can tell.

**Shown well: a copy keeps an old rule alive, or falls out.** A new wording of one rule needed 31 edits (episode `12-18-prompts-of-the-batch-script`). The order on open gaps lived in the plans and fell out when one was trimmed. The share of gaps that nobody named went from 9 to 21 percent in the four runs of climb batch 42 to 47 percent in climb batch 43 (`f54e276b-81d9`).

**A limit that the arc leaves out:** to stand in the skill is not to be read. While the sentence "Every task needs `records.md`" stood there, 39 percent of the agents did not open that part (`PE/skill-principles/evidence/router-2026-12-28/COUNT.md`).

**Today:** in force in `.claude/skills/fortress-repo/SKILL.md:67`, since 31 December and in no batch yet. The sentence of 22 December was for suites alone. **Not carried through:** `roles/rung-new.md:6` still says "No whole suite, and not the 52 demos". `PLAN.md`, step 4, counts the 30 paragraphs that repeat the skill as work to do only if it comes out of other work.

### 6. A cold read does not guard against losses

**The point:** `cold-read-as-a-guard`, "does not work".

**Shown for a reader who has only the new text and is asked what is unclear.** In October such readers raised no loss, and the curator found a changed rule in the morning (episode `10-08-skill-rewrite`).

**Shown for less: two kinds of fresh reader did find losses.**
- After the installation of 7 December, readers took the places of workers in different areas, each with only the parts that such a worker loads. They found rules that had moved to a part which the worker never opens. The comparison with the old text had passed these (episode `11-30-orientation-outgrows-budget`).
- On 13 October a trial start by the new skill alone found four gaps (`ec40a8cc-1b03`).

**That it makes a text grow is shown:** the repairs after cold reads made a quarter of the orientation's growth (the same episode of 30 November).

**Today:** in force in its new form, `explorations/coordinator/skill-cold-read-brief.md`, since `b53df74da4`. Growth has not stopped since. The coordinator's skill had 138.9K before the rewriting, 128.0K after it, and has 144.8K now (`8ba00e9c91`, `91fccf8516`, `d431442f39`; my count, without `sources.md`, scripts and test cases). So the gain in size was gone within a week. New subjects such as the inventory are part of that, and I did not separate them.

### 7. The writer gets the curator's exact words, each with its occasion

**The point:** `exact-words-with-their-occasion`, "works".

**Shown that notes mislead:** nine of 22 drafts from notes came back, and five of the nine had missed what was meant (episode `10-30-skill-rule-drafts`). The four cases of a widened word show the same.

**Shown for less: "accepted sooner".** Of the 22 drafts from notes, 13 passed at the first reading. Of the nine that were drafted from the words, four did. The nine were the hard ones, so the numbers prove nothing in either direction. What is left are two sentences, on 8 and on 18 December. In both, a fresh worker came at the same time as the exact words. On 8 December the worker also got a praised passage as a model (episode `12-08-skill-register`). Which of these helped, nobody can tell.

**Today:** in force as a sentence in `skill-rewrite.md`, "The method", step 1. Nobody checks it. A hook guards the neighbouring place: `.claude/hooks/curator-words-reminder.sh` speaks up after a write to the held list, the boot note or POSITIONS. In its first six days it fired 116 times, and the coordinator looked 6 times (`PE/kaizen-timeline-2026-12-31/evidence/lost-orders.md`, a report that I did not recount). The arc does not name it.

### 8. Principles lead better where no rule names the moment

**The point:** `principles-for-what-nobody-foresaw`, "works".

**Shown for less than "works". I would call it a sign.** The arc states most limits itself: 57 against 51 and 52 of 64, and the gain from three moments (`PE/skill-principles/evidence/round-1.md`). Two things are missing:
- The writer's sources held what the curator had said on two of the eight moments. Without these two the lead is 4 and not 6.
- Both skill texts did worse than no skill where the right act was to stop or to send nobody.

It was tried for one part of the coordinator's skill, and never for `fortress-repo`. The review of climb batch 46 found nothing worse and nothing better. Eight test moments were kept back and never run.

**Today:** in force in `skill-rewrite.md`, "What a skill holds". The curator holds to it (`2492abf6-17f6`). On 25 December they also wrote "I believe we reached peak of how skills can steer you", and that hooks have to follow (`4c0282d9-c0be`). The arc leaves that out.

### 9. Nothing goes through a list of found losses until each is settled

**The point:** `listed-losses-brought-back`, "nobody has tried".

**Wrong as "nobody has tried".** I found three times that it was done:
- 13 October: 65 entries left their old home only after a search had found their rule in the skill, and three waited until it was added (episode `10-12-coordinator-skill-written`).
- 23 December: each of some twenty conditions was weighed, and the notes name what stays, what goes and why (`bdae203f2c`).
- 31 December: the four rules and six sentences that were still open were settled by name (`PE/next-steps-2026-12-31/skills-settled.md`).

**What is right:** it is no fixed step, and on 25 December it failed. Four rules were struck, and the curator was told only that "the rest" was (`8a0d8f99-2430`). The order on `records.md` came back on the 28th.

**Today:** there is something near it that the arc does not name. The inventory (`.claude/skills/coordinator/scripts/inventory/inventory.py`) is a hook since 26 December. At a compaction it lists what stands open in the talk and has no home. Whether it would have named the four rules, nobody has tried.

### 10. Before each batch, what its workers are told is compared with the batch before

**The point:** `compare-orders-before-a-launch`, "nobody has tried".

**Right for a launch.** It was tried afterwards on 58 past runs (`PE/prompt-layers-2026-12-30/REPORT.md`). With the known words in its filter, the short list showed all four changes. With general words it showed one. The full comparison holds all four, in some 75 sentences. So a person or a large model has to read the whole difference.

**Places searched for a later trial:** `PLAN.md`, `HELD.md`, `BOOT.md`, both skills, `explorations/coordinator/tools/`, and the log since 30 December.

**Today:** not in force. On 1 January 2027 `PLAN.md`, step 4, lists it as wanted once before the next launch. That is later than the talk that I may use.

## In force today, and not in the arc

- **What waits for the curator's yes.** `skill-rewrite.md` says that a rewriting of `SKILL.md` or of a whole part waits for it. It was passed over on 25 and on 31 December, both times with the curator's leave (`5c26b273-57d3`, `ffec0ad4-8e19`).
- **The pages of changes.** Each change of a skill goes on a page for the curator. On 31 December 333 landed changes waited there unread, and what came after 28 December was on no page (`PE/next-steps-2026-12-31/what-waits-for-his-review.md`). "If the volume of change is too large, I usually abdicate and just accept" (`ffec0ad4-8e19`). So this page does not guard against a loss. The arc's writer cut it for length, and it should come back.
- **Who made each rule.** Each skill has `references/sources.md`, with the curator's message or "the coordinator" behind each rule. The writer has to add a line for each change (`explorations/coordinator/skill-writer-brief.md`). The arc asks for "the question who made it" and does not say that it has this home.
- **`Remedy-test:` in a commit.** The line says what will show that a remedy works, and the review after a batch reads it (`.claude/skills/coordinator/references/batch.md:125`). The landing of 31 December has six (report of `abfd7681d6b247855`). No review has read those yet.
- **When a rewriting may land.** `PLAN.md:82`: a rewriting of `fortress-repo`, the role files or the batch's script waits on a branch until the record landing has ended.
- **"By the fewest words."** `explorations/coordinator/tools/record-landing/skill-task.md:15` and `:19` tell the writer to change a sentence so after each landing. On 8 December this was named as the main cause of the slipped register (episode `12-08-skill-register`). I found no reason on file for keeping it, other than that its change was to be tried first.
- **Test cases without a user.** `.claude/skills/coordinator/evals/` holds the 24 moments. No text of the skill, `PLAN.md` or `HELD.md` says when they run.

## Where two points lead to opposite acts

1. **Compare with the old text, or ask only what the reader would do?** Point 1 says the first. Today's `skill-rewrite.md` says the second, "and not whether each line is still there". **Point 1 is right that the comparison has to run.** It has found faults in 29 of 33 cases that I can name: the 29 landings and the four of the table. The other question has never been tried without it. The two do not exclude each other: the comparison finds, and the question decides what comes back. A rewriter who follows today's sentence alone repeats 25 December.
2. **A list does not work, and "a preservation check against the table" does.** The arc names the same place under both points. The second is right (claim 2).
3. **Lost conditions come back, or a lost rule comes back only as a principle.** Both are right, for different things. A condition of a fact comes back as it was. A rule of conduct comes back through its principle. The arc does not draw this line, and `skill-rewrite.md` draws it only with "Facts are another matter".
4. **The writer does not read the old text, and facts stay word for word.** For `fortress-repo` on 25 December the facts were copied, and only the rules were written anew. `skill-rewrite.md` says only that the writer does not read the old text. Whoever rewrites `fortress-repo` by that sentence alone loses facts.

## What I would hand to somebody who writes the instructions anew

1. Have somebody other than the writer hold the final form of every rewritten file against its full old text and ask for lost conditions, since this found faults in 29 of 33 cases. **Sure.**
2. Put a lost condition of a fact back as it was, and a lost rule of conduct back by sharpening the principle that should have covered it. **Sure of the curator's will; that it leads to better acts is not shown.**
3. Gather the curator's exact words on the subject before the writing, and ask of each rule who made it, since the old text cannot show what it had lost or widened. **Fairly sure; the whole method has met no batch.**
4. Keep each rule in the skill alone, strike its copies in prompts and plans, and say by name that the skill stands above the brief. **Sure that copies do harm; the rank is shown in six cases.**
5. Go through the found losses one by one and tell the curator each one that stays out, in the chat and by name, since the page of changes is not read. **Fairly sure.**
