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

## Not decided

- Whether reading the skills in full makes a worker's writing for the curator worse. No test was run.
