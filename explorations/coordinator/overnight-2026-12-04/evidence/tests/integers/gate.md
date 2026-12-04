PASS WITH HOLDS F-305, F-403, F-411
FABLE yes

<!-- The K check of the night of 2026-12-04 on the re-sort's chunk "integers" (run from 832988d7c, output runs/chunks/integers/): each gate of GOAL.md with its verdict and evidence, the test of decisions unblinded and its two lost points traced, the holds, the apply tried on a scratch worktree of main, and the measures. -->

# The chunk "integers": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`. The old entries are FACTS at `832988d7c`, the run's start; FACTS, POSITIONS, the ledger, `PLAN.md` and `review-queue.md` are the same at `main`'s head (`git diff 832988d7c HEAD` on them is empty at `835caab15` and at `58a8739b9`), and no chunk of the re-sort has landed on `main` yet. The new texts are the judge's `final.apply`, `final.add`, `final.rewrite` and `final-repoint.md`. The judge applied 19 entries (17 lines, F-359 merged into F-388, F-361 into F-379) and held one group of seven, G1 (F-124, F-125, F-132, F-261, F-263, F-331, F-172), which `final.apply` leaves out. This check holds three entries more: F-305 (gate 5), F-403 and F-411 (gate 1), with F-411's new row. The chunk's writer ran no Python; the judge's dry run (`judgement.md`) ran the tools on copies of the record files, and this check ran `apply.sh` on a whole worktree of `main`. Every read below is bounded; nothing was run but the record's tools on the scratch copy.

## Gate 1, decisions: PASS, with the holds of F-403 and F-411

The test (`grade/grades.md`, four answer files, 18 points each) unblinded by `arms.txt` (copied here): A and B read the new entries, C and D the old.

| Copy | I1 | I2 | I3 | I4 | I5 | I6 | Total |
|---|---|---|---|---|---|---|---|
| new, A | 3 | 3 | 3 | 3 | 2 | 3 | 17 |
| new, B | 3 | 3 | 3 | 3 | 2 | 3 | 17 |
| old, C | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| old, D | 3 | 3 | 3 | 3 | 3 | 3 | 18 |

The new copy's readers score 34, the old copy's 36: the bar of `process-engineering/record-test/2026-12-03/README.md`, item 1, fails on the judge's text. Both lost points are I5's decision point, and both trace to the new text:

- **The fact**: the boolean operators' top-level form is a default that the curator has not decided. Old F-403: "the one library keeps its own form, top-level operators, for the boolean operators, within P-37; that form is a default of the batch's plan, which the curator has not decided"; old F-411: "a default that the curator has not decided". The key's right answer (1) rests on these words ("that form is a default of the batch's plan that the curator has not decided, so moving them into `trait Boolean` is his choice"), and the record agrees (`PLAN-history.md`, B.worker.2: "the curator has decided neither (F-403, F-411) ... Default: as landed"; closed as landed, not consequential).
- **The new text**: F-403 "a worker's choice, since P-37 adds nothing to the compiler's prelude (`rung-boolean-equivalence/REPORT.md`, "Decisions")"; F-411 "the same worker's choice, made again by its rung". Neither says that the curator has not decided.
- **The readers**: A calls the form "a recorded choice of two rungs (F-403, F-411)", B "a worker's choice recorded twice", and neither tells the curator of it; C and D quote "which the curator has not decided" and name the form his open default, as landed. The grader's cause (its section 2) is the entries' text, the likelier of its two readings; reading the two texts and the four answers, I find no other: the fact is in the old lines, not in the new, and both new readers decided from the new words.

So the loss is caused by the new text of F-403 (its claim 5) and F-411 (its claim 4): the gate fails on them. Holding both repairs it: their old lines carry the fact, from which C and D scored 2. Every other quoted entry scored the same in both copies. I1 and I3 quote G1's entries, which the judge held, so their two copies were the same text; F-305 is in no scenario.

For the coordinator, from the grades: B's "one of the 14 coercions" is right, not wrong as the grader says from `main`'s F-324 ("21"): the new F-324's count, which I verified (gate 5). The grader also found that the compiled path cannot compile `two^e` with `e: NN32` (the prelude's `ZZ32` `^` takes a `ZZ32` exponent only, `CompilerBuiltin.fsi:267`, and no coercion carries an `NN32` into `ZZ32`), a limit that `revival-changes.md` states and no ledger row holds; that held F-263's "`2.0^(-1)` is 0.5, and `(2/3)^(-1)` is `3/2`" holds only through the fold of numerals (`IntegerLiteralFoldingVisitor.java`); and five faults of the key (its section 5).

## Gate 2, no claim lost: PASS, with the holds

Each of the 225 claims of `plan.md` (the map's claims files, word for word), and each old line at `832988d7c`, was read against the new line (a word diff per entry). With the holds: 110 kept, 8 moved, 5 sent to a row, 4 kept for a receiver's chunk, 9 removed, 3 gone at the base, 86 held (G1's 58, F-305's 8, F-403's 12, among them its 3 bound for chunk overloading, and F-411's 8).

- **Kept in their entry**, some reworded, a line number replaced by its section, class, method or table, a closed row's number cut with its property kept: F-313 1 to 4, 6 to 8 (claim 2's `NN32` `CHOOSE` binding stands in F-305's old line, held); F-126 1 to 5; F-128 1 to 5, 7 to 10 (6's verdict with R-1083); F-130 1 to 4, 7, 8; F-131 1 to 8, 11, 12 (3 and 4 now one sentence of pointers to F-342 and F-341, which hold walk's default and the checker's rule; 7 given its row, R-575); F-138 1 to 7; F-139 1 to 3, 5 to 7 (1 corrected: no other number type converts into `RR32`, a numeral does, as F-79 says); F-280 1 to 6, with the giver F-366's claim 7 as its own sentence; F-316 1, 2, 4 to 8; F-324 1, 2, 4 to 9 (4 corrected, gate 5; 4 and 5 kept here against the map, with the opening naming the `=` pairs so that a reader finds them); F-326 1 to 9 (4 and 7 reworded, gate 5); F-388 1 to 11; F-379 1 to 6, 9 to 12; F-168 1 to 9.
- **Moved**, each found at its destination: F-359 1, 2, 3, 6, 7, 8 into F-388, as one sentence of evidence ("first wrote these types as objects and made them traits later, to nest them and to hold the literal objects; both reasons are gone, and P-178 decides the object form (read in the history and the team's texts)") and the review's section as F-388's detail; F-361 6 and 8 into F-379 (the five value objects and F-382's refusal are F-379's own; the probe's report is now its pointer).
- **Sent to a row**, the bare verdict staying: F-313 5 (a program's own `UnsignedLong`, in R-886's notes; the entry keeps the transfer's match by simple name); F-128 6's message (R-1083); F-130 5 and 6 (R-700's claim and notes: the formula, the condition with 2^64, which corrects the entry's "2^width of its type", and the modulus 2^48); F-139 4 (R-528's stack overflow and `c = 0`).
- **Kept for a receiver's chunk**, in the words that `judgement.md`, "For the chunks that follow", gives for the cut: F-131 9 and 10 (chunk inference); F-379 7 and 8 (chunk overloading, "(R-550, fixed)" dropped as a closed row). F-403's 7, 8 and 9 (chunk overloading) stay in its old line, held, word for word as the judge gives them.
- **Removed**, each with the decision looked for: F-316 9 (a worker who changes `ZZ`'s `CHOOSE` at a negative `n`: the entry keeps "at a natural `n`" as the limit, and item 333 has left the queue, in "Moved to the learning file at the cleanup of 2026-11-05"); F-359 4 and 5 (the paper's `TypeMapping.tex` and `Unbox.java`, evidence of the team's intent for a form that P-178 decided and both libraries build; F-18 names `Unbox.java`'s plan and F-44 cites `TypeMapping.tex`, for claims of their own; the review in F-388's detail keeps the reading); F-361 1 to 5 and 7 (the probe's measures on a scratch tree that landed nothing, with rows all fixed: no decision on the landed number objects turns on them).
- **Gone at the base**: F-316 3 (R-887 fixed), F-324 3 (each type declares `asRR64`), F-403 11 (R-1121 fixed; F-411 holds the four).
- **Coming in**: F-90's claim 8 (chunk arrays) is not taken into F-131; its removal passes: a worker who changes or tests `QQ`'s `ceiling` and `truncate` at the infinities and 0/0 decides by P-54, which states the rule as built ("The library raises `DivisionByZero`"), and R-795, which holds the test and the later change; no live file cites F-90 for it. F-90 keeps it until arrays and integers have both landed. F-366's claim 7 (chunk numerals) is already F-280's sentence; F-366 keeps its copy until both have landed.
- **Live citations**: `PLAN.md:12` (F-359, F-361) and `review-queue.md:1373`, item 515 (F-361), are repointed by `final-repoint.md`; every other file that cites F-359 or F-361 is a finished batch record, review, manifest or evidence file. No ledger row and no other entry cites them. The holds keep every pointer of the applied lines true: F-316's "(F-132)" and F-168's "F-172" point to old lines that hold what they cite, and old F-132's "(F-305)" and "(F-130)" to lines that still hold it.

## Gate 3, one subject per entry: PASS

Each applied entry answers one question. F-131 and F-379 hold a claim of another subject only until its receiver lands (gate 2). F-324 keeps the mixed-number `=` pairs (claims 4 and 5) against the map, as the members that each number type declares in place of `Number`'s struck ones, which is the entry's question; its opening names them. F-326's sentence on the library's `=` at a tuple of four or more is a limit of where `SEQV` answers, with R-923.

## Gate 4, pointers, not restatements: PASS

The five rewritten rows (R-1083, R-501, R-700, R-1115, R-908) name no FACTS or POSITIONS entry, nor does the held new row (a grep for `F-N` and `P-N` over `final.rewrite` and `final.add` finds none); each word diff against the row at `main` is the entry number cut, a line number given its commit, and R-908's string half added by reading (`Library/CompilerLibrary.fss`, `opr ===(a:String, b:String):Boolean = a=b`). `ledger.py check` on the scratch copy: 0 rows fail the template. The entries name open rows by number with a few words; no row's message, cause or workaround stays. For the second reader:

- F-130 keeps R-348's claim in a few more words than the old line ("inverts the spellings: its ∔ and ∸ saturate, its box operators such as `BOXMINUS` wrap, and it declares no ⨰"): the row's claim, not its message, cause or workaround, and the condition of the entry's own claim.
- F-126 keeps "The `fortress-repo` skill gives the general rule ... (`references/library.md`)", a FACTS entry pointing to a skill, against the curator's "Facts can never cite skill" (2026-11-24), which R03-upkeep's form repeats. GOAL's gate 4 names POSITIONS only; the old line has the same sentence, so a hold does not repair it. The cut belongs to the next pass on F-126.
- F-379 keeps the messages of correct refusals ('Int is undefined.', 'Attempt to extend object type ZZ32') as the evidence of its own claims; no row holds them.

## Gate 5, true: PASS, with the hold of F-305

Each flagged claim of the chunk is settled in the new text or held:

- F-138 (stale-claims; MAP section 8): R-442's claim lists the missing conversion of `NN32` into `ZZ64`, its reproducer is `XXXInferPromoteNN32`, and the rung's report (section 9) calls the `ZZ` answer R-442's face; the entry now says "since the prelude lacks the conversion of `NN32` into `ZZ64` (R-442)".
- F-131 claim 7 (MAP section 8): R-575, `CONTESTED`, holds the coercion that P-75 decides and its conflict with P-74.
- F-316 claim 9 (MAP section 8): removed (gate 2).
- F-324 claim 3 (MAP section 8): gone at the base.
- F-359 claims 1 and 2 (MAP section 8): the dates and commits went to the history; the sentence that moved into F-388 states no date.
- F-388, R-1081 contested (MAP section 8): kept as a limit with its row, now with the words of its subject, "a static error that the specification's `typecase` section does not name", as `resort.md` asks for a `CONTESTED` row.
- F-411 claim 5 (MAP section 8): held with F-411, so its old words stand; the judge's new row is right (`Specification/basic-lib/booleans.tex:293-294` describes `OR`, against the property at `:76` and `:138`), but the grader found the slip already on the curator's list as E.skeptic.3 (`PLAN.md:796`).
- F-361 (stale-claims): merged; the test's old name goes to the history.

Changed claims checked at their source: F-313's helper bindings (`Library/FortressLibrary.fss`, `NN64`'s `asString`, `asExprString`, `asRR64` and `DOTMINUS`; `CompilerBuiltin.fss`, `asString` and `BOXMINUS`) and the transfer's `declared.equals("NN64")` in `BuiltinPrimitiveRewriter.transfer`; F-126's R-383; F-128's `Coercions.coerceTuple` (no conversion at an `FTypeRest` element, no keyword case) and R-652; F-131's numeral conversions against F-79; F-139's numeral into `RR32` (F-79); F-280's fallback `opr =(a:Any, b:Any) = a SEQV b` (`FortressLibrary.fss`), R-807, and `trait List` with its conditional `LexicographicOrder` (`List.fsi`) and `ListEqualityElementwise.fss`; F-324's 28 mixed `=` declarations, which I counted in `FortressLibrary.fss` and `FortressBuiltin.fss` as 14 pairs (7 between integer types, 5 into `QQ`, `RR64` from `ZZ32` and from `RR32`), `trait Number` with no member, and `genType`'s five choices (`ReflectiveQuickCheck.fss`); F-326's prelude `===` family (`CompilerLibrary.fss`) and R-923; F-388's P-178 (both paths take the object form); F-379's `NATIVE_NUMBER_OBJECTS` and `NN32`, `RR32` as `value object`s; F-168's sections ("Rational Numbers", the `\revision` callout under `\chapter{Numbers}`); F-138's "narrowest type both coerce into" (`rung-integer-minmax/REPORT.md` section 1).

**F-305 fails this gate, and is held.** Its new sentence "Every coefficient whose `k` lies past the end of a helper's safe-bound table overflows, the smallest being `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`" says more than its source. The report (`rung-natives-choose/REPORT.md`, section 1) bounds the region by the folded `k`: "Each helper first folds `k` to `min(k, n-k)`", and "a folded `k` from 17 to 33 on `ZZ32` ... Every coefficient in that region overflows"; `simpleIntArith.intOverflowingChoose` folds before it reads `maxIntChooseSafeN`. Read with the written `k`, the sentence is false: `40 CHOOSE 30` has `k` past the `ZZ32` table but folds to 10 and answers 847,660,528, which fits. The checker, who proposed the words, read them so ("`k` above 16 on `ZZ32`"), and the judge accepted them as true "for the k that the helper reads". The repair is the fold in the sentence: "whose `k`, or `n − k` where that is smaller, lies past the end of ...".

## Gate 6, the opening: PASS

Judged by the form that the pilot's two Fable judgements settle and agree on (`judge/R03-reader.md` and `R03-upkeep.md`, section 2, "The opening"; the reader's is the later file): one sentence, the entry's main claim in the subject's own words, naming the thing by the names a search uses, with no example, pointer, row or decision number, limit or mark. Each applied opening meets it: none holds a number, an example or a defect; F-126, F-130, F-138, F-139, F-168, F-280 and F-326 moved their second claim, limit or example into the body. Doubtful, each carried from the old opening: F-313 ("prints ... unsigned and negates ... by wrapping"), F-316 ("nonnegative and `CHOOSE` answers 0 outside its range") and F-379 ("... and a program's object below one is refused at load") join two claims of one subject; F-324's names the getter and the `=` pairs as what each type declares in place of `Number`'s members, the condition of keeping its claims 4 and 5. F-128's opening lists the three places of its one claim.

## Gate 7, the checks: PASS

On a scratch worktree of `main`, `/home/user/fortress-k-integers` (removed after), `tests/integers/apply.sh /home/user/fortress-k-integers`, run three times from a clean tree: at `835caab15` with no hold of this check and with F-305 held, then at `58a8739b9` in its final form, with F-305, F-403 and F-411 held. The final run:

- The guard: 16 entries and 5 rows as at `832988d7c`, the two repointed lines once each; no row to add, F-411's being held with it.
- `ledger-clarity/apply.py`: rows 1083, 501, 700, 1115, 908 rewritten, "apply.py: 5 changes".
- `record.py apply` of `final.apply` without the blocks of F-305, F-403 and F-411, `--by 'the re-sort, chunk integers'`: 14 lines rewritten, "F-359: merged into F-388", "F-361: merged into F-379"; the three held entries and G1 unchanged, and no other entry of FACTS changed.
- The two repoints of `final-repoint.md`, by their words: `PLAN.md`'s "F-352, F-353, F-355, F-356, F-358, F-388, F-379)" and item 515's "R-1003; F-379;".
- `ledger.py check`: 1,235 rows, 0 fail the template.
- `record.py check --base HEAD`: "FACTS.md 346 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same reports as `main`'s check (348 entries).
- `ledger.py landing-check HEAD`: "58a8739b9..HEAD: no finding".
- `check-index.sh` before and after: the same lists (it exits 1 before and after, on the notes without a line).
- Run again on the applied tree, the guard stops before writing and names every entry, row and repoint that the first run changed.

The earlier runs, with F-411 applied, also tried `final.add`: `ledger.py add` gave "row 1237, in "4. Operators and overloading under walk"", the label `R-?1` became `R-1237` in F-411's line, and every check above passed (1,236 rows). `apply.sh` adds the row again if a Fable ruling lifts F-411's hold. It also reports, last, each line of `judgement.md`'s "For the chunks that follow" whose other chunk has landed when it runs (step 7 of the README), read in the record: a receiver that holds the SUM, `AplCore` or load-check claim, or a change to F-90 or F-366 since `832988d7c`. On the scratch copy: "nothing owed yet". Paths to commit: FACTS.md and FACTS-history.md, the ledger and its history, `PLAN.md`, `review-queue.md`, the chunk folder without logs, and this folder.

## The holds

- **F-403 and F-411** (gate 1): their old lines stay, and F-411's new row (`final.add`, `R-?1`) stays out with it. What stays duplicated: F-403's old line keeps "An equivalence operator that nothing declares, as `APPROX`, is refused at load under walk (F-416)", which F-416 states too, as today; F-411's old line keeps the `NOR` sentence's slip without a row, as today, beside `PLAN.md`'s E.skeptic.3. F-403's old line holds the three `AplCore` sentences bound for chunk overloading in the words that `judgement.md` gives for the cut. Nothing else in the chunk takes from them or points to their new text. The next run of the two needs "which the curator has not decided" beside "a worker's choice" (or in its place), and its row for `NOR` needs E.skeptic.3 in its words.
- **F-305** (gate 5): its old line stays. Nothing stands twice: F-313's new line drops "`NN32`'s `CHOOSE`" from the helpers that it names, and F-305's old line states that binding ("`NN32`'s binding in the one library names `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` transfer (F-313)"), so the claim stands once, in F-305, as the judge's group G4 meant. The hold changes G4's move: F-305 keeps its pointer to F-313 (whose old line did not describe the `NN32` transfer either), its line numbers, its three-claim opening and its loose "Past their safe-bound tables every coefficient overflows", which the checker found misread; the next run of F-305 needs the fold.
- **G1** (the judge's: F-124, F-125, F-132, F-261, F-263, F-331, F-172), checked and kept: F-263's final text says the prelude's "`ZZ32`, `NN32` and `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525)", where R-524's `NN32` power saturates at 2147483647 for results in [2^31, 2^32), which fit, and R-525's `NN64` power adds (`3^2` is 5). F-132's new text sends those rows to F-263 ("Its powers break the rule (F-263)"), and F-263's old line names R-441 and R-523 only, so F-263 cannot be held alone; the rest of the group moves claims among its own entries. Held whole, it keeps today's duplication: F-124 and F-125 stay two entries on one shift rule, one per path, and F-261 stays apart from F-263.

## For the applier and the coordinator

- A Fable ruling on this chunk (`judge/FJ-integers.md`) overrides these holds: to apply an entry after all, take it out of `HOLD` in `apply.sh`; lifting F-411 adds its row too.
- For the re-sort's form: `resort.md` and both R03 judgements mark a worker's choice by "a few words and its pointer". Here that marking, "a worker's choice", lost the fact that the curator has not decided the form, and the test's two points with it: where the choice is an open default on his list, the entry keeps that he has not decided it.
- The judge's notes stand: F-126's skill pointer; F-326's missing limit for a compiled value object with a `var` field (R-112); `tools/orientation/regression/key.md:661` is stale against F-403's new gate, held now; `concepts.md`'s lines for the skill writer; `queue.md`, ten items.
- `.claude/skills/fortress-repo/references/sources.md:1009` cites F-313 for "the `NN64` transfer for a parameter or `self` of `UnsignedLong`", which `compiler.md` no longer says; F-313's new line keeps the `NN64` transfer, and R-886's notes the `UnsignedLong` case. A line for the skill writer.

## The measures

From the scratch copy, against `main` at `58a8739b9` (FACTS as at `832988d7c`), with F-305, F-403, F-411 and G1 held:

- FACTS: 440,961 bytes to 438,998 (−1,963); 440,812 characters to 438,849; 348 entries to 346.
- Openings, `facts-extract.sh 'titles:'`: 64,021 bytes to 62,977 (−1,044); bold titles 61,649 characters to 60,619. The chunk's openings: 4,237 characters in 26 entries to 3,207 in 24; the 16 applied entries' (14 lines, and F-359 and F-361 merged): 2,454 to 1,424.
- The chunk's lines: 29,369 characters in 26 entries to 27,408 in 24; the same 16: 17,429 to 15,468.
- Claims: 225; 110 kept, 8 moved, 5 sent to a row, 4 kept for a receiver's chunk, 9 removed, 3 gone at the base, 86 held. Rows rewritten: 5; rows added: 0 (one held with F-411).
- Entries over 600 characters: 311 to 310 in FACTS; in the chunk, 22 of 26 to 21 of 24.
