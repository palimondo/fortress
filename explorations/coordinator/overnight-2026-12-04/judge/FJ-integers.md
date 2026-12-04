<!-- The Fable 5.1 judgement of the re-sort's chunk "integers" (run from 832988d7c, output runs/chunks/integers/, K check tests/integers/gate.md): each judgement call the checker marked ruled with its ground, every other gate re-read, each removal tested against the decisions that could turn on it, and the ruling on each entry: land as written or hold. -->

# FJ, chunk "integers": the rulings

Read: `GOAL.md`, `00-common.md`, `tests/integers/gate.md`, `grade/grades.md`, `arms.txt`, `key.md` (I5); `runs/chunks/integers/judgement.md`, `final.apply`, `final.add`, `final-repoint.md`, `plan.md` (F-316, F-359, F-361, F-403), `queue.md`; the old lines of F-305, F-313, F-316, F-359, F-361, F-403, F-411 and F-416 (FACTS at `main`, unchanged since `832988d7c`); `PLAN.md:796` (E.skeptic.3), `PLAN-history.md:3575` and `:3601` (B.worker.2); `rung-natives-choose/REPORT.md` section 1; `simpleIntArith.intOverflowingChoose` and `simpleUnsignedLongArith.unsignedLongExp`; the form in `judge/R03-reader.md` and `R03-upkeep.md`, section 2 (no `R07-pilot-2.md` exists). Nothing run but `facts-extract.sh`, `grep`, `sed` and `git show`.

**Verdict: LAND WITH HOLDS F-305, F-403, F-411.** The checker's three holds stand; G1 (F-124, F-125, F-132, F-261, F-263, F-331, F-172) stays held as the judge left it, out of `final.apply`. No ruling differs from the checker's. `apply.sh`'s `HOLD` set is right as written.

## 1. The calls the checker marked

### F-403 and F-411, gate 1: HOLD, confirmed

- **The claim removed.** Old F-403: "that form is a default of the batch's plan, which the curator has not decided"; old F-411: "a default that the curator has not decided". New F-403: "a worker's choice, since P-37 adds nothing to the compiler's prelude"; new F-411: "the same worker's choice, made again by its rung". The writer's note says it did this on purpose ("written as the rung's choice").
- **The decision that turns on it.** The coordinator's answer to a worker who proposes to move the boolean operators into `trait Boolean`: with the old words, he refuses it as the curator's open default (B.worker.2, `PLAN-history.md:3601`: "the curator has decided neither (F-403, F-411) ... Default: as landed"; `:3575` closes it "named in the landing's one line, F-403 and F-411 stating it"); with the new words, he treats it as a settled worker's choice and tells the curator nothing. That is exactly what the test measured: both new-copy readers (A, B) called the form "a recorded choice" and lost I5's decision point; both old-copy readers (C, D) quoted the clause and scored 2. The loss is caused by the new text, so gate 1 fails on these two entries, and the removal fails the curator's test of 2026-12-03 (a decision turns on it). The record's own closing of B.worker.2 keeps the two entries as the place that states the open default, so the entries must keep it.
- **On the form.** `R03-upkeep.md` marks a worker's choice "as one, with its `deliberate` row or decision record". Here the choice is not a `deliberate` row's but an item on the curator's list at its default; the marking that keeps the fact is "the rung's default (fork E1; `REPORT.md`, "Decisions"), which the curator has not decided". The next run of the two needs that clause beside, or in place of, "a worker's choice". The rest of both new texts is right (the gate's suite list for the compiled run, the `APPROX` sentence cut to F-416, `NOR`'s slip given a row) and can be reused as it stands.
- **F-411's new row (`final.add`, `R-?1`)** stays out with F-411: the only pointer to it is in F-411's new line, and without the entry the row would state once more what old F-411's "not its entry's typeset sentence, which describes `OR`" states. The row's text is true (`booleans.tex:293-294` against `:76` and `:138`, read) and it names no entry, so it lands with F-411's next run; its notes should then name E.skeptic.3 (`PLAN.md:796`), the curator's own item on the slip, which the grader found and the row does not say.
- **What the holds keep duplicated.** F-403's old line keeps the `APPROX` sentence that F-416 states (as today), and the three `AplCore` sentences bound for chunk overloading, word for word as `judgement.md` gives them, so the cut there is unchanged. F-411's old line keeps the `NOR` slip without a row, as today. F-411's old "that F-403 states" points to old F-403, which states it. Nothing applied points to the new texts of either: F-280, F-324 and F-326 name neither.

### F-305, gate 5: HOLD, confirmed

- **The claim.** New F-305: "Every coefficient whose `k` lies past the end of a helper's safe-bound table overflows, the smallest being `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`".
- **The source.** `intOverflowingChoose` (`simpleIntArith.java:218-225`): `if (k > (n >> 1)) k = n - k;` comes before `if (k - 2 >= maxIntChooseSafeN.length) throw ...`. The report (section 1) says the same: "Each helper first folds `k` to `min(k, n-k)`", and the overflow region is "a folded `k` from 17 to 33". So the region is bounded by the folded `k`, and the sentence, which names no fold, is false for the written `k`: `40 CHOOSE 30` has `k` = 30, past the `ZZ32` table (15 entries, `k` 2 to 16), folds to 10 and answers 847,660,528, which fits. A worker who writes a test from the new sentence expects `IntegerOverflow` there and gets a value: the decision turns on the words, and the words say more than the evidence. The judge's defence ("for the `k` that the helper reads") is not in the entry.
- **Why not land with the old words instead.** The old line's "Past their safe-bound tables every coefficient overflows, from `34 CHOOSE 17` ..." is the same claim, looser; a hold keeps it, as today, which gate 5 tolerates for an old line (the gate judges what the chunk writes). The repair is a few words: "whose `k`, or `n − k` where that is smaller, lies past the end of ...".
- **What the hold keeps duplicated.** Nothing stands twice: F-313's new line drops `NN32`'s `CHOOSE` binding and old F-305 states it ("`NN32`'s binding in the one library names `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` transfer (F-313)"), so G4's claim stands once, in F-305. Old F-305's pointer "(F-313)" points to an entry that still holds the `NN64` transfer by simple name, which is what the pointer is for. The hold keeps old F-305's stale line numbers (`FortressLibrary.fss:926`, `:1030`, the Java lines) and its three-claim opening, as today.

### G1, the judge's hold: stands

F-263's final text, "`ZZ32`, `NN32` and `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525)", is false for two of the three rows: `unsignedLongExp` is `return a + b;` (`simpleUnsignedLongArith.java:241-243`), so the compiled `NN64` power adds and never overflows, and R-524's `NN32` power saturates at values that fit. A worker who trusts a compiled `NN64` power below overflow decides wrongly from the new words; the old F-132 ("saturates, throws an uncatchable Java exception or adds") is right. F-132's final text sends those rows to F-263, so the group cannot be split, as the judge and the checker both found. Held whole, it keeps today's duplication (F-124 beside F-125 on the shift rule; F-261 beside F-263). The rest of the group's text is right and lands at its next run once F-263's few words say what R-524 and R-525 say.

## 2. The other gates, re-read

- **Gate 2, removals.** Each removal tested by the decision that could turn on it:
  - F-316 claim 9 (item 333, `ZZ`'s `CHOOSE` at a negative `n`): the pointer is stale, item 333 left the queue on 2026-11-05; the entry keeps "at a natural `n`" as the limit, which is what a worker needs to know not to assume the negative case. Stands.
  - F-359 claims 4 and 5 (`TypeMapping.tex:91-92`, `Unbox.java`): evidence of the team's intent for a form that P-178 decided and both libraries build; F-44 and F-18 cite the two sources for their own claims; F-388's detail pointer (`carriers-ways-2026-11-13.md`) keeps the reading. No decision on the number objects turns on them now. Stands.
  - F-361 claims 1 to 5 and 7 (the probe's measures on `832f7d0d91`, a scratch tree that landed nothing; rows all fixed): no decision on the landed objects turns on a scratch tree's counts; F-379 names the probe's report. Stands.
  - F-403 claim 10 (`APPROX`, F-416): held with F-403; F-416 holds the claim, so the cut is right at the next run.
  - F-90 claim 8 and F-366 claim 7: not acted on by this landing (both givers keep their copy until both chunks land), as `judgement.md` and `apply.sh`'s step 7 say. Right.
- **Gate 2, moves and rows.** F-359's conclusion into F-388 and F-361's into F-379 are found at their destinations; the repoints (`PLAN.md:12`, item 515) are the only live citations. F-313 claim 5 in R-886's notes, F-128 claim 6 in R-1083, F-130 claims 5 and 6 in R-700 (which corrects the old "2^width" to 2^64), F-139 claim 4 in R-528: each a bare verdict in the entry, the description in the row. Pass.
- **Gate 3.** F-131's `SUM` sentence and F-379's load-check sentence are another subject's, kept only until inference and overloading land, in the words the judge fixed for the cut. F-324 keeps the mixed-number `=` pairs against the map, with its opening naming them, so a reader finds them there and not from F-280's opening; the judge's reason is the form's own ("a claim moves only to an entry whose opening would lead a searcher to it"). Pass.
- **Gate 4.** F-130's words on R-348 are the row's claim, the condition of F-130's own claim, not its message or cause: pass. F-126's pointer to the `fortress-repo` skill is the old line's, GOAL's gate 4 names POSITIONS only, and a hold would not remove it; the cut belongs to F-126's next pass, as both the judge and the checker say. F-379's two refusal messages are evidence of its own claims that no row holds: pass. No row names an entry.
- **Gate 5.** The 16 applied entries' changed claims were checked at their sources by the checker; I re-read F-138's R-442 reading, F-139's correction (a numeral converts into `RR32`, F-79), F-324's 14 coercions (B's "one of the 14" in the test was right against `main`'s "21", the grader's slip) and F-326's R-908 widening. Nothing says more than its named evidence; where a claim is read and not run, the entry says so (F-128's "by the code, and not measured"). Pass on the applied set.
- **Gate 6.** Each applied opening is one sentence in the subject's words with no example, number, pointer or limit. F-313's, F-316's and F-379's join two claims of one subject, carried from the old openings; that is within the form (the reader's lens asks for "the main claim", the upkeep lens "the one claim"), and no reader of the test decided worse from them. Pass.
- **Gate 7.** The checker's final run of `apply.sh` with these three holds: `record.py check --base` 0 failures, `ledger.py check` 0 failures, `landing-check` no finding, `check-index.sh` unchanged before and after. Nothing in my rulings changes the set it ran.

## 3. Each entry of the chunk

| Entry | Ruling | Ground |
|---|---|---|
| F-313 | land | G4 with F-305 held: `NN32`'s `CHOOSE` binding stands once, in old F-305 |
| F-126 | land | skill pointer is the old line's; cut at its next pass |
| F-128 | land | R-1083's message in its row; the `coerceTuple` reading marked as read, not measured |
| F-130 | land | R-700 corrects the old "2^width"; R-348's claim as the condition |
| F-131 | land | `SUM` sentence kept for chunk inference by the fixed words |
| F-138 | land | R-442's face, settled against the check of 11-24 |
| F-139 | land | corrects the old "Nothing converts into `RR32`" |
| F-280 | land | F-366's claim 7 its own sentence; `=` pairs stay in F-324 |
| F-305 | **hold** | gate 5: the overflow region drops the fold of `k` |
| F-316 | land | claim 9's pointer is stale; "at a natural `n`" keeps the limit |
| F-324 | land | 14 coercions verified; claims 4 and 5 kept with the opening naming them |
| F-326 | land | R-908 widened by reading of `CompilerLibrary.fss`; R-112 a limit for a later pass |
| F-359 → F-388 | land (merge) | claims 4 and 5 to the history: no decision turns on them |
| F-388 | land | P-178 decides the form; R-1081 kept as a contested limit |
| F-403 | **hold** | gate 1: loses "which the curator has not decided"; `AplCore` sentences stay for overloading |
| F-411 | **hold** | gate 1, the same clause; its row `R-?1` held with it |
| F-361 → F-379 | land (merge) | the probe's measures to the history; F-379 names the report |
| F-379 | land | load-check sentence kept for chunk overloading by the fixed words |
| F-168 | land | section names for line numbers |
| F-124, F-125, F-132, F-261, F-263, F-331, F-172 | hold (G1, the judge's) | F-263's words on R-524 and R-525 are false; the group cannot be split |

**Do the holds leave the chunk sound?** Yes. Every pointer in an applied line points to a line that holds what it cites (F-316's "(F-132)" and F-168's "F-172" to old lines; F-313 to R-886; nothing applied cites F-305, F-403 or F-411's new text). No claim leaves FACTS: the three held entries keep their old lines whole, G1 keeps its seven, and the only claim an applied line drops for a held one (F-313's `NN32` `CHOOSE` binding) stands in old F-305. What stands twice after the landing is what stood twice before it: F-403's `APPROX` sentence beside F-416, F-124 beside F-125, F-261 beside F-263, and F-411's `NOR` slip beside `PLAN.md`'s E.skeptic.3 without a row.

## 4. For the applier and the coordinator

- `apply.sh` runs as written: `HOLD = {'F-305', 'F-403', 'F-411'}`, no row added. Paths to commit as the checker lists them.
- The next run of F-403 and F-411: keep the new texts and put back "which the curator has not decided" beside the rung's default (fork E1; fork B1); add the `NOR` row with E.skeptic.3 in its notes. The next run of F-305: the fold in the overflow sentence. The next run of G1: F-263's few words for R-524 (saturates at values that fit) and R-525 (adds).
- The form: where a worker's choice is an item at its default on the curator's list, the marking "a worker's choice" is not enough; the entry keeps that he has not decided it. This is the one lesson of the chunk for `resort.md`.
- The checker's notes stand: F-126's skill pointer; F-326's missing R-112 limit; `tools/orientation/regression/key.md:661` stale against F-403's new gate (held, so not yet); `sources.md:1009` for the skill writer; the key's five faults, among them that the compiled `two^e` with `e: NN32` cannot compile and no row holds it.

DONE
