<!-- The follow-up of the ledger-splits coverage report of 2026-12-04: four multi-defect rows split with their citations repointed, the one-defect rule added to the re-sort's tool, three false sentences rewritten out of R-495, R-496 and R-300, and the night of 2026-12-02's verdicts copied from scratch into evidence. -->

# The ledger splits: follow-up

The ground is `process-engineering/ledger-splits-coverage-2026-12-04.md` (the coverage report). Base: `main` at `bb4aaba70`. Every commit below was pushed to `main` and its two mirror refs. Before each commit that touched the record or the ledger, `record.py check --base <head before>` gave 0 failures and `ledger.py landing-check <head before>` gave no finding.

## 1. Four rows split

Each split followed brief 14 (`overnight-2026-12-02/evidence/briefs/14-split-texts.md`) with its section "Added at G3". Brief 14b's check was then made on each split, and brief 18's rulings decided the repoints. Then came `ledger.py split --dry-run`, the repoint file, and `ledger.py split --repoint`. Under brief 14, step 4, the old row keeps the defect that its reproducer reproduces. Where it has no reproducer, the old row keeps the defect that its claim names first.

| Row | It keeps | New row | The new row holds | Commit |
|---|---|---|---|---|
| R-1211 | walk's lone `T` over tuples of mixed widths stays at their join (no coercion of a tuple), so the pair order refuses mixed numbers (`TupleOrderMixedRefused`) | R-1249 | walk's tuple parameter `(T, T)` over mixed widths, unified unpromoted by the first pass (`EvaluatorBase.java:634-637`); no test, the skeptic's probe `SkK20.fss` by its old path | `6cf554cb6` |
| R-368 | the native-wrapper generator refuses a whole imported Java class with a public method of an unmapped type | R-1250 | that refusal's message names the type and not the method (`FortressMethodAdapter.java:295-302`) | `e11bf5e28` |
| R-1217 | a type assumption at a generic method's receiver is refused (`XXXAsIfGenericMethodCompiled`) | R-1251 | a type assumption at a call of an overloaded generic function is refused (`XXXAsIfGenericFunctionCompiled`) | `6a30f1843` |
| R-1240 | the checker's readers that go through a type's parents (`TypeAnalyzer.ancestors`) see a conditional parent at no instance | R-1252 | the readers of the `extends` clause itself (`excludesClause`, `transitivelyExcludes`, `TypeHierarchyChecker`) apply the inherited `excludes` at every instance | `926a0c77f` |

Brief 14b's check: each new part is a defect of its own, and FACTS states none of them as built. For R-1240, both halves rest on a reading of the code, so I read it. In `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala`, `ancestors` (`:1031`) reads `parents`, which filters the conditional entries out (`:975-978`). `excludesClause` (`:1066`) reads every `extendsTypes` entry. The two halves are therefore separate code.

### The repoints

Brief 18's rulings apply. The citations in past reports, evidence and batch folders keep the old number. The live texts were judged one by one:

- **R-1211.**
  - Repointed to R-1249: F-137 and P-76, which mean the tuple parameter's half.
  - Kept: F-92, the lone `T` half. Also kept: `revival-changes.md:55`, `sources.md:1275` and review-queue item 527 with its lines, all of which mean the pair order.
  - R-1249 added beside R-1211, in lines that list every such walk gap: `revival-changes.md:103`, `sources.md:571`, `PLAN.md:102` (Q-walk's devices) and R-395's siblings, the last by `ledger.py rewrite`.
- **R-368.** Every live citation keeps R-368: F-106 (the refusal), `INDEX.md:674`, which summarises a past note, and `PLAN.md:72`. R-1250 was added beside "R-368's public half" in the list of `PLAN.md:63`.
- **R-1217.** F-325 names both cases. Each case now carries its own number, by `record.py set`: "at a generic method's assumed receiver (R-1217); and at an overloaded generic function (R-1251)". R-1251 was added in review-queue item 376.
- **R-1240.** F-255 names both groups of readers. Each group now carries its own number, by `record.py set`: the parents' readers (R-1240), and the readers of the clause itself (R-1252).

### The POSITIONS change

P-76: only its row number changed.

- Old: "Walk gaps: coercion through tuple and varargs parameters (R-395, R-511 and R-1211)."
- New: "Walk gaps: coercion through tuple and varargs parameters (R-395, R-511 and R-1249)."

## 2. The one-defect rule in the re-sort's tool

`explorations/coordinator/tools/record-clarity/resort.md` changed in two places (`6e77e1658`):

- "Defects and ledger rows" now has the rule. A row that the writer adds or rewrites holds one defect, one that can be fixed, tested and closed apart. A passage that names two such defects gets two rows. An existing row that holds two goes to `proposals.md` for the coordinator. The rule cites the coverage report and the case of R-1240.
- The checker's "Rule" item now checks the rule: a row whose text names two such defects is a failure. Round 2 has not run, so the rule is in place for it.

## 3. Three false sentences rewritten

Each sentence was checked at its source. `ledger.py rewrite` then rewrote each row (`9cfb420db`).

- **R-495**, the case "reached at `ZZ32`". The arm at `ZZ32` runs.
  - The reproducer, `XXXDispatchMethodArmRungG`, asserts this case third, after the renamed arm, which fails first, so the test never reaches it.
  - I compiled and ran the `Kint` case alone on the compiled path, at `6e77e1658`. The build dates from 2026-11-30 06:50, after the last commit that changed code (06:48). The library's jars were in `default_repository/caches`.

        $ bin/fortress compile ProbeKintZZ32.fss; bin/fortress run ProbeKintZZ32
        Kint.grab(t) = SubM[ZZ32]

  - The probe is the test's declarations of `Tag`, `Sub`, `IntSub`, `Marker`, `TagM`, `SubM`, `Kint` and `name`, with one call, `t: Tag[\ZZ32\] = IntSub; println(name(Kint.grab(t)))`.
  - The claim now names only the arms that rename their static parameters. The notes record the run at `ZZ32`.
  - **F-136** pointed to R-495 as "Generic dotted methods (R-495)". It now reads "Generic dotted methods whose arms rename their static parameters (R-495)", by `record.py set`.
- **R-496**, the `VerifyError` case. The probe `S2CtxConvWinsZ.fss`, taken from the parent of `ab067d9b6`, now compiles and runs at `6e77e1658`:

      k(z) into ZZ64: 5
      k(z) untyped: 5
      O.km(z) into ZZ64: 5

  `castArmResultToRange` came in with `1ce04203c` (`git log -S castArmResultToRange -- .../OverloadSet.java`), and `compile-ladder/rung-return-rule-object/REPORT.md:156` lists the repair. The "Also:" sentence is replaced by a note that the case runs since `1ce04203c`. The old note also said "walk refuses that set". I dropped that clause. Walk does refuse the probe, but at the object's generic method `km`, with 'Missing type T' (`S2CtxConvWinsZ.fss:9:18`), so the clause did not say what it seemed to say.
- **R-300**, "`fill` takes untyped lambdas". The library declares only `fill(v:E)` and its siblings (`Library/FortressLibrary.fsi:1593`, `:1612`, `:1632`, `:1685`, `:1695`, `:1748`, `:1791`, `:1913`), so `fill` takes a value. The probe `v09_mapfn.fss`, in the parent of `11bf69c39`, passed `fill` a lambda.
  - The claim now names only the functional method as a value of `map`.
  - The notes say that the lambdas are the finding of R-131 and R-176 and that `fill` now takes a value.
  - They also give `FlatArrays2.fss` its parent commit.

## 4. The night's verdicts as evidence

They are in `explorations/coordinator/row-splits-2026-12-02/evidence/verdicts/` (`9eb8f6886`). `collect.py`, in that folder, copies them from `tmp/overnight/` and generates the two tables:

    $ python3 -I explorations/coordinator/row-splits-2026-12-02/evidence/verdicts/collect.py
    find files 26 (rows judged 650); writers 19; recheck 7; candidates 179: rejected 128 (S14 108, S14b 20), applied 51

- `find/`: the find's verdicts (S01, second run).
- `writers/`: the split writers' output files (S14).
- `recheck/`: the recheck's output files (S14b).
- `rejections.tsv`: each of the 128 rejected rows, with its step, the find's verdict and the reason.
- `splits.tsv`: each of the 51 applied splits, with its halves. R-30 is among them, though its new row, R-1175, was later retired.

The split folders' row texts and repoint drafts were not copied. The committed ledger history holds the applied texts.

## Defects

- R-494 (`FIXED`) still says in its notes that "R-495 and R-496 still reach the first" spelling of `ZZ32`. For R-495 at `ZZ32`, the run above shows that this no longer holds. The row is closed, and this work did not rewrite it.
- R-908, R-442 and R-463 are left as they are, as the brief says.

## Decisions

1. **Which half each split's old row keeps.** I followed brief 14, step 4. For R-1211, the reproducer reproduces the lone `T` half, so R-1211 keeps it. F-92 therefore keeps R-1211, and F-137 and P-76 move to the new row, as the coverage report read them. The other choice, keeping the half that the claim names first, `(T, T)`, would have moved F-92 instead.
2. **Entries that name both halves.** Brief 18's ruling for such an entry is `keep N`, with the new number added beside it. Instead, I put each number at its own half in F-325 and F-255, so that each pointer names one defect. This is the problem that the coverage report's section 3 raises. No decision of the curator covers it.
3. **R-1249's reproducer is `none`.** No test holds the `(T, T)` case. Its notes give the skeptic's probe by its old path, as the row template allows. I wrote no test, because the brief asks for a split, not a fix.
4. **R-496's walk clause dropped,** for the reason given in section 3. The alternative was to keep it as "walk refuses the probe at `km`", but that is another construct and not this row's subject.

## For FACTS

- On the compiled path, a generic dotted method's arm reached at `ZZ32` runs. Under `object Kint` with `grab[\X\](t: Tag[\X\])` and `grab[\X\](t: Sub[\X\])`, `Kint.grab(t)` for `t: Tag[\ZZ32\] = IntSub` gives `SubM[ZZ32]`.
  - Limits: one run of one program, at `6e77e1658`; no test gates it, because `XXXDispatchMethodArmRungG` stops at the renamed arm first.
  - It belongs beside F-136's sentence "Where the argument is a `ZZ32`, the second form runs".
  - Evidence: section 3 of this report.

## Questions for the curator

None new. The coverage report's questions 1 to 3 still decide R-908, R-442 and R-463.

## Commits

`6cf554cb6`, `e11bf5e28`, `6a30f1843` and `926a0c77f` (the splits), `6e77e1658` (`resort.md`), `9cfb420db` (the three rewrites and F-136), `9eb8f6886` (the evidence), and the commit of this report.
