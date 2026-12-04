<!-- The re-sort's chunk "harness", night of 2026-12-04: the judge's verdict on each of its 25 entries and the new entry F-?1 after the second cold read, group by group, with the source checked; 24 apply (21 lines, F-107 as it stands, and the removals of F-112 and F-162) with the new entry, and 1 holds (F-283, whose final text cites the skill that cites it); the dry run on a scratch copy, the measures, and the lines for the chunks that follow. -->

# Chunk "harness": judgement

Base: `main` at `b621bf97a`; FACTS, POSITIONS, the ledger and the review queue are unchanged since (`git diff --stat b621bf97a HEAD` on the four files is empty, at `835caab15`). Read: `plan.md` (head and each entry's claims), `resort.md`, `GOAL.md`, `assessment.md`, `proposals.md`, `proposals.apply`, `clean.txt`, `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `check.md`, `cold-read-2.md`; each entry's old line and the givers F-9 and F-416; the rows and POSITIONS entries named below; the code, tests and reports named below; the runtime chunk's `proposals.md` and the classes chunk's `final-splits/F-416/` for the parts that cross; `HIS-WORDS.md` 5.3 and `overnight-2026-12-02/QUESTIONS.md`, settled answer 6.

**Verdicts: 24 apply, 1 holds,** and the new entry F-?1 applies. Applied: F-7, F-17, F-237, F-98, F-99, F-100, F-102, F-104, F-113, F-203, F-234, F-383, F-404, F-239, F-163, F-166, F-169, F-319, F-371, F-182, F-185 (21 lines); F-107, which stands as it is and has no line; the removals of F-112 and F-162; F-?1. Held: F-283.

## The groups

- **G1, applied: F-104's claim 1 (the harness's three streams) to F-98.** F-98's opening now names the check keys and the three streams, so a reader who looks for the streams is led there; F-104's opening keeps "the exception stream beside output and error output" and reads alone. No live line cites F-104 for the streams (`git grep -w F-104` over FACTS, POSITIONS, PLAN, the queue, the skills, the ledger and the tools: only F-104's own line). Applied together, the claim stands once, in F-98.
- **G2, applied: the giver F-9's claims 6 and 7 (chunk runtime) into F-7, as a sentence with R-833.** R-833's claim holds both causes and its notes say "By reading; not run"; F-7 keeps "by reading". F-9 keeps the sentence until both chunks land (below).
- **G3, applied: the giver F-416's claim 8 (chunk classes) into the new entry F-?1, not F-100 as the map gave.** F-100's opening (the build's caches) and F-203's (`env.sh`) would not lead a reader who looks for the parser folder to it (`resort.md`, "Where a claim goes"). `RatsUtil.getTempDir` registers the hook (read). F-?1 copies the giver's test, `RatsTempDirJUTest.java`, and its report section. F-416 keeps the claim until both chunks land (below).
- **G4, applied: F-182 with R-18's and R-122's rewrites, and the giver F-416's claims 1 and 2 (the `dim`) kept out.** Walk loads a `dim` and only the compiled checker refuses it (R-26), where F-182's three forms stop both paths in the index builder; the classes chunk gives the `dim` an entry of its own (`classes/final-splits/F-416/new-1.md`). R-120 is POSITIVE-VERIFIED: F-182 keeps it as its evidence, and the coordinator closes it as a row.
- **G5, applied: F-17 with the new row R-?1.** No row held the defect; R-757's trigger differs. Claim 2, the rerun, is the row's workaround.
- **G6, applied: F-239 with R-746's rewrite.** **G7, applied: F-319 with R-440's rewrite.** Each row loses only its entry number.
- **G8, applied: the removal of F-112, with the repoints of `sources.md:161`, `:238`, `:241` and `:483`.** **G9, applied: the removal of F-162, with the repoint of `sources.md:401`.** The ground is the map's "not about the tree" (each is a rule of citation, a rule of work; `resort.md`: such an entry goes by `remove F-N` once each pointer to it is repointed), and the removal test: the facts that serve each rule (no test comment cites a `.tex` line; the api listings are generated from the `.fsi` files and are not in the tree) change no decision apart from the rule. The skill's lines that cited them by title now cite the tree (commit `dc0eee2fe`; `default-libraries.tex`, `fortress/build.xml`). No other live line cites either: the hits of `git grep -w` and of their titles are finished reports, batch records, plan manifests (`lists65.py`, `lists7b.py`) and the record's evidence folders. See "For the coordinator" on the wording of the writer's ground.
- **Kept against the map:** F-166 (P-25 gives it as its ground; F-163 and F-271 point to it) and F-234 (P-150 gives it as its ground; review-queue item 249 cites it). A coordinator who weighs which text governs, or a resident compiler again, decides by them. F-107's claim 7 stays against the map's cut: it is the entry's only observed evidence for claim 1.
- **Held alone: F-283** (below). It is in no group: no row, no move and no pointer of another entry changes with it.

## Each entry

- **F-7: apply, G2.** The check's three wording points are fixed: "by reading", "it turns the Scala checker off, the Java checker that it would run instead is gone", "on the programs that it runs" (P-12's words). The second reader's doubts (`CoercionInvocation`, now in `concepts.md`; which checker walk would run) change no action. Checked: old F-7, F-9, P-12, R-833.
- **F-17: apply, G5.** The opening's "with no jar" is the report's "no jars at all" (`perf-probes/boxing/REPORT.md` section 1); the second reader's "one jar missing" reading leads to the same check of the five jars. R-?1's notes now say "no later run of it is recorded". Queue item 3 (the row's status). Checked: old F-17, R-757, the row template.
- **F-237: apply.** "A gap" and "asserts today's single error (R-776)" mark R-776 as a defect; "a static parameter of the callee's result type" matches `XXXStaticArgBoundAtCall`. The choice is the coordinator's: `coordinator/CLIMB-BATCH-16.md`, call 4, "The specification is silent on where". Claim 6's removal passes the test: the distance's value is F-53's, and `PLAN.md:498` and `plan-consolidate/brief-C.md:23` cite F-237 for the place, not for claim 6. The second reader's doubts (the coordinator, the compiled `XXX` refusal test) are terms of `concepts.md`. Checked: old F-237, R-776, R-720, CLIMB-BATCH-16.md call 4.
- **F-98: apply, G1.** "A `run` step with no `run_out_*` key" is fixed as the check proposed. Claim 3 is a limit, not a row (`generalTestFailed`'s Javadoc lists the forms it looks for). Checked: old F-98, `FileTests.generalTestFailed` (by the check and the assessment).
- **F-99: apply.** R-640's verdict is bounded to "a deep recursion whose operands fork", as the row's claim. Checked: old F-99, R-640.
- **F-100: apply.** Each correction holds in `build.xml`: `checkCaches` keeps a folder only if `sources.unchanged` (the sources' fingerprint and the build's stamp as the last successful build left them) and the folder's stamp is that build's; `stampCache` keeps on an equal stamp, else deletes and starts again; `cleanCache` deletes `cache0`, `cache1` and `cacheOne` and stamps them `if:set="cleanCache.stamp"`. The opening agrees with the body. The second reader's "the sources" (Java and Scala, or also `.fss` files) is settled by the comment "The caches and the implementation": the build's sources hold no `.fss` or `.fsi` file; added to `concepts.md`, since a worker who read it the other way would only expect a deletion that changes nothing, a run checks its entries by date. `local_repository` is in `concepts.md`. Checked: old F-100, `build.xml` (`checkCaches`, `stampCache`, `cleanCache`, `implementationFingerprint`, the comment).
- **F-102: apply.** The pointer F-29 becomes F-383, which holds walk's `load_` keys. Checked: old F-102, F-383, F-29.
- **F-104: apply, G1.** Checked: old F-104.
- **F-107: apply, as it stands (no line).** Claim 7 is evidence that a decision needs (`resort.md`). Checked: old F-107.
- **F-112: apply, the removal, G8.** Checked: `tests-writing.md:139`, `specification.md:62`, `sources.md:161`, `:238`, `:241`, `:483`, `git grep -w F-112`, the title.
- **F-113: apply.** The opening names the folder that `-Dfortress.caches` names, as `worktrees.md` gives the rule; "When the two builds differ only in the checker" is the condition of the report's run (`rung-return-type-rule/REPORT.md` section 4: "`811053f15`'s three Scala files built into a copy of the build"). The message is marked inferred. Queue item 2. Checked: old F-113, the report section, `worktrees.md`.
- **F-203: apply.** Line numbers cut; the second reader's "gate's runners" and the stages' headers are the old text's. Checked: old F-203.
- **F-234: apply, kept against the map.** "1.8 % of that time" is the report's share of the agents' lifetime. Checked: old F-234, P-150, `fresh-jvm-commands.md` (by the check).
- **F-283: hold.** Its final text adds "the skill's `tests-running.md`, "Outside the gate", says after which changes to run the driver", in place of the old "so a batch that changes walk or its library runs them again (P-79)". The skill's `sources.md:860` gives that passage's sources as "the team demos, F-283, P-79", so the entry and the skill would cite each other: a cycle, against his "Facts can never cite skill" and "That the skill holds a point is never a ground to cut it from a fact" (`HIS-WORDS.md` 5.3, 2026-11-24) and settled answer 6 ("the record forms no cycle"), which gate 4's one-way rule rests on. The base line cites no skill. The rest of the rewrite holds (the three files, R-986's cause left to the row, "run it again"). Queue item 1. Checked: old F-283, P-79, R-986, `sources.md:860`, `tests-running.md`, "Outside the gate".
- **F-383: apply.** The opening states claims 1, 3 and 5, as `plan.md` gives the title; R-1160 is marked a defect, "no plain walk test can assert such a refusal"; "section 1, item 8". The second reader read "a top-level initializer that throws it directly" two ways: the initializer's own call reaches the library's `fail`, or it throws a new `FailCalled`. Both give a passing test: `tests/TrivialOpenRangeAtMostStop.test` asserts a library `fail` at load with `load_exception_contains=FailCalled`, and the report's committed form "throws a new `FailCalled` from a plain initializer", where the form with `stopped = do a[5] := "y" end` was red in 6 of 8 runs (`rung-library-arrays-strings/REPORT.md` section 1, item 8). So no reading makes a worker write a failing test. Checked: old F-383, R-1160, the report item, `TrivialOpenRangeAtMostStop.test`.
- **F-404: apply.** `implementationFingerprint` includes `${PF}/build-one/**`; "made before that target" is the report's "until an `ant` target builds it". Checked: old F-404, `build.xml`.
- **F-239: apply, G6.** "The compiled checker refuses such a clause on a value that is not a `Boolean`" is `CLIMB-BATCH-16.md`, call 6, "and the checker refuses the rest". The second reader asked whether walk tests the trait's name: `Evaluator.maybeType` tests `Just` or `Nothing` and `Glue.extendsGenericTrait(t, "Maybe")`, as the opening says; the list of refused values leaves out a `Just` outside a `Maybe`, which the opening's "every other value" covers. Checked: old F-239, R-746, `Evaluator.forIf` and `maybeType`, call 6.
- **F-162: apply, the removal, G9.** Checked: `specification.md:13`, `sources.md:401`, `git grep -w F-162`, the title.
- **F-163: apply.** "the release of 2008" (`reviews/spec-change-form.md`). Checked: old F-163.
- **F-166: apply, kept against the map.** "P-25 rules which text governs, `covariant` included" points to P-25 with its few words. Checked: old F-166, P-25.
- **F-169: apply.** "its numbers `n`, `r` and `v`" is P-174's: `NaturalNumeral` takes three of the four. The second reader's tension between "never named the type that a library gives an integer numeral" and "the Working Draft's `NaturalNumeral`" is the old text's; the body says what was missing ("it names no type that a library declares for a numeral"). Checked: old F-169, P-174.
- **F-319: apply, G7.** "the compiled path's library has no `QQ`" is R-440's "The prelude has no `QQ`". Claim 9 settled: no `.test` is needed beside a walk program. Checked: old F-319, R-440, P-159.
- **F-371: apply.** R-405's pointer carries its words. Checked: old F-371, R-405 (by the check).
- **F-182: apply, G4.** "At top level" is restored; `IndexBuilder`'s match answers with `bug("Not yet implemented: " + d)`; R-121: "As an object member it does not even parse". Checked: old F-182, R-18, R-120, R-121, R-122, R-26.
- **F-185: apply.** `TestTask.java` holds the two commented lines (the check); step 7 is F-97's ("each program judged by its own verdict"). The map holds one subject for the entry, so the second reader's "separate subjects" changes nothing. Checked: old F-185, F-97, the map's line.
- **F-?1: apply, G3.** "`SIGKILL`, as `timeout -k` sends once its grace period ends" is the report's "a run killed by `SIGKILL`"; "in `/tmp`" is `env.sh`'s search. The second reader met the skill's contrary sentence (`build-and-caches.md:13`), which `concepts.md` lists for the skill writer. Checked: `RatsUtil.getTempDir`, F-416, F-203.

## Rows

`final.rewrite` is every line of `proposals.rewrite`, `final.add` every line of `proposals.add`: each row goes with an applied entry. Each rewrite cuts only its entry number (a word diff against the ledger). No row names an `F-N` or a `P-N`. Lengths with `wc -c` on a file holding the line alone, the row and its notes cell: R-18 907 and 562; R-122 901 and 693; R-440 1,135 and 611; R-746 998 and 563; R-?1 928 and 643 (claim 198). All under 1,200 and 700. R-?1 sits in "14. Contracts, tests and tools", beside R-757. `final-repoint.md` is every line of `repoint.md`, each going with the removal of F-112 or F-162. The chunk has no `splits/`, so no `final-splits/`.

Applied entry lines, `wc -c` (line and newline): F-7 1,124; F-17 376; F-237 1,771; F-98 673; F-99 772; F-100 2,041; F-102 852; F-104 845; F-113 792; F-203 1,553; F-234 1,248; F-383 1,482; F-404 1,233; F-239 1,203; F-163 880; F-166 637; F-169 1,179; F-319 1,244; F-371 1,354; F-182 973; F-185 880; F-?1 463.

## The dry run

On a scratch copy at `/home/user/fortress/tmp/judge-harness/` (FACTS, POSITIONS, the ledger and their histories copied at their paths; the rest of the tree linked in), with `--root`:
- `ledger.py add` of `final.add`'s row: "row 1237, in "14. Contracts, tests and tools"". I replaced `R-?1` by `R-1237` in a copy of `final.apply`; the real number is the one that the landing gives.
- `ledger-clarity/apply.py`: "row 18: rewritten (905 characters)", 122 (899), 440 (1135), 746 (998); "apply.py: 4 changes".
- `record.py apply --by 'the re-sort, chunk harness'`: the 21 lines "rewritten", "F-112: removed", "F-162: removed", "F-422: added", in "The harness and the gate".
- `record.py check --base b621bf97a`: "FACTS.md 347 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same reports as `main`'s check (348 entries). `ledger.py check`: "1236 rows, 0 fail the template" (`main`: 1,235). `ledger.py landing-check b621bf97a`: "no finding".

Nothing on `main` was changed.

## Measures

- **Entries:** the 25 of this run: 25 at the base, 24 as judged and as proposed (F-112 and F-162 removed, F-?1 added). The chunk's 29 with the four that the assessment keeps (F-101, F-103, F-105, F-165, 2,544 characters, unchanged): 29 at the base, 28 after.
- **Characters:** the 25: 24,011 at the base; 25,427 as judged (25,489 as proposed). The 29: 26,555 at the base; 27,971 as judged.
- **Openings' characters:** the 25: 3,852 at the base; 3,449 as judged and as proposed. The 29: 4,414; 4,011.
- **Claims** (154 in `plan.md` for the 25): kept 134, moved 1, sent to a row 1, kept for a receiver's chunk 0, removed 12, held 6 (F-283, unchanged). Moved: F-104's claim 1 into F-98. Sent to a row: F-17's claim 2 (the rerun, R-?1's workaround). Removed: F-237's claim 6; F-112's claims 1 to 6; F-162's claims 1 to 5. Kept with their detail left to the row: F-237's 3 (R-776's example), F-99's 4 (R-640's measurement), F-383's 4 (R-1160's test), F-319's 6 (R-440's values), F-182's 1 and 3 (the messages of R-18, R-121, R-122). Coming in: F-9's claims 6 and 7 into F-7; F-416's claim 8 into F-?1. Not taken: F-416's claims 1 and 2.
- **Rows:** 4 rewritten (R-18, R-122, R-440, R-746), 1 added (R-?1). R-120 to close (POSITIVE-VERIFIED).
- **Entries over 600 characters:** the 25: 20 at the base; 22 of 24 as judged and as proposed.
- **Tokens the writer stream wrote:** 87,361 (`writer-1.log`, "resumed written 87361 context 474123") and 93,148 (`writer-2.log`, "new written 93148 context 93148").
- **The checker's table** (characters per line; the checker's new column is the first text, the final column `proposals.apply`):

| Entry | Old | Checker's new | Final | Verdict |
|---|---|---|---|---|
| F-7 | 818 | 1,044 | 1,123 | apply |
| F-17 | 343 | 376 | 375 | apply |
| F-237 | 1,775 | 1,668 | 1,770 | apply |
| F-98 | 498 | 661 | 672 | apply |
| F-99 | 779 | 730 | 771 | apply |
| F-100 | 1,059 | 1,731 | 2,040 | apply |
| F-102 | 783 | 851 | 851 | apply |
| F-104 | 913 | 844 | 844 | apply |
| F-107 | 889 | 889 | 889 | apply (no line) |
| F-112 | 798 | removed | removed | apply |
| F-113 | 508 | 754 | 791 | apply |
| F-203 | 1,539 | 1,552 | 1,552 | apply |
| F-234 | 1,221 | 1,234 | 1,247 | apply |
| F-283 | 985 | 965 | 1,047 | hold |
| F-383 | 1,446 | 1,369 | 1,481 | apply |
| F-404 | 1,176 | 1,148 | 1,232 | apply |
| F-239 | 1,049 | 1,064 | 1,202 | apply |
| F-162 | 580 | removed | removed | apply |
| F-163 | 837 | 857 | 879 | apply |
| F-166 | 778 | 614 | 636 | apply |
| F-169 | 1,191 | 1,166 | 1,178 | apply |
| F-319 | 1,248 | 1,202 | 1,243 | apply |
| F-371 | 1,304 | 1,304 | 1,353 | apply |
| F-182 | 902 | 883 | 972 | apply |
| F-185 | 592 | 711 | 879 | apply |
| F-?1 | new | 412 | 462 | apply |
| Total | 24,011 | 24,029 | 25,489 | |

## For the coordinator

- F-283 is held for one clause. A later run of it drops "and the skill's `tests-running.md`, "Outside the gate", says after which changes to run the driver" and keeps "The demos run in no suite; P-79 keeps them running."; the rest lands as written.
- F-112 and F-162: the writer's `proposals.md` gives as the removal's ground that the skill holds each rule, which his word 5.3 says is never a ground to cut a fact. I apply them on the map's ground, that each is a rule of citation and not about the tree, whose home is the skill as a rule of work, with the skill's sources repointed to the tree; their facts serve only the rule. If he reads the generated listings' sentences as facts of the tree, `record.py` restores F-162 from its history.
- The applied entries F-7, F-17, F-100, F-102, F-104, F-113, F-203 and F-163 keep the pointers to the `fortress-repo` skill that their base lines had, against 5.3; the rewrite adds none. Cut them at the next pass on each entry.
- The skill's `worktrees.md:71` states F-113's message ("Otherwise the run step fails with "Could not load ... Resource not found"") as seen; F-113 now marks it inferred (queue item 2).
- `concepts.md`: two terms added from the second cold read (the build's sources; a `CoercionInvocation` node). Its "For the skill writer" lines (`build-and-caches.md:114`, `:13`; `sources.md:238`) go to the skill writer's next task.
- R-120 to close as a row (POSITIVE-VERIFIED); F-182 keeps it as evidence. `R-?1` in `final.apply` (F-17) and `F-?1` take the numbers that `ledger.py add` and `record.py apply` give.

## For the chunks that follow

- **The giver F-9 (chunk runtime), claims 6 and 7, now stand in F-7 too:** "After the switch-over, P-12 has walk run the checker on the programs that it runs, and walk cannot do so as it stands: it turns the Scala checker off, the Java checker that it would run instead is gone, and walk has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833)." When runtime and harness have both landed, the applier cuts from F-9 the sentence that runtime's `proposals.md` quotes as kept for harness ("Walk cannot do so as it stands: it runs with type checking and the Scala checker off, the Java checker is gone (`compiler/StaticChecker.java:228-229`), and it has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833)."), or, if runtime's line did not land, the base's words from "and walk cannot do so as it stands" to "by reading (R-833)". F-9 keeps its pointer to P-12. The line that cites F-9 for the claim: `POSITIONS.md:12`, P-12, "F-9 and F-290 say what walk and the library lack for that step", which should then cite F-7 for walk's lack (F-7 and F-290); a change of the pointer's number only.
- **The giver F-416 (chunk classes), claim 8, now stands in this chunk's new entry F-?1:** when classes and harness have both landed, the applier cuts from F-416 (its line as `classes/final-splits/F-416/kept.md` writes it) "`RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one." and the test clause "; for the parser's folder, `syntax_abstractions/rats/RatsTempDirJUTest.java`", which serves only that claim. No live line cites F-416 for it (F-403 cites F-416 for the undeclared operator).
- **Homes that depart from the map:** F-416's claim 8 goes to the new entry F-?1, not F-100; F-416's claims 1 and 2 (the `dim`) stay out of F-182 (the classes chunk gives them an entry); F-17's claim 2 goes to the row R-?1; F-383's claim 4 keeps its verdict with its test left to R-1160; F-107's claim 7 stays, not cut; F-166 and F-234 stay, not removed.
- **Pointers from outside the chunk to entries that the map removes but that stay:** F-271 (chunk inference) and P-25 to F-166; P-150 and review-queue item 249 to F-234. Nothing to repoint.
- **Held F-283:** keeps its base text. No other chunk's plan names it; P-79's pointer to it holds with either text.
- **`repoint.md`, its part for the applier:** none; the P-12 line above waits on runtime's landing.
