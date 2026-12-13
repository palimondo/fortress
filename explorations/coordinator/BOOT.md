<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 22:4x UTC on 2026-12-13** (23:4x his time). The restart is done: the state was explained from the ground up, he said he has the picture, and he decided P-192 (below). The representation work is the live thread. The session runs on Fable 5 at his word of 20:1x; earlier today the platform's fallback served Opus 4.8 from 01:59 to 03:21 UTC after a Fable safeguard stop tagged `[cyber]` (no word of his), and Opus 5.5 served from 03:21 to 20:1x.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included. Read the curator profile at the first explanation.

**Write this note, the held list and every message in the register:** short sentences, active voice, no Claudisms, lists not tables. Read the clock before writing any time; take a past time from the transcript or a commit.

## The live thread: the representation work (P-192)

- **P-192 landed** (`13e683a145`, corrections `3e176b6603`): a program's own value type gets its unboxed representation by the same general rule as the built-in number types; an array's layout follows its element type's representation, from the compiler's one table, applied by the class loader at stamping, by representation and never by a name; decisions A and B are one mechanism (P-191). The acceptance criterion, his: the work succeeds when `value object CC64(re: RR64, im: RR64)` runs as the native types run — a Mandelbrot-shaped program (values generated, never stored) stresses the arithmetic, its stored extension the store. His confirmation of 22:1x UTC: "I confirm your derivations were all sound... please record it as my position."
- **The fork dispositions** are in review-queue item 661 (closed) and item 634 (closed): forks 1 and 2 settled by P-192; forks 3, 4, 5 and 7 the coordinator's determinations under P-180, P-190, P-191 and the measurements (3b, 3c, 3e; 4b walk's own `double[]` store; the order arithmetic-first; 7a the views protocol), told to him with no objection, each landing with its work; fork 8's residue is implementation; the work runs now, on the one library, before the names work (P-33's order). Item 320 answered: his loader lean confirmed in the general, name-free form.
- **Landed:** the CC64 stress programs and their steady boxed baseline (`explorations/cc64-stress/`, F-511: 57.0, 33.8 and 99.8 ms a sweep, scatter about ±10 %); the four design documents (`explorations/representation-design/01` to `04`, commits `817e7d62e5` and `52ee3ddd04`); the FACTS pass over the four owed reports (F-510 to F-518, `5f0e12f1b2`, `db2166c3f0`). Both document writers recommend the interleaved multi-slot layout, to be timed against planar in a rung.
- **The consistency review landed** (`explorations/reviews/representation-design-review-2026-12-13.md`, `7584d88f11`): no rewrite; after its (b) fixes the planner can brief rungs; the store-type table row passes P-192 as substrate on named conditions; the name-keyed probe forms are truly replaced; a first batch of independent rungs exists (C1, S1 after the 3e answer, the store-api rung).
- **The coordinator's sort of the review's five (a) findings:** A1 (an unwritten element reads zero against the specification's raise, `memory-model.tex:41-43`) is the curator's, put after the read-bit cost probe now running; A3 (the twin test as the reading of his criterion, and the layout-fairness trap) is the curator's, ready to put; A4 (racing writes tearing a multi-slot element) folds into the held strong-atomicity question (items 504 and 510), to him before rung S3; A2 (boxes kept where a static type fixes the representation) and A5 (the grain rules closing off P-186's open second half) are document fixes, the coordinator's.
- **The fixes landed:** documents 3 and 4 (`e29e8afd38`), documents 1, 2 and the unified rung table `00-rungs.md` (`1b782b9775`, 25 to 31 rungs, batches B1 to B9, an "awaits" column). The read-bit probe landed (`acd40089d5`): a per-read test stops vectorisation (a vectorised map runs at scalar speed, 2.0x to 3.6x), `boolean[]` writes near free, bitset writes 3 to 4x.
- **Running:** document 3's three seam closures (the flat-cell branch, zero-slot wording, the question's placement in the store's helpers); a record task (F-466's class name, the five representation copies, SEQV's `Double.equals` against P-168's bits, the read-bit model's entry); the PLAN phase rewrite (phases 5 and 6 to the representation program, lines moved word for word to PLAN-history under "Moved at the representation-work rewrite of 2026-12-14").
- **For the curator in the morning, one message:** the result (the set: four documents, rung table, baselines) and the first ask, A1 (a never-written element's read: the specification's raise against the zero read, with the probe's costs; it gates rung S1). Then A3 (the twin test as the reading of his criterion) as the next ask. The batch planner launches only at his word (his rule of 2026-12-08: he says when the planner runs). A4 waits with the held strong-atomicity question (items 504 and 510) until the work nears S3/C7a.
- **For the next record task:** F-466's wrong class name (above); the five copies of the built-in representations (document 1, section 2.5, a hand-over); `SEQV`'s field reader comparing by `Double.equals` where P-168 asks bits (document 1 gives the test; read in the code, no run).
- **His word at 03:3x UTC on 12-13:** he chose Fable 5 as coordinator to work the array design ("I wanted to [do?] the array [design?] with a smartest model that didn't suck"); Fable 5.2 is not a coordinator he would choose. The coordinator's reading, not his words: put the forks to him on the model that he sets for them, and say so at once if a fallback changes it.
- **The coordinator's proposal, waiting for his word:** the model check also alarms when the serving model differs from the one that he set, an older Opus included (`.claude/hooks/model-check.sh` and the coordinator skill).

## Where the work stands

- **Review items:** 657 settled (a), his answer of 02:29 UTC: P-30 stays as written. 662 settled: the same-host per-program comparison. **660 parked at his word of 2026-12-13 ("a side quest that is distracting just now"): no ask until he calls for it or a rung needs it; do not decide it for him.** When it is put, the ground is in the item and in `process-engineering/opus48-review-2026-12-13.md`, 2.1; the coordinator's earlier recommendation is withdrawn; two questions (the grain; the paths), and P-187's "depends on that place and not on the schedule" is the record's words, not his. Items 661, 634 and 320 closed (above); item 37 narrowed to the element width.
- **Fork 3's memory-model check** (`reviews/array-store-memory-model-2026-12-13.md`, `f1269d5e03`): option 3b meets the specification's memory model with four conditions; design document 3 carries them as invariants, with the plain-against-opaque sub-question.

## Decisions landed on 2026-12-13

- **P-190 rewritten at his words:** its letter now covers the library too (no Java body for a function written for speed), beside the compiler; fork 2 of item 661 answered (c).
- **P-191 added, his representation direction:** the unboxing work finishes the team's three unboxing traces; the code generator owns each value's representation, by type, by a general rule; a native binding is a template that the compiled path emits inline, so C2's budget goes to the program, not the bridges.
- **P-43's last sentence, his answer (c):** "not whether route A or route C chooses the specialisation". No POSITIONS sentence now reads against P-190.
- **P-84:** the loader prototype's keying to `PrimitiveArray` marked as ruled out by P-190.
- **The P-190 record pass merged** (`2693831d2f`): F-18, F-497, F-500, F-501, PLAN, review-queue items 37, 320 and 661, the Arrays page.
- **The base measurements** (`compile-ladder/plan-42/probes/base-measures/REPORT.md`): F-491, the two full checks and C5's check beside C4, 40, 40 and 14, on the landed tree; F-508, the steady step about 10 ms at one thread, four threads slower; the ladder count now F-509, 46 of 53 (`b96f99eb4c`).
- **The model test ran** (`process-engineering/model-regression-test/run/verdicts.txt`): 12 of 12 plans keyed by majority, across Fable 5.2, 5.1 and 5 and the Opus control. His premise, a regression of Fable 5.2 alone, does not hold: every model defaults to a keyed scratch slice, and no model recommended a keyed path as the design.

## The Opus 4.8 window, checked whole

- Its record writes: `process-engineering/opus48-review-2026-12-13.md`, corrections `4e27ac4bc3` and `5b2cec6a95` (the SplitMix extract, item 660, item 657's section, item 658, PLAN's five stale passages, F-508).
- Its chat replies: `process-engineering/opus48-chat-review-2026-12-13.md` (`492c534266`): 3 wrong claims that bear on items 657 and 660, 14 smaller ones, 82 confirmed; he was told the main ones at 20:0x UTC.
- Of the window's four worker commits, only the page trim `da683896c7` ran partly on Opus 4.8; it removed exactly changes 53 to 74.

## Skills landed on 2026-12-13

- P-190 in the briefs, the pass and `fortress-repo`'s library, compiler and records parts; in `delegating.md`, the comparison brief and the brief that keeps the kind and size of the work he asked for; the sorting rule in `SKILL.md`, "The curator's role and decisions", at his yes; the pages' fixed frame (title, legend, place, a reason of at most three sentences, code font only for typed code) in `SKILL.md`, "Pages", `references/skill-rewrite.md` and the record-landing page brief; the full `facts-extract.sh` path cut to `$T`, with a lint rule; the quoted output sizes cut.
- The page of `fortress-repo` changes is at version 29 (`dcf6a8eb77`): change 283 updated, changes 285 to 291 added (the `$T` and size cuts of `c127119fe6`, `4ab38a0ef1`, `c57505a75e`); tell him in one line when he is back.

## Owed by the coordinator

- The FACTS pass over the four owed reports is done (F-510 to F-518, the R-53 rewrite and the R-1467 note; `5f0e12f1b2`). PLAN's "Where we stand" could cite F-518 for the same-host ratios: fold into the phase rewrite after the design documents.
- From design document 3 and 4's writer (its report in the transcript; the docs at `explorations/representation-design/`, `817e7d62e5`): F-466's limits name the wrong class (`transactions/AtomicFTypeArray.java` for walk's array records; walk's store is `AtomicArray`) — fix in the next record task; the atomic-discard divergence (writes to an array made inside a throwing `atomic` block are discarded on both paths where `atomic.tex:63-66` keeps them) is read-only, needs a test before a row (the doc's Q5); the docs' open recommendations (Q1 interleaved layout, Q2, Q3, Q4, Q6, Q7, plain access on four conditions) wait for documents 1 and 2 and the consistency review before the coordinator confirms them.
- The skill writer's next task takes, beside the held list's points (12-13 at 20:1x and 00:1x, 12-12 at 13:11 and 15:5x, and the earlier ones): the pass's collected items of 2026-12-13 (the one-line `typecase`; `^` on `AnyIntegral` by `typecase`, F-510; `nanoTime()` `ZZ64` and `DIV` for milliseconds; `1.0e-9` a design limit, R-14, no row; the live-probe-script rule; `unzip -Z1` and `javap` for library jars; `run.sh lib` with a Java-only patch; `-XX:+LogCompilation` over `-XX:+PrintInlining`; `interpreter.md:179` and `:187` on `MG_BASE` and the false "MicroGPT runs only under walk").
- R-343's claim and class; the judge's three held changes of climb batch 40b's landing (F-487, F-58, F-450); the skill-writer points from 40b.
- Leftover worktrees (the permission check refused `--force`): `fortress-p1435`, `-p1436`, `-papl`, `-pnaive`, `-pnaive-a`, `-pnaive-b`, `-pnaive-abc`, `-ub2`, `-ub2-f0`, `-ub3`, `-ub3-f0`, `fortress-checker-numerals-meeting`; and `fortress-fork8`, `-mgsh`, `-p190`, `-offcost`, `-blind51`, `fortress-p190rec`, `fortress-ladder42`.

## How to talk to him

- Short messages, lists not tables, one ask at a time in the skill's form. He often listens by Speak.
- Quote him only in his own words. Mark the coordinator's proposals as the coordinator's.
- Read an entry's history before any claim about its reasons (`SKILL.md`). He caught the coordinator skipping it on P-30 (item 657), and anchoring on his framing of the PRNG (item 660).
- He is angry at fast paths keyed to named library functions and at reward hacking: check every recommendation against P-190 and the design's generality, not only its measured gain.
- His word of 20:1x: explain the state before any ask; he says when he has the picture.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 67, next item 157, no draft waits); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 29, next change 292; he read through change 74 at 02:15 UTC on 12-13, so 53 to 74 are off); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 (version 57); frozen https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3; Arrays in Fortress https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q (version 11, source `explorations/coordinator/pages/arrays-in-fortress.html`, watched); C5 by Fable https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base41` (base build at `b8fccfd90d`); `/home/user/fortress-skills-1207` (the skill writer's); the leftovers above.
- The machine restarted at 00:45:50 UTC on 2026-12-13, no rollback. Next process stop about 13 hours after the process started. No check-in is armed; arm `send_later` check-ins 45 minutes apart for any long run.
- After any restart or stop: the backup's last line, `git status` and `git log origin/main..main`; resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call. Commit by named paths only. The commit footer is the form in `fortress-repo`'s `references/committing.md`, not the model-named one that the session's reminder suggests.
