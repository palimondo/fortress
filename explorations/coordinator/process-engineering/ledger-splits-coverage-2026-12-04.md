<!-- Whether the gap-ledger splits of 2026-12-02 ran over the whole ledger, how many rows of the ledger on main at 8ba8abb24 still hold more than one defect that can be fixed, tested and closed apart, and what such a row does to the FACTS and POSITIONS entries that cite it after the re-sort of 2026-12-04. -->

# The ledger splits: what ran, what is left, and the effect on FACTS

The curator asked whether the ledger splits were forgotten, and what a row that holds several defects does to the record. Base: `main` at `8ba8abb24`, 2026-12-04. Nothing in the ledger, FACTS or POSITIONS is changed by this note.

## In short

- **The splits ran, over every open row.** The find read all 650 rows open at its base. 179 rows were candidates. 51 were split and 128 rejected, and no candidate was left without a verdict. R-30's split was then undone (R-1175 retired), so 50 splits stand. The split chain ran every planned step. One verification has no committed result: the per-row who-cites check of the 47 later splits.
- **What is left.** I read 200 of the 723 open rows. 110 of them I read whole: every row that the find did not read, and every open row that tonight's re-sort rewrote. The other 90 are a seeded random sample of the rest. I also read the 12 rejections that rest on the switch-over.
  - 7 rows hold two or more defects by the curator's test, with no doubt: R-908, R-1211, R-1217, R-1240, R-368, R-442 and R-463.
  - 16 more are borderline: they pass the curator's literal test, but the night's own conventions count them as one.
  - 5 more fail on both paths in separate code. Brief 01 counts such a row as one defect.
  - My estimate for the whole ledger is about 15 clear rows (2 % of the open rows; the samples' 95 % bounds allow up to about 70) and about 45 borderline rows. Before the night, 50 of 650 open rows (7.7 %) held several defects by the night's own judgement.
- **New multi-defect rows still arrive.** Tonight's re-sort added 12 rows. One holds two defects (R-1240) and one is borderline (R-1248). The re-sort's rules for writing rows (`tools/record-clarity/resort.md`, "Defects and ledger rows") do not state the one-defect rule, and its checker does not check it.
- **The effect on FACTS.** After the re-sort, an entry names a defect only by its verdict, the row and a few words, so the row is the only description of the defect. If a landing fixes one defect of a two-defect row, it cannot close the row. An entry whose verdict that fix made false then stays as it is, and no check finds it. Two rows give entries that can go stale in this way: R-1211 (F-92, F-137, P-76) and R-368 (F-106). F-366 and P-173 can too, through R-1017, if the curator counts a row that fails on both paths as two defects. If the landing closes such a row anyway, `ledger.py close` rewrites the row to one line. The other defect's text then remains only in the history file.

## 1. What ran

### How the candidates were found

The find (step S01, brief `overnight-2026-12-02/evidence/briefs/01-find-several-defects.md`) read the whole open ledger and no closed row. Its 26 chunks (`args/01-find-a.json`, `args/01-find-b.json`) list exactly the 650 rows that were open at `d62c4a360`, the commit before the first split:

    $ (script over git show d62c4a360:explorations/fortress-gap-ledger.md and the two args files)
    open at d62c4a360 650 find 650 open-not-read [] read-not-open []

- Sonnet judged each row from the row's own text alone ("Open nothing else", brief 01, step 2).
- The find ran twice: the boot note at `91a454afa` says the corrected brief "runs again on all 650 rows". The second run's result:

      $ python3 explorations/coordinator/overnight-2026-12-02/evidence/make-args.py find
      find: 26 files, 0 unfinished, 650 rows judged: one 472, several 157, unsure 21
      sample: 6 of the 7 marked several (343 675 854 1036 202 529), 0 unsure (); of the other 43, 6 marked several (510 252 1059 729 71 285), 0 unsure ()

- The candidates were the 178 rows marked several or unsure, and R-30 from the sample of 2026-11-30: 179 rows in all.
- The 472 rows marked one had no second reading. This was the plan's design: the find was tuned for high recall, and the Opus writers filtered what it marked (PLAN, S01 and S14). The find's recall was measured only on the 50-row sample. S20 found that 3 of the sample's 7 rows really held several defects, and the find marked all 3 (`row-splits-2026-12-02/CHECK.md`, "The find on the sample").

### What happened to the 179

| Step | Brief | Result | Source |
|---|---|---|---|
| S14, the split writers (Opus) | 14 | 71 written, 108 rejected as one defect | boot note `91a454afa` ("the other 67 written splits"), with the first seven |
| S19 and S20, the first seven | 19, 20 | R-30, R-1036, R-202 and R-529 split; R-343, R-675 and R-854 rejected. HOLD 6 of 7: R-30's new row R-1175 retired | `CHECK.md`; `evidence/applied-first7.md` |
| G3 | 14, 18, 19 | each brief amended by S20's proposals | the briefs' "Added at G3" sections |
| S14b, the recheck (Opus), added by the coordinator at G3 and not in the plan | 14b | of the other 67: 32 pass, 15 repaired, 20 rejected | boot note `91a454afa` |
| S18 and S19, the rest | 18, 19 | 45 applied; R-262 and R-1020 refused because their citations had moved, then repointed again and applied; 43 `add` lines applied | `evidence/applied-rest.md`; `38a6ea0d1` |

The totals:

- 51 splits applied (4 + 47). R-30's split is undone in effect, so 50 stand.
- 128 rejections (108 by the writers, 20 by the recheck).
- 0 rows left without a verdict.
- New numbers R-1175 to R-1236. R-1175 is `RETIRED`, so 61 new rows are open.
- `git log --oneline --grep=split -- explorations/fortress-gap-ledger.md` lists the 51 split commits (`b5fb8caf5` to `1f884140f`) and two commits that add new numbers to the lines that cite the split rows (`1d7895e58`, `86c5aeb0b`). The other `add` lines are in commits whose subjects do not hold "split" (`applied-rest.md`, "The `add NEW<k>` lines").

Brief 13 is not part of the splits. It prepares the review of the `R-N` citation rewrite. The split chain's briefs are 01, 14, 14b, 18, 19 and 20.

### What did not run, or left no record

1. **The who-cites check of the rest.** Brief 19, step 2 asks the applier to compare, for each applied row, the query of who cites the old and new numbers with what `repoint.txt` gave. `applied-rest.md`, "Checks", records only `landing-check` and `record.py check --base`. A script for the comparison exists in the night's scratch, but no output of it is committed. The first seven had this check in S20.
2. **The night's evidence is kept only in scratch.** The find's 650 verdicts, the 179 split folders (the texts, `halves.md`, the repoint drafts) and the reasons for the 128 rejections are under the gitignored `tmp/overnight/`. The committed record holds the counts and the applied lists. It does not say why a marked row was judged to hold one defect. A VM restart or a cleanup loses these reasons (the `cloud-container` skill).
3. **The rejections and the split briefs do not agree.**
   - 12 writers rejected a row because the switch-over closes its parts together: R-71, R-82, R-305, R-316, R-348, R-349, R-374, R-381, R-442, R-463, R-528 and R-1059.
   - Brief 01 says the opposite (`briefs/01-find-several-defects.md:31`: "'Closes at the switch-over' or one shared fix in the future does not make two defects one"). S20 held R-529's split of three prelude omissions on that rule.
   - Brief 01 also holds two rules that conflict: "two areas, for example … walk and the checker" are several (`:24`), and "one behaviour that fails under both walk and the compiled path" is one (`:29`). Brief 14, step 2 keeps only the second.
4. **Rejections keep sentences that the recheck found false.**
   - R-495's claim still names the case "reached at `ZZ32`". S14b rejected the split because that face is gone (F-388).
   - R-496's notes still give the `VerifyError` case. S14b found that `1ce04203c` repaired it.
   - R-300's claim still says `fill` takes untyped lambdas. FACTS states that this form is no longer built (F-158).
   - A rejection writes no file, so these sentences stayed in the rows.

## 2. What is left

### Method

- I read the rows of the ledger on `main` at `8ba8abb24` myself: the claim, the status, the reproducer and the notes. I judged each by the curator's test: two things that can each be fixed, tested and closed apart. I applied brief 01's rules and the night's precedents (S20's holds; brief 14's amended step 2: a reading kept as a note is no defect, and neither is a behaviour that FACTS states as built).
- I sorted what I found into three classes. Decision 1 gives why.
  - **Clear**: two different wrong behaviours that need separate changes.
  - **Borderline**: the literal test counts two, but a convention of the night or a reasoned rejection counts one.
  - **Both paths**: one behaviour that fails on walk and on the compiled path in separate code.
- The 723 open rows fall into six strata. I read three of them whole. From the other three I drew random samples with Python's `random.Random(20261204).sample` over the sorted row numbers. I counted no closed row.

| Stratum | Rows | Read | Clear | Borderline | Both paths |
|---|---|---|---|---|---|
| Not read by the find: the rows that the splits made, R-1176 to R-1236 | 61 | all | 2 | 3 | 1 |
| Not read by the find: the rows that tonight's re-sort added, R-1237 to R-1248 | 12 | all | 1 | 1 | 0 |
| Open rows that the re-sort rewrote (`overnight-2026-12-04/evidence/reports/apply.md` rewrote 43 rows; 6 of them are closed) | 37 | all | 1 | 2 | 2 |
| Marked one by the find, not in the rows above | 447 | 50 sampled | 1 | 1 | 0 |
| Marked, then rejected by a writer or by S14b, not in the rows above | 117 | 25 sampled | 0 | 6 | 2 |
| Kept rows of the splits, not in the rows above | 49 | 15 sampled | 0 | 1 | 0 |
| All open rows | 723 | 200 | 5 | 14 | 5 |

- A targeted read outside the samples covered the 12 rejections that rest on the switch-over (section 1). It found 2 more clear rows (R-442, R-463) and 2 more borderline ones (R-349, R-1059).
- **Rates.**
  - The rows read whole: 4 clear in 110 (3.6 %).
  - The rows marked one: 1 in 50 (2 %; Clopper-Pearson 95 % interval 0.05 % to 10.6 %).
  - The rejected rows: 0 in 25 (upper bound 13.7 %), though the targeted read found 2 among them.
  - The kept rows: 0 in 15 (upper bound 21.8 %).
- **Estimate.** About 4 + 9 (2 % of 447) + 2 ≈ 15 clear rows in the ledger, about 2 % of the open rows. Adding the samples' upper bounds for the rows not read gives about 70. Borderline rows: about 6 + 9 + 28 + 3 ≈ 45.

### The clear rows, each with its defects

- **R-908** (prelude): the floats' `===` is answered by `=` (0.0 against −0.0, NaN against itself) ‖ the strings' `===` is by value, not identity, and the row says this half is by reading. They are separate declarations (`Library/CompilerLibrary.fss:66-68`). R-529's split, which S20 held, is the precedent.
- **R-1211** (walk): a `(T, T)` parameter unifies a tuple without promotion (`EvaluatorBase.java:634-637`) ‖ a lone `T` over tuples of mixed widths stays at their join, since there is no coercion of a tuple (`Coercions.coercionTargets`). The reproducer `TupleOrderMixedRefused` holds only the second.
- **R-1217** (codegen): a type assumption at a generic method's receiver (`XXXAsIfGenericMethodCompiled`) ‖ a type assumption at a call of an overloaded generic function (`XXXAsIfGenericFunctionCompiled`). The row has two messages and two tests. It was split from R-818 by message, and it kept two messages.
- **R-1240** (checker, added tonight): the readers that go through a type's parents (`TypeAnalyzer.ancestors`, used by `checkP` and by the overloading checker's `above`) see a conditional parent at no instance ‖ the readers of the clause itself (`excludesClause`, `transitivelyExcludes`, `TypeHierarchyChecker`) apply the inherited `excludes` at every instance. Both halves are by reading.
- **R-368** (codegen): one public method with an unmapped type makes the whole `import java` fail ‖ the message names the type, not the method. R-8's split, where R-1180 took the diagnostic away from the limit, is the precedent.
- **R-442** (prelude): a catalogue of omissions, with these tests:
  - the conversions `NN32` to `ZZ64` and `ZZ32` to `RR64` (`XXXInferPromoteNN32`);
  - the shifts (`XXXNNShiftRungP`);
  - `GCD` and `LCM` on `NN32` and `NN64` (`XXXNNGcdLcmRungP`);
  - `MIN` and `MAX` into `ZZ64` (`XXXMaxNN32IntoZZ64RungM`);
  - `check`, `/` on `ZZ32`, `^` on `ZZ64` and `asRR64`.

  It was rejected because the switch-over closes them all at once.
- **R-463** (prelude): `__cond` for the `if` that binds a generator (`XXXIfGeneratorClause`) ‖ `__whileCond` for the `while` (`XXXWhileGeneratorClause`). It was rejected on the same ground.

### The borderline rows

- **One pattern at two sites:**
  - R-122: the `property` declaration fails at top level (`IndexBuilder.scala:189`) and in an object (`:349`).
  - R-1113: the getter (`Common.scala:69`) and the setter (`:82`), by reading.
  - R-1067: the two binders of one construct, with one test.
  - R-1248: the same TODO in `FGenericFunction` and `GenericConstructor`, by reading.
  - R-852: duplicate value parameters and duplicate static parameters pass one check.
- **One guard, several constructs:** R-818 has one message and four `XXX` tests: the functional or dotted method, the assumed receiver, the dotted call's argument, and a functional method in the dispatch.
- **A family of missing declarations or commands:**
  - R-56: three subscript blocks, commented out. It was rejected because the mixed forms call the pair form.
  - R-349: the prelude's getters.
  - R-1059: `=/=` at `RR32` and at `RR64`, with one test.
  - R-1222: `remove`, `uninstall` and `removeApi`.
  - R-1223: `extract` and `install`.
  - R-1224: `hide` and `constrain`.
- **Layers of one unbuilt construct:**
  - R-50: the disambiguator, walk's `NI`, and the missing library operator.
  - R-482: the checker's `NI`, and the desugarer's throw, which is known by reading only.
- **A second face whose cause is not shown:** R-495. The arms that rename their static parameters fail with `ClassCastException` ‖ an inherited generic arm beside a plain method fails with `IndexOutOfBoundsException` in `readAndExpandGenericThing`. Its report leaves the split to the curator (`perf-probes/generic-distribute/REPORT.md`, section 8, item 4).
- **A positive finding beside a defect:** R-191. `fortress parse` is the fast check ‖ it fails with an empty message on a component that uses an expander.

### The rows that fail on both paths in separate code

- R-307: the checker refuses to infer a `bool` parameter ‖ walk does not unify one (a note).
- R-1017: the checker's `open` ‖ walk's `belowByNumerals`.
- R-1232: the checker and walk each accept a numeral coercion whose body calls a method.
- R-914: walk's library raises `EmptyReduction` ‖ the prelude's `beyond` cuts one code unit early.
- R-330: the brackets are a `ZZ64` under walk and an `RR64` compiled, where P-68 makes them `ZZ`.
- The claims of 37 open rows name both paths. Of the 14 of these that I read, 3 fail in separate code. The others fail in a phase that both paths run: the parser, the disambiguator or the index builder.

## 3. The effect on FACTS

### The mechanism

1. After the re-sort, an entry names an open defect by a verdict, the row and a few words. The row's message, example, cause and workaround leave the entry (`tools/record-clarity/resort.md:68-78`). No row points back to an entry. So when a row holds two defects, only the entry's few words can say which defect the entry means.
2. A landing that fixes one defect of such a row cannot close the row, because the other defect stays open.
   - The landing check compares entries with row statuses only for the entry lines that the landing changed (`records_disagree`, `tools/ledger.py:1394`; the test at `:1406` skips any line that is unchanged since the base).
   - So an entry whose verdict the fix made false, and which the landing did not touch, is never flagged.
3. A commit whose subject names the row, or whose message says it fixed it, makes the landing check ask for the row to be closed or noted (`commits_say_fixed`, `:1358`, `:1380`).
   - If the worker closes it, `ledger.py close` writes the one-line `FIXED` row: the claim's first sentence and `fixed HASH; full text: history, R-N`.
   - The other defect's text then leaves the live ledger and is kept only in the history file. Since the re-sort moved the description out of FACTS too, no live text holds it any more.
   - The template's other way, a note that one half is fixed (`fortress-gap-ledger.md`, "The row template"), keeps the text, but no tool makes the worker take that way.

### Each row, with the entries that cite it

These lists come from a script over FACTS and POSITIONS. They agree with `facts-extract.sh --check 'R-N+'`. For example:

    R-1211+ … pointed to by 3 entries (F-92, F-137, P-76); pointed to by 1 row (R-395); cited on 82 lines of 49 other files
    R-368+  … pointed to by 1 entry (F-106); … cited on 185 lines of 93 other files

| Row | Entries | What goes wrong |
|---|---|---|
| R-1211 | F-92, F-137, P-76 | The entries mean different halves, and none says which. F-92 cites the row for the pair order's refusal of mixed numbers (the lone `T` half, `TupleOrderMixedRefused`). F-137 ("a varargs or tuple parameter over mixed widths") and P-76 ("coercion through tuple and varargs parameters") mean the `(T, T)` half. A fix of either half leaves the row open and makes the other entries' verdict false without any check firing. This is the worst case found. |
| R-368 | F-106 | F-106 cites only the refusal ("makes it refuse the whole import (R-368)"). If a fix lets the import skip unmapped methods, F-106's sentence becomes false while the row stays open for its message. If a fix changes only the message, F-106 stays right. |
| R-442 | F-138, F-173, P-69, P-70 | Four entries, each for a different part: F-138 and F-173 for `NN32` into `ZZ64`, P-69 for the shifts, P-70 for `GCD` and `LCM`. Their few words do name the part. Under P-38 all the parts close at the switch-over, so the risk is low today. If one part lands early, three entries point to a row whose open half is not theirs. |
| R-908 | F-326, P-168 | F-326 names both halves ("floats and strings by `=`"), and P-168 cites the whole row. Both halves close at the switch-over. Cut to a verdict, F-326 now states the string half with the same weight as the measured float half. Only the row says that the string half is by reading. |
| R-1217 | F-325 | F-325 names both halves in words, and each half has its own `XXX` test. A landing that builds one half must note the row, not close it, and must edit F-325 by hand. No check links a promoted test to the entry's words. R-818 is the same, in the same entry, with four cases. |
| R-1240 | F-255 | F-255 names both groups of readers in words. The re-sort's comprises chunk wrote this row tonight from F-255's old text, so the re-sort itself turned a passage with two defects into one new row. The risk is low: both halves are by reading, and neither changed a result on the library. |
| R-463 | none | — |

- Among the other rows of section 2:
  - F-366 and P-173 cite R-1017 for a numeral that fails "on both paths". A fix of the checker alone makes that false, and R-1017 stays open.
  - F-136 cites R-495, whose claim still holds the `ZZ32` case that S14b found gone. A reader who follows that pointer meets a stale case.
  - F-182 relies on R-122 holding the forms inside an object, which it does.
  - F-134 names both forms of R-1067.
  - F-331 (R-349), F-366 (R-1059) and P-68 (R-330) cite the whole row.
  - No entry cites R-1113, R-1222, R-1223, R-1224, R-1248, R-852, R-50, R-56, R-482, R-191, R-1232, R-914 or R-307.
- In all: four entries can go stale without notice when a row is partly fixed: F-92, F-137, P-76 and F-106. Two more, F-366 and P-173, can do so if the curator counts a row that fails on both paths as two defects. The other entries name both halves in words and need only a hand edit at the landing.

## Decisions

1. **Three classes, not one count.**
   - Alternatives: count every row that passes the curator's literal test (28 named with the borderline and both-path rows, about 70 estimated), or count only the clear rows (7 named).
   - I report the three classes apart because the borderline and both-path classes turn on conventions that the night applied unevenly (section 1, item 3). Counting them as clear would decide those conventions for the curator.
   - No decision of the curator covers this.
2. **The sample is seeded and stratified.** Reading all 723 rows was the other way. The samples bound the error; the sampling script is in "Commands".
3. **Closed rows are left out,** including the 6 closed rows that the re-sort rewrote, because the curator's test asks about defects that are still open.

## Questions for the curator

1. **The prelude's rows that close together at the switch-over.**
   - One way: one row per missing declaration, as brief 01 says (`:31`) and as S20 held for R-529. This splits R-442, R-463 and R-908, and decides R-349 and R-1059.
   - The other way: one row per family, as 12 writers judged. This makes R-529's split, R-1178 and R-1179 the exception.
2. **A behaviour that fails on both paths in separate code.**
   - One way: one row, by brief 01 (`:29`), brief 14 (step 2) and the skill's rule that a row names the paths that show its defect.
   - The other way: two rows, by brief 01 (`:24`) and the curator's test. This affects R-307, R-1017, R-1232, R-330 and R-914, and maybe about 8 rows of the 37 whose claims name both paths.
3. **One pattern at several sites, one guard that refuses several constructs, a family of commands.** For example R-1113, R-1067, R-818 and R-1222. One row each, or one row per site, construct or command?
4. **The night's verdicts and reasons.** Should they be copied, by a script, into `row-splits-2026-12-02/evidence/` before the scratch is lost?

## Recommendation, with its cost in tokens written

1. **Split R-1211, R-368, R-1217 and R-1240 now.** Brief 01's rules and the night's precedents count each as two defects, with no decision needed. Split R-908, R-442 and R-463 after answer 1, or now under brief 01 as it stands.
   - How: one Opus agent at effort high, on brief 14 with its G3 addition, brief 14b's check and brief 18's rulings, through `ledger.py split --dry-run` and then `--repoint`.
   - The repoints fix the "which half" problem of F-92, F-137, P-76 and F-106.
   - Cost: about 0.25M. The plan's rates were about 10K per row for S14, 5K to 20K for S18 and 40K for S20's check.
2. **Before round 2 of the re-sort runs,** add to `resort.md`, "Defects and ledger rows": "a row that you add or rewrite holds one defect; a passage that names two gets two rows". Add the same item to the checker's part. Cost: about 0.02M. Round 2 is prepared but has not run (`8ba8abb24`).
3. **Rewrite the sentences that the recheck found false** (R-495, R-496, R-300) with `ledger.py rewrite`. Cost: about 0.03M.
4. **Copy the find's verdicts and the rejection reasons into evidence,** if the answer to question 4 is yes. Cost: about 0.01M.

Total: about 0.3M tokens written.

- **Not recommended:** an Opus reading of the 447 rows that the find marked one. It would cost about 0.7M to 1M for an expected 9 rows (95 % bound about 45). The rule that a worker splits a row its brief gives it (`fortress-repo`, `references/records.md`) finds them as they are worked on.
- **If the answers to questions 1 to 3 count the borderline and both-path rows as several,** splitting about 50 rows costs about 1M to 1.5M. The night spent about 23K per candidate row by its plan (about 4.1M for 179 candidates).

## For FACTS

None. These findings are about the record and its tools, not the tree.

## Commands

- Open rows now, and the rows that the find did not read:

      python3 explorations/coordinator/tools/ledger.py heads | awk -F'\t' '$2!="FIXED" && $2!="DUPLICATE" && $2!="RETIRED"{print $1}'

  This list is compared with the `items` of `overnight-2026-12-02/evidence/args/01-find-{a,b}.json`.
- The samples:

      random.Random(20261204).sample(sorted(pool), k)

  The pools are the strata of the table in section 2, without the 43 rows that the re-sort rewrote. k is 50, 25 and 15.
- The entries that cite a row: a regular expression `R-N(?!\d)` over the `- F-`/`- P-` lines of FACTS and POSITIONS, checked against `facts-extract.sh --check 'R-N+'`.
