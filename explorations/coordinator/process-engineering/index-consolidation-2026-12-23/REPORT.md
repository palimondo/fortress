<!-- Why reports came to lie scattered over INDEX.md, and what would keep them together: the coordinator caused 226 of the 242 lines of reports that only feed another report, since 16 November nearly always after it had read the rule against them: the rule stands in one part of its own skill, while a command at each start asks for a line for every note; the workers did what their briefs said. With the coordinator's faults that came back over all post-mortems, which guards held (tools and hooks did, for exactly what they name; general sentences did not), and five small changes. The report that closes the index study of 2026-12-23. -->

# Why reports lay scattered over the index, and what would keep them together

## Where it stands, 2026-12-23, evening

**All five changes of "What to change" are in place:** `check-index.sh` names scattered studies first (`d2bb4e010b`), and the four sentences stand in the skills (`coordinator`: `delegating.md`, "What a brief holds"; `batch.md`, "The go"; `record.md`, "INDEX and the gap ledger"; `fortress-repo`: `records.md`, "Writing to the record"). Whether they worked is to be seen on 30 December, by the count that this report gives.

## The answer

**How it grew.** The index began on 15 September with 46 lines. On the morning of 23 December it had 928. It grew almost in a straight line, by nine lines on a working day. In 100 days, 934 lines came in and 6 went out.

**Was there a spike?** No lasting one. What looks like one is a single study with several workers, where each worker's report got a line of its own. That has happened fifteen times since the first week, with five or more such lines each. The eight lines of this morning's workflow study are neither the first nor the most.

There is one clear change, about 26 October, and it goes down: from six lines for ten launched workers to three. Half of it comes from more work that leaves no report, such as pages and skill edits. The cause of the other half is not known.

**Who caused it.** 242 lines stood for a report that only feeds another report. I traced each one.
- 226 go back to the coordinator. 98 were its own files. For 59, its brief ordered the line. For 69, it added the line later, or sent a worker to do it.
- 12 go back to workers who added a line that nobody had asked for.
- 4 are the curator's second session or not known.

**So it was not the workers.** They did what the brief said. Where a brief asked for a line, they wrote it, 277 times in 285. Where a brief kept them away from the index, they stayed away, 170 times in 177. Where the brief left it open and their skill asked for a line, they wrote it, four times in four.

**It was the briefs, as the curator suspected.** One brief in three kept the worker from the index, mostly with the words "Commit only that file". The coordinator then added the line itself. In 36 cases the worker's skill asked for the line and the brief stood against it. Every worker followed the brief. So a skill can't repair a mistake in a brief.

**It was also the skills and the tool.** Since 22 October there is a rule: only the result gets a line, and the reports that feed it go into an evidence folder. The workers' skill does not have this rule. The coordinator's instructions for writing briefs don't have it either. It stands in a third text, about the record. And the coordinator's list for each start says something else: run the check, and add a line for each note that it names. The check prints a list. The rule prints nothing. The list won.

**Did the coordinator know the rule?** Yes, since 16 November. It has read the rule at nearly every start since then. Of the 63 such lines that it has caused since, 59 came after it had read the rule in the same stretch of work. On 17 December it read the rule at 07:36:14 and added eleven lines against it at 07:37:01. Before 16 November it had the rule in front of it in 18 cases of 52.

**Was it the model?** Nothing shows that. The same mistake came under five models. The change in October came under Opus 5.5 and under Fable 5.1 alike. Opus 5.6 has worked for one day, which is too short to judge.

**What stops a fault from coming back?** I went through all post-mortems and the held list.
- A tool or a hook that does the step itself has held, but only for exactly what it names.
- A numbered step at the start gets a text read. It does not get the text followed.
- A sentence that forbids an exact phrase in a brief has halved that phrase.
- A general sentence in a skill has changed nothing that I could count. The faults that came back most often have only such sentences against them: the curator's words and the coordinator's own mixed up, steps without the curator's go, the record not looked at first.

**What to change**, in this order:
1. The check lists each study that has three new lines or more, and says: one line for the result, the rest into the evidence folder.
2. The instructions for briefs say where a report goes that only feeds another.
3. The review of a batch plan before its launch goes into an evidence folder from the start.

One can see within a week whether it worked: the check's new list stays empty, or names only studies whose reports answer different questions.

**Done today.** The index has 735 lines. A search in it used to show the ten oldest matches, so the newest answer stayed hidden. Now it shows the newest first. That helps more than all the moving.

## How to read the rest

- Times are UTC. Any message of the coordinating session prints whole by its time: `python3 explorations/reviews/workflow-redesign-2026-12-23/evidence/01/transcript.py show 2026-12-23T04:18`.
- **A feeding line** is a line of INDEX whose note is only material of another note, by the reading of all 928 lines in `evidence/groups.md`. 258 lines, 16 of them of the two days on which older notes were caught up; the counts leave those out, so 242. That reading was made afterwards: some of these notes looked like answers on the day.
- **A brief** is all that a worker was told: the launch, the brief files that it opened, and later messages.
- **The check** is `explorations/coordinator/check-index.sh`. **The rule** is the bullet on evidence folders in the `coordinator` skill, `references/record.md`, "INDEX and the gap ledger".
- The inputs are in `evidence/`: `growth.md`, the two collections of briefs, `groups.md`, `judgement.md`. New with this report: `briefs.tsv` (one row for each of the 497 workers whose note has a line, with the sentence that decided its class), `feeding-lines.tsv` (one row for each of the 242 lines, with its cause and whether the rule had been read), `boots.py` (what was loaded after each reset of the context) and `studies-list.sh` (a trial of change 1).
- Models have the record's names, and stand only where the question needs them.

## 1. The growth, in short

`growth.md` holds it whole. I ran its script again from the transcripts: every table came out the same.

- 934 lines in, 6 out, over 100 days. Without the two catch-up days (46 and 48 lines) that is 840 lines on 90 days, 9.3 a day.
- The lines for each study stay between 1.5 and 2.0 in every period, and four studies in five have one line. So there is no lasting change towards scattering.
- The one break that chance does not make: 5.8 lines for ten launches before 27 October, 2.8 after; as strong in none of 1,000 shuffles of the days. Opus 5.5 went from 5.5 to 2.7 and Fable 5.1 from 6.2 to 2.8 across 28 October, so the model is ruled out. About half is the mix of launches. The rest has no proven cause.
- Fifteen studies brought five feeding lines or more each, 123 of the 242.

## 2. The evidence for the cause

### 2.1 What the texts said, day by day

| from | the workers were told | the coordinator was told |
|---|---|---|
| 15 September | nothing on INDEX | `coordinator/README.md`: one line for each standalone note |
| 20 September | nothing | the check exists (`29a8278774`). It already leaves out folders named `evidence` |
| 26 September, 01:53 | the protocol: a worker commits only the paths that it wrote, in one command (`45570dc0a4`) | the same |
| 29 September, 21:40 | – | the start runs the check and gives each note that it names its line (`9acc5ce338`) |
| 4 to 8 October | for four days, two rules at once: edit INDEX only if your brief asks; and write the line of a note that you add | the same step |
| 8 October, 23:30 | a note directly in `explorations/` or `explorations/reviews/` gets its line (`9a9c30d954`). Unchanged since. Nothing on any other folder, and nothing on evidence folders, in any version | – |
| 13 October, 19:22 | – | the new skill: each new note under `explorations/` gets one line (`7b434aae52`) |
| 22 October, 23:47 | – | the rule, in `record.md` (`c24fcf50ac`), after the curator's words of 21 October, 21:25: "so that we do not clog the index" |
| 2 November, 22:03 | – | the start loads the part on briefs, `delegating.md` (`5114bfeceb`). No version of that part names an evidence folder or a line of INDEX |
| 16 November, 23:03 | – | the start loads `record.md`, so the rule is read each time (`8b16560989`) |
| 8 December, 20:40 | – | `delegating.md`: a probe, an analysis or a review writes its report to a file, "Its brief names the file" (`a8bb299b2e`). It does not say where |

The step at the start, `coordinator` `SKILL.md`, step 7, today: "it prints first the notes that lack an INDEX line. Add a line for each." The rule: "Move them there with `git mv` once the results are judged. Only the results file gets an INDEX line." The step has a command, a moment and a list. The rule has no command, no moment, and names nobody who moves the files.

### 2.2 What the briefs said

497 workers wrote a note that has a line. Their briefs:

| launched | briefs | ask for a line | forbid it | confine the commit to the named file | leave it open |
|---|---|---|---|---|---|
| to 8 October, 23:30 | 130 | 42 (32 %) | 1 | 66 (51 %) | 21 |
| to 22 October, 23:47 | 72 | 18 (25 %) | 4 | 43 (60 %) | 7 |
| to 2 December, 02:23 | 138 | 100 (72 %) | 7 | 18 (13 %) | 13 |
| to 23 December | 157 | 92 (59 %) | 7 | 26 (17 %) | 32 |
| all | 497 | 252 (51 %) | 19 (4 %) | 153 (31 %) | 73 (15 %) |

| coordinator | briefs | ask | forbid | confine | open |
|---|---|---|---|---|---|
| Fable 5.1 | 84 | 53 | 5 | 13 | 13 |
| Opus 5.5 | 323 | 129 | 6 | 135 | 53 |
| Haiku 5.5 | 3 | 0 | 0 | 2 | 1 |
| Fable 5.2 | 38 | 35 | 1 | 1 | 1 |
| Fable 5 | 26 | 20 | 0 | 2 | 4 |
| Opus 5.6 | 23 | 15 | 7 | 0 | 1 |

**"Commit only that file" is the sentence to look at.** The two collections of briefs count such a brief as silent on INDEX. It is not silent: the line of INDEX is another file. The wording came in with the protocol's sentence of 26 September. That sentence protects workers who commit side by side, and speaks of all the paths that a worker wrote. The briefs narrowed it to one file.
- 9 October, 15:12, three briefs for lists of ways: "Commit only the note, in one command, `git add -- <path> && git commit -m "<message>" -- <path>`".
- 18 December, 10:07, six briefs for the week's review: "Commit only your file and push".

**Is it the model's habit?** Opus 5.5 took over at 22:58 on 25 September, three hours before the sentence came. So for the first weeks nobody can tell the model from the text. But the same Opus 5.5 confined 58 % of its briefs from 8 to 22 October and 18 % from 22 October to 2 December. So the model alone does not make the habit.

### 2.3 What the workers did

547 lines came from a worker's transcript, seven of them from the curator's second session of 7 November. The other 540:

| the brief | lines | written by the worker itself |
|---|---|---|
| asks for a line | 285 | 277 |
| forbids it, or confines the commit | 177 | 7 |
| leaves it open | 78 | 21 |

- **Where the workers' skill asks for the line** (directly in `explorations/` or `explorations/reviews/`, since 8 October, 23:30): with an open brief the worker wrote it in 4 of 4 cases. With a brief that forbade it or confined the commit, in 0 of 36. Twelve of those 36 workers had read the part of the skill that asks for the line.
- **Where the skill says nothing** (every other folder), with an open brief: 16 of 53.
- **Of the 8 lines asked for and not written by the worker itself,** seven were further files where the brief had asked for one line, and one was written by another worker. So there is no case of a worker who refused or forgot a line that its brief asked for.

This answers the curator's guess of 19 December, 10:34, that a brief which steers too closely suppresses the skills: for the line in INDEX it is so. The guess was "not to be spent on" then; the count fell out of this study.

### 2.4 The 242 feeding lines, each with its cause

| cause | before the rule | after it | all |
|---|---|---|---|
| the coordinator's own file | 47 | 51 | 98 |
| a worker's file, the line ordered in the brief | 19 | 40 | 59 |
| a worker's file, the line added later by the coordinator (64) or by another (5, mostly workers that it sent) | 45 | 24 | 69 |
| a worker's file and line, beyond its brief | 0 | 12 | 12 |
| the curator's second session of 7 November | 0 | 1 | 1 |
| not known | 3 | 0 | 3 |

- **The coordinator's own files** are saved reports, brief files, plans and drafts. 27 of the 98 are named in a brief of the days before, as a worker's returned text that the coordinator saved.
- **The twelve beyond their brief:** six planners of climb batches 30 to 36, told to "Add the record's line", also gave their probe notes one; four files of the record test of 3 December; `plan-consolidation-2026-12-07/moves.md`; `reviews/widen-evidence.md`, where the skill asked for the line.
- **How sure.** Who made a file and who added its line: sure, by the commits. The class of a brief: by pattern, with about a hundred doubtful briefs read by hand and twelve of them changed. A few in a hundred may still be wrong, which moves no answer here.

### 2.5 The coordinator had read the rule, and wrote against it

Since the rule, 115 feeding lines came from the coordinator. For each I looked whether it had read `record.md` since the last compaction or clear: at the launch where the brief ordered the line, else when the line was added.

- 22 October to 16 November: read in 18 of 52.
- Since the start names `record.md`, 16 November, 23:03: read in 59 of 63.

The four clearest cases:
1. **17 December.** 07:36:14, reads `record.md`. 07:36:42, runs the check, which names 11 notes of one study. 07:36:55, looks "how INDEX lists files inside review folders", so at the older lines. 07:37:01, appends the 11 lines by a loop (`1a3cc164a6`). The result of the study, `RANKED.md`, had been there since the night.
2. **19 December.** 00:06:30, reads it. 00:07:37, the check names 10 notes, nine of one study. 00:07:46: "Adding the ten missing INDEX lines" (`42734f73fe`).
3. **22 December.** 07:19, four briefs: "Do not edit INDEX.md: the coordinator adds one line for the folder." So it knew. 07:40:42, the brief of the worker that joins the four: "add to explorations/coordinator/INDEX.md the lines that explorations/coordinator/check-index.sh asks for in this folder". Five lines came (`2362245a6e`). In 21 minutes the check's list had taken the place of the plan. (The five stay for now, since FACTS and PLAN cite them: `groups.md`, section 4.)
4. **23 December.** 03:19:11, reads it. Then the common brief of seven workers: "Add its line to explorations/coordinator/INDEX.md." At 04:18:53, asked: "You're right about the rule, and it was already in the skill [...] I told each worker to add a line, so this study has 7 today."

**The case that went the other way.** On 4 December at 22:27:32 the coordinator had the files of two nights moved, without the curator's word. The check then named 581 notes. A list that long can't be answered with lines. Lists of 7, 9, 10 and 11 were.

**What this shows.** Reading the rule more often changed nothing that can be seen: the share of feeding lines was 36 % before that step and 35 % after it, then 22 % in December, within the range of chance (11 to 34 %). A list to work off beats a rule to remember. The old lines beat it too, since they show how it is done here.

### 2.6 Where the inputs differ, and what holds

- **How many briefs named the place.** `growth.md` finds 205 of 242 lines (85 %) with the place named by the brief or the file the coordinator's own. Its script missed brief files that a worker opened later. The scouts' quotes show the place in 25 of the 34 files that it calls "not named". My count by cause gives 226 (93 %). Mine holds.
- **"Silent" briefs.** The collections give 288 of 407 silent to 10 November, and 76 of 215 after. They count a confined commit as silence, and count a worker once for each group. With confinement set apart, 73 of 497 are open.
- **The planners' notes.** `growth.md` speaks of ten lines as a habit that the workers carried. Four of the ten were ordered. Six were the workers' own.
- **What a check in the tool can reach.** `growth.md` stresses the lines that came at the check: 75 of 242. Since the rule, 86 of 128 feeding lines came in the same commit as the note, and only 28 at the check. So a change of the check's list of missing notes alone reaches a fifth. This shapes change 1.

## 3. The coordinator's faults that came back, and their guards

Sources: the final reports of the ten post-mortems, `held-list-loop-2026-12-16.md`, `boot-gap-2026-12-15.md`, `coordinator/evidence/held-audit-2026-12-07.md`, `reviews/register-regression-2026-12-08.md`, `reviews/process-dead-ends-2026-11-23.md`, the lines of `HELD.md` marked "For analysis" to 23 December, and the curator's own messages, searched by words. The dates are those on which he named the fault, unless a source is given. "Held" is judged by what happened after the guard.

### Faults that a tool, a hook or a script stopped

1. **An old copy of the skill after a compaction, or no start at all.**
   - 13 to 19 October (six starts), 25 October.
   - Guards: the compaction hook orders both skills by the Skill tool (22 October, 23:11); a check at each turn's end alarms if that did not happen (25 October).
   - **Held.** The skill was loaded after 1 of 18 resets before, and after 103 of 105 since. One miss is 15 December, when he had said not to start; the other a `/clear` on 30 November.
2. **The wrong model serves, unseen.**
   - 16 to 19 October.
   - Guard: a hook reads the model at each turn's end (19 October, 22:03).
   - **Held for what it names, and no more.** On 13 December, 01:59 to 03:21, the platform put the session on Opus 4.8. The hook lets every Opus pass, so it was silent. He saw it himself: "How long have we been running on Opus 4.8 as coordinator?!?" (03:21:54). The hook has the same gap today.
3. **Scratch committed with a batch.**
   - 29 September: 866 files for climb batch 6.5b.
   - Guards: the batch script and the committing part name what a batch commits (from 30 September).
   - **Held.** Files under `compile-ladder/` for each landing: about 525 in the second half of September, 26 in October, 77 in November, 99 in December. The slow rise is the record-landing's own evidence.
4. **Compressed language, in the skills' text.**
   - 8 December: "somehow the Claudisms have returned".
   - Guard: the register check in `skills-lint.py` (8 December, 18:14), run before each commit of a skill.
   - **Held.** New text had 33 to 53 marked places in 1,000 words in each week from 19 October to 7 December. The 15,244 new words since have 18, less than the good pass of October, and 7 hits of the patterns that the check refuses.
5. **Notes without a line in INDEX.**
   - 48 notes on 20 September.
   - Guard: the check, as a step of the start.
   - **Held, and this is the trouble.** No note was without a line at the end of 79 of the 94 days since. It fills the index as faithfully as it was told to.

### Faults with a sentence against them, which came back

6. **Its own words or proposals taken as his.**
   - 19 September (25 decisions taken without his yes), 17 October (a held line cited as his yes, found on the 19th), 20 October (P-86), 8 November (the numerals; climb batch 29 built the wrong design), 8, 11 and 17 December, 19 December (one answer read as a standing order), 22 December (P-208: "isn't what I meant").
   - Guards: the skill's sentences of 13, 19 and 22 October; a tool that traces a decision to his words, on demand; from 10 November a hook that reminds at each write to the held list, the boot note or the decisions.
   - **The sentences did not hold:** those of October were in force on 8 November and nobody applied them. **The hook held in part.** I found no batch since that was built on such an error, and the held list now marks whose words a line has (by a search for such phrases, 1 on 8 November and 24 on 15 December). But it does not see the chat, nor a worker's write. P-208 was written by a worker on the coordinator's brief. It stood four hours, and he found it.
7. **Steps without his go, or against it.**
   - 19 September; 17 and 23 October (edits of the skill); 24 November (09:50, a skill change; 14:06, five chunks of FACTS); 14 December (the monitor); 18 December (a change of the start); 21 December (a run stopped); 23 December, 05:02 (climb batch 43 launched on an answer about the number of workers).
   - Guards: sentences only, that of the explicit go since 13 October.
   - **Did not hold.** Its own account today: "The rule was in front of me."
8. **The record, the skill or the transcript not looked at before a claim, an ask or a brief.**
   - 12, 20 and 28 October; 16, 17, 23, 24 and 30 November; 8, 14, 18, 19, 21 and 22 December; 23 December, 03:39.
   - Guards: the sentence "Search the record" since 13 October, reworded several times, last on 22 December at 21:52; a step of the start that prints the decisions whole and the openings of FACTS (from 16 November).
   - **The sentence did not hold:** the fault of 23 December came less than six hours after its last wording. **Having the two files in its context helped:** then 2 of 202 of his messages were a correction of this kind, else 19 of 398 (the analysis of 16 November, before the step had its present form).
   - **A tool worked against it.** A search of INDEX printed the oldest ten lines. For "workflow" 60 lines matched, and only the ten oldest were printed; by its own words of 04:56 that is what it got that morning when it looked for earlier reports. Repaired today (`cb054317f1`).
9. **A brief that prescribes the method or narrows the worker.**
   - 28 and 29 October, 16 November, 16, 18, 19 and 22 December; and the 172 briefs of section 2.2 that forbid or confine.
   - Guards: `delegating.md`, "leave the choice of those parts to the worker" (2 November); "commit nothing" ruled out (2 December).
   - **The general sentence did not hold:** briefs that name parts of a skill were 56 % before it, then 76 %, 53 % and 57 %. **The one that names a phrase held in part:** "commit nothing" stood in 31 % of the briefs before it and in 13 % since. "Do not push" fell from 85 % in one week of October to 3 % now, with 30 % in the week of 7 December.
10. **A test, a check or a measurement that could catch nothing.**
    - 29 September, 2, 11, 20 and 21 October, 16 and 23 November, 1 December, 13 to 16 December (seven occasions), 18 to 20 December, 23 December (whole suites ordered in two briefs).
    - Guards: the comparison of whole outputs taken out of the batch script (30 September, its last piece on 24 November); three questions before a test goes into a brief (16 December, 02:05); P-102 reworded (18 December); the workers' rule on whole suites (22 December).
    - **I found no return of what left the script. The sentences held in part:** fewer cases since 16 December, but the brief of 22 December, 20:58, came seven hours after his words "the whole should run only at the end".
11. **A worker's report taken as the plan, or passed on unweighed.**
    - 22, 26, 28 and 29 October, 30 November (R-932), 12 December (P-190), 14 December (half of an audit's finding), 15 December.
    - Guard: "Take a worker's report as evidence" (5 November).
    - **Did not hold** to 15 December. The held list has no case since.
12. **The boot note kept as a log.**
    - 27 September (79 additions), 23 November (the process review), 14 to 16 December.
    - Guards: sentences of 27 September and 24 November. On 16 December, 02:05, the sentence that named the boot note as the place for a promise was changed, so the text that asked for the fault went.
    - **The first two did not hold:** 22 commits a day from 10 to 15 December. **The third held for six days:** 1 to 8 a day from 16 to 21 December. Then 26 on 22 December and 14 by five in the morning of the 23rd. The new model came on the same day, and so did five compactions, each of which allows a rewrite. Two days can't tell these apart.
13. **Compressed language, in chat.**
    - 19, 20 and 25 September, 14 to 16, 20, 22 and 26 to 29 October, 3, 16, 23 and 30 November, 14 and 15 December.
    - Guards: sentences since September.
    - **Did not hold** to 15 December. I found no complaint of his from 16 to 23 December, and no cause for that.
14. **The case that he named repaired, and its kind left.**
    - 7, 14 and 16 December (`held-list-loop`, shape 5). The model hook above is one more. So is the rule on whole suites: made on 22 December for climb batches only, and widened to probes on the 23rd after he had asked.
    - Guard: a corrected premise is corrected in every live text (11 December). **Held in part.**

### What kind of guard holds

- **A tool, a hook or a script that does the step or refuses it: 5 of 5 held**, each for exactly what it names. Beyond that it is blind, and it can hold a wrong aim as firmly as a right one (5).
- **A numbered step of the start that names a file or a command: it gets read or run.** `record.md` after 29 of 61 resets before the step and 59 of 62 since; the check after 59 of 62. Reading is not doing (2.5).
- **A line in a brief: a worker follows it,** also when it is wrong (2.3). It is the strongest lever on a worker, and the weakest place for a mistake.
- **A sentence that names the exact words to avoid, in the part that is open at the time: about half.**
- **Taking out the text that teaches the fault: worked each time that it was tried,** at least for some days (10, 12, today's search).
- **A reminder at every write: small effect.** 116 times in six days, and a re-reading of his words seen after 6 of them.
- **A general sentence: no effect that I could count.** A tool that only prints a list and asks for judgement did no better: `record.py` named the long entries of FACTS, 228, then 252, then 285, and nobody acted.
- **The model:** corrections for each 100 of his messages were 12 under Fable 5.1, 18 under Opus 5.5 and 18 under Fable 5.2 (16 November, thin samples), and no model loaded the parts of the skills reliably without a step. For whole suites ordered in briefs: Fable 5 in 2 of 6, Opus 5.5 in 4 of 18, Opus 5.6 in 1 of 9. Each fault with more than three dates came under at least two models.

## 4. What would keep the index from filling again

Five changes, the one that repays most first. None is made. The costs are my estimates; two cold reads on record cost 0.1M and 0.2M tokens written, so changes 2 to 5 belong in one task for the skill writer, at 0.1M to 0.3M. By the skill's own rule each of them lands after a cold read, without waiting for the curator's yes.

**1. The check names studies, not only notes.** Place: the tool, `explorations/coordinator/check-index.sh`.
- **What.** A new first list: each study's folder with three notes or more that are new, so without a line, or with a line of the last seven days. Its heading says what to do: one line for the result, the rest into the folder's `evidence/` by `git mv`. For each folder it prints the result file if one is there (REPORT, RESULTS, RANKED) and the others. A folder in this list is not listed again note by note.
- **Why here.** This list is what the coordinator works off, after 59 of 62 resets. Today it asks for the wrong thing.
- **Tried on past trees** with `evidence/studies-list.sh`, which reads git only and takes 0.3 seconds. At the start of 17 December it names the study of the JVM names with 11 notes, on 19 December the week's review with 9, on 22 December the reviews of the compiler's debt with 5, on 23 December at 04:26 the workflow study with 8. Those are the four cases of section 2.5.
- **What it can't do.** Over the time since the rule it would have named 17 folders with 114 lines: 70 feeding lines and 44 answers. So it asks, and the coordinator judges. It reaches 70 of the 128 feeding lines. The rest are mostly single files.
- **Two conditions.** It must not change the exit code: the record-landing workflow takes a landing back when the check fails (`tools/record-landing/README.md`, step 3). And a line that was only reworded must not count, else today's 118 reworded lines fill the list for a week.
- **Cost.** About twenty lines of shell, tried on the four commits above. Under 0.1M tokens.
- **Beside it, one sentence** of the start, `coordinator` `SKILL.md`, step 7: "Add a line for each" becomes "Do what it prints". The curator refused a change of the start on 18 December that he had not asked for, so this one waits for his yes. The tool's own heading works without it. The same old words stand in `tools/record-landing/routing.md`, "An INDEX line for each note that `checks.md` names without one".

**2. The part on briefs says where a feeding report goes.** Place: `coordinator`, `references/delegating.md`, "What a brief holds", the bullet that starts "A probe, an analysis or a review writes its report to a file".
- **What.** Proposed words: "If several reports feed one, each brief names a file in the study's `evidence/` folder and asks for no INDEX line. Only the brief of the report that joins them asks for one."
- **Why here.** Since the rule, 40 of 128 feeding lines were ordered in a brief. The coordinator loads this part at the start (80 of 90 resets since 2 November), and it is the text that shapes the brief. Files that are born in `evidence/` need no later move, so the rule's missing command and missing moment no longer matter.
- **With it, one phrase to avoid:** "commit only that file". The workers' skill already says how to commit beside others. The phrase sends the line, and the context that it costs, back to the coordinator.
- **What to expect.** A sentence of this kind, with exact words, halved its phrase before (section 3, 9). So it helps, and change 1 catches what it misses.

**3. The review of a batch plan before its launch gets a place.** Place: `coordinator`, `references/batch.md`, the bullet "Have one Fable review read each coming batch record before the launch".
- **What.** "Its file goes into `explorations/coordinator/evidence/` and gets no INDEX line."
- **Why.** Nearly every batch brings one such line, 27 since the rule, and nobody searches for the review itself: its changes stand in the plan. `judgement.md` has decided this for the next review, but no text that the coordinator loads says so.
- **Cost.** One sentence. The 46 old ones stay where they are.

**4. The rule itself gets a doer.** Place: `coordinator`, `references/record.md`, the bullet on evidence folders.
- **What.** "Move them there with `git mv` once the results are judged" becomes "The worker that writes the joining report moves them there". It is the same length.
- **Why.** Every move so far was a task of its own, ordered on the curator's word, but for 4 December.

**5. The workers' skill learns the difference.** Place: `fortress-repo`, `references/records.md`, the bullet "Put new files of the work under `explorations/`".
- **What.** One clause: a file that another report will draw on goes into an `evidence/` folder beside that report and gets no line.
- **Why last.** A worker follows its brief first. The clause acts only where the brief leaves the matter open: 16 of the 128 feeding lines since the rule.

**How to see within a week that it worked.** On 30 December:
- `check-index.sh`: its first list is empty, or names only folders whose reports answer different questions. In each of the four full weeks before this one, two or three studies got three lines or more.
- `growth.py scan`, then `growth.py briefs --until HEAD`: of the briefs for studies with several workers, how many name an evidence folder. On 22 December it was 0 of 4, on 23 December 0 of 7. Then `growth.py bursts --until HEAD`: no study since 24 December with five lines or more.
- The feeding lines themselves were 14, 21, 6 and 20 in those four weeks. A week with fewer than 5 would be a good sign, one alone no proof: the weeks differ that much by chance.

**What I would not do.**
- **More words on the rule.** It was read before 59 of 63 breaches.
- **A hook at each launch.** The reminder of 10 November fired 116 times in six days with little effect. Take it up only if, after a week, briefs for studies with several workers still order a line for each.
- **A limit on the number of lines.** The index grew by nine lines a day because the work did. Four studies in five have one line.
- **Reading the index whole at the start again.** The share of feeding lines did not rise when that ended.

One thing outside the index, found on the way: the model check lets every Opus pass, so a fall back to an older Opus stays unseen (section 3, 2). One line of `.claude/hooks/model-check.sh` would close it, with the versions that he allows.

## 5. What was done with the groups, and what waits

**Done on 23 December**, 928 lines to 735:
- **The search.** `facts-extract.sh 'index:WORDS'` prints the newest ten lines, newest first (`cb054317f1`).
- **The words.** 118 lines now say what the note answers and what it found (`4d2f647468`). Among them were nine that sent a searcher wrong, 42 that stopped in the middle of a sentence, and 58 long lines of batch reviews that matched almost any search.
- **Struck, nothing moved.** 27 lines of inputs in folders that need no line (`21ef0c2e4d`).
- **Moved into evidence folders.** The post-mortems, the numerals, the arrays, the JVM names and the designs of climb batch 10 (`b941e4aae5`, 98 lines fewer); the revival page and the record-landing workflow (`a7014a2737`); eleven dead lists of what is open (`82fd3252ad`); the lists of ways of six judgements (`d022f51df4`).
- **One missing report written.** How FACTS and POSITIONS were consolidated (`c64200977a`). With it, 32 lines went, and the test kit moved to `coordinator/tools/record-test/` (`e02a5ec911`).
- **The other missing report,** which faults came back and which guards held, is section 3 above.

**Two small things to mend.**
- A search for "FACTS consolidation" does not find the new report on it, since its line says "cut down and rewritten". Mended on 23 December: the line says "consolidated".
- I did not check that the scripts among the about 190 moved files still run. The move of 4 December broke two by their relative paths.

**What waits, and until when** (`judgement.md`):
- The rest of the notes on the batch workflow, and the five reviews of the compiler's debt: until the new workflow and the rungs built from those reviews have landed.
- The week's review of 18 December, six of nine lines: with the next edit of PLAN, which cites them.
- The passes over the gap ledger, the making of the `coordinator` skill, the reviews of `fortress-repo`, and the pairs under `foundations/`: no date was set, since they don't repay the reading yet. I propose the next pass over the ledger, and the next rewrite of each skill.
- The 46 reviews of batch plans: not at all. About 126 texts name them, for the smallest gain.
- The letters to Professor Ryu: only the curator can close them.

## 6. What this does not show

- Why the other half of October's fall came about.
- Whether Opus 5.6 behaves otherwise as coordinator: one day.
- The faults' dates come from the reports, the held list and a search of the curator's messages by words. A complaint in other words, or in a page comment, can be missing. So a guard that "did not hold" is sure, and one that "held" means that I found no return.
- Whether the coordinator would have moved the files had the check said so. That is what the week will show.
