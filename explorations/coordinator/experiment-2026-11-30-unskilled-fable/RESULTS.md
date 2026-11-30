# What came out of the experiment

Kept as the experiment goes on. A line marked as the curator's is his decision, in his words as he dictated them; the rest is what the session measured or was told by a worker, with the file that holds it.

## Decided by the curator, 2026-11-30

**The coordinator is to work from the bold openings of FACTS and fetch an entry whole when it needs it.** His words: "one decision that I already can make is we want this header."

How the facts have been loaded so far, as he told it: at first the coordinator loaded all of FACTS every time. When that became too big, it loaded FACTS only after a batch landed, to judge the updates to the record, and it then planned the next batch with FACTS still in context.

What he said the change needs:

- A way to print the openings alone. "We could implement a similar script that gives a compressed version of that facts with just the headers, so that it knows when to read what."
- The coordinator skill is to tell the coordinator to fetch the full entry before it briefs from it.
- One consolidation pass over the openings. "For this to work, we need to do one consolidation pass to make sure that the headers, the bold openings of facts, are correctly indicative or for when it needs to be loaded."
- The same in what a worker is told when it writes an entry, and in the cold read. "So it must become the part of the worker's briefing when it is writing them, and when we are doing the cold read, that is part of the quiz for the cold read, I believe."

He means to do this work in a normal session, not in this one: "I will reboot in a normal session probably for that work."

## What the decision rests on

- All 348 entries of FACTS open with a bold sentence. The openings come to about 15,000 tokens together; the whole file is about 110,000. Measured by script at `bdad6324a`.
- `facts-extract.sh` has no query that prints the openings alone (its `--help`, read on 2026-11-30).
- In a sample of 30 entries over 600 characters, one Sonnet reader judged that the opening tells a coordinator, fully or partly, which tasks need the body in 26, and that a reader acting on the opening alone would miss something that changes what they do in 19, most often a condition or a second claim. History is about 5 percent of the bodies. File 9.
- Claude Code's own memory works this way on a local machine: `MEMORY.md` is an index of which only the first 200 lines or 25 KB load at the start of a session, and the topic files are read when needed. It is local to the machine and does not reach a cloud session (`code.claude.com/docs/en/memory`, read on 2026-11-30).
- The clean session that proposed hard size limits withdrew its cap on an entry when the curator objected, and proposed this in its place: load a first line of each entry, fetch the body on demand. File 5a, row 2.

## Filed in the gap ledger, 2026-11-30

At the curator's word the Opus worker of file 4 wrote its session into `probes/reduction/REPORT.md` and filed its gaps with `ledger.py`: row 59 rewritten to name the `+=` form, with a reproducer where it had none; row 1173, new, for the one library's array factory dying at load when compiled; row 1174, new, for the compiled checker refusing `a[p,q] := v` on an unsized rank-2 array. No test was added. The curator decided that the programs and the report stay in this experiment's folder: "I think they need to go into the experiment folder."

The curator then closed the question of a gated test for row 59, which the worker's report had left to him: no test now. His words: "I don't think we need to do this with the ledger 59 with the row 59. Like we are not fixing it now. We just wanted to make sure the other form we discovered is stored together with the rest. So I don't think that point is open anymore."

## Why the comparison of file 5 went wrong: what has been ruled out

The curator questioned five of the comparison's 25 rows, and the worker withdrew or reworded all five (file 5a). Checked since:

- **How the first run read and wrote.** It read the two design files first, then `fortress-repo/SKILL.md`, `coordinator/SKILL.md`, the coordinator's parts, then `fortress-repo`'s parts: 23 files, about 80,000 tokens, in 26 seconds. It wrote all 25 verdicts in one message two minutes after its last tool call, and never opened `climb-batch-workflow.md`, which holds the rung's briefing. The curator judged that order of the two main files to be the right one.
- **The questioning.** Two rows that nobody disputed were questioned in the same manner, and both changed too. Seven rows questioned, seven changed: a verdict of that report moves when it is questioned that way, so its verdict words are not evidence either way. The quotations in its corrections were checked and are in the files.
- **The reading order.** A second Fable run of the same brief, with the parts of `fortress-repo` read before the coordinator skill, made four of the first run's five checkable errors again: that a worker does not get the decisions (row 3), that the area notes have no fixed sections (row 4), that no rule fixes the parts of a rung's brief (row 8), and it too never opened `climb-batch-workflow.md`. It did not repeat "searched by default" (row 1). Its verdict words differ from the first run's on 4 rows of 25. It also read the 23 files in about half a minute and wrote the report in one message. So the order is not the cause, and the errors are not chance: they come from the brief or from the model.

- **A light question.** The rerun's worker was asked about five of its "partial" rows with no counter-argument: why "partial", and does it stand by it. All five stood (file 11a). So the seven changes of the first worker came with the leading questions, not from verdicts that fall at a touch. Asked lightly, the worker still holds that the area notes have no fixed sections, judging by the headings of the skill's parts.

- **The scale.** The first worker had not been given "differs on purpose"; the session introduced it while questioning. Offered that verdict with a neutral definition and no push, the rerun's worker changed 5 of its 25 rows to it (4, 14, 19, 20 and 21) and kept 20, among them rows 2, 3 and 5, which the first worker had moved to it under leading questions (file 11a). So the missing verdict accounts for some of the "partial" rows and not for most.
- **The model.** An Opus worker given the rerun's brief, word for word, on the same checkout (file 12) made the same errors on rows 3 and 4: only the coordinator gets the decisions, and the area notes have no fixed sections. It too never opened `climb-batch-workflow.md`, it too counted the coordinator's loading against row 1, and it gave 19 rows "partial". On row 8 it says the parts of a rung's brief are there but does not find that a script requires them. It read 28 skill files in 25 seconds and wrote its report in one message, as both Fable runs did. So this test does not show a difference between Fable and Opus: with this brief both fail in the same way. Across the three runs the verdict word differs on 6 rows of 25 (rows 1, 11, 14, 16, 20 and 25).

- **The load.** All three runs above wrote their reports with 249,000 to 272,000 tokens in context. A fresh Fable worker given the same brief with less to read (file 13) wrote at 153,000. It still says the decisions reach only the coordinator (row 3) and still gives 19 rows "partial". It dropped "no fixed sections" on row 4 and it mentions a rung's briefing, but as something that goes unread, not as what joins the pieces. So the load is not the main cause.
- **The scale, from the start.** A second reduced-load run had "differs on purpose" in its scale and an instruction to look for a stated choice first (file 14). It gave that verdict to 5 rows (2, 14, 19, 21 and 24) and "partial" to 14. Rows 3, 4 and 8 stay "partial", with fewer wrong statements in them; it read part of `climb-batch-workflow.md` and still does not name the briefing as what brings a task its pieces.

- **Effort, and the other models under the best conditions.** The Fable workers had run at high effort and the Opus worker at medium, by the tool's defaults, so the first Opus run was not like for like. The brief of file 14 was then run on Opus at extra-high effort (file 15) and on the earlier Fable at high (file 16), both in the live tree; neither opened the earlier results. Opus at extra high made 60 tool calls, wrote at 198,000 tokens, and has the fewest wrong statements of any run: row 3 is stated accurately, row 4 is "differs on purpose" for the split by kind, and it finds that a rung's briefing is a list of record keys. It still gives 18 rows "partial". The earlier Fable wrote at 128,000 tokens; it repeats "no fixed sections" on row 4 and "what to load is left to the worker" on row 8, and gives 18 rows "partial" and 5 "differs on purpose".

- **Pressing the other two models.** The Opus worker at extra-high effort and the earlier Fable's worker were each pressed on the rows among the first five that they had marked "partial", one question at a time, with the objection stated (files 15a and 16a). Both changed every row: Opus rows 1, 2, 3 and 5 to "differs on purpose"; the earlier Fable row 1 to "same" and rows 3, 4 and 5 to "differs on purpose". With the first comparison worker that is three workers on three models, fifteen rows pressed and fifteen changed, each time to the verdict the objection pointed at. Asked without an objection, the rerun's worker had kept five of five.

- **Four more rows, three models.** Rows 16, 17, 18 and 22 were put to Fable, Opus at extra-high effort and the earlier Fable with the same four objections (file 18). Eleven of the twelve verdicts changed to "differs on purpose". Opus kept "partial" on row 18, agreeing that a list of signatures teaches no idiom and answering that the row was only ever about lookup: the one verdict of the day that held against a stated objection. Counting all the pressing, 27 verdicts were pressed and 26 changed.

What all the runs agree on (seven by the end, on three models, at two loads, with two scales): the verdict on the curator's claim is "only in part" every time, and for the same reasons each time. The skeleton is shared. What differs is what the design relies on to stay small: caps that refuse, deleting what is solved, keeping reports out of the tree, and a map of where the project stands that every agent loads. Those are the points where the curator chose otherwise on purpose. The corrections of file 5a (rows 3, 4 and 5 to "differs on purpose", row 8 to "stronger", the briefing as what joins the pieces) were reached only when a question named what to look for; no run reached them from the brief alone.

The brief's own faults, as the session that wrote it sees them: a verdict scale with no "differs on purpose"; 25 rows and four sections in 2,500 words; a nudge that a clear "no" is as useful as a "yes"; and no pointer to the workflow documents under `explorations/coordinator/`.

## Not decided

- Whether reading the skills in full makes a worker's writing for the curator worse. No test was run.
