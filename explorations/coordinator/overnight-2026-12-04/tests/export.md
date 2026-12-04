<!-- The test of decisions for the re-sort's chunk "export" of the night of 2026-12-04: its base, its six scenarios with the entries each rests on and why it was chosen, and the key's sentences checked against the tree. -->

# The test of decisions for the chunk "export"

Run `scen-a`, from the brief `briefs/S01-scenarios.md`. The test is `tests/export/questions.md` and `tests/export/key.md` beside this file, in the form of `process-engineering/record-test/2026-11-24/` and `2026-12-03/`: a role, the entries as `{FACTS n}` lines, a task; the key with the right decision, the sentences, where else the facts live, the pointer, the wrong answers and the rubric (decision 0 to 2, sources 0 to 1; total 18). The kit's `fill.py` fills it: run on the base, it fills 17 placeholders.

## The base

`main` at `2f46eaf4e905b9880492c9246d30eb199f9c3609`, named in the head of `questions.md`. FACTS, the ledger, POSITIONS and the reports were read as they stand there (FACTS and the ledger unchanged on `main` since, when the files were written); `overnight-2026-12-04/runs/` was not opened.

## The scenarios

Scenario 4 of 2026-11-24 rests on F-240 and F-43, both of this chunk, so it is taken first, word for word with its key. No other scenario of 2026-11-24 has all its entries here. The five new ones are numbered E1 to E5, so that they do not collide with the other chunks' tests.

| Scenario | Entries quoted | What the map does to them (sections 5 and 6), and why the scenario aims there |
|---|---|---|
| 4. A gate that reads one error and runs slow | F-240, F-43 | Taken from 2026-11-24. F-240 rewritten in place under F-111's subject, its detail 4 and history 2, 3, 5 cut; F-43 stays. Both changed since 2026-11-24 (R-562's fix in F-43; the times of climb batch 37b in F-240), so the key carries a note on how to score them at the base (below). |
| E1. An operator and an abstract method added to `List` | F-287, F-297, F-294 | F-287 and F-297 are split, their parts on the library's members going to F-286; their defects R-834, R-835, R-836 and R-841 become bare verdicts whose descriptions go to the rows. F-294 keeps R-844 and R-834. The decision turns on what each row says: R-835 a known gap with its workaround, R-836 an undecided choice, R-841 walk's blindness, beside the property of the abstract member. |
| E2. A component that leaves its types to its api | F-370, F-254, F-266 | F-254 is merged into F-370, its history 5 cut: its condition "exactly one api declaration ... an untyped parameter matches any type" decides line (c) and is the kind a merge can drop. F-266 and F-370 carry R-405 and R-1032 (flagged "a ledger row's status disagrees": R-1032 is CONTESTED). |
| E3. Which rungs the checker's two stages measure | F-42, F-53, F-111 | F-42's properties 2 and 3 (the count's early return, the distance's every stage) are cut as repeats of F-53, so the test checks that F-53 still carries them; F-54 is merged into F-53; F-111, the subject's owner, takes F-240, F-288, F-289 and F-295, and holds the `nativeHelpers/` condition deep in its body, the one that makes rung H wrong. |
| E4. A refactor of the code generator's dispatch methods | F-354, F-232, F-108 | F-232 owns "both paths: deterministic order", and F-108 and F-354 are rewritten under it, each with its defect (R-430, R-996) sent to the row. F-354's "a result that depends on the order can come and go between builds" and F-232's "no choice among a call's declarations" are claims that a writer could judge to change no decision, while (d) turns on them. |
| E5. A memo of the checker's subtype test | F-235, F-231, F-236 | F-235 and F-231 are rewritten under F-65's subject (F-231's history 4 cut; F-235 flagged "beyond its support"); F-235's rule for a new memo sits in its body's last sentences; F-236 stays. F-231's "it ran interpreted and took most of the checker's time" is history that a writer could cut, while (e) turns on it. |

That is 17 entries of the chunk's 29, and through the merges F-54 (into F-53) and F-289 (into F-111). The chunk's other ten (F-63, F-65, F-66, F-282, F-286, F-288, F-290, F-295, F-334, F-408) have no placeholder; F-298, P-39, P-158 and the rows are reached by pointer. Claims that section 8 lists as unsettled were kept out of the keys or checked first: F-111's "The count stage calls `Shell.compilerPhases` with `PhaseOrder.compilerPhaseOrder`" (false since 2026-10-24) is not used; F-354's "590 of 590" (beyond its support) is not used; F-240's times were read against `climb-batch-37b/gate/distance.txt`; F-254's `FortressLibrary.fss:131` is not used.

## The key's sentences checked against the tree

Each scenario's key lists its checks under "Checked against the tree at the base" (scenario 4 in its note). In short:

- 4: `OverloadingChecker.scala:79` (the memo's property, default on); `distance/run.sh:86` and `checker-count/run.sh:78` (off at the gate); `climb-batch-37b/gate/distance.txt:13-14` (199 s, load 0.23), `climb-batch-37/gate/distance.txt:13-14` (196 s, 0.58), `climb-batch-36/gate/distance.txt:13-14` (117 s, 0.29); `reviews/batch-16-review.md` section 2 (217 s and 574 s); the skill's "Timings and citations" and the coordinator skill's "The checker count and the distance".
- E1: `ExportChecker.scala:395`, `:431-437`, `:613-620`, `:654-662`, `:846-870`, `:879-891`; the `.test` keys of the four `XXXExport...` tests; `source-code.tex:356-361`, `:381-399`; `List.fsi:69`, `List.fss:106`, `:252`.
- E2: `ApiTypeExtractor.scala:79-83`, `:84-116`, `:196-209`, `:211-277`; `STypeEnv.scala:72-75`, `:198-200`, `:243-247`; the `.test` keys of `XXXObjectParameterWithoutType` and `XXXLocalFunctionUntypedParam`; R-620, R-621 FIXED, R-405, R-1032.
- E3: `StaticChecker.java:262-280`; `distance/run.sh:2-5`, `:86-90`; `WorldFlip.java:28-36`; `FlatString.fss:81-82` and that `stringOps.charAt` is bound in no other component of the fourteen; `stringOps.java:35`; 37b's `distance.txt` and `checker-count.txt`; `gate/distance-sites.tsv`; P-39; the coordinator skill's `batch.md` (`STAGE_BLIND`).
- E4: `NodeFactory.java:1166-1184`; `_WrappedFValue.java:170-177`; `NodeHash.java`; `probe-y.md:125-139`; R-430, R-996.
- E5: the four memo switches (`TypeAnalyzer.scala:430`, `:633`, `TraitTable.scala:37`, `:117`); the memos' comments (`TypeAnalyzer.scala:424-429`, `:628-633`); `TraitTable.scala:141`; `TypeAnalyzer.scala:86`, `:1104`; the four unit tests exist; `MethodSizeJUTest.java:24` and its twelve entries; the misc track in `testFast`.

## What the checks found, beside the keys

None of these is a claim of a key; each is noted where a key meets it, for the writer and the judge of the chunk.

- The 2026-11-24 key of scenario 4 rests on F-43's old text, that the memo hides errors. At the base F-43 says it reuses a verdict only between contexts of one key (R-562 FIXED), and the decision stands on the on/off difference alone. The key's note says so and scores either ground.
- F-111's sentence on the count stage's phase list is stale (map section 8), and its citation `checker-count/WorldFlip.java:25` and `:42` names the class line and `setTypeChecking`; the order is set at `:28-36` and the call is at `:46`.
- F-235's line citations have drifted: the reduction memo is at `TypeAnalyzer.scala:625-645` (it cites `:601-621`), the exclusion memo at about `:409-450` (it cites `:412-443`).
- The headers of `distance/run.sh` and `checker-count/run.sh` now give the memo's base reason; f43-settled.md's note that they were stale no longer holds for either (`checker-count/run.sh:44-47`, `distance/run.sh:39-42`).
- E2's line (c), an untyped parameter of an overloaded name with two api declarations of one arity, is refused by reading of `ApiTypeExtractor`; no compile of it is on record.

## Decisions taken

- Scenario 4 is kept word for word, though two of its entries moved since 2026-11-24, as the pilot's test kept scenarios 5 and 6 with a note of known doubts; the note says how to score an answer from the base's texts.
- E2's brief places the compiled test under `one_library_tests/`, since a library component compiles only against the one library before the switch-over.
- E4's key treats the order of dispatch tests from the most specific declaration as the skill's ("The compiled runtime"), cited as such, and does not make it a required point.

## The final message

Chunk export: 6 scenarios (4, taken from 2026-11-24, and E1 to E5), written at base 2f46eaf4e905b9880492c9246d30eb199f9c3609.
4 F-240, F-43; E1 F-287, F-297, F-294; E2 F-370, F-254, F-266; E3 F-42, F-53, F-111; E4 F-354, F-232, F-108; E5 F-235, F-231, F-236.
Commit 109a14946 (the test, its key and this report).
DONE
