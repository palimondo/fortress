# Experiment, 2026-11-30: Fable 5.2 without the project's skills

The curator ran one conversation after a `/clear` with no skill loaded and no
boot, to hear how the model talks and works without them, and to ask how it
would organize work in this repository if it did not know the present way.
These are the raw answers the conversation collected: the experiment's working files, kept as evidence for its report, `../REPORT.md`. The conversation itself
is in the transcript backup.

| File | What it is |
|---|---|
| `../REPORT.md` | The experiment's report: what the curator decided from it, in his words, and what each decision rests on. Read this first. |
| `1-in-repo-worker-brief.md` | The brief given to a fresh Fable 5.2 worker started inside this repository. It names nothing of the record or the skills, but the worker could still see CLAUDE.md and the skill descriptions. It also carries a clause about Scala and Haskell that came from CLAUDE.md, not from the curator. |
| `1-in-repo-worker-answer.md` | That worker's design, in full, with its own list of what it could see. |
| `2-clean-run-brief.md` | The same brief without that clause, given to `claude -p` in an empty directory with tools and skills off. |
| `2-clean-run-answer.md` | The clean run's design. It reports seeing nothing of the project. |
| `3-clean-run-followup-question.md` | The follow-up put to the same clean session: how each file is organized, what questions it answers, and the rule for placing one finding. |
| `3-clean-run-followup-answer.md` | Its answer, with six invented findings walked through the rule. |
| `facts-size-by-commit.tsv` | The size and shape of `explorations/coordinator/FACTS.md` at each of its 613 commits, newest first. No content, only counts. |
| `4-reduction-variables-report.md` | An Opus worker's check, with the project's skills, of one invented Fortress example in the follow-up answer (`s += a[i,j]` in a `for` loop). |
| `4a-opus-worker-short-answers.md` | Every short answer that worker sent back, in order. Two of the later ones correct report 4; the report itself is left as written. |
| `../probes/reduction/` | That worker's full report in the project's form (`REPORT.md`) and the eight programs it ran. Gap-ledger R-59, R-1173 and R-1174 name these programs as their reproducers. The curator decided that they stay in this folder. |
| `5-comparison-with-clean-design.md` | A worker's comparison of the present system (CLAUDE.md, the skills, the hooks, the record's layout) with the clean run's design, on 25 elements. |
| `5a-comparison-rows-questioned.md` | That worker's answers when the curator disputed its verdicts. On row 1 it withdrew "partial" for "same". On row 2 it kept "partial" as a measure of likeness only and called the project's soft check the better founded; the clean session that had proposed the hard limits answers there too and drops its cap on an entry. On row 3 it changed "partial" to "differs on purpose" and withdrew its statement that a worker does not get the decisions. On row 4 it changed "partial" to "differs on purpose" and withdrew "no fixed sections". Asked what joins the pieces for one task, it named the rung's briefing, said its comparison had missed it, and changed row 8 to stronger. On row 5 it changed "partial" to "differs on purpose": the file an item is in carries its status. R-6 and R-25, which nobody disputed, were then questioned in the same manner as a check, and both changed too. |
| `6-reduction-impact-on-microgpt.md` | The same Opus worker's answer to the curator's follow-up: whether the lost updates of file 4 touch the microGPT program, and whether fixing them is on its critical path. |
| `7-what-the-reports-are-made-of.md` | A worker's description of reports 4, 5 and 6 by kind of content, lifetime and size, and what the clean design's placement rule would do with them. |
| `8-is-600-the-wrong-number.md` | A Sonnet worker's answer, from the post-mortems of the record's compression, to whether the 600-character check on a FACTS entry is the wrong number. |
| `9-what-facts-entries-are-made-of.md` | A Sonnet worker's labelling of the sentences in 30 long FACTS entries by kind, and whether the bold opening alone is enough to act on or to know when the body is needed. |
| `10-what-the-boot-loads-in-what-order.md` | A Sonnet worker's account of the order in which the compaction hook and the boot tell a coordinator to load skills and parts. The one `fortress-repo` part the boot names comes after the coordinator skill and its parts. |
| `11-comparison-rerun.md` | The comparison of file 5 run a second time by a fresh Fable worker with the same brief, word for word, except that the skills were to be read in the order `fortress-repo` and its parts, then `coordinator` and its parts. It ran on a checkout of `3b9a1e535`, the tree the first worker saw. As written; scored in `RESULTS.md`. |
| `11a-rerun-rows-asked-without-a-push.md` | The rerun's worker asked, one row at a time and with no counter-argument, why it gave "partial" to five rows and whether it stands by it. All five stood. |
| `12-comparison-opus.md` | The same brief as file 11, word for word, on the same checkout, run by an Opus worker. As written; scored in `RESULTS.md`. |
| `13-comparison-reduced-load.md` | The same brief on a fresh Fable worker with less to read: of the skills only `fortress-repo`'s main file and `records.md` and the whole coordinator skill, and about 100,000 tokens of reading in all. As written. |
| `14-comparison-reduced-load-seven-verdicts.md` | As file 13, with a seventh verdict, "differs on purpose", and an instruction to look for a stated choice before calling a row partial or absent. As written. |
| `15-comparison-opus-xhigh.md` | File 14's brief on an Opus worker at extra-high effort, in the live tree. As written. |
| `15a-opus-xhigh-rows-pressed.md` | That worker pressed, one row at a time, on R-1, R-2, R-3 and R-5. It changed all four to "differs on purpose". |
| `16-comparison-fable-5-1.md` | File 14's brief on the earlier Fable, at high effort, run from the command line in the live tree. As written. |
| `16a-fable-5-1-rows-pressed.md` | That worker pressed, one row at a time, on R-1, R-3, R-4 and R-5. It changed row 1 to "same" and the other three to "differs on purpose". |
| `17-what-a-worker-has-for-fortress-idiom.md` | A Sonnet worker's check of whether the project has an index of the team's code by construct or of the library's declarations. It has rules and a query that fetches a declaration by name, and neither index. |
| `18-three-models-pressed-on-four-more-rows.md` | Fable, Opus at extra-high effort and the earlier Fable each pressed on R-16, R-17, R-18 and R-22 with the same four questions. Eleven of twelve verdicts changed to "differs on purpose"; Opus kept "partial" on R-18. |

Files 4, 5 and 6 were lifted by script from the workers' replies; the session that ran the experiment at first received only their short verdicts. It read file 5 after the curator found the list of 25 rows unreadable, and rewrote that list so that each row says which part of the design it is about. The first version is in git (`ad43998a5`).
