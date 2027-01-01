# 26 September: workers commit and push their own files, and the permission check refuses them

## The days, before the account was opened

**What brought it up.** In the night batch 4 was running, and beside it two workers that the coordinator had launched by hand: S1 (how the specification marks a change) and S2 (what becomes of the examples that a rule refuses). Both briefs said "Commit nothing". The platform's stop hook therefore kept reminding the coordinator of uncommitted files. At 01:52 the curator ordered: "Workers should be committing themselves as they go, focused their files only. Protects against container failures and stops from harness bothering you about uncommitted files, that you are hiding under `.` replies" (f8677d2d), and asked whether that was not already a standing protocol (8b21b13a).

**The rule.** Within a minute the coordinator sent it to both running workers (b91eef26, 14a4be90) and wrote it into protocol § 5 and POSITIONS (commit `45570dc0a4`, eeabe7da). A worker commits only the paths it wrote, in one command, and pushes `main` and the container branch. Before a push it checks that `git log origin/main..main` lists only its own commits, because a batch's gather commits to the same local `main` before its gate has passed. To the curator's question it answered: yes in essence. Batch agents had pushed to their own `wip/` branches since his yes of 18 September. "Commit nothing" for the workers launched by hand stood nowhere in his words; the coordinator had carried its own practice across compactions as if it were his (0e2c6f5a).

**The refusals of the night.** The automatic check gave the same reason each time, "[Modify Shared Resources]".
- 01:54, S1: its commit `9e288c508` went through, its `git push origin main` was refused (b4d7c15e). It stopped and tried no other way.
- 02:13, S2: its `git add` and `git commit` of its own folder were refused (d2a7536a), and 14 seconds later a harmless run of two probes as well (9e0968f4). It finished its note with 8 of 22 probes not run.

Both workers had the permission only from a message of the coordinator's that changed their brief.

**What was done until noon.** The coordinator did not push S1's commit for the worker, and held its own pushes too, since any push of `main` would have carried it. It asked that workers commit and it pushes (5c85a39c), and asked again, wider, at 02:26 (46818c0b). The curator answered in the morning: "(a), push" for batch 4, which took S1's note along (583918f3), and "Also push everything to main" (a548270e). The coordinator took this as standing: it commits and pushes whatever a worker is refused (bb46f029). The briefs of that morning said "commit your file as you go, do not push", and these commits went through. The curator ordered the 8 probes run (1a96a0ef); the coordinator ran them itself, and found a fault in the probe runner on the way (f2e9ef73). Protocol § 5 went on saying that workers push.

**Noon.** At 12:28 the coordinator launched a Fable worker whose brief told it to push to `main`. Now the launch itself was refused (8142af4b). It proposed the same worker with its files in the scratchpad and nothing committed, said that this broke the morning's rule and risked the work, and named a permission rule in the settings as the other way. The curator: "I'm giving explicit permission to push. Tell the auto classifier to fuck off." (47f11702). The coordinator put his words, quoted and dated, into the brief and launched again at 12:35. It went through (0322ee9b), and the worker pushed its own judgement (`d53bd8d452`, 13:19).

**What came of it.** The later briefs of that day say that he has authorized the push, or "you have explicit permission", and carry the check of `origin/main..main`. Those workers pushed without a refusal. The check also did its work: the Fable worker of the afternoon (a62ff461) withheld its push, because a commit of batch 5's gather lay on local `main`. No permission rule was set that day. That his quoted words made the difference is likely, but nobody tested it.

**For whoever takes over.** Put the curator's own words, with the date, into the brief from the start when a worker is to push. A rule that reaches a running worker only by the coordinator's message may not count for the check. After one refusal the next harmless call can be refused too. A commit that a worker leaves behind on local `main` stops everybody's pushes until the curator answers, here for five hours.

## The account held against the days

The account is `09-26-refused-pushes.yaml`. Only its part about 26 September was held against the sources; 17 and 19 October were not checked. Its facts about the 26th are nearly all right. Checked in the transcripts: the two refusals of the night and their only reason, the order to commit that came while the workers ran, the coordinator's pushes held from 01:54 to 07:11, and the two launches of noon, whose briefs differ in exactly the one addition that the account describes.

**A correction to my own page.** I wrote that the later briefs of the day say that the curator has authorized the push. Three of them do not: those of 17:56, 18:10 and 18:34 give only the push commands. All three launches passed, and the workers pushed.

**What it lacks, the weightiest first.**

1. **The order itself as an event.** The heading of this part names "the curator's order that workers commit and push their own files". The account has it only as "the curator's standing order", as if it had always been there. It was given at 01:52 of that night, against the coordinator's practice of briefing "Commit nothing", and the first refusal came two minutes after the coordinator had sent it on. The coordinator admitted that the practice stood nowhere in the curator's words and that it had carried it across compactions as if it were theirs (0e2c6f5a). Who was there misses the start of the story. Who was not there does not learn why the two briefs said "Commit nothing", nor that one's own habit can pass for the curator's rule.
2. **The arrangement that held from morning to noon.** After 07:14 the coordinator briefed every worker to commit its own files and not to push, and pushed for them (bb46f029). Thirteen workers were launched so between 07:12 and 10:28, and the check refused none of them a commit. This is the way that is proven to work without any permission, and the account does not name it. It also explains the refusal of noon: that launch was the first whose brief gave push commands.
3. **The check before a push.** A worker pushes only if `git log origin/main..main` lists nothing but its own commits, since a batch's gather puts commits on the local `main` before its gate has passed. This was the coordinator's condition on the order from the first minute, and the briefs still carried it in the evening. In the afternoon it kept a worker from publishing a commit of batch 5 (a62ff46123199281d). Somebody who copies only the push commands out of this account leaves the safeguard out.

**What it has wrong or puts too strongly.**

4. "And then all further runs of its test programs": the check refused one command, which would have run two programs (9e0968f4). The worker then tried no other, so 8 stayed not run. The refusal text itself tells a worker not to pursue the same outcome by another way. The difference matters to a reader who wants to know what the check does and what a worker makes of it.
5. "Later ones gave only the commands, and that was enough": such briefs passed already at 17:56, 18:10 and 18:34, before the five with the words of permission, which date from 19:01 to 19:59. So the words in the brief were not needed that evening. The curator's sentence stood in the talk by then. The account's caution under `worked` is right, and this would strengthen it.
6. Under `why` it passes on the coordinator's guess that the check objected to a push to `main` while a batch runs. Two launches with push commands passed while a batch ran: that of 12:35, and that of 27 September 03:17, whose brief had no words of permission. So a running batch alone does not bring the refusal about. The account could say so.
7. "On the curator's word to push everything … it ran the 8 programs itself" joins two orders. The programs were run on a separate word of the curator's at 07:31 (1a96a0ef), which `from` does not list. `phases` names 25 and 52 and leaves out 22, in which the night and the morning lie. Both are small, but a reader who looks for the night by the phase does not find it.

**What is not of these days' matter.** About half of the text is of 17 and 19 October. It belongs to the account's own topic, but it splits the 26th over `wrong`, `why`, `done` and `worked`, with October between the pieces.

**What it has better than my page.** It compares the two launches word for word. It sees that the workers of the night had the permission only from a message while they ran, and sets that beside the later cases. It follows the permission to its loss, when the clean-up of POSITIONS on 27 September took the entry out (`892687076f`, confirmed), and to the allow rules that ended the matter. It says plainly what one case does not prove. For a reader months later the end, the whole commands in `.claude/settings.json`, is worth more than anything of the 26th.

## The three answers

**Would somebody who was there find the days again?** The refusals, the five hours and the noon, yes. The beginning, no: the curator's order in the night, the coordinator's admission, and the working arrangement of the morning are missing.

**What would somebody with the like work do differently because of it?** They would put the curator's permission with its date into the brief, would not count on a rule sent to a running worker, and would look for the allow rules in the settings. They would not learn that "commit, and I push" works without a permission, and not that a worker must look at `origin/main..main` first.

**Grade: 3 of 5.** True and careful, but it tells the refusals and not the order that they met.

**What in its build brought this about.** The account is cut by a fault, the refused push, across four weeks, and sorted into fields by kind (`wrong`, `why`, `done`, `worked`). What was not a refusal had no field: the order became background in `matter`, and the quiet arrangement that worked fell out because nothing went wrong in it. Told in order of time, with the 26th as one piece from 01:52 to the evening, both would have had their place.
