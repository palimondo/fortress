<!-- Evidence of the index study of 2026-12-23: how INDEX.md grew from 2026-09-15 to 2026-12-23, what brought its lines, where the behaviour changed, and which cause each change has. Read at `83526ca76d`, 928 lines. The figures come from growth.py beside this file; growth.tsv holds one row for each day. -->

# How INDEX.md grew, and what drove it

## The answer

**The index grew almost in a straight line, by nine lines on a working day.** It has had 934 lines in 100 days and lost 6 of them. September had 18 launches of workers a day and December has 32, yet a day in December brings fewer lines, nine against twelve.

**There is no lasting spike.** I looked for one in two measures: the lines for each study, which stay between 1.5 and 2 in every period, and the lines for each launch of a worker. The second has one change that chance does not explain, and it goes down: from 5.8 lines for ten launches to 2.8, about 26 October.

**What looks like a spike is a burst, and bursts have come since the first week.** A burst is one study with several workers, each of whose reports gets its own line. Fifteen studies brought five or more such input lines each, together more than half of all input lines. They came under Fable 5.1, Opus 5.5, Fable 5.2 and Opus 5.6 as coordinator. Today's eight lines for the workflow study are one of them, neither the first nor the largest.

**A burst comes from the coordinator's briefs.** The brief names a file of its own for each worker, beside the result and not in an `evidence/` folder. Until 22 October the texts asked for just that: one line for each note.

**Since then two instructions of the coordinator skill pull against each other, and the one with a command wins.** `record.md` says that worker reports go into `evidence/` once the result is judged, and that only the result gets a line. The boot says: run `check-index.sh`, and add a line for each note that it reports. The check prints a list at every boot. The move has no command and no moment. On 17 December the coordinator read the rule at 07:36:14 and added eleven lines against it at 07:37:01, because the check listed them. On 19 December the same happened with ten.

**It is not the workers.** Of 242 lines that are only inputs of another note, 205 (85 %) stand for a file whose place the coordinator's brief named, or that the coordinator filed itself. The workers' skill has never mentioned evidence folders.

**It is not a model.** The rate halved in October under Opus 5.5 and under Fable 5.1 alike, by the same factor. The share of input lines under Opus 5.6 is 26 %, under Opus 5.5 28 %. Opus 5.6 has one day on record, so only a large difference would show.

**How sure.** Of the two catch-ups, the straight line and the ruling out of the models for the change in October: sure. Of the briefs as the source of the bursts: sure, it is counted. Of the two instructions as the reason why the rule of 22 October changed so little: fairly sure, since the same reader had both texts before it and followed the one with the command. Of the cause of the halving in October: half of it is the mix of launches, the rest I cannot name.

## 1. The timeline

`growth.tsv` has the 100 days: the model of the coordinating session, launches of workers, workflow stages, rungs and landings, lines added and removed, their kind, who wrote them, inputs among them, new studies, notes without a line at the day's end, and new `.md` files in folders that need none.

| | lines added | launches | rungs landed | a batch | probes | reviews | designs | process | pages, record files | by the coordinator | by a worker | not known |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 September, the first list | 46 | 11 | 0 | 0 | 0 | 40 | 6 | 0 | 0 | 46 | 0 | 0 |
| 16 to 30 September | 231 | 271 | 53 | 56 | 29 | 44 | 38 | 50 | 14 | 134 | 93 | 4 |
| October | 263 | 563 | 74 | 55 | 29 | 24 | 18 | 131 | 6 | 193 | 60 | 10 |
| November | 180 | 681 | 93 | 53 | 16 | 30 | 6 | 63 | 12 | 62 | 117 | 1 |
| 1 to 23 December | 214 | 726 | 85 | 31 | 27 | 61 | 11 | 78 | 6 | 71 | 141 | 2 |

- **No workflow stage wrote a line,** as far as the transcripts show. The stages write their reports into the ladder's folders, which need none.
- **Seven days had no work:** 1 October, 11, 12, 22, 26, 27 and 28 November.
- **Two catch-ups** hold a tenth of all lines: the first list of 15 September (`cc1dd66a49`, 46), and the 48 older notes that the new check found on 21 September (`2c837b175b`; the check is of 20 September, `29a8278774`). They are left out of every rate below.
- **Lines hardly ever leave.** One went on 18 September, four on 22 October, one on 19 December. Eight more went today at 04:43, after the tree that I read.
- **A third of the lines are about the process,** 322 of 934: the skills, the record, the post-mortems, the measuring of batches. October has the most, 131, half of that month.
- On a day with work the index gets 9.4 lines, with a deviation of 7.3.

## 2. The measures, and why these

**A day's lines measure how much was done.** So I set them against the work, in two ways.

- **Lines for each study.** A study is a folder, or a file name without its role and date (`study()` in the script). One question should end in one report, so this is the behaviour in question itself, and more work does not raise it.
- **Lines for ten launches.** A launch is a worker of the Agent tool or a headless session. It shows whether the same amount of delegated work leaves more lines. Its weakness: a launch that lands a branch or edits a page owes no report, so the mix of launches moves it.

And one judgement by reading: **the input lines**, those that the worker of `groups.md` found to be material of another note. I took its lists over line by line: 258 lines, and 46 reviews of batch records counted apart.

| from | launches | lines | for 10 launches | input lines, share | its 95 % range | lines for each study | its 95 % range | studies with one line |
|---|---|---|---|---|---|---|---|---|
| 16 September | 116 | 77 | 6.6 | 23 % | 4 to 40 | 2.00 | 1.21 to 3.14 | 81 % |
| 26 September | 297 | 188 | 6.3 | 28 % | 18 to 39 | 1.47 | 1.23 to 1.79 | 78 % |
| 10 October | 295 | 146 | 4.9 | 31 % | 16 to 45 | 1.81 | 1.33 to 2.43 | 77 % |
| 26 October | 457 | 149 | 3.3 | 36 % | 19 to 51 | 1.63 | 1.13 to 2.37 | 87 % |
| 16 November | 382 | 79 | 2.1 | 35 % | 21 to 50 | 1.45 | 1.09 to 2.00 | 82 % |
| 2 December | 694 | 201 | 2.9 | 22 % | 11 to 34 | 1.52 | 1.23 to 1.88 | 86 % |

The studies leave the climb batches out. The ranges come from drawing the studies again at random, 2,000 times. Every range overlaps every other: **neither the lines for each study nor the share of inputs has changed.** Four studies in five have one line, in every period. The rest is a few large ones.

**The search for a break** splits the days where the rate changes most, and asks how often shuffled days do as well.

| lines | strongest break | rate before and after | shuffles that do as well |
|---|---|---|---|
| all, whole time | 27 October | 5.8, then 2.8 | 0 of 1,000 |
| all, before it | 13 October | 6.5, then 4.7 | 221 |
| all, after it | 12 December | 2.6, then 3.4 | 774 |
| answers only, after 26 October | 6 December | 1.5, then 2.4 | 87 |
| inputs only, whole time | 22 October | 1.8, then 0.8 | 73 |

The variance of the days is four times that of chance, because of the bursts. So a change smaller than about a third does not show in a month.

## 3. The changes, each with its cause

### 3.1 From 26 September: a fixed set of lines for each batch and each design question

- **The change.** The records of climb batches 1 and 2 have one line each. From climb batch 6 on a batch has three as a rule: the record, the review before the launch, the review after the landing; and one more for each further run from 21b on. In the same week the design questions begin to cost two lines, a list of ways and a judgement: 11 lists and 19 judgements or verdicts between 26 September and 9 October, against 2 judgements before.
- **How clear.** Plain in the names, invisible in the rate: 6.6, then 6.3.
- **What came before.** Two rules in `protocol.md`, section 6, both on the curator's yes: gathering and judgement by two workers (`a0924cd6c2`, 20 September, 23:02), and a worker who lists every way before a choice reaches him (`38829a6368`, 25 September, 22:02). The review before a launch was his ask too ("reviewed by Fable and then we can go?", session fe616d40, 26 September, 19:03:44). The separate file with its own line came from the coordinator's brief: "write your reasons [...] into `explorations/coordinator/climb-batch-6-review.md`, and add one line for that note to `explorations/coordinator/INDEX.md`" (the same session, 19:36). Climb batch 4 had such a review on his word of 00:44 and no file for it.
- **The model.** The coordinator changed from Fable 5.1 to Opus 5.5 at 22:58 on 25 September, 56 minutes after the second rule. The rules were written before, under Fable 5.1, and they ask for the two workers by their words.
- **Cause:** the texts for the two workers; the coordinator's briefs for the two files. Fairly sure. Brief and model stay confounded for the second half.

### 3.2 About 26 October: half as many lines for each launch

- **The change.** 5.8 for ten launches before, 2.8 after, and it stayed. The one break that no shuffle matches.
- **The model is ruled out.** The record holds the comparison, since the models came back several times:

| coordinator | before 28 October | after |
|---|---|---|
| Opus 5.5 | 592 launches, 327 lines, 5.5 | 771, 208, 2.7 |
| Fable 5.1 | 121 launches, 75 lines, 6.2 | 309, 87, 2.8 |

- **About half of it is the mix.** Headless sessions, skill edits, page work and copies of the coordinator make notes in fewer than one launch in ten. They were 14 % of the launches before 26 October and 39 % after. Without them the rate falls from 6.7 to 4.6.
- **The rest.** Three things changed within six days: the rule on evidence folders (22 October, 23:47, `c24fcf50ac`), the boots without INDEX (from 27 October, 07:02, at first by his word each time), and the first long stretch with Fable 5.1 (28 October, 05:56). The rule is the only one whose words would lower the number. But it speaks of inputs, and the share of inputs did not fall after it: 31 %, then 36 % and 35 %. So its words do not explain the fall.
- **What the rule did do.** Files that a run makes by the dozen went into `evidence/` from the start: 120 for the audit of POSITIONS, 430 for the pass over the ledger, 157 for the post-mortem of 24 November. Without it the index would hold many more lines.
- **Cause:** the mix for about half, sure; the rest open.

### 3.3 On 2 December: who files the report, not how many there are

- **The change.** Of the launches for research (scouts, probes, reviews, by their descriptions), 8 of 76 made a note of their own from 16 November to 2 December, and 110 of 172 after. Fourteen of the 76 had made evidence files only; one of the 172 did.
- **What came before.** `delegating.md`, 2 December, 02:23 (`2a46ab298d`): "The worker commits and pushes its own report and work [...] so that no commit of its files costs your context." On 8 December, 20:40 to 21:14 (`a8bb299b2e` to `35815f5752`), after the curator's words of 20:04 and 20:11 that a worker writes its report to a file: "A probe, an analysis or a review writes its report to a file and commits it with its work." Neither says where an input goes.
- **The model.** Opus 5.5 coordinated from 30 November, 19:07, on both sides of the change, and also from 17 to 24 November, when 1 launch of 17 made a note. So the text and not the model.
- **Did it raise the lines?** From 2.1 to 2.9 for ten launches. Chance makes such a break easily (774 of 1,000 shuffles; for the answers alone, 87). Before, the coordinator saved the returned text and wrote the line; now the worker does. It is a likely push upwards that the numbers cannot confirm.
- **Cause of the change of hands:** the text, fairly sure. What stays confounded: the nights of 2 and 4 December, with their many small workers, began at the same time.

### 3.4 Small habits

- **The planners' probe notes,** ten lines from 2 to 24 November (climb batches 25 and 29 to 36). The brief of 2 November, 00:40, asked for "one INDEX line each for the record and NOTES.md". The briefs from climb batch 30 on asked for the record's line only, and the planners went on, as their neighbours had done. This is the one habit that the workers carried.
- **The closing reports of 29 October.** He asked at 22:38 to "close the postmortems by writing a final report". Five reports came, with five lines, and the input lines beside them stayed, about 40.

## 4. The bursts

The studies with five input lines or more, the two catch-ups left out. "At the check" means: later than the file, within 90 minutes of a run of `check-index.sh` by the same agent.

| study | days | lines | inputs | coordinator | whose choice the place was | the lines |
|---|---|---|---|---|---|---|
| post-mortem of 19 September | 20 to 23 September | 5, and 14 at the catch-up | 5, and 14 | Fable 5.1 | briefs, 4 | 4 by workers |
| sizes, `perf-probes/nat` | 21 to 25 September | 10 | 8 | Fable 5.1 | briefs, all | coordinator; 4 at the check |
| post-mortem of 29 September | 29 to 30 September | 12 | 11 | Opus 5.5 | briefs, 8 | 6 at the check |
| the designs of climb batch 10 | 3 October | 11 | 11 | Opus 5.5 | briefs, 10 | 7 at the check |
| the baseline interview | 12 October | 7 | 6 | Fable 5.1 | the coordinator's files | 6 at the check |
| the slices of FACTS | 13 October | 7 | 7 | Opus 5.5 | briefs, all | workers |
| the record test | 13 October, 24 November, 3 December | 16 | 15 | Opus 5.5, Fable 5.2 | 11 by the workers | 7 at the check |
| post-mortem of the Haiku window | 19 October | 5 | 5 | Opus 5.5 | the coordinator's files | 4 at the check |
| audit of POSITIONS | 21 to 22 October | 7 | 5 | Opus 5.5 | the coordinator's files | coordinator |
| post-mortem of 28 October | 28 October to 3 November | 10 | 9 | Fable 5.1 | the coordinator's files, 8 | 7 in one commit, for the check |
| post-mortem of the numerals | 9 to 10 November | 19 | 17 | Fable 5.1, Fable 5.2 | the coordinator's files | 12 in one commit |
| the record's regrowth | 24 November | 9 | 7 | Fable 5.2 | briefs, 7 | 5 by the coordinator |
| colliding JVM names | 17 December | 11 | 9 | Opus 5.5 | briefs, 10 | all 11 at the check |
| the week's review | 19 December | 9 | 6 | Opus 5.5 | briefs, 8 | all at the check |
| the workflow study | 23 December | 8 | 8 | Opus 5.6 | briefs, 7 | 7 by workers, as told |

Eight more have five lines or more with four inputs at most, by `groups.md`: the exclusion rule (8 lines), the prelude (6) and the foundations review (5) with four each; the program C5 (7) with two; the exit of phase 3 (5) with one; the compiler's debt of 22 December (5), the representation design (6) and the research items of 20 December (5) with none.

**Before and after the rule of 22 October.** Nine of the fifteen began in the 37 days before it, six in the 62 days after. For the same number of launches that is about a quarter as many. But the answers became rarer too, for the same work, so the share of inputs stayed where it was (section 2), and the rule cannot be told from what else changed in that week (3.2).

**Against the ordinary spread.** With the launches of the day taken into account, the days that stand out most, among those with ten launches or more, are 17 December (16 lines where 4 were to be expected), 9 November (23 for 8) and 31 October (15 for 6). 23 December has 11 where 6 were to be expected, within the ordinary spread.

**How the 242 input lines came.**

| | input lines | answers |
|---|---|---|
| a worker's file, its place named in the brief | 109 (45 %) | 330 (60 %) |
| the coordinator's file, named in a brief before | 27 (11 %) | 81 (15 %) |
| the coordinator's file | 69 (29 %) | 82 (15 %) |
| a worker's file, not named in its brief | 34 (14 %) | 36 (7 %) |
| not known | 3 | 23 |
| line written by the coordinator | 153 (63 %) | 287 (52 %) |
| line at the check, after the file | 75 (31 %) | 131 (24 %) |

**The two instructions, side by side.** The boot, `SKILL.md`, step 7, as it stood on 17 December: "Run `explorations/coordinator/check-index.sh | head -30`: it prints first the notes that lack an INDEX line. Add a line for each, without reading INDEX whole." The rule, `references/record.md`: "Move them there with `git mv` once the results are judged. Only the results file gets an INDEX line."

- **17 December.** The coordinator read `record.md` at 07:36:14, ran the check at 07:36:42, which listed 11 notes, all of one review, and appended the 11 lines by a loop at 07:37:01 (session fe616d40; `1a3cc164a6`). `RANKED.md`, the result, had been there since the night.
- **19 December.** The file was read at 00:06:30, the check ran at 00:07:37 and listed 10 notes, and the lines were committed at 00:07:58 (`42734f73fe`).
- **22 December.** Four briefs said "Do not edit INDEX.md", and the fifth, for the worker that joined them: "add to explorations/coordinator/INDEX.md the lines that explorations/coordinator/check-index.sh asks for in this folder" (07:40).
- **23 December.** The coordinator, asked at 04:18: "You're right about the rule, and it was already in the skill [...] I told each worker to add a line, so this study has 7 today" (04:18:53).

**When were files moved instead?** On his word on 21 October (13 notes; "so that we do not clog the index", 21:25), 22 October (25 notes; the coordinator had changed the check's script to let them pass), 30 November and today. Without his word on 4 December, when the check listed 581 notes, the files of two nights: "so the index check is useful again" (22:27:53). So the coordinator moved files by itself when the list was too long to answer with lines. Lists of 7, 10, 11 and 14 got lines.

**Do the briefs know the rule?** The share of briefs that name an evidence folder was 0 before 19 October, 11 % in the week of the rule, 41 % in the week of 26 October, 33 % in the week of 23 November, and 1 to 9 % in every other week since. Both peaks are studies with their evidence folder set up at the start: the foundations review and the post-mortem of 28 October, most of it under Fable 5.1, and the post-mortem of 24 November under Fable 5.2. Fable 5.1 did not do it for the post-mortem of 9 November. `record.md` was read at nearly every boot since 16 November, and the share did not rise.

## 5. What changed when

Models of the coordinating session, by the `model` field of its messages (`growth.py models` has each stretch): Fable 5.1 to 25 September, but for 17 and 18 September with Opus 5; Opus 5.5 to 28 October, but for 11 and 12 October with Fable 5.1 and 16 to 19 October with Haiku 5.5; Fable 5.1 to 7 November; both by turns to 10 November; Fable 5.2 to 17 November; Opus 5.5 to 24 November; Fable 5.2 to 30 November; Opus 5.5 to 12 December; mostly Fable 5 to 15 December; Opus 5.5 to 21 December; Opus 5.6 since 22 December, 06:22. The workers are Opus 5.5 in 69 % of the launches and in 75 % of the input lines that a worker made.

| when (UTC) | what | commit |
|---|---|---|
| 15 September, 22:36 | the index begins; the README: one line for each standalone note, searched before a fact is called absent | `cc1dd66a49` |
| 20 September, 14:34 | `check-index.sh`, with evidence folders among those that need no line | `29a8278774` |
| 20 September, 23:02, and 25 September, 22:02 | `protocol.md`: gathering and judgement by two workers; a worker who lists the ways | `a0924cd6c2`, `38829a6368` |
| 29 September, 21:40 | the boot runs the check and "gives every note it reports its line" | `9acc5ce338` |
| 4 October, 10:34 | the skills begin; the same step in the boot | `70736a81d1` |
| 8 October, 23:30 | the workers' skill: a note directly in `explorations/` or `explorations/reviews/` gets its line; unchanged since | `9a9c30d954` |
| 13 October, 19:22 | the coordinator skill written new: "Give each new note under `explorations/` one line in INDEX" | `7b434aae52` |
| 22 October, 23:47 | the rule on `evidence/` folders, in the coordinator's `record.md` only | `c24fcf50ac` |
| 27 October, 07:02 | his word: boot without INDEX, for that boot, and again on 28 October, 5 and 6 November; from 16 November the skill reads it whole only at his word | |
| 16 November, 23:03 to 23:09 | the boot reads `record.md` each time; "Add a line for each, without reading INDEX whole" | `8b16560989`, `a0535eb9a8` |
| 2 December, 02:23, and 8 December, 20:40 | a worker commits its own report; a probe, an analysis or a review writes a file | `2a46ab298d`, `a8bb299b2e` |

What the briefs said for each group since 11 November is in `briefs-from-2026-11-11.md`.

## 6. What stays confounded, and what would separate it

- **The models against the texts at the change of October:** separated, by the same model before and after.
- **Opus 5.6 against Opus 5.5:** 107 launches with 31 lines, against 180 with 64 in the stretch before. The ratio is 0.81, with a range of about 0.35 to 1.9. A month of launches would tell; so would the same three studies briefed by both, with the check's list given to each.
- **The rule on evidence folders against the mix and the boots without INDEX:** not separated. All three fall into six days.
- **The two instructions against habit:** 17 and 19 December show the order of reading and acting, not the reason. The test is cheap: let the check itself name the rule where a folder holds a results file and other notes, and see whether the next five studies with several workers still bring input lines. The model stays the same, and one text changes.
- **The boots that no longer read INDEX whole** took away the one reader who paid for its length. That could have let the inputs grow; their share did not, so I count it as no cause.

## 7. The limits of this count

- An agent is matched to a commit by the hash or the message in its transcript. 17 of the 934 lines found none.
- "Named in its brief" looks for the path or the file's own name in the launch, in the brief file that it opens, and in later messages to the worker.
- The kinds and the purposes of launches come from paths and descriptions, by patterns. I read the list of all lines, not the notes.
- A study by its folder or name misses studies whose files share neither. `groups.md` groups by the question; its input lines give the same picture.
- A gap in the transcripts would show as days with lines and no launches. There is one, 18 September, whose work ran in workflows.

## 8. To run it again

    python3 growth.py scan                       # the transcripts, once; a minute of processor time
    python3 growth.py days > growth.tsv          # this study's tree; --until HEAD for later days
    python3 growth.py periods                    # section 2; also models, breaks, routes, bursts, mix, briefs, lines
