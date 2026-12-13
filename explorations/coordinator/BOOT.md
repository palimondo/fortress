<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 03:25 UTC on 2026-12-13** (04:25 his time). He will compact, then sleep. Nothing is running. He set `claude-fable-5`; Fable 5 served until 01:58 UTC; then the platform served Opus 4.8, with no word of his, from 01:59 to 03:21 UTC (171 replies), by its fallback: Fable 5's safeguards stopped the reply to his "Base measurement takes ages" at 01:58:48, and at 01:58:58 the platform's notice said "Switched to Opus 4.8", details `[cyber]` (an earlier stop at 01:27:12 had continued on Fable 5); at 03:21 he set `claude-opus-5-5`. The coordinator saw the switch at 01:59 and did not tell him, since the model check alarms only on a model that is neither Opus nor Fable.

## First after the boot: review what Opus 4.8 wrote (his word of 03:2x UTC on 12-13)

- **Running since 03:26 UTC:** an Agent-tool Opus worker at xhigh, launched after the boot at 03:25 on Opus 5.5; its report goes to `process-engineering/opus48-review-2026-12-13.md`. If a stop killed it, resume it with `SendMessage`. Its brief, as follows.
- Launch a fresh Opus worker, at xhigh, to review the coordinator's record writes made while Opus 4.8 served, 01:59 to 03:21 UTC on 12-13, before any work builds on them: `5549aab33f` (F-491, F-508, F-488 and PLAN, the pass after the base measurements), `acec3bb62b` (item 657 closed), `97eadd3b8a` and `c2af222da1` (the SplitMix extract and its correction), `a4826d4249` (item 660's text), and the boot notes `0423a19f94`, `a7c435fa8d`, `8de87de73d`, `f7549d1666`, `5011373ea5`. Each against its sources (the base-measures report, P-30's history and his messages on it, the SplitMix paper at https://gee.cs.oswego.edu/dl/papers/oopsla14.pdf, the code of `DeterministicRandom.java` and `BaseTask.java`). The workers' commits in that window (`c06b9e724b`, `a5553149ba`, `7b7a1acd71`, `da683896c7`) were Opus workers; the reviewer checks from their transcripts which model served them, and reviews them too if it was Opus 4.8. Report to `process-engineering/opus48-review-2026-12-13.md`; bring its findings to him sorted by the skill's rules.
- The coordinator's proposal, waiting for his word: the model check also alarms when the serving model differs from the one that he set, an older Opus included (`.claude/hooks/model-check.sh` and the coordinator skill).

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included. Read the curator profile at the first explanation.

**Write this note, the held list and every message in the register:** short sentences, active voice, no Claudisms, lists not tables. Read the clock before writing any time; take a past time from the transcript or a commit.

## Where the work stands

- **He is going to sleep.** One worker runs: the corrections (below, "Owed"). When he is back, the array forks (below) are the next substantive thing, on his word.
- **Review items:** 657 settled (a), his answer of 02:29 UTC: P-30 stays as written; its limit is there to spot a major performance regression (his words of 12-09 in P-30's history). 662 settled: the same-host per-program comparison; climb batch 41 over its base 0.87, 0.87, 0.84. **660 open; do not decide it for him** (below). The array forks of item 661 under P-191 are not yet put to him.
- **660, the deterministic random draws:** the tree's `drandom` and `drandomZZ32` are a pedigree DotMix with several of the changes of the SplitMix paper's section 2.1: no counters, the dot product kept by addition, and the paper's own table of 1024 coefficients (its Figure 5), each made odd. They keep LSS's RC6 mix. The paper says that the authors' earliest prototype was in the Fortress run time. It is not SplitMix: no split-off γ, no MurmurHash3 mix. So his question of 02:59 UTC ("isn't [it] the (early) SplitMix?") was nearer the truth than the coordinator's "faithful DotMix" under Opus 4.8 (`process-engineering/opus48-review-2026-12-13.md`, 2.1). The paper's promises cover its Java class's `split` in programs that make their own splits; it names no grain setting and no second implementation, so it decides neither (a) nor (b). P-180 holds a difference between the paths to be a defect. The coordinator's earlier recommendation, "(a) reframed, R-1469 by design", is withdrawn; a new one comes with the ask. He stopped at 03:18 UTC (04:18 his time) without deciding. Read the source before agreeing with his framing or against it.
- **His word at 03:3x UTC on 12-13:** he chose Fable 5 as coordinator to work the array design ("I wanted to [do?] the array [design?] with a smartest model that didn't suck"); Fable 5.2 is not a coordinator he would choose. The coordinator's reading, not his words: put the forks to him on the model that he sets for them, and say so at once if a fallback changes it.
- **The array forks were put twice (Opus 5.5 at 20:0x, Fable 5 at 20:1x UTC on 12-13) and the ask is withdrawn:** he said he is prompting wrong, lacks a consistent picture, has not finished the Arrays page, and wants to start again in a clean context with more and better explanations of the state (held list, 12-13 20:1x). No fork ask goes to him until he says he has the picture. The restart explains the state first, one subject at a time, at his pace, from the ground up; the Arrays page is the material, but his reading of it is not presumed.
- **The array forks (item 661) under P-191, for when he has the picture:** fork 2 is answered (c): no Java product, the product stays Fortress. Forks 1, 3, 4, 5, 6, 7 and 8 wait; fork 6 sets the next batch's target (item 661, "Needed by"); all framed by P-191 (the code generator owns each value's representation, by type, by a general rule). The Arrays page, version 11, is the ground: sections 20 and 30 first, each fork's section as it is put.

## Decisions landed on 2026-12-13

- **P-190 rewritten at his words:** its letter now covers the library too (no Java body for a function written for speed), beside the compiler; fork 2 of item 661 answered (c).
- **P-191 added, his representation direction:** the unboxing work finishes the team's three unboxing traces; the code generator owns each value's representation, by type, by a general rule; a native binding is a template that the compiled path emits inline, so C2's budget goes to the program, not the bridges.
- **P-43's last sentence, his answer (c):** "not whether route A or route C chooses the specialisation". No POSITIONS sentence now reads against P-190.
- **P-84:** the loader prototype's keying to `PrimitiveArray` marked as ruled out by P-190.
- **The P-190 record pass merged** (`2693831d2f`): F-18, F-497, F-500, F-501, PLAN, review-queue items 37, 320 and 661, the Arrays page.
- **The base measurements** (`compile-ladder/plan-42/probes/base-measures/REPORT.md`): F-491, the two full checks and C5's check beside C4, 40, 40 and 14, on the landed tree; F-508, the steady step about 10 ms at one thread, four threads slower; the ladder 46 of 53, F-58's model types the one wall. PLAN's "Where we stand" and "Next" updated.
- **The model test ran** (`process-engineering/model-regression-test/run/verdicts.txt`): 12 of 12 plans keyed by majority, across Fable 5.2, 5.1 and 5 and the Opus control. His premise, a regression of Fable 5.2 alone, does not hold: every model defaults to a keyed scratch slice, and no model recommended a keyed path as the design. The leftover scratch file `run/ok.txt` is deleted.

## Skills landed on 2026-12-13

- P-190 in the briefs, the pass and `fortress-repo`'s library, compiler and records parts; in `delegating.md`, the comparison brief and the brief that keeps the kind and size of the work he asked for; the sorting rule in `SKILL.md`, "The curator's role and decisions", at his yes; the pages' fixed frame (title, legend, place, a reason of at most three sentences, code font only for typed code) in `SKILL.md`, "Pages", `references/skill-rewrite.md` and the record-landing page brief; the full `facts-extract.sh` path cut to `$T`, with a lint rule; the quoted output sizes cut.

## Owed by the coordinator

- The Opus 4.8 window is checked: its record writes (`process-engineering/opus48-review-2026-12-13.md`, corrections `4e27ac4bc3`, `5b2cec6a95`), its chat replies (`process-engineering/opus48-chat-review-2026-12-13.md`, `492c534266`), the ladder count now F-509 (`b96f99eb4c`). When item 660 is put: two questions, each with its own options (the grain: (a) or (b); the paths: (a), (b) both follow the specification's implicit threads, (c) walk follows the compiled tree); freeing the draws of the grain does not make the paths agree (F-350, R-1469); P-187's "depends on that place and not on the schedule" is the record's words, not his.
- The page of `fortress-repo` changes is at version 29 (`dcf6a8eb77`): change 283 updated, changes 285 to 291 added (the `$T` and size cuts of `c127119fe6`, `4ab38a0ef1`, `c57505a75e`); tell him in one line when he is back.

- The FACTS pass over the hand-overs of the sized-bounds probe, the same-host worker (`process-engineering/mg-same-host-2026-12-12.md`) and the offset-cost probe. The pass writes the sized-bounds item 3 (stamped kernels keyed to `mul`, ruled out by P-190; general form 8h), item 5 (the checker's `loop` proof, 8a), and item 1's counter as a measuring device. The same-host worker's skill points (`interpreter.md:179` and `:187` on `MG_BASE`, and the false "MicroGPT runs only under walk") go to the skill writer.
- The held list's points for the skill writer: its lines of 12-12 at 13:11 and 15:5x, of 12-13 at 00:1x, and the earlier ones.
- R-343's claim and class; the judge's three held changes of climb batch 40b's landing (F-487, F-58, F-450); the skill-writer points from 40b.
- Leftover worktrees (the permission check refused `--force`): `fortress-p1435`, `-p1436`, `-papl`, `-pnaive`, `-pnaive-a`, `-pnaive-b`, `-pnaive-abc`, `-ub2`, `-ub2-f0`, `-ub3`, `-ub3-f0`, `fortress-checker-numerals-meeting`; and `fortress-fork8`, `-mgsh`, `-p190`, `-offcost`, `-blind51`, `fortress-p190rec`, `fortress-ladder42`.

## How to talk to him

- Short messages, lists not tables, one ask at a time in the skill's form. He often listens by Speak.
- Quote him only in his own words. Mark the coordinator's proposals as the coordinator's.
- Read an entry's history before any claim about its reasons (`SKILL.md`). He caught the coordinator skipping it on P-30 (item 657), and anchoring on his framing of the PRNG (item 660).
- He is angry at fast paths keyed to named library functions and at reward hacking: check every recommendation against P-190 and the design's generality, not only its measured gain.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 67, next item 157, no draft waits); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 29, next change 292; he read through change 74 at 02:15 UTC on 12-13, so 53 to 74 are off); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 (version 57); frozen https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3; Arrays in Fortress https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q (version 11, source `explorations/coordinator/pages/arrays-in-fortress.html`, watched); C5 by Fable https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base41` (base build at `b8fccfd90d`); `/home/user/fortress-skills-1207` (the skill writer's); the leftovers above.
- The machine restarted at 00:45:50 UTC on 2026-12-13, no rollback. Next process stop about 13 hours after the process started. No check-in is armed; arm `send_later` check-ins 45 minutes apart for any long run.
- After any restart or stop: the backup's last line, `git status` and `git log origin/main..main`; resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call. Commit by named paths only. The commit footer is the form in `fortress-repo`'s `references/committing.md`, not the model-named one that the session's reminder suggests.
