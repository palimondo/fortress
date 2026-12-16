<!-- Why the curator's corrections do not change the coordinator's behaviour, studied 2026-12-16 at his ask of 01:45 UTC: the faults that recur on the held list and in the night's messages, grouped by shape with dates; the path from a held point to a rule that the boot loads, with the time of each step and where it stalls; five fixes ranked by the recurrence they prevent for their cost, with which need his yes; and a disposition for each of the 64 held points. -->

# The held list loop: why corrections do not stick

Written 2026-12-16 by an Opus worker, read-only except for this file. All times are UTC; the curator's time is one hour later. Sources: `HELD.md` and its git history (385 commits), the coordinating session's messages from 22:56 on 12-15 to 01:46 on 12-16 (user and assistant text only), the two excerpts and the two Fable answers in the coordinator's scratchpad folder (`/tmp/claude-0/s/942566632896/scratchpad/`, not kept: `test-first-excerpt.md`, `cargo-excerpts.md`, `fable-answer.md`, `fable-answer2.md`), the history of the `coordinator` and `fortress-repo` skills since 2026-11-15, and the earlier studies `process-engineering/held-audit-2026-12-07.md`, `process-engineering/boot-gap-2026-12-15.md` and `reviews/register-regression-2026-12-08.md`, which this study builds on and does not repeat.

## Summary

- Yes, we have a problem. Your corrections are written down, but most never reach the text that the coordinator acts from. Some that do reach it still lose to an older text that says the opposite.
- Five faults come back. The largest: a test, a check or a measurement proposed when nothing could fail for it to catch. It came back on seven separate occasions since 1 December, in about twenty of your messages. Next: a rule's words applied where its purpose does not hold, nine occasions since 7 December. Then: a rule that the skill already holds, not applied at the moment it was needed. Then: the boot note written on every turn. Then: the case you named fixed, and its other cases left.
- Where it stalls. A held point waits for "the next opportunity", a writer task that nothing starts. The skill writer last changed the coordinator skill at 22:00 on 14 December. Thirteen points arrived since then. The 13 points marked "for analysis" since 8 December had no step that reads them; only two were touched before tonight, as side parts of other studies. Your reading of test first waits in a review of nine principle candidates, while P-102 still says "Every edit of source code ... starts from a failing test", and every worker reads that.
- The short path works when it is used. Your point on the prelude rule became P-38's new text at 01:52, 16 minutes after you made it. The three-question rule went onto the held list at 01:24, and the coordinator's brief of that same minute broke it.
- The fixes, ranked:
  1. Name the failure before any test, check, method or rule goes into a brief or a plan: the three questions, one bullet in the coordinator skill.
  2. Rewrite P-102 by its reason, at your yes to its words. Then the worker skill's test-first rule follows.
  3. Take the boot note out of the rule for promises. One sentence.
  4. A correction acts at once: on the plans and briefs in the same turn, and on the skill line that caused the fault in the same session. Words that need your yes go to you in chat.
  5. Give the held list back its first job, and remove the points that are done.
- Fixes 2 and 4 need your yes to their exact words, and so does the scope sentence of fix 5. Fixes 1 and 3 do not, by the skill's own rule. Fix 1 can still go to you in one line, since you said yes to it at 01:24.
- The 64 points: 15 are done or stale, 10 are analysed by this study, 4 are small tasks for the coordinator, 9 are for the skill writer, 23 need your decision, each with a default, and 3 are your own items.

## 1. Which faults recur

A shape here means the kind of fault, whatever the subject. Each date is a time that you named or caught the fault. Times tonight are from the transcript, not from the held list's own lines, which are wrong (shape 3).

### Shape 1: a check with nothing to catch

The coordinator proposes a test, a check, a measurement, a standing instrument or a method, and cites the form itself as the care. When caught, it concedes in words, and its next message rebuilds the same step under another name. Its checks grow instead of shrinking. The Fable reader called this a form applied without the reason that produced it (`fable-answer2.md`, section 2).

- 12-01, 08:0x: the evidence test with three fresh Opus readers per passage and three controls. Withdrawn at your objection.
- 12-13, 00:1x: a probe turned into a 240-run blinded trial.
- 12-14, 11:00 to 15:43: benchmarking folklore, five messages, among them "at least ten separate JVM processes" at 14:13 ("Welcome to the performance cargo cult").
- 12-14, 18:05 to 18:31: the library monitor's repeated pass, then the monitor struck: "You even proposing monitoring this was an error."
- 12-15, 06:58: "Just once. I don't want to make a ritual of this."
- 12-16, 00:17 to 00:47: test first for a JVM flag, then a test, two hash settings and two whole-library compiles for the determinism fix, then a doubled compile in every rung. Nine turns by the Fable reader's count (`fable-answer.md`, section 2).
- 12-16, 01:12 to 01:43: "JUnit first" for the five clean-up rungs, removed at 01:27. The same step kept for S, M1 and M2 by one reason for the group, "they change behaviour". Caught at 01:41.

Count: seven occasions in sixteen days. The Fable reader counted twelve rebukes that use the words cargo cult, folklore or ritual from 12-14 to 01:15 tonight; the catches after 01:15 make about twenty messages.

### Shape 2: the letter of a rule over its purpose

The coordinator, or a worker that it passes on, applies a rule's words where the rule's purpose does not hold. A point that the design's intent settles reaches you as a fork, or a worker's framing reaches you unsorted.

- 11-23, 12:5x: "take neither side" used to defend the record's words ("You're gaslighting me").
- 12-07, 00:5x: item 616 built into an architectural dilemma ("stunning lack of good judgement and common sense").
- 12-07, 18:13: the plan's consolidation ("I find this common sense and totally obvious. What kind of instructions do you need").
- 12-08, 07:02: a running batch left out of the boot's check ("your lawyeristic reading").
- 12-08, 07:3x: R-1151's array literal sent to you as open.
- 12-12, 13:11: a worker's table of library names passed on as the recommendation (P-190).
- 12-14, 08:50: "apply the principles already on file. Do they answer this?"
- 12-15, 06:28: a classifier's phase buckets passed on ("break out of its framing").
- 12-16, 01:30 to 01:38: the determinism worker searched only for "the same pattern", as the brief said, and asked you whether to fix the checker's site ("Of course"). Rung B kept the prelude's swapped test lines "because rungs in one batch can't build on each other's work", and the prelude rule was held by its letter ("Its purpose was different").

Count: nine occasions since 12-07, ten since 11-23.

### Shape 3: a rule the skill holds, not applied

The rule is in the coordinator skill, loaded at boot, and the coordinator does not apply it at the moment.

- Shorthand and register (`SKILL.md`, "Talking to the curator", "Use no internal shorthand"): 12-08 at 17:37, four times on 12-14 (13:15, 14:22, 17:22, 18:49), 12-15 at 16:59, and the boot summary at 23:23 on 12-15 ("riders", "the SQCAP rename"), which the coordinator itself named at 23:59.
- A claim repeated without a check (`SKILL.md`, "The standing goal": a report is evidence; a thing is done only after the tool call): 11-24 at 09:4x, three times on 12-14 (08:1x audit), and the stray file at 23:42 on 12-15 ("only you can remove it").
- The history tool left unused (`SKILL.md`, "an entry's history is part of that search"): 12-14 at 18:36.
- A method prescribed in a brief (`references/delegating.md`, "What a brief holds": "an order or steps only where they matter"): 12-16 at 00:27 and 00:34.
- The held list deferred: at 01:08 the coordinator said it would add the boot-note point "when you next do a reading, not now". You corrected it at 01:09.
- The clock (`SKILL.md`: "Read the clock before you write any time, in a call of its own"): six of tonight's held lines carry times up to 36 minutes late. The line "02:1x" was committed at 01:43 (`eff3e76a88`), "01:5x" at 01:34 (`065259b881`), "01:4x" at 01:30 (`22c2606910`), "01:3x" at 01:24 (`1531822391`), "01:1x" for your message of 01:08 (`5809850220`), and "00:4x" for your message of 00:34 (`421eee9f82`). The same fault on 12-14 was corrected later by hand ("about 12:3x" for a message of 14:13).

### Shape 4: the boot note written as a log

- 11-24, 11:33: your approved words: "The boot note carries the state across a compaction. Rewrite it whole when the curator asks if you can be compacted" (`e514909ea4`). They replaced "Rewrite the boot note whole at every change."
- 12-14 and 12-15: a commit to the boot note for nearly every event, eleven between 06:10 and 08:36 on 12-15 alone.
- 12-15, 16:57: your rule again: "You don't need to be rewriting boot note at each turn. Only when we go for compaction or clear."
- 12-15 evening: the compaction came without your ask (you compacted on Sonnet because of the model picker), and the boot at 23:21 found the note out of date.
- 12-15 23:43 to 12-16 01:06: eight boot-note commits after your rule, all before your "What the fuck is this compulsion?" at 01:08. The rewrite at 23:23, after the compaction, was the one that your rule allows.

### Shape 5: the named case fixed, its kind left

- 12-07: your correction on STM reached one review only. This led to the rule of 12-11 that a corrected premise is corrected in every live text.
- 12-14, 19:45: an audit's finding carried half into the fixer's brief (`boot-gap-2026-12-15.md`, section 1).
- 12-16, 01:24: test first removed from the five clean-up rungs, kept for S, M1 and M2.
- 12-16, 01:30: the determinism search covered reads in hash order, not the defect under it, two declarations on one JVM name.

### What the shapes share

- Tonight's faults came 45 minutes to 2.5 hours after a fresh boot at 23:21. A long context is not the cause tonight.
- Of tonight's recurrences, most had a rule in the skill already (shape 3). Shapes 1 and 2 had a general rule that would have stopped them ("Weigh a rule by what it protects against what it costs", `SKILL.md`, "The curator's role and decisions"). Shape 4 had your approved words. So adding a rule has not been enough.

## 2. Why a correction does not change behaviour

### 2.1 The path, and how long each step took

The skill's path for a rule that you state about the coordinator's work (`SKILL.md`, "The record: what goes where", the bullet that starts "Put on the held list each rule"):

1. The coordinator writes it on the held list, in minutes.
2. It waits for "the next opportunity": "the next task that you give the writer that has its own cold read".
3. The skill writer changes the skill, and a cold read checks it.
4. If the change touches your role, the asks, the held list, the review queue or the register, it waits for your yes to its exact words, on the page of skill drafts.
5. It lands, and the next boot loads it.

Two traces from tonight, and one from tonight that took the short path:

- The boot-note rule. Your words of 16:57 on 12-15 were on the held list at 16:57 (`487e9fcae5`), marked "for the skill writer". The boot note's "Owed" list put them in "the skill writer's next pile". No writer task followed: the last commit by the writer to the coordinator skill is `009b9596fa`, 22:00 on 12-14. The boot at 23:21 read the held list. Eight breaches followed, from 23:43 on 12-15 to 01:06 on 12-16. Step 2 took 9 hours and had not ended.
- The three-question rule. You said yes at 01:24. The coordinator wrote it on the held list "for the skill writer" (`1531822391`, 01:24). In the same minute its brief to the plan writer said "Keep the test-first steps of the other rungs (F, B, S, M1, M2): they change behaviour". The plan landed so at 01:27 (`96da4c8211`). You found S, M1 and M2 at 01:41. Correction to recurrence: 17 minutes, in the same session, with the rule in context.
- The prelude rule, the short path. You made the point at 01:36 and gave the reason at 01:38. A writer rewrote P-38 and rung B in POSITIONS and the plan at 01:52 (`422b23a683`). Sixteen minutes, into text that every boot and every worker reads.

Across the held points since 12-07 that ask for a rule (about 25):

- Twelve reached a skill, in 0 to 19 hours, about 7 hours at the median. Each did so in a sitting where the coordinator gave the writer that point as a task, or where you read the page of skill drafts. Examples: the boot's order on 12-08 (the same minute), the report written to a file on 12-08 (30 minutes), a corrected premise corrected everywhere on 12-11 (1.5 hours after your yes, `df2927ec45`), the shape of your ask kept in a brief on 12-13 (1 hour, `fc10d857bb`), P-190 in the coordinator's sort (12.5 hours, `0c4647bf03`, after you read the page that night), the promise rule on 12-14 (10.5 hours, `dd2603e332`).
- Thirteen have not reached a skill. The oldest: the visible output of 12-07 (9 days), your rule on asks during a discussion (12-08, 8 days, waits for your yes), the check that a named open question is really open (12-08, 8 days, "for analysis"). The six rules of the boot-gap study (12-15) wait in the writer's pile, each for your yes.
- Of the 13 points marked "for analysis" since 12-08, only two were touched before tonight, each as a side part of another study (the P-190 record pass of 12-13; section 2 of the boot-gap study of 12-15).
- The writer's commits to the coordinator skill: 46 in the week of 7 to 13 December, 2 since 14 December.

### 2.2 Where it stalls

1. **At "the next opportunity".** No event starts a writer task for a held point. The pile waits for some other skill change. The batching saves a cold read, about 0.1M to 0.2M tokens written each (the cold reads on record measured 107K and 207K), and costs hours to days per rule.
2. **At your yes for the gated sections.** The yes goes through the page of skill drafts. That page's source (version 67) lists items 103 to 156 as landed changes that you have not marked read, about 50 items, and draft 160 waits under "Proposed changes". Your yes arrives only when you sit down to read the page.
3. **At "for analysis".** No step of the skill reads a point so marked. The tag parks it.
4. **At "principle candidate".** Your correction of your own decision, P-102, was held at 00:59 (`8719e97625`) as a candidate "for his review with the others". The nine candidates have waited since 07:5x on 12-14. Meanwhile P-102 and `fortress-repo` `SKILL.md` ("Write the test before the fix for every edit of source code in the original tree") still say every edit, and the boot and every worker read them.
5. **The held list's own rule.** Its header and the skill say "being on this list answers nothing". A rule of yours placed there is, by that rule, not in force. The skill adds that your rule "is not a yes to the skill's wording" and to keep it on the list until the skill holds it. Nothing says that your rule binds the coordinator's work at once.

### 2.3 Why a rule in the skill still loses

1. **A concrete text pulls the other way.** At the moment of writing a brief, the coordinator follows the nearest concrete instruction:
   - For shape 1: P-102's "Every edit of source code in the original tree starts from a failing test", and the same words in `fortress-repo` `SKILL.md`, "Rules for every task". Read by the letter, they ask for test first on a JVM flag, a refactoring, a rename and a test move. Your reading is that the rule's reason, "the rule replaces one-off validation scripts, which no later build runs", decides where it applies.
   - For shape 4: the promise rule (`SKILL.md`, "The standing goal", landed 20:34 on 12-14) names "the boot note, PLAN, a review-queue item or a brief", the boot note first. The bullet on the boot note in "The record: what goes where" calls it "the one home of state: what runs, with each run's ID". Your approved words say when to rewrite it whole, not that it is written only then.
   - For shape 2 tonight: P-38's old text ("The compiler prelude's own text is not repaired") until 01:52.
2. **A general principle has no moment.** "Weigh a rule by what it protects" and "Before each ask, proposal or launch, state the project's goals and principles again to yourself" do not ask a question at the step. At 01:24 both were in context, and one reason for a group of rungs ("they change behaviour") passed for five separate cases.
3. **The live text keeps the fault.** The coordinator conceded in words, but the plan, the rung table and the brief kept the step, and the next message was written from them. The skill's rule for a corrected premise (`references/record.md`, "Reading and writing": correct every live text that states it, in the same turn) exists. Tonight's corrections were filed as held points, not treated as corrected premises, so it was not applied.

A rule cannot make the model reason. It can make it answer a fixed question at the moment of the step, and it can remove the text that teaches the fault. The fixes below do those two things.

## 3. Fixes, ranked by the recurrence they prevent for their cost

Draft words below are this study's, not yet cold-read. The skill writer writes the final text by its method.

### Fix 1. Name the failure before any step goes into a brief or a plan

- **What changes.** One bullet in `coordinator` `SKILL.md`, "The standing goal", merged with the bullet "Before each ask, proposal or launch, state the project's goals and principles again to yourself", so the section does not grow. Draft: "Before you put a test, a check, a measurement, a method or a rule's demand into a brief, a plan, a rung or a proposal, answer in one sentence each, for each case and never for a group: what wrong outcome it would catch in this change; whether something that the build or the work already runs catches it; and, if nothing does, the smallest thing that would. With no wrong outcome, leave the step out and say what the change does. Never give a rule's name as the reason. Name the failure."
- **What it prevents.** Shape 1 whole: "JUnit first" for the clean-up rungs, test first for S, M1 and M2, the determinism test and the doubled compile, the two whole-library compiles in a brief, ten processes, the monitor. Shape 2 where the reason given was a rule's name: rung B's "rungs in one batch can't build on each other's work".
- **Why nothing that exists prevents it.** The bullet on goals asks for the goals, not for the failure. "Weigh a rule by what it protects" has no moment. `references/analysis.md` keeps only tests of process changes small. At 01:24 a group reason passed with all three in context.
- **Cost.** One writer task and one cold read, about 0.1M to 0.3M tokens written. It replaces text, so the skill does not grow.
- **Your yes.** "The standing goal" is not among the sections that wait. But the bullet it merges with names the ask, and the skill says that a change that may touch the asks waits. Since you said yes to the rule at 01:24, its final words can go to you in chat in one line.

### Fix 2. P-102 stated by its reason

- **What changes.** P-102 in POSITIONS, at your yes to its words, by an Opus writer through `record.py`. Then the skill writer brings `fortress-repo` `SKILL.md`, "Rules for every task", and `references/tests-writing.md` in line, which needs no yes. Draft for P-102: "A defect fixed in the original tree leaves a test in the suite that fails without the fix and passes with it; the worker sees it fail first. A change that no program can observe, such as a refactoring, a rename, a test moved or a property of the build, gets no new test: the check that already sees the change, such as the byte comparison, the suites or the build, is its proof, and the report names it in one line. A new check is added only for a named failure that nothing already catches. Why: the rule replaces one-off validation scripts, which no later build runs." It absorbs the held candidate of 00:3x (`HELD.md`, "Test first applies where a behaviour can fail in the suite").
- **What it prevents.** Shape 1 at its source, for every worker, planner and skeptic, who read P-102 and `fortress-repo` and never the coordinator skill. Without it, a rung worker of batch 42 can still write a test first for a refactoring, since its skill says "every edit".
- **Why nothing that exists prevents it.** P-102's letter says "Every edit of source code". The worker skill says the same. Your correction waits in a review of nine.
- **Cost.** One ask; an Opus writer for the entry and a skill writer task, about 0.2M to 0.4M tokens written.
- **Your yes.** Needed. It reads your decision anew.

### Fix 3. The boot note out of the promise rule

- **What changes.** One sentence of the promise rule in `coordinator` `SKILL.md`, "The standing goal". Draft: "Write the promise into its carrier in the same turn: a worker's brief, a review-queue item or PLAN, by the promise's kind. The boot note is rewritten whole only before a compaction or a clear." Your approved words in "The boot" stay as they are.
- **What it prevents.** The eight boot-note commits after your rule tonight, and the edits on nearly every event of 12-14 and 12-15.
- **Why nothing that exists prevents it.** The promise rule names the boot note first. Your approved words say when to rewrite it whole, not "only then". Your rule of 12-15 sits on the held list, addressed to the writer.
- **Cost.** One sentence, in the same writer task as fix 1.
- **Your yes.** Not needed by the skill's rule. One case stays open for you: a compaction that you start without asking, as on the evening of 12-15, finds the note as old as its last rewrite (section 4, "Your decisions").

### Fix 4. A correction acts at once

- **What changes.** In `coordinator` `SKILL.md`, "The record: what goes where", the bullet that starts "Put on the held list each rule": its "at the next opportunity" and the sentences after it. Draft: "A rule that the curator states about your work binds it from that moment; only the skill's wording waits. In the same turn, correct every live text that states the premise that he corrected (`references/record.md`, 'Reading and writing'): a plan, a rung table, a brief, POSITIONS. In the same session, give the writer the change to the skill line or the entry that taught the fault, as its own task, one task for the points of one sitting. If the change waits for his yes, put its exact words to him in chat after its cold read, while he is present; the page item follows. A fault of yours that he names goes the same way; do not hold it for analysis." Here a live text means a text that work still reads and acts on, as `references/record.md` defines it.
- **What it prevents.** The 9-hour wait and eight breaches of the boot-note rule; the 17 minutes from the three-question yes to the brief that broke it; the 13 points parked "for analysis"; gated rules that wait 8 to 9 days for a page reading.
- **Why nothing that exists prevents it.** The trigger in the skill is an unrelated writer task. The held list's rule says that a held point answers nothing. The rule for a corrected premise exists, but a correction filed on the held list is not treated as one. The page route waits for your reading of about 50 unread items.
- **Cost.** One writer task and its cold read per sitting with corrections, about 0.1M to 0.3M tokens written. One short ask in chat for each gated rule. P-38 tonight shows the path: 16 minutes.
- **Your yes.** Needed: it touches the held list, the asks and your role.

### Fix 5. The held list back to its first job

- **What changes.** The scope of the held list, in the same bullet as fix 4 and in its header: it holds the points of a reading that you have not ended, your decisions to come, and the smaller items that you own. Your rules go by fix 4. Each principle candidate becomes one ask, or one review-queue item. Now, a worker removes the points that section 4 marks done, stale or analysed, with the evidence named in the commit, and corrects tonight's six wrong times.
- **What it prevents.** A list of 54K characters, read at every boot, that changes nothing; points from September still open; your distrust of a list that only grows.
- **Why nothing that exists prevents it.** The skill already lets the coordinator remove a point that is addressed, with the evidence checked. Nobody has run it since 7 December (`9a6d8e5807`).
- **Cost.** One worker for the removal, about 0.1M to 0.2M tokens written. No boot step and no new tool: with fix 4 the inflow stops, so no standing step is needed.
- **Your yes.** The removal: not needed. The scope sentence: needed (the held list).

### The order to run them

Fixes 1 and 3 in one writer task now. Fix 2 as one ask. Fix 4 and fix 5's scope as one ask with their exact words after the cold read. The removal of section 4's points now. All before batch 42, as your point of 11-02 asks ("correcting ... the coordinator skill's rules, comes before running the next batch").

## 4. The 64 held points now

Each point is named by its time and its first words, with its line in `HELD.md` as it stands at `eff3e76a88`.

### Done or stale: remove, with the evidence (15)

- 12-16 01:1x (line 14), test first for the clean-up rungs: removed from K1 to K5 (`96da4c8211`); the same edit for S, M1 and M2 is promised. Remove when it lands.
- 12-16 01:4x (line 18), the determinism search and the checker site: the work runs (the Fable review, `e50fb5e5f1`; the checker site after the skeptic). Its home is the boot note's work in flight. Its fault is shape 2, under fix 1.
- 12-16 01:5x (line 20), rung B: P-38 and rung B rewritten (`422b23a683`).
- 12-15 ~06:2x (line 29), the classifier's framing: phase 0 exists, 27 rungs in `docs/revival-story/state.json`.
- 12-14 09:0x (line 39), the clean-up rung's test-first form: declined at your yes of 01:24 (`1531822391`).
- 12-14 08:1x (line 46), actions claimed before they were taken: the promise rule landed (`dd2603e332`), and `boot-gap-2026-12-15.md` section 2 analysed it. Its boot-note side is fix 3.
- 12-14 14:1x (line 54), ten processes: the recipe was corrected (`129d59ccdf`).
- 12-14 11:5x (line 56), the compiler part teaches the landed design: the skeptic's check of decision sites landed in `references/batch.md` (`dd2603e332`). The compiler part's passage lands with the consolidation rungs, so it belongs in their briefs.
- 12-14 10:4x (line 62), recovery mode: stale; the session was cleared and compacted since.
- 12-14 08:3x (line 64), the verifier confrontation: the dossier is written (`reviews/verifier-class-version-dossier-2026-12-14.md`), and its asks are items 670 and 671.
- 12-13 00:1x (line 70), the 240-run design: the rule is in `references/delegating.md`, "What a brief holds" (`fc10d857bb`).
- 12-12 15:5x (line 74), the biased Fable review: the rule on comparisons is in `references/delegating.md` (`fc10d857bb`), and the blind test ran (`4583e6f26b`).
- 12-11 21:24 (line 80), reading back with no compaction: stale.
- 11-30 21:0x (line 119), entries with several subjects: the split rule (`references/record.md`, "What an entry is") and the re-sort mode of the clarity workflow landed on 12-04.
- 11-16 12:28 (line 147), dispatch's cost: answered on the page's thread; you retired the page.

### Analysed by this study: remove when you have read it (10)

- 12-16 00:0x (line 7), your distrust; 02:1x (line 22), "I don't trust you". This report is the answer.
- 12-16 00:1x (line 8), test first as a badge: shape 1, fixes 1 and 2.
- 12-16 00:4x (line 10), the method prescribed: shape 3, fix 1.
- 12-15 16:5x (line 26), compressed references: shape 3.
- 12-14 18:31 (line 42), the monitor: unwired and its tool retired (`8bb9839cad`); shape 1. Its second fault, your "Agreed." taken to cover a clause, goes to the skill writer below.
- 12-14 18:36 (line 43), the history tool: shape 3.
- 12-14 13:15 to 18:49 (line 44), the register failures: shape 3; the register lint exists (`e57b24232e`).
- 11-24 09:4x (line 125), a premise defended unchecked: shape 3.
- 11-23 12:5x (line 129), "take neither side" as a defence: shape 2.

### Small tasks for the coordinator, then remove (4)

- 12-14 16:40 (line 50), your strike: write "every benchmarking method goes to him before it runs" into POSITIONS, since it is your decision already (`references/record.md`: a decision is written in the next commit); the suite's design stays "later-ish" in PLAN.
- 11-22 06:19 (line 135), walk's tuple comparison of any length: a PLAN line beside R-923.
- 11-15 23:1x (line 151), the blackboard letters: the PLAN line beside R-18 was never written; PLAN has no such line.
- 11-09 09:3x (line 159), P-165's history to quote your words: not done; `POSITIONS-history.md` lacks "Let it land as the batch wrote it".

### For the skill writer (9)

- 12-16 01:1x (line 12) and 12-15 16:5x (line 27), the boot note: fix 3.
- 12-16 01:3x (line 16), the three-question rule: fix 1.
- 12-12 13:11 (line 75), P-190's remainder: `fortress-repo` `references/library.md` says that the desugarer's library names are no precedent for a fast path. No yes needed.
- 12-11 15:48 (line 82), rule 2 (rule 1 landed, `df2927ec45`): the record-landing pass checks every entry that a landed fact contradicts. The sweep ran (`63e0446a64`), but the workflow's briefs do not name the check. A brief change by `references/record.md`, "The consolidation tools": pilot first.
- 12-08 17:37 (line 85), the register: the lint (`e57b24232e`) and the rule on repeated frames (`reviews/skills-writing-principles.md`) are done. Left: the landing's skill task rewrites a sentence when a fact enters it, a brief change, pilot first.
- 12-08 15:2x (line 90), no ask that you deferred while you discuss: waits for your yes (the asks).
- 12-08 07:3x (line 92), R-1151: the case is done (R-1151 fixed; item 637 answered by P-173). Left: the briefs of the post-batch review, the planner and the skeptic ask whether a named open question is really open, by the design's intent and plain sense, before it goes to you. No yes needed for the briefs.
- 11-06 09:5x (line 163), a check-in right at the weekly reset: `cloud-container`, its stops part. No yes needed. It matters on Friday.
- From line 42: a yes answers the point that you answered, not a clause that rode along with it. Waits for your yes (your role and decisions).

### Your decisions (23)

Each has a default; the default stands unless you pick another.

- The principle candidates (lines 35, 36, 37, 38, 40, 41, 52, 58, 60). Default: line 37 goes now as fix 2. Lines 35, 36 and 40 one ask each. Lines 38 and 41 as one ask on P-193's wording. Lines 52, 58 and 60, the benchmarking principles, into PLAN with the suite's design, at your "later-ish".
- 12-13 20:1x (line 68), no fork ask until you have the picture: does it still stand after the Arrays page's version 12 (`1d188e1619`)? Default: it stands until you say.
- 12-07 17:3x (line 96), the "." reply at a check-in: the form is yours to set. Default: keep ".", drop the lines between tool calls.
- 12-01 (lines 100, 106, 108, 110), the source map, the quiz's time, the landing's time, the ledger's count: cut off by your refocus of 17 November (line 40's lesson). The specification's row mentions are gone (no R-number in `Specification/`). Default: drop all four.
- 11-30 20:0x (line 121), the revival part small: it is 21.3K characters against the orientation tool's 8K to 12K budget (it was 34.5K). Default: keep the budget, and run the consolidate mode when a cold read shows that the part no longer reads whole.
- 11-17 06:23 (line 141) and 11-02 06:51 (line 172), the skills' size: the coordinator's `SKILL.md` grew from 33.7K characters on 11-16 to 39.0K now, about 107K with its parts. Each correction adds a rule while the fault comes back. Default: no rewrite now; fixes 1, 3 and 4 replace text rather than add it.
- 11-10 16:4x (line 155), the museum exhibit: default, a PLAN parked line.
- 11-03 18:3x (line 167), the review queue scared you at 100K characters: it is 331K now. Default: a consolidation of the queue after batch 42, by the same triage as fix 5.
- 11-02 07:4x (line 171), the record and the coordinator's rules before the next batch: default, it applies now, to fixes 1 to 4.
- 10-28 10:39 (line 176), three asks: the Haiku post-mortem (`postmortem-2026-10-19-haiku/`) and the delegation bullet (`SKILL.md`, "The standing goal") answer two. Default: drop.
- 09-27 (line 184), why one test has 50 checks: default, drop.
- From fix 3: a compaction that you start without asking finds the boot note as old as its last rewrite. Default: the boot after the compaction rewrites it, as at 23:23 on 12-15; no new rule.

### Your own items (3)

- Lines 188, 189 and 190 stay. In line 190, R-348's swapped spellings are now rung B's work (`422b23a683`).

## 5. Limits

- The count of about 25 rule points since 12-07, and of 12 that reached a skill, comes from matching held lines to `sources.md` lines and commits by hand. It may be off by one or two either way.
- The counts of shapes 1 and 2 rest on your messages that the keyword search and the two excerpts found. Rebukes in other words may be missing.
- The costs are estimates from the cold reads on record (107K in climb batch 16, 207K in a record-landing replay), not measurements of these fixes.
- Nothing in the record or the skills was changed. This file is the only change.
