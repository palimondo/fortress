<!-- The assessor's settlements for round 2's chunk "r2-owed" of the FACTS re-sort (F-92, F-93, F-237, F-298, F-417, F-146, F-176): each point that plan.md, findings.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, settled by a bounded read, with the checks that fail and their quoted passages; written against main at 5bbef4b5d. -->

# Assessment: chunk "r2-owed"

Base: `main` at `5bbef4b5d`. Each entry is round 1's landed line (`FACTS.md`). The folder holds `plan.md`, so this follows `tools/record-clarity/resort.md`, "The assessor's part": the six checks are the frame; a check that passes has no line. Nothing was run but `facts-extract.sh`, `grep`, `sed`, `awk` and `ls`.

Every entry goes to rewrite: each holds the sentence that `findings.md` names, a mark or pointer without the few words that say whose a decision is (`judge/R07-pilot-2.md`, section 6, rule 5). Each disposition is **reword**: the claims stay where they are, no claim moves in or out, and the meaning is supported. No entry is marked investigate; every point below was settled by a read.

Three points go beyond `findings.md`. They are failures of the same rules on the same entries, found while checking its grounds: F-298's unmarked choice of fork 3 and its pointer to a skill, and F-146's R-683 pointer. Each is marked **(beyond findings.md)** so that the coordinator can see it and decide whether this round takes it.

| Entry | Scope | Present meaning | Evidence | Comprehension | Ownership | Consistency | Disposition |
|---|---|---|---|---|---|---|---|
| F-92 | fail (the mark) | pass | pass | pass | pass | pass | reword |
| F-93 | fail (the mark) | pass | pass | pass | pass | pass | reword |
| F-237 | fail (the mark) | pass | pass | pass | pass | pass | reword |
| F-298 | fail (R-849's words; fork 3 unmarked) | pass | pass | pass | fail (names a skill) | pass | reword |
| F-417 | fail (the mark) | pass | pass | pass | pass | pass | reword |
| F-146 | fail (R-767's words; R-683's words) | pass | pass | pass | pass | pass | reword |
| F-176 | fail (R-767's words) | pass | pass | pass | pass | pass | reword |

In each case, Scope fails for the same reason. The mark or pointer says less than its source about whose the decision is. A reader takes a reversible default, or a question for the curator, as settled, which is the loss that R07 section 3, item 1, traced. There is no other failure, except as noted.

## F-92: reword

**Settled.** The bound is a choice made at a default that the curator has not decided. The wording `findings.md` gives holds: "a worker's choice at the judgement's default, way 1b, which the curator has not decided".
- `compile-ladder/rung-tuple-orders/REPORT.md`, section 1: "item 43 at the default of `explorations/reviews/tuple-comparisons-judgement.md`, way 1b, on the curator's standing go, listed for his review".
- `reviews/tuple-comparisons-judgement.md`, "The recommendation": "Tuples, now: the ways note's way 1b", so the default is the judgement's recommendation.
- P-154 at `main`: "The tuples' own rule is not decided here."
- `review-queue-learning-2026-11-05.md`, item 213, "The tuple comparisons, reopened (PLAN item 43 ...)": "built on the standing go while his answer was pending ... Default: as built". The item moved to the learning file at the cleanup of 2026-11-05 with no answer. That file says "One word of his still changes any of them".
- `judge/FJ-arrays.md`, section 2 and section 5, owes the words.

**Fails.**
- Scope: "The bound is a worker's choice, built at the default of the tuple-comparisons judgement, way 1b (`reviews/tuple-comparisons-judgement.md`; `compile-ladder/rung-tuple-orders/REPORT.md` section 1)." The sentence does not say that the curator has not decided.

**The map against the rules.** None. The map's claim 3 named R-511. At `main` the line cites R-1211, the tuple shape split from R-511, and its test, `tests/TupleOrderMixedRefused.fss`. R-1211's row agrees, and no change is needed. F-421's claim 1, `CMP` and `LEXICO` at `Unordered`, is already in this line. Of the rows F-92 cites, only R-1211 names no curator, so no other pointer owes words.

## F-93: reword

**Settled.** This also settles the map's section 8 item for F-93 and F-237 ("whether their designs are a worker's choice or the coordinator's") and the stale-claims item ("stated the design as established", beyond its support). Round 1 marked the design as a worker's choice. Its full status is "a default that the curator has not decided": his answer is pending, and the design stands at its default as built.
- `PLAN.md:205`, item 45: "built at the judgement's ways 1, 3 and 6 while his answer is pending ...; default, as built (F-93). Review-queue item 39".
- `review-queue.md:25`, item 39, open: "A generator's size: the counted `opr |self|` as built, or the three size bodies deleted. Default: as built."
- `compile-ladder/rung-generator-size/REPORT.md:15`: "item 45 is not answered, and the rung builds it at the default of `explorations/reviews/generator-size-judgement.md`, ways 1, 3 and 6, on the curator's standing go, listed for his review."
- The judgement "recommends one combination" (`reviews/generator-size-judgement.md:19`), so "as the generator-size judgement recommends" is true.

**Fails.**
- Scope: "The design is a worker's choice, built as the generator-size judgement recommends, its ways 1, 3 and 6, one for each of the three shapes (`reviews/generator-size-judgement.md`; the rung's report section 1)." It does not say that the curator's answer is pending. `PLAN.md:205` and item 39 are the sources of that.

**For the writer.** The mark covers the whole design, the two departures from the team's library included (`increasing((0#4).reverse)`; learning item 132 is part of the same rung). One mark beside the design sentence is enough. Do not mark each sentence.

## F-237: reword

**Settled.** This settles the map's section 8 item and the stale-claims item ("PLAN gives it as a default"). The place is the coordinator's call, made at a default that the curator has not decided.
- `coordinator/CLIMB-BATCH-16.md`, section 2, "The coordinator's calls this batch builds, listed for your review", call 4: "The specification is silent on where". Calls 4 to 6 are "drafted here for its confirmation".
- `PLAN.md:498`, under "Climb batch 16, listed for his review": "A static argument that breaks the callee's bound is reported once at each call (K.skeptic.1, K.judge.1, with the coordinator's call 4; F-237). Default: as landed."
- `tests/harness/gate.md:132` owes the words.

**Fails.**
- Scope: "The place is the coordinator's choice, where the specification is silent (`coordinator/CLIMB-BATCH-16.md`, call 4)." It does not say that the place is listed for the curator as an undecided default.

**The map against the rules.** None. The map cut claim 6, and round 1 removed it (`tests/harness/gate.md:39`). R-776 names no decision, so its pointer owes no words.

## F-298: reword

**Settled.**
- **R-849 (findings.md; stale-claims, "a ledger row's status disagrees").** R-849 is `CONTESTED`, class `deliberate (parser)`. Its notes say: "P-58 does not name a varargs declaration, so whether one is rewritten or refused is for the curator". `PLAN.md:633`, under "Climb batch 23, listed for his review", gives "Default: as landed, the text standing and the departure named in Appendix I", with review-queue item 311, closed to the learning file. Round 1's "is open" works as a status word and does not say whose the question is. Write it as the curator's: "whether it should be rewritten instead is the curator's (R-849)". Because `PLAN.md:633` records a default, "a default that the curator has not decided" is also true.
- **The map's section 8: `NamingCzarJUTest.testForeignOneLibrary` not searched.** It exists: `ProjectFortress/src/com/sun/fortress/compiler/NamingCzarJUTest.java`, method `testForeignOneLibrary`. The test pointer stands.
- **Fork 3, unmarked (beyond findings.md).** The entry states two worker's choices as properties:
  - "A string under that package that names no public static method is a static error".
  - Every other string, "the glue classes' among them", stays a call of `builtinPrimitive` that is checked against no Java signature.
  
  Sources:
  - `compile-ladder/rung-natives-compiled/REPORT.md`, "Decisions", 1(a) and 3: "The refusal only under the helpers' package (fork 3). Way not taken: refuse every string that names no helper".
  - `PLAN.md:630`, under "Climb batch 23, listed for his review": "Fork 3 of climb batch 23's record, its reading of P-58's 'refuse a string that names no helper': only a string under the helpers' package is refused, and each glue string stays a call of `builtinPrimitive`, checked against no Java signature. Default: as landed."
  - `review-queue-learning-2026-11-05.md`, item 309, which asks "Does he take that reading?"
  
  No line of F-298's history marked it. The decision that this changes: a worker could take the package-keyed refusal for P-58's settled rule and refuse every string that names no helper, the way that the rung did not take. Add one mark beside the static-error sentence: "fork 3's reading of P-58, a default that the curator has not decided".
- **R-865, R-884, R-882, R-883, R-845.** None of these rows names the curator. R-883 is a design limit, not a choice. Their pointers owe no words.

**Fails.**
- Scope: "A declaration with a varargs parameter is refused too, and whether it should be rewritten instead is open (R-849)."
- Scope (beyond findings.md): "A string under that package that names no public static method is a static error." It is a choice at a default, stated as a property and not marked.
- Ownership (beyond findings.md): "The `fortress-repo` skill's `references/compiler.md`, "Natives", gives the messages." `resort.md`, "The shape of an entry", says "no entry names a skill", and so does R07 section 6, rule 6.

**The map against the rules.** The map's claim 9, the pointer to the skill, has fate "stays", which is against the rule. Before the writer removes it:
- Search: no live file cites F-298 for this pointer. The skill cites F-298 the other way (`.claude/skills/fortress-repo/references/sources.md:935`, `:1009`), so the skill's citation is unchanged.
- The decision looked for: a worker who needs a refusal's message. That worker has the skill loaded, and the rows give the messages (R-849, R-865, R-884 and R-882 quote 'Variable builtinPrimitive is not defined.' and 'builtinPrimitive names no static helper'). So the worker decides the same without the sentence.
- `writer.md`'s removal accounting applies to this cut.

## F-417: reword

**Settled.** The single-name binding of the whole value is the rung brief's default, fork W1, which the curator has not decided.
- `coordinator/CLIMB-BATCH-37.md`, section 3, "Forks the batch takes", item 9, W1: "Default: so."
- The rung brief, rung W, item 2: "A single name of a pattern that is no tuple still binds the whole value."
- `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2: "keep the single-name binding of the whole value elsewhere (fork W1)".
- The section's lead says "Each fork below ... chooses where the record leaves an implementation open, and each can be undone".
- The batch ran "with its forks at the planner's defaults on his go of 2026-11-29" (`PLAN.md:64`). That go took the batch's forks as a group. It did not rule on W1. No PLAN line or review-queue item holds W1 as decided, so "which the curator has not decided" is true.
- `judge/FJ-sizes.md`, gate 5 and "For the next pass", owes the words.

**Fails.**
- Scope: "Where the pattern or the value is not such a tuple, the pattern's one name binds to the whole value, the choice of the rung's brief (`rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2)."

**A note, not a failure.** The example `(first, ZZ32) => first` is the form whose standing R-1064 contests: the brief's lead says "whether that form stands is the contested R-1064". F-382 owns R-1064 and agrees with F-417, so Consistency passes. The words that this round adds should not imply that the form is settled. R-1164 and R-964 name no curator.

## F-146: reword

**Settled.**
- **R-767 (findings.md).** The R-767 pointer owes the words "listed for the curator, default deferred". R-767's row names no curator. `PLAN.md:513`, under "Climb batch 17, listed for his review", C.worker.1: "Plan a solver of sizes, or leave the case deferred? Default: deferred, the row open with its two expected failures". `judge/FJ-sizes.md`, gate 1, says that this fact cost both old readers scenario 5. Write it as `findings.md` reads: "(R-767, deferred by default; a solver is the curator's to decide)".
- **R-683 (beyond findings.md).**
  - R-683's row ends "The reading is the curator's to choose".
  - `PLAN.md:443`: "R-683 (`CONTESTED`): two different size parameters count as different sizes; default kept, gated".
  - The line says "(R-683, contested)", which is R-683's status word, with no words on whose the reading is.
  - Under rule 5, the few words are whose the decision is, "never ... its status word", and `resort.md` says "the words stay beside the pointer, even where the row says them too". The fix: "(R-683, the reading the curator's to choose)".
  - The sizes chunk keeps "contested" as a concept (`runs/chunks/sizes/concepts.md`, "a row whose behaviour no decision settles"). The writer may keep that word beside the curator's words for consistency with F-20, F-71, F-129, F-140 and F-382. The curator's words must be present.
- **R-675.** "(F-140, R-675)" is a pointer to the entry that owns R-675. The row names no curator. FJ-sizes held F-140's old line, which still holds the claim.

**Fails.**
- Scope: "Neither path infers a static parameter that a parameter type writes inside an operation (R-767)."
- Scope (beyond findings.md): "so the checker calls a `typecase` clause unreachable that walk reaches at equal arguments (R-683, contested)."

**For the writer.** F-176 states the same R-767 verdict as a limit of its own claim, for the specification's identity of sizes. Each entry keeps it as a condition of its own subject. The few words must be the same in both.

## F-176: reword

**Settled.**
- **The map's section 8: the cited range `IntNat.java:126-147`.** At `main` the line cites no line range. The R-767 sentence is a bare verdict, and R-767's row holds the route, `IntNat.unifyStaticArg` at `:133-146`. The sources are named by section: `types-vals-vars.tex`, "Types", and the grammar's `IntExpr`. Nothing is left to fix.
- **R-767 (findings.md).** The same as in F-146, with the same ground (`PLAN.md:513`; `judge/FJ-sizes.md`, gate 1).

**Fails.**
- Scope: "Neither path infers a size parameter written inside an operation (R-767)."

**The map against the rules.** None. P-55 is named as the curator's decision ("P-55, the curator's decision on arithmetic in a size, takes this rule"), and that wording is correct.

## For the writer, in short

| Entry | The sentence | The words it owes | Ground |
|---|---|---|---|
| F-92 | "The bound is a worker's choice, built at the default of ..., way 1b" | "which the curator has not decided" | rung-tuple-orders section 1; P-154; learning item 213 |
| F-93 | "The design is a worker's choice, built as the generator-size judgement recommends" | "a default that the curator has not decided" | `PLAN.md:205`; review-queue item 39 |
| F-237 | "The place is the coordinator's choice, where the specification is silent" | "the coordinator's call, at a default that the curator has not decided" | `PLAN.md:498`; CLIMB-BATCH-16 call 4 |
| F-298 | "whether it should be rewritten instead is open (R-849)" | "is the curator's (R-849)" | R-849's notes; `PLAN.md:633` |
| F-298 | "A string under that package that names no public static method is a static error." (beyond findings.md) | "fork 3's reading of P-58, a default that the curator has not decided" | rung-natives-compiled "Decisions" 3; `PLAN.md:630` |
| F-298 | "The `fortress-repo` skill's ... gives the messages." (beyond findings.md) | removed: no entry names a skill | resort.md; R07 rule 6 |
| F-417 | "..., the choice of the rung's brief (...)" | "the rung brief's default (fork W1), which the curator has not decided" | CLIMB-BATCH-37 section 3, item 9 |
| F-146 | "(R-767)" | "(R-767, deferred by default; a solver is the curator's to decide)" | `PLAN.md:513` |
| F-146 | "(R-683, contested)" (beyond findings.md) | "the reading the curator's to choose" | R-683's notes; `PLAN.md:443` |
| F-176 | "(R-767)" | as in F-146 | `PLAN.md:513` |

No row needs a rewrite: the words go into the entries, beside the pointers. No claim crosses a chunk, and no live file cites a sentence that changes, apart from the cut of F-298's skill pointer, which none cites.
