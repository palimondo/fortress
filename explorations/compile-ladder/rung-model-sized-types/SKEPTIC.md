<!-- Climb batch 40b, rung Z (rung-model-sized-types): the skeptic's check of decision D's two diffs applied, the adapted checks and the record; three corrections of the record, none contested; verdict approved. -->

# Rung Z: the skeptic's check

Head judged: `e837e028e8` (the worker's last commit). One launch of the skeptic worked the rung; no earlier `SKEPTIC.md` was on the branch. Verdict: **approved**. The change is right: both diffs are applied exactly as written, no model line is changed beyond them, the adapted checks assert the same values, and the runs agree with the folders. Three corrections of the record were made, each a settled correction, none contested.

The rung changes no code of the original tree (`git diff --name-only 0f595ad34f...HEAD` lists 24 paths, all under `explorations/`), so no harness test, stage or suite applies, and the worker built nothing. The batch's base build `/home/user/fortress-base40b` is at `eaf3b4ebc5`, an ancestor of the base `0f595ad34f`; the 38 commits between them change only `.claude/`, `docs/revival-story/` and `explorations/` (`git diff --name-only eaf3b4ebc5 0f595ad34f`), no code and none of the rung's programs. So the old code is the base's code. My programs and outputs are under `tmp/rung-model-sized-types/skeptic/`. Every run was at `FORTRESS_THREADS=1` under `nice -n 19`, with a `timeout` of 120 s for each program. No program here writes a mutable variable that the rung adds (the checks' `var`s are as on the base), so no run at four threads was needed.

## What I checked

1. **The stages.** None ran, rightly: no changed path is outside `explorations/`. The report's tables are those of the worker's head; it declares no count or distance table.
2. **Test first.** No harness test exists for a change to microGPT's programs. The worker's before is F-58's command on the base files (`f58.sh base c4 apl`, call `zswTkb` at 01:08:31). The first `git apply` came later, at 01:12:18 (`UDGS1B`). The worker's after is the same command on `cbcf11f28c` (01:17:25, `Q3jnRr`), after the last change of a program. Its outputs, `tmp/rung-model-sized-types/f58-base.txt` and `f58-after.txt`, say what REPORT.md quotes: `crashes 3 / FlatData.fss 2 / total 2` and `crashes 2 / FlatData2.fss 2 / AplMgSyntax.fsi 1 / total 3` before; `crashes 0 / total 0` and `crashes 0 / AplMgSyntax.fsi 1 / total 1` after. The APL program's site after is in `MicroGptApl.fss:49:1-110:2` (the object `Gpt`) and `:116:1-117:105` (`adam`), each with `errors=1` (`f58-after/apl/run.txt:798-799`).
3. **The diff, line by line.** I re-applied both diffs to the base's files, laid out with `git archive 0f595ad34f` outside any git repository, and compared the result with the head:

       git apply --check $R/*.diff && git apply --check $R/apl/*.diff && git apply --check $R/*.diff $R/apl/*.diff && git apply $R/*.diff $R/apl/*.diff
       c4check0 / aplcheck0 / bothcheck0 / applied / done     (no cmp line: all 17 files equal the head's)

   Each of the 17 head files also equals its folder copy (`cmp`). Commits `79ef82965b` and `aee4080ce4` hold exactly the 7 and the 10 files. The 5 spans `apl⦇ … ⦈` of `MicroGptApl.fss` are equal on the base and the head (a regular expression over both). The loaders' two lines are the diffs' own: `parseRow` at `Array[\RR64,ZZ32\]` (`explorations/run-c4/src/FlatData.fss:44`, `explorations/apl/mg/FlatData2.fss:47`) and `ignore(parseRow(line, out, 0))` (`FlatData.fss:64`, `FlatData2.fss:67`). `ignore(_:Any):()` is `Library/FortressLibrary.fsi:30`. The five check files change only as REPORT.md's tables say. The section asks for `checkFd` as a top-level generic function with `1.0 p0`, and the worker followed it. `1.0 p0` multiplies by one exactly, so the perturbed weights equal `p0.copy()`'s.
4. **The library's way.** `vector[\RR64,4\](0.0)` is the library's sized constructor (`Library/FortressLibrary.fss:2876-2877`). `0 p0` and `tabulatedVector` are the quick-check diffs' own spellings. The shim's `step4` follows the shim's existing renaming of C4's members. Nothing in the rung is a device the library already provides.
5. **Assertions kept.** I extracted every `report(` call, tolerance, `goldensDir`, `readVector(` and `eps` line of the three adapted checks, base against head. Two kinds of difference appear and nothing else: `checkFd`'s two `report` lines and `eps` move to the top-level function, and the two `checkFd` calls gain `gpt, p0` and `tabulatedVector` keys. In `MicroGptAgainstC4.fss` no such line differs.
6. **Differentials** (section below).
7. **Defects.** The report names no new defect, and my programs measure none of the change's. The compiled stop that my run meets is R-1300 (rung D's in this run), as the folder gives it.
8. **The ledger.** I compared `ledger.py find --open --all --cites FILE` for the 22 edited program files with the record's list. Both name the same 16 rows: 62, 173, 286, 295, 299, 305, 310, 342, 798, 918, 1002, 1092, 1117, 1427, 1428, 1433. The new lines of R-1427 and R-918 add no case or cause; each replaces the sentence on C4's `×` with one on the sized vocabularies. Two rows cite lines that the diffs move, and record.md had kept both unchanged (fix 2 below). `find` on my own words ("parseRow", "MicroGptFlat", "MicroGptApl", "FlatArrays2", "AdamC4", "C4 sizes") prints no other open row whose claim the change makes false.
9. **The report.** I opened each line that the five provenance lines and the other citations name with `sed -n`. Each says what the report claims of it, with two exceptions (fix 3). The FACTS sentences: F-58, F-478, F-479 and F-450 are quoted rightly. F-59 and F-364 also name the flat program's clause-form sum, `matOffset`, which the diff removes, and record.md missed them (fix 1). F-156 names `plane` in C4's vocabulary, which is still declared in `FlatArrays.fss:111`, so its sentence stands. F-362's two sums of the sign `∑` still stand (`MicroGptFlat.fss:25`, `:44`). The R-1427 wait is right: a grep of every `opr` in the two vocabularies and the glue shows none whose parameter is an array type without sizes. On the base, the ones that took two such arrays were `FlatArrays.fss:25`, `:26` and `:210` and `FlatArrays2.fss:214` (with `FlatArrays.fsi:15`, `:16` and `:59` and `FlatArrays2.fsi:148`).
10. **Competing declarations.** The rung adds `checkFd` (top-level in both full checks), `gpt4` and `step4` (`explorations/run-c5/src/AdamC4.fss`). A grep of `explorations/run-c4/src`, `explorations/apl/mg`, `explorations/run-c5`, `Library` and `ProjectFortress/LibraryBuiltin` finds no other declaration of these names. The rung adds no name to the original tree.
11. **Failure modes.** No loud failure becomes a quiet value. `ignore` discards the count that walk already discarded on the base.

## Differentials: my programs, base's files and code against the head's

Each program ran on the base's files with the old code (`old-fortress.sh`) and on the head's files with the rung's build. The rung's build is the base's code, so these differentials measure the programs.

- **The five training steps of each model, under walk** (each program's own `run`, which neither the worker nor the folders' checks ran on this tree). Run from the laid-out `explorations/run-c4/src` and `explorations/apl/mg`, as `timeout -k 5 120 old-fortress.sh … MicroGptFlat.fss` and `timeout -k 5 120 bin/fortress MicroGptFlat.fss`. The same for `MicroGptApl.fss`.

      base C4:   step 1 loss 3.365966947584851 … step 5 loss 3.2208830897506235   rc=0 secs=40
      head C4:   step 1 loss 3.365966947584851 … step 5 loss 3.2208830897506235   rc=0 secs=39
      base APL:  step 1 loss 3.365966947584851 … step 5 loss 3.2208830897506235   rc=0 secs=49
      head APL:  step 1 loss 3.365966947584851 … step 5 loss 3.2208830897506235   rc=0 secs=47

  All five losses are equal digit for digit, on both programs and both trees (`walk-base-MicroGptFlat.txt`, `walk-head-MicroGptFlat.txt`, `walk-base-MicroGptApl.txt`, `walk-head-MicroGptApl.txt`).
- **The compiled checker over the checks that the rung adapts.** These are programs that F-58's command does not read: `MicroGptFlatCheck`, `MicroGptAplCheck`, `AdamC4` and `MicroGptAgainstC4`, laid out in one folder with what they import. The command is `plan-31/probes/model-closure/run.sh check` with those four targets after the library, counted by `sites.py`:

      base: crashes 0 / MicroGptFlatCheck.fss 1 / MicroGptAplCheck.fss 1 / total 2     (AdamC4 errors=0, MicroGptAgainstC4 errors=0)
      head: crashes 0 / MicroGptFlatCheck.fss 1 / MicroGptAplCheck.fss 1 / total 2     (AdamC4 errors=0, MicroGptAgainstC4 errors=0)

  The one site of each full check is the same line on both trees: `if s = 0 then g0.assign(fn (i: ZZ32): RR64 => g[i]) end`. The checker says 'An 'if' clause without corresponding 'else' has type Array[\RR64,ZZ32\] instead of type ().' on the base and '... has type Array1[\RR64,0,4192\] ...' on the head (`MicroGptFlatCheck.fss:71:9`, `MicroGptAplCheck.fss:73:9` on the head). The site was there before the rung. The rung neither causes nor touches it, and no value that a check asserts depends on it (for the batch after, below). The adapted shim and C5's check have no site; they had none before either.
- **The compiled path under the one library** (`FORTRESS_LIBRARY=one`, a private copy of `caches-one`, `fortress link MicroGptFlatQuick.fss`, then `fortress run`; the base's from a copy of the base build's `caches-one` through `old-fortress.sh`):

      base: Library/FortressLibrary.fsi:1622:7-10: / T is not in the kind env [][][] / File MicroGptFlatQuick.fss has 1 error. / link rc=255
      head: link rc=0 secs=36 / loader: ... diff 0.0 PASS / corpus: ... diff 0.0 PASS / java.lang.IllegalMonitorStateException / run rc=1
            at RangeInternals$CompactFullRange2D$RTTIc.lazyInit(...)  at FlatArrays$\=fn@123... (FlatArrays.fss:123)

  On the base, C4 stops at the checker's internal error (R-1346, F-58). On the head, it links, passes the loader and corpus checks, and stops at R-1300 in the batched product at `explorations/run-c4/src/FlatArrays.fss:123`, as decision D's folder reports (its REPORT.md, "In short", "Compiled run"). Rung D works on R-1300 in this run, so this stop can move on the merged tree.

## Findings and fixes

All three are corrections of the record, settled by the brief ("For the landing": "Quote in record.md each sentence of theirs that your change makes false"; item 9 of the skeptic's checks; the skill's `records.md`: "If your work changes what a row says, write the row's whole new line"). None is contested.

1. **`a024d3d6e0`: record.md quotes the sentences of F-59 and F-364 that decision D makes false.** F-59 says: "The flat program of the model has one clause-form sum, `∑[j <- 0#i] matCount(j)` in `matOffset` of `explorations/run-c4/src/MicroGptFlat.fss`." F-364 says: "the flat program's one clause-form sum does not (F-59)". The diff removes `matOffset` with the layout table. `grep -n '∑\|SUM' explorations/run-c4/src/MicroGptFlat.fss` now prints only `:25` (`∑ e`) and `:44` (`∑ vm`), two sums over arrays. Each false sentence is quoted with the words that make it true.
2. **`52c0579120`: record.md gives R-286 and R-1002 whole new lines.** The diffs move the lines that these two rows cite, and record.md listed both as unchanged. R-286 cites the `*` rule at `explorations/apl/mg/AplMgSyntax.fsi:234`, now at `:238`. It also cites `pow` at `AplMg.fss:37`: `pow` was at `:38` on the base and is at `:40` now. R-1002 cites lines 50 and 51 of `explorations/run-c4/src/FlatArrays.fss`, the two postfix `^T` declarations, which are now at `:47` and `:48`. R-286's notes have no room for a note: with one, they would hold 809 characters, over the limit of 700. So each row gets a whole line with its citations moved, linted: `ledger.py check: .../rows2.txt, 2 rows, 0 fail the template`.
3. **`0d84dde35a`: two sentences of REPORT.md.** The precedent line cited the base's `explorations/run-c5/src/AdamC4.fss:5`, the shim's import. The shim's renaming of C4's members is at `:6-7`. The report also said that a `diff` of the two full checks past their headers shows three lines only. It shows the component's name, three imports, the title line, the path and the name in the `fail` line, as it does on the base.

The worker's account of its decisions is left as written. I differ from it in one place. REPORT.md and its FACTS entry say "no compiled run measured here", which is true of the worker's own runs. My compiled run above is in this file only, because rung D's work on R-1300 can change that stop on the merged tree.

## Points to report reached

These are the rung's own eight points, each reversible, as REPORT.md's "Points to report" lists them. The evidence above agrees with each. In each loader, the lines that no size forces, `parseRow` and `numbersOf`, are the worker's to make and report under P-87, for the curator. Their how and why are in REPORT.md, "The loaders' two lines that no size forces". No point holds the push.

## Left open, for the batch after

- **Settled fix: the microGPT walk-through.** The pages under `docs/microgpt/` quote and link C4's lines as they were before decision D: `nParams` and `zeros(` appear in `adam.html`, `arrays.html`, `check.html` and `listing.html`, and the line links run from `task.html:147` on. The precedent settles it: `068ba72542` brought the walk-through "in line with the model after its four diffs", built by `explorations/microgpt-walk/build.py`. That work is for the batch after: no rung of this run may edit `docs/`.
- **Settled fix: one `if` without `else` in each full check.** The site is `if s = 0 then g0.assign(...) end` (`explorations/run-c4/src/MicroGptFlatCheck.fss:71`, `explorations/apl/mg/MicroGptAplCheck.fss:73`). Under the compiled checker its clause has an array's type where it must have `()`: "If there is no else clause in an if expression, then every clause must have type ()" (`Specification/basic/expressions/if.tex`, "If Expressions"). It is the same on the base and the head. Walk checks no static types, so it runs the line. Writing the clause so that its type is `()` changes no asserted value. It is a check's line, outside this rung's adaptation, and is work for the batch after.

## Files

The rung's files are the 17 of the diffs, the 5 of the checks and the shim, and this folder's `REPORT.md`, `record.md` and `SKEPTIC.md`, all under `explorations/` (STAGE_BLIND). My commits change only `record.md`, `REPORT.md` and this file.
