<!-- Why climb batch 39c's record landing left F-358 saying that the transaction check had no measured share after F-460 landed a measurement of it, the change to the sort's brief and the evidence script that finds such entries, and its pilot on that landing. -->

# Entries that a newly landed fact contradicts: why the pass missed F-358, and the change

This is steps 1 and 2 of `.claude/skills/coordinator/references/record.md`, "The consolidation tools", for the rule that the curator approved on 2026-12-11 (`explorations/coordinator/HELD.md`, "Held in chat (2026-12-11)", 15:48): the record-landing workflow's pass checks every entry that a newly landed fact contradicts. The proposed change is the patch beside this file, `contradicted-entries-2026-12-11.patch`. It is not applied on `main`.

## 1. The answer

- **The cause.** The sort decides what the record owes, and every later stage holds to its list. Three of its rules left F-358 out:
  1. The pass on an entry that the batch changed judges the batch's change to that entry. F-358 was such an entry: the gather changed only its pointer.
  2. The rule for "made false" reaches the other entries that state a changed behaviour or figure. F-358 states no figure. It says that the cost is unmeasured.
  3. The evidence script links entries to the landed facts only through the unchanged entries, and only at the worktree's head. The gather had cut F-358's link to the measurement, the number of row R-641, before the head. The run itself wrote F-358's new pointer to F-460, after the evidence.
- **The change.** The patch has three parts:
  - The evidence script adds two parts to `cites.md`: each changed entry with what it names now and what it named at the base, and each claim of no measurement beside the figures of what its entry names or named.
  - The sort's brief gets two new rules and one wider rule: read each listed entry against what it names, by the record's consistency check; an entry that says that a cost is unmeasured, beside a figure of that cost, is made false unless it says where the cost was measured.
  - The rule for "made false" now also covers a figure that the batch measured, and claims that a thing is not measured, and it searches FACTS's text as well as its titles.
- **The pilot.** I ran the changed Sort stage four times on climb batch 39c's landing. With the general rule alone, the sort still passed F-358 (runs 1 and 2). With the final change, both runs listed F-358 as made false (runs 3 and 4). They also listed F-12, which the record correction `9f5ddbc478` corrected for the same reason.

## 2. The case

- F-460 entered FACTS in rung D's commit of climb batch 39c: `git log -S'- F-460 ' --format='%h %ad %s' --date=short -- explorations/coordinator/FACTS.md` prints `1232ddc856 2026-12-09 Compiled path: no transaction check at an uncaptured local, ...`. The landing's run is `explorations/compile-ladder/climb-batch-39c/record-landing/` (`run.env`: `BASE=229ff3c18`, `LANDING=5591d372a`, `AT=e62bfbded`, the worktree `/home/user/fortress-landing-39c`). Its commits on `main` are `cd1d0737b1` and `8ea78b8dc7` (the Workflow run `wf_a1682543-b05`).
- At the base, F-358 named R-641 for the check, and R-641's claim held the probe's measurement. `rows.md:41`, "Row 641, closed as FIXED":

      - Claim at the base: compiled code calls `BaseTask.inATransaction()` before every read and write of a mutable local, top-level variable or `var` field, outside `atomic` too: about 1 to 2 ns a check, 64 % of a loop over an array with mutable locals (7 checks an element), 9 to 15 % of a scalar accumulator loop

  The batch closed R-641. The close shortened its claim to "... outside `atomic` …" and moved the figures to its history, so they left the live ledger.
- The gather rewrote F-358 at 21:49Z. Only its pointer changed. `entries.md:359-374`, "F-358, changed":

      At the base: ... The rest has no measured share: the read through the store's wrapper with its checks and its `cast`, the range's closure for each iteration, and the transaction check (R-641) and the box on the accumulator (F-12, ...)
      Now: ... and the transaction check (the check that a captured local or a `var` field keeps, by the atomicity rule's repair, review-queue items 504 and 510) and the box on the accumulator (F-12, ...)
      - Written by the gather: 2026-12-09 21:49Z · rewritten · ... R-641 closed; the check that a captured local keeps

- The run then pointed F-358 at F-460, and F-460 holds a new timing of the check: "the check is gone from TxArray's loops (9 and 8 checks before, 0 after; its 20.75 ns an element against 8.03 ...)" (`entries.md`, "F-460, added"). F-358 landed still saying that the check had no measured share (`final.apply:42`). F-12 landed the same way with "No share of the 0.74 s is measured", although the probe's TxScalar is `bench1t`'s loop. The record correction `9f5ddbc478` (2026-12-11) rewrote both.

## 3. The cause, stage by stage

The three questions of the task, first.

- **Did the sort choose its entries only from the landing's own changes?** No. It gives a pass to each entry that the range added or changed (`sort.md:40`), and a change of kind "made false" to each other entry that states a behaviour or figure that the batch changed (`sort.md:43`). But each rule has a narrow scope. The pass judges the batch's change to the entry, against the entry's ground. "Made false" looks for entries that state the changed behaviour or figure.
- **Was F-358 outside them?** No. It was one of the 36 entries that the batch changed (`entries.md:5`). The sort gave it C20, a pass of weight low on its pointer alone (`owed.md:28`):

      - C20 | home: F-358 | kind: the pass | weight: low | ground: entries.md F-358, now: "the transaction check (the check that a captured local or a `var` field keeps, ... review-queue items 504 and 510)" names review-queue items: the pointer is F-460, the check that the loop's captured accumulator keeps; one subject, the rehearsal's one timing of a dot loop | ...

- **Did some check look at the entries that cite a changed entry, and miss this one?** Yes, and it could not see F-358:
  - `cites.md`'s part "Other entries" lists the entries that name a changed entry or row. It skips the changed entries (`evidence.py:413`, `if not e.key or e.key in KEYS: continue`) and reads names at AT only. F-358 was a changed entry. At AT it named neither R-641 (the gather had cut it) nor F-460 (the run wrote that pointer later, by C20).
  - The part "The entries that share terms" matches only code spans and row numbers (`evidence.py:528-535`). F-358 names the check in prose. For F-460 it lists F-374, F-126, F-354, F-393 and F-455, not F-358 (`cites.md:258`).
  - After the writers, `facts-extract.sh 'F-460+'` lists F-12, F-358 and F-374. But no stage reads it: the checker's coverage class runs `F-N+` only for a split (`check.md`, "coverage").

The sort had all the facts in its own context. In its transcript (section 8) it reads F-358's line at 23:48:03Z, F-460's timing at 23:48:23Z, R-641's claim at the base with "64 %" at 23:49:01Z, and `plan.md:105-106` at 23:49:32Z. Those two adjacent lines are PLAN.md:134, with the 64 %, and PLAN.md:138, "the rest has no measured share (F-358)". Its C88 then judged PLAN.md:138 to stay true: ":42 and :138 F-358's timing, unchanged in substance" (`owed.md:113`).

Each later stage held to the sort's ground:

- **The entries writer.** Its brief says: "An entry that a citation alone changes keeps its other sentences" (`entries.md`, the brief, line 38). Its report on C20 says "Meaning: unchanged" (`entries-report.md:146-150`). In the fix round it left the cold reader's point on F-358 as "Wording in sentences that the batch and this round did not change" (`entries-report.md:65`).
- **The checker.** Its six classes are coverage, fidelity, form, subject, direction and routing (`check.md`, the brief, "The six classes"). The consistency check of `record.md:58` ("entries on the same subject agree, or state their different scopes or their conflict") is not one of them. Fidelity measures a change against its own ground. Its verdict was: "**C20** (F-358). Pass. "the transaction check on the accumulator, which the loop's closure captures (F-460, the compiled local's check)", Q1 and Q3." (`check.md:51`).
- **The cold reader.** It reads `clean.txt` and the worker skill only, so it cannot know the probe. It marked F-358 clear except for the wording of "6 to 7" (`cold-read.md:149-158`).
- **The judge.** It rules on the changes of `owed.md` and on each writer's "Not in owed.md" (`judge.md`, "The question"). It applied C20 as written.

So the cause is the scope of the sort's rules and of its evidence. No step compared an entry's standing claims with the facts that its own citations lead to.

## 4. The change

The patch `contradicted-entries-2026-12-11.patch` changes three files under `explorations/coordinator/tools/record-landing/`. `git apply --check` passes on `main` at `53afbaf676`: these files are the same at AT and on `main`.

- **`evidence.py`** adds two parts to `cites.md`, after "Other entries". Section 5 shows what each finds for climb batch 39c.
  - "The changed entries that name a changed entry or row, now or at the base": each changed entry, with what it names now and, after "at the base only", what it named at the base and no longer names, with the sentence at the base.
  - "The claims of no measurement beside a measurement": each sentence that says that something is not measured or not timed, in an entry that names a changed entry or row now or named one at the base. Beside it are the sentences with a figure (a number with %, ns, ms, s or times) of each entry or row that it names: an entry's line now, and a row's claim now and at the base.
- **`test_evidence.py`** gains two tests, one for each part. With the patch, `python3 test_evidence.py` prints `Ran 10 tests ... OK`. With `main`'s `evidence.py`, both new tests fail ("no section of the changed entries in cites.md", "no section of the claims of no measurement in cites.md") and the 8 old tests pass.
- **`sort.md`** changes in four places:
  - "Where the sources are" names the two parts.
  - The rule for "made false" now covers "each behaviour or figure that the batch changed or measured". It covers an entry that "states that it is not measured, not run or not known", and it adds a search of FACTS's text, since the title queries read titles only.
  - New rule: read each listed entry whole against what it names, and against a closed or rewritten row's claim at the base, by the consistency check of "What an entry is". A claim that fails gets a change of its own, of kind "made false", also where the batch changed only a citation.
  - New rule: an entry of the part on claims of no measurement is made false, at weight high, unless it says beside its claim where the cost was measured. "A figure of the same cost in another program or loop measures the same thing." Weight none is allowed only where the two are different costs, both named.

The writers, the checker and the judge are unchanged. A new "made false" change reaches them as any other change of `owed.md` does.

## 5. The pilot

**How it ran.** The replay mode could not run the changed briefs. `record-landing.js:47` fixes the briefs' folder to the main tree (`const T = '/home/user/fortress/explorations/coordinator/tools/record-landing/'`). The task forbids changing the live briefs, and this session has no Workflow tool. So I piloted only the stage that I changed: `prepare.sh` with the changed `evidence.py`, then the sort with the changed `sort.md`.

- The worktree is `/home/user/fortress-landing-39c-pilot`, on the local branch `record/landing-39c-pilot` at the landing's AT, `e62bfbded`. Its three tools files carry the patch, uncommitted.
- Each run was a headless Opus session with the Sort stage's own launch message (`record-landing.js:109`), in which `T` is the pilot worktree's tools folder:

      cd /home/user/fortress-landing-39c-pilot
      claude -p --model opus --session-id <uuid> --permission-mode acceptEdits --allowedTools Bash Read Write Edit Grep Glob Skill --output-format json "$(cat tmp/pilot/prompt.txt)"

  `tmp/pilot/prompt.txt` holds, in full:

      Read your brief and follow it: /home/user/fortress-landing-39c-pilot/explorations/coordinator/tools/record-landing/sort.md

      Your batch: climb batch 39c, its base 229ff3c188c93d21a4996f08459e1e7f25c453a0, its landing commit 5591d372a119503f1da70c14305304c682de0bce. Your worktree: /home/user/fortress-landing-39c-pilot. The run's folder: /home/user/fortress-landing-39c-pilot/explorations/compile-ladder/climb-batch-39c/record-landing/
      First run, exactly: /home/user/fortress-landing-39c-pilot/explorations/coordinator/tools/record-landing/prepare.sh 39c 229ff3c188c93d21a4996f08459e1e7f25c453a0 5591d372a119503f1da70c14305304c682de0bce e62bfbded28579b9c34af920fb8690cda2932e9f /home/user/fortress-landing-39c-pilot record/landing-39c-pilot

- Between runs I removed `owed.md`, and `cites.md` where the evidence changed. The pilot's `entries.md`, `rows.md`, `plan.md` and `checks.md` are byte for byte those of the run (`cmp`).

**The evidence.** For climb batch 39c, the new part on changed entries lists 30 entries. Among them, F-12, F-358 and F-374 have "at the base only, R-641 (closed as FIXED)". The part on claims of no measurement lists four entries:

      - F-12 (FACTS.md:10): No share of the 0.74 s is measured.
        - R-641 (closed as FIXED), claim at the base: ... about 1 to 2 ns a check, 64 % of a loop over an array with mutable locals (7 checks an element), 9 to 15 % of a scalar accumulator loop
      - F-18 (FACTS.md:12): A class loader that would give an instance class a `double[]` field ... does not exist and is unmeasured.
      - F-358 (FACTS.md:34): The rest has no measured share: ... and the transaction check (...) ...
        - R-641 (closed as FIXED), claim at the base: ... 64 % of a loop over an array with mutable locals ...
      - F-65 (FACTS.md:71): Its time with the memo off has not been measured since;

`cites.md` grows from 59,282 to 73,907 bytes.

**The results.** In the table, "sort.md" names the version of the brief that each run used.

| Run | sort.md | F-358 | F-12 | Other findings |
|---|---|---|---|---|
| The run of 2026-12-10 | as on `main` | C20, the pass on its pointer only | C1, the same | — |
| Pilot 1 | general rule only: read the listed entries against what they name | C20, the pass on its pointer only | C1, the same | F-340 made false (C38) |
| Pilot 2 | pilot 1's, with the consistency check and "a pointer alone states no scope" | C20, "read against F-12 and R-641 (closed)", pointer only | C1, the same | F-351 made false (C38). F-340 judged consistent (C44). PLAN.md:138 judged to stand (C84) |
| Pilot 3 | the patch | **C41, made false, weight high** | **C40, made false, weight high** | F-340 made false (C39). F-18 and F-65 weight none, "different costs" (C54, C57) |
| Pilot 4 | the patch, run again | **C42, made false, weight high** | **C41, made false, weight high** | F-340 made false (C39). PLAN.md:138 made stale (C65). F-18 and F-65 weight none (C47, C48) |

The decisive lines, pilot 3's `owed.md:51-52`:

      - C40 | home: F-12 | kind: made false | weight: high | ground: F-12's "No share of the 0.74 s is measured", beside the transaction check's measured share of a scalar accumulator loop, 9 to 15 % at about 1 to 2 ns a check (`perf-probes/transactions/REPORT.md`; R-641's claim at the base) and the check's cost in a loop over an array, 20.75 against 8.03 ns an element (F-460); the entry says nowhere that the check was measured elsewhere | ...
      - C41 | home: F-358 | kind: made false | weight: high | ground: F-358's "The rest has no measured share: ... and the transaction check (...)", beside the same figures (`perf-probes/transactions/REPORT.md`: 64 % of a loop over an array with mutable locals, 9 to 15 % of a scalar accumulator loop; F-460: 20.75 against 8.03 ns an element); "A loop of this shape ... runs on `main`, untimed" stays, another program untimed | ...

And pilot 4's `owed.md:53`:

      - C42 | home: F-358 | kind: made false | weight: high | ground: "The rest has no measured share: ..., and the transaction check (...)": the check's share was measured in loops of the same shape: 64 % of a loop over an array with mutable locals and 9 % to 15 % of a scalar accumulator loop (`perf-probes/transactions/REPORT.md`; R-641's claim at the base), and after R-641's fix 20.75 against 8.03 ns an element in TxArray (F-460); the clause states that the check's cost was measured there, and that the loop's own accumulator, in its closure, keeps it (F-460) | ...

So the general consistency rule alone did not catch F-358 in two runs. Both of those sorts read F-358 against what it names and judged its claim to concern its own loop. The pairing of the claim with the figure, with the rule that a figure of the same cost in another loop measures the same thing, caught F-358 and F-12 in both runs.

**The cost.** These are the wall times of the agent sessions, for cost only. The machine had 4 CPUs (Intel Xeon @ 2.30GHz, cpu family 6, model 173) and booted at 2026-12-11 15:46:02 UTC. The tokens come from `spend.py` over each session's transcript.

| Run | Minutes | Tool calls | Tokens written | Tokens read |
|---|---|---|---|---|
| Pilot 1 | 12.0 | 70 | 307.6K | 14.91M |
| Pilot 2 | 10.0 | 50 | 309.4K | 10.63M |
| Pilot 3 | 9.7 | 41 | 305.9K | 8.31M |
| Pilot 4 | 8.6 | 44 | 277.4K | 8.91M |
| All four | 40.3 | 205 | 1.20M | 42.76M |
| The run's own sort, 2026-12-09/10, a Workflow agent | 22.8 | 126 | 550.3K | 43.47M |

The change does not raise the stage's cost: the runs with the patch wrote no more than the runs without it. The new parts add about 5K tokens of reading. The evidence script's time stays within seconds.

## 6. Limits

- **Only the Sort stage ran.** No writer, checker, cold reader or judge ran on the pilot's `owed.md`, so the pilot does not show F-358's final text. The record correction `9f5ddbc478` already wrote that text on `main`.
- **One landing, two runs of the final briefs.** The runs differ. F-340 was made false in pilots 1, 3 and 4, and judged consistent in pilot 2. PLAN.md:138 was made stale only in pilot 4: pilot 3 marked it to follow F-358's rewrite, with no change.
- **The claim-of-no-measurement part is lexical.** It finds "not measured", "no measured", "unmeasured", "untimed", "not timed" and "not profiled", within 60 characters. A claim worded otherwise ("no share is known") is not paired. It reads only entries that name a changed entry or row, now or at the base. An unlinked entry is left to the wider "made false" rule and its search of FACTS's text, which the pilot did not test on its own.
- **PLAN lines are not in the new parts.** The rule names entries. PLAN.md:138 restated F-358's claim. `plan.md` already lists it, and only pilot 4 acted on it.
- **Not piloted:**
  - a consistency class in the checker, which would read `facts-extract.sh 'F-N+'` after the writers and so see the pointers that the run itself writes;
  - step 3 of the order, the run over the whole record.

## 7. Decisions

- **The sort, not the checker.** The sort decides what the record owes. The writers change only what `owed.md` lists, and keep the other sentences of an entry that a citation alone changes. The checker checks each change against its ground. A change in the sort reaches every later stage with no other edit. Alternative: a seventh class, "consistency", in `check.md`, not piloted. The curator's rule does not choose. I acted on the reading that "the pass" is the sort's.
- **A mechanical pair for the measurement case.** Two runs of the general rule passed F-358, each by bounding its claim to its own loop. So the evidence pairs each claim of no measurement with the figures of what its entry names, and the brief rules on scope. Alternative: the general rule alone, which failed in pilots 1 and 2.
- **The pilot of one stage, outside the Workflow.** The reason is in section 5. Alternative: apply the patch on a branch, point `T` in `record-landing.js` at that branch's worktree, and run a replay with `at: 'e62bfbded'`. That costs about 2M tokens written, by the README's figure for climb batch 24's replay.

## 8. For the coordinator

- **F-340 is live on `main` and contradicts F-347.** F-340 says: "A place whose value is no JVM constant is filled before `run()` (F-347), so a coercion that raises stops the program before `run()`". F-347 says that a place whose type names a type parameter is "filled once, at the place's first evaluation" (`compiler_tests/NumeralGenericPlaceCompiled`, since R-957's fix in `1232ddc85`). Three of the four pilot sorts listed F-340 as made false (pilot 3's `owed.md:50`). The run of 2026-12-10 did not list it. This is read in the record only; no run of the tree is behind it. It is an entry that step 3, the run over the whole record, would reach.
- **The replay mode reads its briefs from `main`** (`record-landing.js:47`). It cannot pilot a changed brief as the README's "Running it" implies. Step 4 of the order needs the patch on `main` first.
- **The pilot worktree is left in place.** It is `/home/user/fortress-landing-39c-pilot`, on the local branch `record/landing-39c-pilot`, not pushed. Its `tmp/pilot/` holds each run's `owed.md`, the versions of `sort.md` that runs 1, 2 and 3-4 used, the `cites.md` files, and each session's JSON result; `tmp/` is scratch. To remove it: `git worktree remove --force /home/user/fortress-landing-39c-pilot && git branch -D record/landing-39c-pilot`.
- **For FACTS:** none. The findings are about the workflow, not the tree.
- **Rules for the skills:** none beyond the change itself.
- **Questions for the curator:** none. The change is his rule of 2026-12-11. Steps 3 and 4 are the coordinator's.

## 9. The transcript index

The 0-based line index of each JSONL transcript under `projects/` on the `transcripts-blinded` branch. In this container the same files are under `~/.claude/projects/`, with the same line counts. To print one line verbatim:

    python3 -c 'import json,sys; d=json.loads(open(sys.argv[1]).readlines()[int(sys.argv[2])]); print(d.get("timestamp")); print(json.dumps(d["message"]["content"], indent=1, ensure_ascii=False))' FILE LINE

The run of 2026-12-09/10. The sort, `-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_a1682543-b05/agent-ac15087a44ff82403.jsonl`:

- 51, 23:48:03Z: `entries.md`'s F-358 block, "(R-641)" at the base.
- 57, 23:48:23Z: F-460's block, "20.75 ns an element against 8.03".
- 60, 23:49:01Z: `rows.md`'s Row 641, its claim at the base with "64 %".
- 80, 23:49:32Z: `plan.md`'s PLAN.md:134 (64 %) and PLAN.md:138 ("the rest has no measured share").
- 355, 00:08:11Z: `owed.md` written: C20, C29, C88.

The entries writer, `-home-user-fortress-landing-39c/e368ecc9-9689-4e4b-a011-165e5894c966.jsonl`:

- 440, 00:21:59Z: `record.apply`, F-358 with its pointer alone changed.
- 575, 00:26:07Z: `entries-report.md`, C20 "Meaning: unchanged".
- 841, 01:03:35Z: the fix round, F-358's "6 to 7" left as wording.

The checker, `.../wf_a1682543-b05/agent-a47524d5414e4da50.jsonl`:

- 291, 01:00:02Z: `check.md`, "C20 (F-358). Pass."

The pilot runs, in this container only, under `~/.claude/projects/-home-user-fortress-landing-39c-pilot/`:

- pilot 1: `69e5201b-3181-4438-a330-af811fcfd3f4.jsonl`
- pilot 2: `ebe7e7bb-467d-4990-b88f-51c01cc8f79a.jsonl`
- pilot 3: `6375d157-9f3b-46dd-a0df-4113e23fd015.jsonl`
- pilot 4: `ae898b81-833b-416f-b447-50ea19d1e10d.jsonl`

The sessions' thinking is redacted in all four.
