<!-- The findings that round 2 of the re-sort corrects in the chunk "r2-inference": for each entry, the sentence that held it in the pilot's second run, the right reading and its ground, from the pilot's gate check, its judge and the Fable judgement R07; and for the three held rows that name F-228, the sentence at issue in each. -->

# Findings: chunk "r2-inference"

Paths are under `explorations/coordinator/overnight-2026-12-04/` unless they start at the repository's root. "Round 1's text" is the entry's line in `runs/pilot-2/inference/proposals.apply`; "the old line" is the entry as `main` holds it.

## F-141

- **The sentence at issue** (round 1's text): "Open defects, each with an expected failure: two bounds that walk cannot meet (R-591); ...; a generic passed over at dispatch when its arguments have several minimal common supertypes (R-589)."
- **The right reading:** R-589's pointer keeps the few words that say whose its repair is, as the old line has them: "(R-589), whose repair changes which declaration runs, the curator's to decide", or "its repair the curator's to decide (R-589)". With them a reader tells the four defects that the rung repairs (R-591, R-612, R-616, R-587) from the one that is the curator's.
- **Its ground:** the old line's end; R-589's notes; `judge/R07-pilot-2.md`, section 1, gate 1 (over both pilot runs, 0 of 4 new whole-entry readers and 3 of 4 old readers named the rung's work), section 3, item 1, and section 6, rule 5.
- **What it does not take back:** its claims 6 and 7 stand in F-228, its claim 14 in R-589's notes (plan head).

## F-60

- **The sentence at issue** (round 1's text): "So the coercions need no rule about identities: where a sum's zero is converted, as at `s: ZZ64 = SUM[j <- 0#0] j`, it is the wider type's zero, and a converted one is the wider type's one."
- **The right reading:** the example converts only on the compiled path with the compiler's library, whose `opr BIG +(): ReductionZZ32` has no static parameter; under walk the local variable's type directs the sum (F-228), and with the one library the checker writes `ZZ64` from the expected type (F-364), so nothing is converted there. Drop the example, or bound it: "as on the compiled path with the compiler's library at `s: ZZ64 = SUM[j <- 0#0] j`". A sentence that changes no decision goes.
- **Its ground:** `reviews/max-min-identities-judgement.md`, section 1 ("On the compiled path, where the coercion is real (`MaxComp.comp.txt`): `s: ZZ64 = SUM[j <- 0#0] j` converts `ZZ32`'s zero into `ZZ64` at the typed binding"); `Library/CompilerLibrary.fsi`, `opr BIG +(): ReductionZZ32`; `tests/pilot-2/gate.md`, gate 5; `runs/pilot-2/inference/cold-read-2.md`, F-60; `judge/R07-pilot-2.md`, section 2, item 3.

## F-51, F-55, F-73, F-78 and F-137 (the group G1, which lands as one, with R-510)

- **The sentence at issue** (round 1's F-137, its opening): "Under walk, a generic call's static arguments are inferred with coercion, by P-74's promotion, also for the declaration that an overloaded call chooses (P-46)."
- **The right reading:** an opening with no decision number and no term that only a pointer defines ("promotion" is P-74's): the claim in the subject's words, as "Under walk, a generic call's static arguments are inferred with coercion, also for the declaration that an overloaded call chooses"; the body then says that it builds P-74 and P-46, each with its subject. The rest of round 1's text of the group passed the judge's reading and stands.
- **Its ground:** `tools/record-clarity/resort.md`, "The shape of an entry" ("no mark, no number (`R-N`, `P-N`, `F-N`), and no term that only a pointer defines") and "The mechanical checks", which print such an opening; `runs/pilot-2/inference/judgement.md`, G1; `runs/pilot-2/inference/cold-read-2.md`, note 1 (the reader could not read P-46); `judge/R07-pilot-2.md`, gate 6 and section 3, item 2.
- **Since round 1:** F-73's claims 3 and 5 stand in F-408 and F-366 and were cut from its old line by step 7: F-73 does not take them back. F-51's claim 2 stays in F-51 as its own sentence, F-119 and F-151 having landed without it (plan head).
- **R-510**, rewritten with the group: its notes cut "(F-55)", "(F-228)" and "(P-12)", the decision's substance in words ("whether before the switch-over, when walk is to take the checker's step, is the curator's"), as round 1's `proposals.rewrite` line does. Ground: `resort.md`, "Defects and ledger rows" (no row names an entry or a decision).
- **`.claude/skills/fortress-repo/references/sources.md:795`:** cites F-73 once and cuts F-55 (round 1's `repoint.md`), on the line as numerals' step 7 left it ("F-55, F-73, F-366, F-128, ...").

## F-85 and F-285 (the group G4, which lands as one)

- **The sentence at issue** (round 1's F-85): "Each form follows a precedent of the library, the generator-slips rung's choice (`compile-ladder/rung-generator-slips/REPORT.md` section 5)."
- **The right reading:** the fused branch's `cast[\O0\]` is not the generator-slips rung's: climb batch 22's rung R took it, the coordinator's call; the generator-slips rung left the widened pattern of `__bigOperator2` to the curator ("a choice for Pavol", its section 5; R-632 "For Pavol", its section 8). The few words say whose each part is: the cast the coordinator's call, the widened pattern the curator's to decide (R-632), each with its report section. The review-queue item of the coordinator's call (item 46) goes in the apply file's note line.
- **Its ground:** `compile-ladder/rung-body-arguments/REPORT.md`, section 3 ("`cast[\O0\]` (taken, the coordinator's call on item 46)"); `compile-ladder/rung-generator-slips/REPORT.md`, sections 5 and 8; `runs/pilot-2/inference/judgement.md`, G4; `tests/pilot-2/gate.md`, gate 5. The held words came from `check.md`'s proposed wording; any wording proposed again is checked at its source (`fix.md`, step 2).
- **F-285:** round 1's text stands (the fourteen components; its claims 2 and 6 into F-85).

## F-271

- **The sentence at issue** (round 1's opening): "The type group's POPL 2019 paper gives P-48's instance rule: a type parameter that a call's arguments do not fix takes the intersection of its upper bounds."
- **The right reading:** the opening without the decision's number, as "The type group's POPL 2019 paper gives the instance rule that a type parameter that a call's arguments do not fix takes the intersection of its upper bounds"; the body names P-48 with its subject. The rest of round 1's text stands.
- **Its ground:** `resort.md`, "The shape of an entry"; `runs/pilot-2/inference/judgement.md`, F-271; `judge/R07-pilot-2.md`, gate 6.

## F-228 (its line stays; the rows that name it)

F-228's line on `main` stays as round 1 wrote it. The rows that name it, "(F-228)", land rewritten, each without the entry's number (R-510 above, with its group):

- **R-717**, the sentence at issue (its notes): "A value of the five native number objects or the four string objects is read at its trait (`LanguageTypes.java`), so the integer case holds (`tests/NestedComprehensionDeclaredTypeWalk`)." **The right reading:** `LanguageTypes.java`'s table holds the four string objects only (`FlatString`, `CatString`, `EmptyString`, `SubString`); the number types are objects of their own names (F-344, F-379). Why the integer case holds is read again in the test and in walk's code and stated from that read, or the clause is cut. **Ground:** `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java`; `runs/pilot-2/inference/judgement.md`, "Rows"; `reports/R04-tool-writer.md`, item 17; `judge/R07-pilot-2.md`, section 2, item 1.
- **R-1008**, the sentence at issue (its notes): "elsewhere it sums at its elements' join, `ZZ32`, and converts after." **The right reading:** at a method's return, the row's own example, walk converts nothing: the interpreter's return check is switched off (R-387), and a value other than a numeral is not converted at a declared return (F-128, "Not converted, as measured"). The sentence says that the sum is taken at `ZZ32` and not converted at a method's return. **Ground:** R-387; F-128; `runs/pilot-2/inference/judgement.md`, "Rows"; `judge/R07-pilot-2.md`, section 2, item 1 (each sentence of a row that states a behaviour is checked against the owner of that behaviour).
