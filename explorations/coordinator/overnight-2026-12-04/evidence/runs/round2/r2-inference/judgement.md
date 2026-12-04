<!-- Round 2 of the FACTS re-sort, chunk "r2-inference", 2026-12-04: the judge's verdict on each of the 11 entries after the second cold read, with the source checked; the groups G1 and G4 ruled as one each by the gates; 11 apply and 0 hold, the three row rewrites applied; the dry run on a scratch copy, the measures, and the lines for the chunks that follow. -->

# Chunk "r2-inference": judgement

**Verdicts: 11 apply, 0 hold.** Applied: F-51, F-55 (merged into F-73), F-73, F-78 and F-137 (the group G1, with R-510 and `sources.md:795`); F-85 and F-285 (the group G4, with F-250's pointer for the applier); F-60; F-141; F-271; F-228, whose line stays as `main` holds it, with its rows R-717 and R-1008. Rows: R-510, R-717 and R-1008 rewritten, all three applied; none added. No split.

Each fault that held these entries in the pilot's second run is fixed at its source (`findings.md`), and each failure that `check.md` named is fixed in the final text. I read every sentence that changed since round 1 (a word diff of each line against `runs/pilot-2/inference/proposals.apply`) at its source, and the rows whole. What the second cold reader still raises is a term of the worker skill, now all in `concepts.md` (I added one), or a point that changes no action, as each line below says.

## The groups

- **G1, F-73's group: applied.** F-55 merges into F-73. F-51 gives claim 1's checker half to F-73 (the `Box[\T\]` sentence) and its walk half to F-137, and keeps claim 2 as its whole line for a pass on F-119 and F-151 (chunk arrays, landed without it). F-55's claim 5 goes to F-78, its claim 4 to F-137's verdict with R-510. R-510 loses `(F-55)`, `(F-228)` and `(P-12)`. `sources.md:795` is repointed to "F-73, F-137, F-366, F-128, ...". The release is F-137's opening, now the claim alone: "Under walk, a generic call's static arguments are inferred with coercion, also for the declaration that an overloaded call chooses." P-74 and P-46 are in the body, each with its subject, read at POSITIONS: P-74's sentence "A call of a generic function with arguments of mixed widths infers, on both paths, the narrowest type into which its arguments coerce", with "integer" from its title; P-46's title "except a numeral's own conversion" and its body "Only then is the chosen declaration instantiated". Every part lands together: F-73 takes F-51's and F-55's claims, F-137 takes F-51's walk half, F-78 takes F-55's claim 5.
- **G4, F-85's group: applied.** F-285 gives its claims 2 and 6 (the fused branch's cast and its precedent in `__builtinFactory1`) to F-85, and F-85's claim 5 is removed. The release is whose each part is, now three sentences, each read at its source: the repairs the generator-slips rung's (`rung-generator-slips/REPORT.md` section 5, "The repairs, each with its precedent and the way not taken"); the cast the coordinator's call at a default (`rung-body-arguments/REPORT.md` section 3, "`cast[\O0\]` (taken, the coordinator's call on item 46)"; `review-queue-learning-2026-11-05.md` item 40, "Default: as built", under "One word of his still changes any of them"); the widened pattern the curator's (section 5, "a choice for Pavol"). R-632, fixed, is cut against `findings.md`'s "(R-632)", by `resort.md`'s rule on a closed row whose report section is the evidence. F-250's "F-85's (`embiggen` ...)" is for the applier (`final-repoint.md`).
- **F-60, F-141, F-271: each alone, applied.** **F-228: its line stays; R-717 and R-1008 apply with it.**

## Each entry

- **F-51: apply, G1.** Round 1's line, with the detail's few words fixed: "the probe in which both paths refused this conversion before its repair", read in `row388-container-probe.md`, "Results", row 3 (`acceptBox(b, n)` refused on walk and by the checker) and "R-388: an extension" ("Both paths refuse it"). The second reader's doubts (the sides of `MIN`, `MAX`, `DOT`; whether the compiled path converts now) change no action: the opening is walk's, F-73 holds the checker's half with its gate, and `tests/InferCoercionRungK.fss` asserts each spelling (read). Checked: the probe, the test.
- **F-55 (merge into F-73): apply, G1.** Each claim is placed as `proposals.md` says: claims 1 and 2 in F-73, claim 5 in F-78 with F-296, claim 4 in F-137's verdict and R-510's notes ("the binding converts a result that is the type parameter itself"). Claim 3's removal holds: each opening leads to its path's rule. The only live citer is `sources.md:795`. Checked: old F-55, R-510, `git grep -w F-55` of the skills, PLAN, the review queue, the tests and the tools.
- **F-73: apply, G1.** The check's fidelity failure is fixed: "The coercion attempt refuses ... (R-507), and a call beyond 64 combinations ... (R-506)" scopes both, as R-506's claim ("the compiled checker's coercion attempt tries at most 64 combinations") has it. "A function argument whose parameter type is not written, as `fn x => x`" is R-507's example and workaround ("type the function's parameter"); the reader read it rightly. Claims 3 and 5 stay in F-408 and F-366, where step 7 put them. Checked: R-506, R-507, P-49, P-74, the three gates in `compiler_tests/`.
- **F-78: apply, G1.** "A worker's choice that the curator has not decided (D4)" holds: review-queue item 2 (`review-queue.md:130-134`) is open, its other way "The two attempts exactly as decided". The R-559 sentence names its routes 1 and 2 as the row gives them. The order is the list `attempts` in `Functionals.scala` (read). There every attempt is kept only when its result converts to the expected type (`kept`), where the entry ties the condition to the first; the old line does the same, and no action turns on it. Checked: R-559, P-48, P-49, `Functionals.scala` (`attempts`, `kept`), `CoverageReturnInferred` and the other gates.
- **F-137: apply, G1.** The opening holds no number and no pointer-only term. The two pointer glosses are no broader than P-74 and P-46 (above). "Walk chooses the type from the run-time types" for "promotes"; R-1249 for the tuple parameter (`tupS[\T\](p: (T, T))`, read). "Walk's deliberate departure under P-59 (R-509)": R-509's class is `deliberate (walk)`. Claim 7 is kept as it stood, with its question (`queue.md`). The second reader's "lone type parameter" is in `concepts.md`. Checked: P-46, P-74, P-59, R-509, R-1249, `rung-inference-walk/REPORT.md` section 2.
- **F-60: apply.** The example `s: ZZ64 = SUM[j <- 0#0] j` is gone, as `findings.md` asks. "A reduction makes its identity at its own type (P-78), so the coercions need no rule about identities" is the judgement's second reason, the one that covers the maximum ("answer 7 never carries an identity across types anyway, since it makes the identity at the fold's own type", "The decision in three sentences"). It changes a decision: a worker who adds a coercion between number types adds no rule that keeps an identity. `tests/simpleSum` catches `EmptyReduction` from an empty `BIG MIN` (read). The reader's doubt on "keeps the arithmetic" is `concepts.md`'s "a coercion is exact" (P-74). Its two glosses of P-78, here and in F-285, are both P-78's own sentences. Checked: `max-min-identities-judgement.md` "The decision in three sentences" and section 1, P-78, `simpleSum.fss`.
- **F-85: apply, G4.** See G4. "The distance stage counts no error at these declarations" for "no site ... is on the distance". "Which call `__bigOperator2` directly, since no desugaring does" is `library.md`'s "no desugaring calls the library's `__bigOperator2`", and both tests call it (read). Checked: the two reports' sections, the learning file's item 40, `library.md`, the two tests.
- **F-285: apply, G4.** Round 1's text, with P-78's subject in P-78's own words ("A reduction written with generators writes its static argument where nothing at the call fixes the element type") and "the checker refuses" for "is refused". R-1159 says that the checker types the subscript at `ZeroIndexed`'s and refuses its binding to a `PureList.List`; the old line's "is refused" had the same reach, and no action changes. The reader's "typecheck kind 0" is now in `concepts.md` (`rung-body-arguments/REPORT.md` section 9, "kind typecheck 4 -> 0"). Checked: P-78, R-1159, `tools/distance/run.sh` and `errors.py`.
- **F-141: apply.** R-589's pointer keeps "whose repair changes which declaration runs and is the curator's to decide", the old line's words and R-589's notes ("The repair is the curator's"); the second reader then wrote "do not repair R-589 without the curator". P-48 now carries its subject. Claims 6 and 7 stand in F-228 with their mark, the coordinator's choice, and F-141 keeps the condition "(F-228)", as `findings.md` says. Checked: old F-141, R-589, R-592, P-48, F-228, review-queue item 80 (`:834`).
- **F-228: apply, its line unchanged.** Every check passes on it (`assessment.md`); `record.py apply` would skip an equal line. Its rows land rewritten (below). Its "It builds P-48" has no subject, which the rule now asks for: for the next pass on F-228 (section "For the coordinator").
- **F-271: apply.** The opening holds no number; "That is the rule of P-48, the decision on the instance of such a type parameter" names it in the body. "It leaves out top-level functions, functional methods, closed types (`comprises`), nominal exclusion (`excludes`) and modularity" is the extract's section 6, "Left open or left out", as it lists them; it changes a decision (a worker who would cite the proof for a `comprises` or `excludes` case). Checked: `research/extracts/ParkPOPL2019-extract.md` section 6, P-48.

## Rows

Applied, as `final.rewrite`, each read whole:

- **R-510**, with G1: `(F-55)`, `(F-228)`, `(P-12)` cut; "whether before the switch-over, after which walk takes the checker's static types, is the curator's" holds at P-12 ("After the switch-over, walk runs the compiled type checker on its programs") and review-queue item 80 ("at Q-walk"). "A field" for "a field declaration" keeps the meaning.
- **R-717**: "(F-228)" cut; "The integer case holds because a `ZZ32` value's run-time type is the object `ZZ32`, so the inner join is the outer's declared element type itself" holds at `BuildEnvironments.java`'s `NATIVE_NUMBER_OBJECTS` (`"ZZ32", "ZZ64", "ZZ", "NN64", "RR64"`, read) and the test's `zs: List[\ZZ32\] = BIG CONCAT[...]` (read). The false `LanguageTypes.java` clause is gone.
- **R-1008**: "(F-228)" cut; "and overflows; a method's return converts nothing (R-387)" holds at R-387 ("a return converts nothing"), and "compiled only where the enclosing call is accepted as written" at F-364 ("A call's argument has no expected type where the call is accepted without one") with F-221's retry. `Functionals.scala` is the tree's one file of that name.

Lengths (`wc -c` of each line with its newline): 1,199, 1,161 and 1,193; notes cells 634, 650 and 661. None names an `F-N` or a `P-N`; none holds two defects. No row is added, so there is no `final.add`.

## The mechanical checks

Both commands of `resort.md`, "The mechanical checks", run on `final.apply` (no `final-splits/`) and on `final.rewrite` (no `final.add`), print nothing.

## The dry run

On copies of FACTS, POSITIONS, the ledger and their histories under `/home/user/fortress/tmp/judge-r2-inference/`, at their paths from the repository's root, the rest of the tree linked in, which the checks only read, so that they resolve the report paths. `main` was not touched (`git status` clean for the record files).

- `python3 -I explorations/coordinator/tools/ledger-clarity/apply.py <chunk> --ledger <copy> --history <copy>`: rows 510, 717 and 1008 rewritten (1,198, 1,160, 1,192 characters), "apply.py: 3 changes". With `--root` on the copy alone it refused R-510's spec and test paths, which the copy lacked; without `--root` they resolve in the tree.
- `record.py apply final.apply --by 'the re-sort, round 2, chunk r2-inference' --root <copy>`: every block applied: F-55 merged into F-73, nine entries rewritten.
- `record.py check --root <copy>`, and the same with `--base c8f927bd1`: 0 failures, FACTS 330 entries (331 at the base). Reported, not failing: the same "from 34, section 1" as `main` (F-262's section, POSITIONS' held headings), none of this chunk's.
- `ledger.py check` on the copies: 1,251 rows, 0 fail the template. `ledger.py landing-check c8f927bd1` with the copies: no finding.

## Measures

- Entries: 11, 14,606 characters, openings 2,168 (Python `len` of each line, old at `main`, `c8f927bd1`). As proposed and as judged (the same, no hold): 10 lines, 14,946 characters, openings 1,383. F-51, kept only for a receiver's chunk, retires when its claim lands in F-119 or F-151.
- Claims, 90 in `plan.md`. As proposed and as judged: kept 73; moved 9 (F-51's 1 and 4, F-55's 1, 2 and 5, F-285's 2 and 6, F-141's 6 and 7, which F-228 already holds); sent to a row 1 (F-55's 4, to R-510 with F-137's verdict); kept for a receiver's chunk 1 (F-51's 2, for chunk arrays); removed 4 (F-51's 3, F-55's 3, F-85's 5, F-285's 4); gone at the base 2 (F-73's 3 and 5, in F-408 and F-366 by step 7). F-141's claim 14 is kept this time, as the few words beside R-589.
- Rows: rewritten 3 proposed, 3 applied; added 0.
- Entries over 600 characters: 11 of 11 old; 9 of 10 as judged (F-51, 588, is under).
- Tokens that the writer stream wrote: 177,225 (`writer-1.log`, a new session) and 38,787 (`writer-2.log`, resumed, context 293,837), 216,012 in all.
- Each entry's length and its opening's: old; `check.md`'s table of the first text; the final text; the verdict. The final text grows by 340 characters in all: the fix round's subjects beside "It builds P-N" (F-73, F-78, F-137, F-141, F-285), which the rule asks for, and F-85's three marks of whose a part is.

| Entry | Old | Opening old | Checked, first text | Final | Opening final | Verdict |
|---|---|---|---|---|---|---|
| F-51 | 621 | 128 | 556 | 588 | 109 | apply |
| F-55 | 954 | 167 | merged | merged | | apply |
| F-73 | 970 | 272 | 1,301 | 1,563 | 76 | apply |
| F-78 | 1,256 | 203 | 1,421 | 1,741 | 120 | apply |
| F-137 | 1,451 | 161 | 1,578 | 1,755 | 131 | apply |
| F-60 | 697 | 140 | 873 | 927 | 112 | apply |
| F-85 | 1,347 | 271 | 1,718 | 1,726 | 199 | apply |
| F-285 | 1,918 | 296 | 1,171 | 1,301 | 207 | apply |
| F-141 | 2,270 | 178 | 2,008 | 2,086 | 83 | apply |
| F-228 | 2,388 | 189 | unchanged | 2,388 | 189 | apply |
| F-271 | 734 | 163 | 819 | 871 | 157 | apply |

## For the coordinator

- `queue.md` holds one item: F-137's numeral case, which the writer puts to the curator. One run of one program settles it, so a worker's probe can answer it before he does.
- The writer's decisions not taken, ruled: F-60's "so the coercions need no rule about identities" stays (it changes a decision, above); F-271's sentence on the paper's date stays, a pointer to F-166, whose duplicate of it is F-166's to drop in a later pass; R-592's notes ("Open for the curator: whether walk moves once it has one") against review-queue item 80 ("Settled or stale. P-12 settles it") are for the ledger pass, since R-592 names no entry of this chunk.
- F-228's "It builds P-48" carries no subject, as F-73's, F-78's and F-141's did before this round: for the next pass on F-228.
- `concepts.md` gains "the distance stage's kinds" for F-285's "typecheck kind 0". Its section "For the skill writer" lists nothing.

## For the chunks that follow

- **Kept in a giver for a receiver's chunk, F-51 to F-119 or F-151 (chunk arrays, landed at `63c3f1451`).** F-51's whole line is the claim: "Under walk, the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements. This holds for `+` and `-` with the scalar on either side, for `MIN` and `MAX`, and for a matrix's juxtaposition with the scalar on either side and its `DOT` with it. Walk converts the scalar, since the container fixes the type variable of the scalar's parameter (F-137). Gated by `tests/InferCoercionRungK.fss`. Detail: `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`, the probe in which both paths refused this conversion before its repair." Arrays' plan does not name it, so a later pass on F-119 and F-151 takes it; then the applier retires F-51 as merged into the entry that holds the claim. No live file cites F-51.
- **A claim of a giver outside the chunk that now stands in this chunk too:** none (`plan.md`, "Givers").
- **Homes that depart from the map, applied:** F-51's claim 2 stays in F-51 for F-119 and F-151, not F-73; F-55's claim 4 is F-137's verdict with R-510, not F-73; F-55's claim 5 goes to F-78, not F-73; F-285's claims 2 and 6 go to F-85.
- **Claims that stand outside the chunk already:** F-73's claims 3 and 5 in F-408 (chunk export) and F-366 (chunk numerals); F-141's claims 6 and 7 in F-228, and claim 14 also in R-589's notes.
- **Lines to change when this chunk lands** (`final-repoint.md`): `.claude/skills/fortress-repo/references/sources.md:795`, "F-55, F-73, F-366, F-128, ..." becomes "F-73, F-137, F-366, F-128, ...".
- **FACTS and POSITIONS, for the applier** (`final-repoint.md`): F-250 (chunk comprises, landed): "and F-85's (`embiggen` typed `BigReduction[\T,T\]`)": cut "F-85's" and keep "`embiggen` typed `BigReduction[\T,T\]`" as F-250's own words; F-85 no longer states `embiggen`, and R-631, its fix, is closed. `record.py merge` repoints the pointers to F-55: none today.
