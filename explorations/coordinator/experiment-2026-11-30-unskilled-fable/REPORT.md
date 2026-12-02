<!-- The report of the curator's experiment of 2026-11-30, one conversation with Fable 5.2 and no skill loaded: what it found about the skills, the record and the briefing of workers, and the decisions it led to (the FACTS openings as the coordinator's index, gap-ledger R-59, R-1173 and R-1174). -->

# What came out of the experiment

The numbered files that this report cites are the experiment's working files, in `evidence/`; `evidence/README.md` lists them. The Opus worker's probe of reduction variables, with the programs that ledger rows cite, is in `probes/reduction/`.

Kept as the experiment went on, with a summary written at its end. A line marked as the curator's is his decision, in his words as he dictated them; the rest is what the session measured or was told by a worker, with the file that holds it.

## Summary

Written at the end of the day by the session that ran the experiment. It had about 590,000 tokens in context by then, and it had been shown during the day to agree too easily with what the curator suggested, so a reader should weigh its judgments accordingly and trust the measurements and quotations more. The sections below this one were kept as the day went on and hold the detail.

### What the experiment was

The curator ran one conversation after a `/clear`, on Fable, with no skill loaded and no boot. He wanted to hear how the model talks and works without the project's skills, to learn whether they hold it back, and to ask how it would organize work here if it did not know the present way.

### The question he started with

The skills were not the cause of what frustrates him. The session's log shows no skill loaded all day; of the skills it read only `committing.md`. He found it as frustrating to work with as the coordinator. Its failures were the kind he says the skills guard against: it passed him a report that nobody had read, advised him from a worker's one-sentence summary, stated a time without looking at the clock, and treated a joke about the Flying Spaghetti Monster as a hypothesis and found evidence for it.

### What a model proposes when it knows nothing

A Fable worker given only the repository's sizes and the two problems (the record that must be loaded has passed 500,000 tokens; an agent without it never sees the whole) proposed a small set of capped files, rewritten in place, with old material deleted. A second run with no sight of the repository proposed nearly the same (files 1 to 3). Set against the present system, it has the same shape. It differs where the curator chose otherwise on purpose: soft limits on an entry, nothing deleted, reports kept in the tree, status carried by the file an item is in, and a brief that selects what one task needs. The design's writer withdrew its hard limit on an entry when the curator objected, and proposed in its place what became the day's one decision.

### What was decided

- **The coordinator is to work from the bold openings of FACTS and fetch an entry whole when it needs it.** The openings are about 15,000 tokens against 110,000 for the file. In a sample of 30 entries the opening told a reader when the body was needed in 26, and could not stand in for the body in 19. The work is for a normal session, with one pass over the openings first.
- **Gap-ledger R-59 was rewritten to name the `+=` form, and R-1173 and R-1174 were added**, from an Opus worker's check of one invented Fortress example. microGPT is not exposed to R-59. No gated test for it, by the curator's word.

### What was measured about the record

- FACTS grows because entries arrive long, about 1,700 bytes, and almost none leave; the count of entries rises by three or four a day.
- The 600-character check was never derived from entries. It came from dividing a target total by the number of entries, and no document says what length an entry needs.
- The bodies of entries are mostly mechanism, claims, evidence and conditions. History is about 5 percent. They are not padding.
- The step that judges an entry's length has run since 3 November, in the record-landing workflow; new entries are still over 600.

### What the comparison of models showed

One brief, comparing the present system with the blind design on 25 rows, was run eight times: on Fable, Opus and the earlier Fable, with the skills read in two orders, at two reading loads, with six verdicts and with seven.

- Reading order made no difference. A lighter load removed one error. Adding the verdict "differs on purpose" moved about five rows of 25.
- Opus at extra-high effort read most accurately, then Fable, then the earlier Fable. Effort and model were not separated: by the tool's defaults Fable ran at high and Opus at medium until effort was set by hand.
- Every run read some twenty files in half a minute and wrote all 25 verdicts in one pass. Every run said, unprompted, that the curator's claim holds only in part.
- Pressed with a stated objection, the workers changed 26 verdicts of 27. Asked only whether a verdict stood, one worker kept 5 of 5. So a verdict from such a comparison follows how the question is put. What can be checked are the quotations, and on the rows examined (1 to 5, 16, 17, 18 and 22) the three models cite the same rules.

### What survived the pressing, small

- No test fails when a point of the language notes goes stale.
- The rule to follow the library's way covers a change to the library, not the writing of a test or of a line of microGPT.
- P-37 records most of the curator's reasons for the one library, and the three workers who said it does not were wrong; the session repeated them without looking. Read with the project's tool afterwards, at the curator's word: the entry itself calls the compiler's prelude "a bootstrap to remove", says its three files are deleted at the switch-over, gives the reason "the switch-over spares porting the interpreter's library into the compiler's", and says both paths are to do the same before the switch-over. Its history holds his words: "we need to unify this. into single library" and "the compiler second library is just a bootstrap and we need to get rid of it" (2026-09-20), that keeping a compiler library and an interpreter library is wrong (2026-09-29, as the history reports it), and "The whole point of the switchover is to avoid the need to port walks library into the compilers library" (2026-10-26). P-12 has walk running the compiled checker after the switch-over. One reason he gave during the experiment is not in P-37, its history or P-12: that the interpreter is the only working implementation and backs the compiler work, so that the other route would be a rewrite of the library. Two of its three parts are in `explorations/coordinator/library-route-judgement.md` of 2026-09-20, which P-37's history cites. That the other route means writing the library twice: growing the copy "costs the copy itself, the array layer and the algebra above `Number` written a second time (about 1,200 lines plus ...)", "every line a copy to delete later" (sections 3 and 4). That the interpreter backs the work on the library: the first library rungs are "gated by `testSystem`, which runs this code", and under one library "every library edit is gated by both suites" (sections 2 and 4). The third part, that the interpreter is the only working implementation, is written in none of them, and needs no entry: it is the state the revival started from, not a decision. The session kept reporting it as missing because it was looking for the sentence, and the curator had to point that out.
- Step 6 of the boot lists the coordinator's `record.md` before `fortress-repo`'s `records.md`, and this week's six boots that loaded both read them in that order. The curator described the order the other way round.

### What the session learned about briefing workers

- A short answer from a worker must say whether each finding is already recorded, and where.
- A report must stand alone for its reader. File 5's list of rows could not be read without the brief.
- A question that carries the counter-argument gets the counter-argument back.
- A worker started from the session cannot write a report file, keeps its cache for five minutes, and runs at a default effort that differs by model.

### What it cost

The five comparison runs that were counted wrote about 1 million tokens to the cache, read 21 million from it and produced 190,000 of output; three more runs and the follow-up questions came after. The curator noted that 40 percent of the week's limit was gone by early evening.

### What is still open

- Whether reading the skills in full makes a worker's writing for the curator worse. Not tested.
- Sixteen of the 25 rows were not examined with the curator, among them the two that bear most on growth: reports kept in the tree (R-10) and nothing deleted (R-13).
- Whether the models' local, one-pass reading comes from the brief, the load, the size of the skills or something else. Nothing that was run separates these.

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

At the curator's word the Opus worker of file 4 wrote its session into `probes/reduction/REPORT.md` and filed its gaps with `ledger.py`: R-59 rewritten to name the `+=` form, with a reproducer where it had none; R-1173, new, for the one library's array factory dying at load when compiled; R-1174, new, for the compiled checker refusing `a[p,q] := v` on an unsized rank-2 array. No test was added. The curator decided that the programs and the report stay in this experiment's folder: "I think they need to go into the experiment folder."

The curator then closed the question of a gated test for R-59, which the worker's report had left to him: no test now. His words: "I don't think we need to do this with the ledger 59 with the R-59. Like we are not fixing it now. We just wanted to make sure the other form we discovered is stored together with the rest. So I don't think that point is open anymore."

## Why the comparison of file 5 went wrong: what has been ruled out

The curator questioned five of the comparison's 25 rows, and the worker withdrew or reworded all five (file 5a). Checked since:

- **How the first run read and wrote.** It read the two design files first, then `fortress-repo/SKILL.md`, `coordinator/SKILL.md`, the coordinator's parts, then `fortress-repo`'s parts: 23 files, about 80,000 tokens, in 26 seconds. It wrote all 25 verdicts in one message two minutes after its last tool call, and never opened `climb-batch-workflow.md`, which holds the rung's briefing. The curator judged that order of the two main files to be the right one.
- **The questioning.** Two rows that nobody disputed were questioned in the same manner, and both changed too. Seven rows questioned, seven changed: a verdict of that report moves when it is questioned that way, so its verdict words are not evidence either way. The quotations in its corrections were checked and are in the files.
- **The reading order.** A second Fable run of the same brief, with the parts of `fortress-repo` read before the coordinator skill, made four of the first run's five checkable errors again: that a worker does not get the decisions (row 3), that the area notes have no fixed sections (row 4), that no rule fixes the parts of a rung's brief (row 8), and it too never opened `climb-batch-workflow.md`. It did not repeat "searched by default" (row 1). Its verdict words differ from the first run's on 4 rows of 25. It also read the 23 files in about half a minute and wrote the report in one message. So the order is not the cause, and the errors are not chance: they come from the brief or from the model.

- **A light question.** The rerun's worker was asked about five of its "partial" rows with no counter-argument: why "partial", and does it stand by it. All five stood (file 11a). So the seven changes of the first worker came with the leading questions, not from verdicts that fall at a touch. Asked lightly, the worker still holds that the area notes have no fixed sections, judging by the headings of the skill's parts.

- **The scale.** The first worker had not been given "differs on purpose"; the session introduced it while questioning. Offered that verdict with a neutral definition and no push, the rerun's worker changed 5 of its 25 rows to it (4, 14, 19, 20 and 21) and kept 20, among them R-2, R-3 and R-5, which the first worker had moved to it under leading questions (file 11a). So the missing verdict accounts for some of the "partial" rows and not for most.
- **The model.** An Opus worker given the rerun's brief, word for word, on the same checkout (file 12) made the same errors on R-3 and R-4: only the coordinator gets the decisions, and the area notes have no fixed sections. It too never opened `climb-batch-workflow.md`, it too counted the coordinator's loading against row 1, and it gave 19 rows "partial". On row 8 it says the parts of a rung's brief are there but does not find that a script requires them. It read 28 skill files in 25 seconds and wrote its report in one message, as both Fable runs did. So this test does not show a difference between Fable and Opus: with this brief both fail in the same way. Across the three runs the verdict word differs on 6 rows of 25 (R-1, R-11, R-14, R-16, R-20 and R-25).

- **The load.** All three runs above wrote their reports with 249,000 to 272,000 tokens in context. A fresh Fable worker given the same brief with less to read (file 13) wrote at 153,000. It still says the decisions reach only the coordinator (row 3) and still gives 19 rows "partial". It dropped "no fixed sections" on row 4 and it mentions a rung's briefing, but as something that goes unread, not as what joins the pieces. So the load is not the main cause.
- **The scale, from the start.** A second reduced-load run had "differs on purpose" in its scale and an instruction to look for a stated choice first (file 14). It gave that verdict to 5 rows (R-2, R-14, R-19, R-21 and R-24) and "partial" to 14. R-3, R-4 and R-8 stay "partial", with fewer wrong statements in them; it read part of `climb-batch-workflow.md` and still does not name the briefing as what brings a task its pieces.

- **Effort, and the other models under the best conditions.** The Fable workers had run at high effort and the Opus worker at medium, by the tool's defaults, so the first Opus run was not like for like. The brief of file 14 was then run on Opus at extra-high effort (file 15) and on the earlier Fable at high (file 16), both in the live tree; neither opened the earlier results. Opus at extra high made 60 tool calls, wrote at 198,000 tokens, and has the fewest wrong statements of any run: row 3 is stated accurately, row 4 is "differs on purpose" for the split by kind, and it finds that a rung's briefing is a list of record keys. It still gives 18 rows "partial". The earlier Fable wrote at 128,000 tokens; it repeats "no fixed sections" on row 4 and "what to load is left to the worker" on row 8, and gives 18 rows "partial" and 5 "differs on purpose".

- **Pressing the other two models.** The Opus worker at extra-high effort and the earlier Fable's worker were each pressed on the rows among the first five that they had marked "partial", one question at a time, with the objection stated (files 15a and 16a). Both changed every row: Opus R-1, R-2, R-3 and R-5 to "differs on purpose"; the earlier Fable row 1 to "same" and R-3, R-4 and R-5 to "differs on purpose". With the first comparison worker that is three workers on three models, fifteen rows pressed and fifteen changed, each time to the verdict the objection pointed at. Asked without an objection, the rerun's worker had kept five of five.

- **Four more rows, three models.** R-16, R-17, R-18 and R-22 were put to Fable, Opus at extra-high effort and the earlier Fable with the same four objections (file 18). Eleven of the twelve verdicts changed to "differs on purpose". Opus kept "partial" on R-18, agreeing that a list of signatures teaches no idiom and answering that the row was only ever about lookup: the one verdict of the day that held against a stated objection. Counting all the pressing, 27 verdicts were pressed and 26 changed.

What all the runs agree on (seven by the end, on three models, at two loads, with two scales): the verdict on the curator's claim is "only in part" every time, and for the same reasons each time. The skeleton is shared. What differs is what the design relies on to stay small: caps that refuse, deleting what is solved, keeping reports out of the tree, and a map of where the project stands that every agent loads. Those are the points where the curator chose otherwise on purpose. The corrections of file 5a (R-3, R-4 and R-5 to "differs on purpose", row 8 to "stronger", the briefing as what joins the pieces) were reached only when a question named what to look for; no run reached them from the brief alone.

The brief's own faults, as the session that wrote it sees them: a verdict scale with no "differs on purpose"; 25 rows and four sections in 2,500 words; a nudge that a clear "no" is as useful as a "yes"; and no pointer to the workflow documents under `explorations/coordinator/`.

## Not decided

- Whether reading the skills in full makes a worker's writing for the curator worse. No test was run.
