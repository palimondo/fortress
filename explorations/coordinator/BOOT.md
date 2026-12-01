<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show 9317aada3:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 05:2x UTC on 2026-12-01** (06:2x his time). Nothing runs: no worker, no workflow, no check-in. Everything is pushed. The machine restarted at 04:51 UTC; the transcript backup was run by hand after it and pushed. So the platform's next stop comes at about 17:50 UTC. The session runs on Opus. Boot by the `coordinator` skill's section "The boot", every step.

## What to do first

He asked for a fresh session that recaps the plan with him before any work: "we need a fresh session to recap the plan before we go and start working."

1. Read `explorations/coordinator/record-consolidation-plan.md` whole: the goal, the order he set, the evidence and the open questions.
2. Read the held list's sections "Held in chat (2026-12-01)" and "Held in chat (2026-11-30)" whole: his points, in his words. Many of the 2026-11-30 points were held while he read, and are answered only in part. Answer none from memory: each has its source in the plan or the files it cites.
3. Put the recap to him in short messages: the order, then each open question one at a time. He reads on a phone; walls of text lose him. Start nothing before his go.

## What came of 2026-11-30's evening

- **His experiment** with Fable 5.2 and no skills is closed. Its report: `explorations/coordinator/experiment-2026-11-30-unskilled-fable/REPORT.md`; the working files are in `evidence/` beside it. Its one decision, the FACTS openings as the coordinator's index, is the plan's goal.
- **Fable runs as Fable 5.1**, at his rule, until a newer Fable is released. The workflow scripts name it by its full name (`FABLE_MODEL`, `a4bca9f38`); a Fable worker of the coordinator's runs as a workflow agent with that name, not by the Agent tool's alias. The skill text waits for the skill writer (held list).
- **The record, corrected:** row 1173 is now the defect of the opened size name written into the template, row 307 only the checker's refusal to infer a `bool` parameter, with their FACTS references repointed (`35886fe96`, `b4ebc0adf`). The ladder's error "`array[\E\](n)` stops at load" (16 model lines) is row 1173's, not row 307's.
- **Row 1006 is settled** by his rule that the team's later word wins (the specification 2009, the checker 2011 and the 2012 restart over Ryu's refusal of 2008), as the coordinator told him at 06:00 UTC on 2026-11-30. The coordinator wrongly put it to him again; it is not open.
- **Rows 923 and 908 are decided:** 923 is fixed so that tuples of any length compare (his words of 2026-11-22 and 2026-11-30; how, more declarations or a built-in comparison, is an ask before its rung); 908 goes with the prelude (P-168, P-38).
- **Row 1098**, `println` of a bare number compiled, is the ladder's rung 4 and waits on review-queue item 616 (which export rule). No line of microGPT prints a bare number: the model prints by juxtaposition, `println "step " (s + 1) " loss " l`.
- **Parameter types:** the compiled checker infers static arguments, not a parameter's type that a declaration leaves out (F-266, F-370, F-371). His word: the rule "write every parameter type" stays until inference is built, and inference goes up the priority list. Its design waits in review-queue items 551 and 552, with no default.

## Owed by the coordinator, small

- File row 746 (walk takes a `Maybe` as an `if` condition) in the review queue: F-239 calls it a default awaiting his review, and no item holds it. He is not asked now.
- Correct F-175, which states row 547's defect though row 547 is fixed (`ec01be9f5`), and row 82, whose claim contradicts its own notes and F-418.
- `test_record.py`'s `test_merge` fails before and after today's change (a worker queued it as a suggested task).

## Where the work stands

**The goal:** microGPT compiled to JVM bytecode and running fast. His decisions are in `explorations/coordinator/POSITIONS.md`.

**The road:** the compile command reads the interpreter's library under `FORTRESS_LIBRARY=one`, and each error that stops a compiled program against it is fixed as one task with its own test: microGPT's slice. The compiler's own 1,907 tests and its prelude move and go last.

**The ladder** (`explorations/compile-ladder/plan-38/probes/ladder.md`, run by `ladder.sh`): 8 of 53 small programs run compiled; none of the 32 array functions that microGPT calls. The first errors: the matrix class's subscript dispatch is invalid bytecode (row 1054, 19 model lines); `array[\E\](n)` (row 1173, 16 lines); `map` on a general `Array` (row 1170, 12 lines); the model's arrays carry no sizes (his open decision D, P-87); the loader's file read (row 1172); smaller rows 1171, 1169, 1137, 643, 1149, 537 and 1098. No batch is planned.

## Still unanswered from the morning of 2026-11-30

He said then: "please, don't start anything yet. We are in the planning phase." The record consolidation took the evening. These wait for him, each already put to him:
1. The order of the slice's work (the coordinator's proposal: matrix and dot product compiled first, then what microGPT needs, then speed).
2. Moving the move of the compiler's tests and the prelude's deletion to after microGPT compiles.
3. His ruling on the native arrays (row 932) has no POSITIONS entry; the coordinator's draft was shown twice. Also open from that post-mortem: whether programs that reach the unchecked native array directly get a ledger row.
4. If a worker's bare atomic push is still refused, the allow rule does not reach workers: tell him.

## What went wrong, so that it is not repeated

From 2026-11-30, morning: answering from summaries; widening his words; choosing fix rows by size, not by what they buy; defending a fix before reading its row; doing more than he ordered; taking code that the team wrote on purpose for a defect; lists of labels in place of concrete things; making small things heavy.

From 2026-11-30, evening:
- It read a worker's statistic (FACTS is 0.6 % of workers' input) as if FACTS mattered little; FACTS's role is the coordinator's decisions and its briefs by pointer.
- It told him a tool could not do something (name Fable 5.1) without reading the tool's manual.
- It put him a question that the record had settled (row 1006), and stated microGPT's code (`println "" n`) without reading it.
- It wrote walls of text while he read, until he named it. While he reads: one line and "holding".
- It drafted rules (the openings') without testing them on the record's own entries.

## The machine

- The main tree `/home/user/fortress` on `main`. The transcript backup's worktree `/home/user/fortress-transcripts-blinded`, last pushed 05:15 UTC. About 11 GiB of disk free.
- After any restart: check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json`, then the backup's last line.
- The scratchpad is `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad`.
- Live pages and older owed work: the note before this one (the header gives the command), and the one before it.
