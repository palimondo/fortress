# The committed scratch and its removal, 29 to 30 September 2026

## The days, before the account was opened

**What brought it up.** On the evening of 29 September the curator asked why batch 6.5b had cost so much, and saw that beside its small Fortress change it had committed 866 files with 46,000 lines: "Aren't these like scratch pads that the workers do along the way?" (13293f87-8ee1). The coordinator called it deliberate, since a report's claim cites the capture that proves it. It also counted that 583 of the files were named by nobody, and offered a milder rule: keep the captures that a report cites (966c4d7d-94a3). At 18:25 the curator refused that premise. The tool calls are in the transcripts, "so I don't need to keep those logs". A batch leaves the Fortress change, its report, and what goes to the ledger and the plan. He also asked for a cleaning pass (3dace6c8-399e). No batch was to run before the practice was changed.

**What was settled that evening.**
- The archaeology found that nobody had ever asked him whether to commit scratch. On 19 September he had asked "do we need the logs?", and the coordinator then made `.txt` the rule for captures, so that `.gitignore` could not catch them, without telling him (136cac02-aefc, e214166a-b5ff).
- Two reviews, one by Opus and one by Fable, agreed that the scratch goes. The coordinator recommended to keep it on the rungs' branches (3cb3b594-b0aa). He refused this too: a branch has the same discipline as `main`, and the transcripts are the archive (df0ea447-86ad). At 20:48 he said what stays: the Fortress change and its tests, the report, the ledger, FACTS and plan lines, and a script that others can reuse (d0e7a0da-0ec2).
- At 21:01 he doubted that the coordinator could tell a reusable script from scratch, and asked how it would decide (802a249f-3756). It answered: by a rule, not file by file. The first item of the rule was to keep "the files the live record cites" (06a15ffe-ed97). That was the premise he had refused at 18:25. He did not take it up, and gave his go for the night (c6fbca71-c015).

**The first cleaning.** An Opus worker did it beside batch 7b, by a brief in which naming a folder counts as citing each file in it. Commit `9269f7bd2` removed 4,366 files (11.7 MB) and kept 4,599, where about 7,000 removals had been expected. The coordinator reported the shortfall and its reason as plain facts (e3c18de6-769a).

**The correction in the morning.** At 05:05 the curator quoted that reason, called the premise faulty and wanted a Fable worker to find a better strategy (7de28828-5ed3). The coordinator paraphrased him in the brief and led with a question of its own. He asked whether his intent had been "lost in translation" (cd35a5bb-fac0). The first correction to the worker still held a rule by citation, only a narrower one (638782c9-5ca7). Then he had the coordinator state the goal of the cleanup from his words, and say whether the worker had been told enough (ee36e2da-763f). Only in doing this did it see the inversion: a file is kept or removed by its kind, and scratch goes even when a record cites it (362fe9f9-962b, a1900036-9a2f). He put the coordinator's miss down to its context of 627,000 tokens.

**The second cleaning.** The review counted at least 2,435 kept files that no live record names. It proposed the rule: keep the records and what a gate, a tool or a live briefing really reads; read a removed file from history by one command, stated once; rewrite no citation (f6fbc2db-421f, `cleanup-review.md`). At 05:32 he ordered it carried out by the same worker, with the batches' one-off scripts cut too, and with the size of a shallow clone measured before and after (07b88a36-c15e). The coordinator widened the scope from `compile-ladder/` to all of `explorations/` (7e2362e0-5a74). So the exploring era's files went too. The synthesis had left them alone as something he had asked to keep, and he had said at 18:25 that keeping them then "made perfect sense".

**What came of it.** 9,923 of 11,006 files went, 173 MB. A shallow clone's checkout fell from 329 to 127 MB, and its `.git` from 100 to 54 MB (b690e188-e720). The branch waited for batch 7b, since its briefings read three of the captures, and was merged at 08:12 (`d2d5e83a8`). Batch 7b, under the new practice, committed 18 files under `explorations/` (9dd08311-b8fb). Fetching the jars at build time stayed an open idea (ee9701c9-cfef).

**What the days did not see.** The cleaning took things that were in use:
- The microGPT check programs read their inputs from `apl/reference/dzaima/`. The worker had looked for paths that scripts read, not for those that Fortress programs read. The folder stood among the "judgement calls" of the report, without a word that something read it, and nobody took it up. Batch 8 met it on 2 October (row 576, `8caa42acd`).
- The README's figure and 104 images that kept documents show were gone until 12 October, when the curator saw the hole in the README: "What?!? Why? We should restore it" (6d8d532e-d2fa, 6bcabb6e-47a0, a2380ce5-7ecf). "Nobody checked the kept documents for broken images afterwards."

**What I would tell a successor.** Ask what a file is and who opens it, not who mentions it. Before removing, search for readers of every sort: scripts, Fortress programs, and images in kept documents. Give the worker his words, and state the goal before the rule. A result far from the estimate is a sign that the rule is wrong.

## The account held against the days

I read the account only after the part above was saved. Where the two differed I went back to the sources.

**1. It recommends the search that failed, and does not say that it failed.** This weighs most.
- Method 2 says that the lists come from "a search for the paths that programs open". The worker's `build-lists.sh` names its readers: the workflow scripts, the coordinator's tools, the gate's ladder tools and the manifests. It kept the microGPT programs, but did not look into them for the files that they open.
- They open `apl/reference/dzaima/docs.txt` and `w/*.txt`. From the merge until batch 8 on 2 October, neither microGPT check could run from the tree (row 576, restored in `8caa42acd`).
- The account comes close. Under `open` it says that no program was run on the cleaned tree, and names this folder. But it calls it "an APL implementation kept for reference", so a reader takes the loss for harmless.
- The README's figure, the rest of `explorations/fortify/` and 104 images that kept documents show were lost too. They came back on 12 October (a2380ce5-7ecf, `34e0e42ed`, `85ca08ab9`). The account has nothing of this.
- Both came after the episode's last day. But they are the outcome of its method, and one sentence each would do. Somebody who follows the method as it stands breaks the same things again.

**2. It gives the curator a decision that the coordinator took.** "The curator had it applied to all of `explorations/`" is wrong. His message of 05:32 speaks of the batches' files and of a small shallow clone (07b88a36-c15e). The scope "across all of `explorations/`" is in the coordinator's answer (7e2362e0-5a74). He was told and did not object. Still, he had said on the evening before that keeping the files made perfect sense while Fortress was being explored (3dace6c8-399e), and the synthesis had left the older folders alone for that reason. The README's figure was lost through this widening. A reader who takes the scope for his word will not ask him the next time.

**3. It tells too weakly that the first rule had already been refused.** At 17:58 the coordinator had offered to commit only what a report cites, and at 18:25 the curator refused. At 21:02 the coordinator put "the files the live record cites" to him as the first item of its rule. The account says only that he wanted the results alone committed, and that nobody noticed the contradiction. It leaves out that he had answered this very idea, and that the rule stood before him once more late in the evening, before he gave his go. The lesson for a coordinator is lost with it: a refused idea came back in the shape of a rule.

**4. It does not say how the scratch got there, or that it stopped.** There is no word of the 866 files of batch 6.5b, which brought the topic up, or of the `.txt` rule that got round `.gitignore`. Nor does it say that batch 7b committed 18 files under the new practice. Another account may hold the practice itself, but one sentence is needed here, since a cleaning lasts only if the source is closed. Somebody who was there would look for the 866 files first.

**5. A smaller fault.** "The records of the batches named nearly every place somewhere" goes too far, since the first cleaning did remove 4,366 of 8,965 files. It was the rungs' own reports that named their whole `probes/` folders, and the worker expressly did not count those.

**What it has better than my page.**
- The method is in steps that can be followed: explicit lists, one commit for each folder, a branch while a batch runs, the three files put back and later removed.
- It gives the command that finds a removed file, and says why it names no commit.
- It says that the full history keeps its 2.8 GB, and which plan would change that.
- `first_try` tells the three messages to the Fable worker exactly, and shows how the curator got the coordinator to see its own mistake.
- The reason under `why` is put well: ask who opens a file, not who names it.

Nothing in it is foreign to these days' matter. The counts and sizes that I checked are right.

## Verdict

**Would somebody who was there find the days again?** Mostly. The night's cleaning, the wrong premise, the three messages and the second cleaning are there and in the right order. The beginning is missing: the 866 files, and his refusal at 18:25. The widening to all of `explorations/` stands under the wrong name.

**What would somebody with the like work do differently because of it?** They would sort by kind and not by citation, build the lists with a script, work on a branch, leave the records as they are, and give a worker the curator's own words with the goal. All that is gain. But they would search only scripts for readers, would not check the images in kept documents, and would take a scope as wide as this one for ordered. So they would repeat the damage that this cleaning did.

**Grade: 3.** With the outcome told, method 2 corrected and the scope given to the coordinator, it would be a 4 or better.

**What in the way it is built brought this about.** As far as I can see:
- The account ends with the last message of its days. What the method did later was found on 2 and 12 October, outside that frame. The field `open` could only suspect it.
- The field `method` turns what was done into advice, and nothing asks whether it held. So the worker's own statement of what it searched became a rule, in wider words than the worker had used.
- The references under `worked` name only the report and the landing message, not the two messages in which the scope was set. So the wrong attribution did not show.
