<!-- Which probes ran whole test suites from climb batch 42's preparation (2026-12-11) to 2026-12-23, what their briefs said, and where the rule on whole suites outside a batch came from: a scout's answer of 2026-12-23, as given. -->

# Whole suites run by probes, 2026-12-11 to 2026-12-23

Times UTC. tF, tS, tQ, tOL, tSD = ant testFast, testSystem, testQuick, testOneLibrary, testSpecData; (n) = minutes per run. O5.5, O5.6 and F5 = the models, by the record's names. "c" = coordinator model (on the message that launched the worker). Workers ran O5.5 on batch 42 (sized bounds: Fable 5.2) and O5.6 on 12-22/23.

1. BATCH 42 PROBES (plan-42/probes, plan-43/probes, perf-probes): 24 launch briefs
Ran whole suites (9):
- 12-14 probe X, prelude tests on one library. c F5. Ordered: "run the compiled test tracks that today run under the prelude — the compiled JUnit suites and the `.test` corpora". 4 tracks side by side, once (10, 5, 3, 2).
- 12-14 frames fix. c F5 (side session 675d9774). Ordered: "Run the one library's compile and the gated one-library tests". tOL ×5 (≈6); tQ once (≈7), own choice.
- 12-17 class version 69. c O5.5. Ordered: "Cover what the gate runs (`testQuick`, `testOneLibrary`, `testSystem`, the misc track, `testSpecData`…)". tF ×3 (9, 11, 11), tS (4), tSD (1).
- 12-18 getter finish. c O5.5. Ordered: "the whole test tracks, never run on the patch". tF (24), tS (9).
- 12-18 size conditions. c O5.5. Brief silent; chose tS (5), tQ (10). After a follow-up, "Run the suites the change needs": tF (25), tS (10).
- 12-18 type-alias finish. c O5.5. Ordered: "the whole tracks once on the final code: `ant testFast`, `ant testOneLibrary` and `ant testSystem`". tS (12), tF (22).
- 12-18 rung F (frames) finish. c O5.5. Ordered: "the whole tracks". tF (15).
- 12-19 R-1535 audit. c O5.5. No run named; asked which calls in "its suites (`one_library_tests/`, `tests/`, `compiler_tests/`)" would move. tOL ×2 (17, 13), tQ ×2 (9, 8).
- 12-20 C6 mechanism. c O5.5. Silent; own choice. tQ ×2 (9, 10), tOL ×2 (20, 20), tS ×2 (6, 6): 72 min.
Ran none (15):
- 12-11/12 unboxing slices 2, 3, H; 12-12 sized bounds checks, offset-check cost. c O5.5, silent.
- 12-13 base measures, read-bit cost; 12-14 Valhalla E0–E2. c F5, silent.
- 12-14 switch-over inventory. c F5, forbade: "do not rerun suites; cite climb batch 41's gate".
- 12-17 dispatch edge suite, Valhalla mixed; 12-18 size-condition atomic finish, binary-word link. c O5.5, silent.
- 12-17 type aliases, c O5.5, limit: "then `ant testFast` once". 12-17 getter checking, c O5.5, limit: "do not re-run whole suites unless the brief's question needs it".
Left out (no whole suite): the 12-16 nondeterminism fix, the 12-18 patch composition check.

2. 12-22/23 (all c O5.6)
- Checker slowdown: brief silent; chose `ant testOnly -DtestPattern=CompilerJUTest` (compiler track twice, plus othercompiler): 21 min.
- Disk cache (component summary): limit, "at most one run of any suite, and none where a smaller check catches the wrong outcome". Ran none.
- Dispatch: limit, "at most one whole suite, `ant testOneLibrary`, if a wrong outcome there is one that nothing smaller would catch". tOL once (24 of test time).
- Numeral: ordered, "Run each of `ant testSystem` and `ant testOneLibrary` once, on the final patches… No other whole suite". Follow-ups: 02:34 "Run no whole suite… if you find that you cannot say so, run testSystem once"; 02:51 "run testSystem and testOneLibrary once each". tS ×3 (7, 9, third stopped at the coordinator's word after ≈23), tOL (19).
- Reviews and design notes: representation, covariance, numeral review, library special cases: forbade ("start no build and no suite"). Disk-cache review: silent. None ran one.
- Not probes, same night: the article worker (brief: "Run what `references/tests-running.md`, \"When to run a whole suite\", asks for work outside a batch, and nothing more.") ran tOL from 02:56; a restart cut it ≈03:30; the remaining tests then ran by hand, done 03:41: the 45-minute run. The cache-repair worker (limit: tF once) had run none by 04:13.

COUNT (launch briefs of probes, reviews, design notes)
c | briefs | ordered a whole suite | limit | forbade | silent
F5 | 6 | 2 | 0 | 1 | 3
O5.5 | 18 | 4 (+1 by follow-up) | 2 | 0 | 12 (with R-1535)
O5.6 | 9 | 1 | 2 | 4 | 2

3. THE RULE, /home/user/fortress/.claude/skills/fortress-repo/references/tests-running.md:80-88 (heading added b00817dca2, 12-22 13:56; text "the rule as it stood", sources.md:2321)
- Checker/walk/shared phase, "run all the tests that it reaches": began as permission. Batch script e32af006d7 (09-30, batch 7b review finding 5) allowed one suite per code state; the first skill 70736a81d1 (10-04) took it: "may run the suite it reaches, whole" (sources.md:958). c69504e173 (10-08 20:36) made it an order, added shared phases and "needs no commit": a cold read, "Settled by the coordinator". "run all" 24af7743b6 (10-08 22:54); the nativeHelpers clause c70c7cc1fb (10-30, blame).
- "For walk, run `ant testSystem`": testSystem named since 10-04; wording bd8e6bb198 (10-08).
- Checker: tOL added 68a92f5fa4 (12-19 02:40), from reviews/batch-42-review.md judge-gate.1 (rung D broke a one-library test that tQ does not run), on the coordinator's task; 158614116f (03:10) reworded it and the shared-phase and "Quote each command" sentences (sources.md:2213-2214).
- Code generator/runtime, "Leave the whole tracks to the gate": there by 10-06 (45aa4b793d).
- "After every other change… only your own tests": 10-04; "either library" c69504e173.
- The fourteen ("also run `ant testOneLibrary`"): e8091fa2a4 (11-21 02:55), the cold read of batch 34b's landing, "in line with `library.md`" (sources.md:1537). library.md got it at 02:48 (2d194074ed), from reviews/batch-34b-review.md, Part 3, item 10: a refused declaration "turns that track red, so `ant testOneLibrary` is a step for each". No word of the curator's is cited.
- Neither rule part names probes. coordinator/references/delegating.md:79 speaks of "a probe that builds and runs suites for an hour".

4. THE CURATOR'S WORDS (typed)
- 09-17 16:00:47: "We do not need to rerun the whole test suite for stuff that we didn't touch unless we are touching Like when we are mocking around in the Fortress library, that's isolated change. If if we touch the type checker, okay, then we need to rerun the whole suite."
- 10-03 06:37:14, on probe P1, whose O5.5 brief had it run the interpreter suite: "Instruct P1 if it didn't finish yet, that it shouldn't run the whole interpreter suite."
- 12-22 13:49:11 (batch workers): "we have a gate step when we are running the suit, and the workers should be running only code that change in them, not the whole suit. That is on the record, right?"
- 12-22 13:50:58: "…we work in parallel and then amortize the cost of the whole should run only at the end."
- 12-23 04:01:53: "Probes aren't supposed to run whole suites!?! Are they? What's standing practice?"
- 12-23 04:04:55: "Briefs written by Opus 5.6! A regression in model behavior nonetheless. Not a workers fault, of their own initiative. Yours as coordinator."
Found no other message of theirs on probes and suites.

Defect seen: curator-profile/show.py misses typed lines serialized `[{"text":…,"type":"text"}]` (its `_skip`), e.g. 12-22 13:49:11. [Remark, 2026-12-24: repaired.]
