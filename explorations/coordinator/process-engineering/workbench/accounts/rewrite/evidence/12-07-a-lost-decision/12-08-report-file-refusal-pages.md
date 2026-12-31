# The reports of workers: who writes them into a file, with which tool, who commits them (8 December 2026)

## The day, from the talk

**Before the talk on it.** Twice in the afternoon a worker launched with the Agent tool came back with the words "Subagents should return findings as text, not write report files", and its report in its last message. The coordinator wrote both reports into files itself, and had a rule put into the coordinator skill (16:51 UTC, `06a75965cd`, widened at 16:57 by a cold read, `979ac74797`): such a worker writes no report file, and the coordinator saves the report. The curator heard of it in one clause of a longer message (96f13ae0, 17:11). The rule rested on the two refusals of that day.

**Who commits.** From 17:35 to 17:59 the curator worked on another bullet of the same list, change 102, on its wording. Its rule already stood: the worker commits and pushes its own report and work. He rejected four versions of the reason. "The commit stays out of your context" was too thin, and "workers work for you" was wrong too, since it is "not about the role" (d4485b68, 03a47434): pushing commits is "the lowest of menial work" and "only creates space for failures". He had a fresh Opus worker write it from his exact words (86bbb1d3; landed `23e7e0ead3`, 0c93528b). So by 18:00 two bullets stood one under the other in the skill, and they contradicted each other. Nobody noticed.

**What brought it up.** At 19:49 the coordinator saved the C5 report from its worker's last message. At 19:59 it told the curator that the next worker, on Fable, would also report in its final message (0d3899e0). He answered at 20:04 (5e1a945b): the worker should write the report to a file, the final message is a short version for the two of them, and "It should commit." The coordinator passed this on, said that it had made the opposite a rule, and named the shell as the way if the refusal came again (457ca95c).

**The cause.** At 20:11 (a8d64485) he said that sub-agents had always written reports, that the skill must be corrected at once, and that he did not recall the refusal as a problem: do a limited archaeology, and find the root cause. The coordinator gave all of it to one Opus worker. He stopped that (0ad7b500): evidence is work for Sonnet, and Opus turns it into a report. The Opus worker was stopped after 80 seconds, a Sonnet scout gathered, and an Opus session analysed (4d5cce71). The result (30f038ee; `process-engineering/evidence/report-file-refusal-2026-12-08.md` and `process-engineering/report-file-refusal-2026-12-08.md`):

- The refusal is built into Claude Code's Write tool. It meets every subagent, from the Agent tool or a Workflow, that writes a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case. It was 186 of 186 since 20 September. Main sessions and headless sessions are not refused, nor is any other name (`record.md`), nor the same file written with Bash (257 times).
- He was right that workers had always written reports, and wrong that the refusal was rare. He had not seen it, because the reports arrived all the same. The batch script had told its workers since 31 October to write with a Bash heredoc. The new rule of the afternoon knew nothing of that, though it stood in the batch's manual.

**The wrong turn.** The analyst judged that a Bash write goes around a guard that Claude Code sets on purpose, and recommended headless sessions. The coordinator took this over, although it had itself offered the shell half an hour before. It told the Fable worker to stay inside the guard, and landed a rule: run such a worker as a headless session, and never write the file with Bash (`6e351247cd`, `a8bb299b2e`, 20:35 to 20:42). It called that "your rule" (00eb151e, 40c35383). For the batch, whose workers cannot be headless, it put a choice to the curator in five messages within twenty minutes, and recommended that the skeptic write the file in place of the worker (00eb151e, f4578189, 40c35383, e08d8ed9, aa67ab63).

**The decision.** At 20:55 (19d7a7c6): "We should tell workers to write the report using bash and avoid the write tools limitations. Fuck that shit. ... You telling workers to write through bash is the correct move." Four minutes later the rule was replaced (`98e73c075d`, `37a4cd1010`; 33fe9567): the worker writes with `cat > <file> <<'EOF'`, the quotes keep backticks and `$` whole, a refusal by the Write tool is not a refusal of permission and so does not forbid Bash, and only if Bash fails too does the whole report go into the final message.

**What followed from it.**

- He asked whether "your rule ... runs as a headless session" was anything he had said (cea357f8). The coordinator owned that it was not: the file, the short message and the commit were his, the headless session was the analyst's (0140cddb).
- He called "whose report the record keeps" a Claudism (4eda2826). The bullet became "A probe, an analysis or a review writes its report to a file and commits it with its work" (`35815f5752`, ea009815). At 21:29 he passed the change on its page (318dde48).
- He read that the batch's skeptic writes the worker's report, and asked whether that can go (70dc09e6). What was left was a fallback: each worker also returned both texts whole in its result. The coordinator wanted to remove it after the first run of climb batch 39, for fear of breaking a landing overnight (54e9529d). "Why not now? We haven't launched the batch yet." (4d119921, 21:39). It was gone by 22:00 (`346449d185`, a8b519b8). A rung whose branch lacks `REPORT.md` or `record.md` now runs again, at most three times in all.

**What came of it.** The four rungs of climb batch 39's first run landed that night, each with its `REPORT.md`. The rule stands today in both skills: `fortress-repo`, `references/records.md`, and `coordinator`, `references/delegating.md`.

**What I would tell a colleague.** Have every worker write its report with a Bash heredoc, commit it and send a short message. When the tool refuses something, count how often it did before and look how the batch already handles it, before you make a rule. A limit of the tool does not outweigh what the curator asked for. And do not call your own means his rule.

# The account against the day

The account is `accounts/episodes/12-08-report-file-refusal.yaml`. I opened it after the text above was saved. No sentence of my page above was changed since.

## What it lacks

1. **How the topic came up, and what the curator asked for.** The account goes from the afternoon's rule to "The curator learned of the rule that evening". The curator's message of 20:04 (5e1a945b) stands in `from`, but the text never tells it. In it he saw that the Fable worker was to report "everything" in its final message, called that wrong, and asked for a file, a short message "for you and me", and a commit. That was before the coordinator told him of its rule. Under `first_try` the account speaks of "what the curator had asked", and the reader has not been told what that was or when. Somebody who was there misses the start of the evening. Somebody who was not there does not see that the demand was about how workers report, and that the refusal was only what stood in its way.

2. **That the right way was already chosen, and then given up.** At 20:05 the coordinator told the curator, and the Fable worker, to write with the shell if the Write tool refuses (457ca95c). At 20:32 it told the same worker not to go around the guard, and at 20:55 to use Bash after all. The account presents the ban on the shell as an addition to a first correction, so the turn cannot be seen: an analyst's scruple about a guard outweighed a request that the coordinator had already met. This is the part of the day with the most to teach, and the account does not say it.

3. **Why the curator decided for Bash.** The account says only that he "refused both the headless sessions and the second worker". His words were that workers should "avoid the write tools limitations", and that the coordinator's earlier telling workers to write through Bash "is the correct move". From them a reader can take the general point: a limit of the tool is not a rule of his, and does not outweigh what he asks for. Without them the reader gets one ruling on one file name.

4. **Who commits, and why.** The topic names it, and the account has one clause, that a rule beside the wrong one says that a worker commits its own report. The same afternoon the curator spent 25 minutes and five comments on the reason in that very rule (change 102, 17:35 to 17:59): committing is the most menial part of the delegated work, it wastes the coordinator's context and only adds steps that can fail. That reason is what made the saving of reports by the coordinator wrong. The account gives the half about context, as its own finding. If another account tells of change 102, a pointer is enough. I did not look, since the other accounts were not mine to open.

5. **That the rule held.** The four rungs of the batch that ran that night each landed with a `REPORT.md`, the first run without the fallback. `worked` stops at the script's checks, which is weaker evidence than what was there to be had.

## What it has wrong

1. **When the curator learned of the rule.** It was told to him at 17:11, in one clause of a longer message (96f13ae0), which the account itself cites under `matter`. In the evening he learned of the rule's reason and that it went against him. The error is small, but it hides something of use: he was told, and it passed him by, because it was one clause among three changes.

2. **The last sentence, under `open`.** "Nobody would learn of it before a report is missing" goes against the account's own `method`. By step 3, a worker whose Bash write fails puts the whole report into its final message and says so. By step 4, a batch finds a missing file at once and runs the worker again. The risk that a later version also refuses the shell is real, and the analysis names it. The consequence is not.

3. **"It passed a cold read and landed."** The cold read raised 11 points, all were fixed, and the fixed text landed with no second read (485c1355). The sentence is not false, but the interest lies elsewhere: a cold read checks whether a rule reads clearly, and this one let through a rule that the curator had never asked for.

The rest that I checked is right: 186 of 186, 257, the 15 similar names, 9 and 31 October, 12 minutes and 0.2M tokens for the scout, the commits, the worker IDs, the three attempts, and the Fable worker's heredoc at 20:59.

## What it has that is not of this matter

Nothing of weight. The scout's method (`method` 1 and 2) is told at more length than a later reader needs, but it shows how to count a refusal over all transcripts, and that is reusable.

## What it has better than mine

- It says why nobody had noticed for eleven weeks, with the script's wrong reason ("four workers of one batch") as a link in the chain. I have the fact and not the link.
- It explains "subagent" and "headless session" in place, so that a reader without the background can follow. My page uses both without a word.
- It says why the wrong rule was wrong in itself: "It took what the message says for the reason, and nobody looked for earlier cases or for what the batch script did about them." That is the best sentence of the account.
- It gives the cost of the scout, and the full rule as it was at the end, ready to be used.

## The three things

**Would somebody who was there find the day again?** Mostly. The refusal, the count, the wrong rule, the headless detour, the words put into the curator's mouth, Sonnet before Opus, and the script made simpler before the launch are all there, and in the right order. They would miss the message that began the evening, the curator's own voice in the decision, and that the coordinator had first said the right thing.

**What would somebody with the like work do differently because of it?** They would brief a worker to write its report with a quoted heredoc, commit it and send a short message. When a tool refuses something, they would count the earlier cases over the transcripts and look at how the batch handles it before making a rule. They would probably not learn to put the curator's request above a scruple about a tool's guard, since the account reports that ruling without its reason. They could still repeat the detour with the next guard.

**Grade: 4.** It is accurate and usable, and the changes needed are few: one or two sentences on the message of 20:04, one on the shell being offered and withdrawn, his reason in his words, a corrected `open`, and the landing of the batch under `worked`.

**What in its build brought the faults about.** The fields ask for `matter`, `wrong`, `why`, `first_try` and `method`, that is, for a defect and its repair. The refusal fits this well, so it became the subject. A request by the curator that starts a matter has no field, so it fell between `matter` and `wrong` and is left in the citations only. `first_try` holds one wrong attempt, so a right step that was taken back before it has no place either. `open` seems to ask for a remaining risk, and one was supplied without a look back at the steps above it.
