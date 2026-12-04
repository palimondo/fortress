OPEN, 2-7 PASS WITH HOLDS F-408, F-342, F-65
FABLE yes

<!-- The K check of the night of 2026-12-04 on the re-sort pilot's first run, chunk "inference" (run wf_d0496fe7-a2a from 5efc43139, output resort-pilot-2026-12-03/evidence/inference/): each gate of GOAL.md with its verdict and evidence, the holds, the apply tried on a scratch worktree of main at e4aedbdbd, and the measures. -->

# The pilot's first run, chunk "inference": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`. The old entries are FACTS at `5efc43139`, the run's start; FACTS, POSITIONS and the ledger are the same at the night's base `b12d2112b` and at `main`'s head `e4aedbdbd`. The new texts are the judge's `final.apply`, `final.rewrite` and `final-repoint.md`. Every read below is bounded; nothing was run but the record's tools on the scratch copy.

## Gate 1, decisions: OPEN

Left open, as the launch message says: a Fable judge rules on the decisions (R03). At 01:16 UTC the test was still running: `grade/` held four answer files and no `grades.md`. The test was not unblinded, and `arms.txt` was not copied into this folder, so that nothing here can unblind its grader.

## Gate 2, no claim lost: PASS, with the holds below

Each claim of the 30 old entries, by the numbers of `plan.md` (the map's claims files, word for word), was found in the new texts. 233 claims: 178 kept, 34 moved, 3 sent to a row, 18 removed.

- **Kept in their entry** (some reworded, a line number or a closed row's number cut): F-28 1 to 4 (the count "11 of 18" cut; the verdict now with R-26, which holds that walk cannot evaluate a dimension type); F-59 1 to 7 (2 to 4 now one sentence of pointers to F-364, F-221 and F-228, which hold them); F-60 1 to 5; F-73 1 to 8 (see the holds); F-78 1 to 7; F-85 1 to 4 and 6; F-87 1 to 5 and 7; F-221 1 to 7; F-242 1 to 6 and 8; F-285 1, 3, 5, 7 to 9, 11, 12; F-344 1 to 8; F-364 1 to 12; F-365 1 to 12 (see the holds); F-114 1 to 5 (4 corrected, gate 5); F-137 1 to 9 (4 a pointer to F-141, which states the rule); F-141 1 to 5, 8 to 13, 15, 16; F-144 2, 3, 5 to 9; F-228 1 to 12; F-367 1 to 6, 8 to 12 (7 gone at the base); F-173 1 to 10; F-271 1 to 6; F-273 1 to 9.
- **Moved**, each found at its destination with its conditions, tests and report section: F-51 1 (checker half F-73, walk half F-137), 2 (F-137, a claim on walk's subject, a disclosed departure from the map), 4 (tests split F-73, F-137); F-55 1, 2 (F-73), 5 (F-78); F-56 1 to 3 (F-87); F-220 1, 4 (F-285); F-243 2 (F-242), 3 (its first half F-251's own; its second half a new sentence of F-251 with R-799), 4 (F-59), 5 (F-255 holds it already); F-248 1, 2, 4, 5, 6 (F-242, with F-253 for the inference); F-285 2, 6 (F-85); F-141 6, 7 (F-228, with `rung-walk-elements/REPORT.md` section 1); F-143 1, 4 to 8 (F-141), 2, 3 (F-228; 3's example is R-716's own); F-144 1, 4 (F-59).
- **Sent to a row**, the bare verdict staying: F-55 4 (R-510's example, in R-510); F-285 10 (R-1159's cause, in R-1159); F-141 14 (R-589's notes: the repair is the curator's).
- **Removed**, each with the decision looked for and found not to turn on it: F-51 3 and F-55 3 (pointers to the entries that now hold the claims); F-87 6 (pointers to F-226 and F-70, other subjects that their own openings index; no choice on the expected type turns on them); F-85 5 (which other entries cleared the rung's other sites: history; F-250 and F-93 state their own edits); F-220 2 (a copied gate value, F-53's) and 3 (a pointer that now runs the other way, F-228 to F-285); F-242 7 and F-248 3 (R-433 and R-21 fixed; `NestedReductionFusion` gates the present answer); F-243 1 and 6 (a past count at climb batches 15b and 16, and the probe's counterfactual that library edits would have cleared 12; review-queue item 188, the one open choice on `AnyList`, turns on P-151's reading, not on the count) and 7 (a report pointer of the cut history); F-285 4 (the list of sites, which a grep finds and the distance stage gates); F-300 1 to 6 (where the POPL 2019 paper, its report and sources are, and their licences: the decision looked for is a worker quoting, publishing or reading the paper's sources; `Papers/Variance/README.md`, "Permission and licence", beside the files, holds every claim, and no live file cites F-300: only the finished review `reviews/popl2019-rules-map.md:7` and POSITIONS' history).
- **Claims bound for chunks not yet applied** (the map's section 6): F-73's claims 3 and 5 go to F-408 (chunk export) and F-342 (chunk numerals), F-365's claim 7 to F-65 (export). The run wrote those receivers and cut the claims from the givers, by the README's rule as it stood when the run began. Tonight's rule (PLAN, the planner's decision 2; the plans of export and numerals, which write these receivers themselves and say that the giver keeps the claim until then) and this gate keep them in their old entries. So `apply.sh` applies F-73 and F-365 with those three claims kept in their old words (and `XXXInferAmbiguousCoercion` with claim 3), and holds the three receivers' new lines. The applier cuts the three claims from F-73 and F-365 when export and numerals land.
- **Inbound**: F-131's claims 9 and 10 (chunk integers) are written here, 9 in F-228 and 10 in F-59, not F-228 as the map gives: F-59 owns the identity's fallback, R-436's cause. F-131 keeps both until integers lands; then the applier cuts them from F-131, knowing that claim 10's home is F-59.

## Gate 3, one subject per entry: PASS

Each new entry answers one question. F-59 holds the library's reductions, their identities and static arguments, with F-144's lifted type as the map sends it. F-242 holds the fusion pairs and the generic `distribute` that both paths run, as the map merges F-243 and F-248 into it. F-141 holds walk's instance of a type parameter that nothing fixes, the open F-bound among them (F-143 merged). F-73 holds two claims of other subjects only until their receivers land (gate 2).

## Gate 4, pointers, not restatements: PASS

The nine rewritten rows (R-510, R-589, R-592, R-663, R-716, R-717, R-825, R-1008, R-1175) name no FACTS entry; each differs from its old line only by the entry numbers cut, R-589 by "the repair is the curator's" (word diffs, `wc -c`: each row at most 1,179 bytes, each notes cell at most 677). Open rows are cited by number with a few words. Three things for the second reader:

- Four rewritten rows still name a POSITIONS entry, as they did before: R-510 (P-12), R-589 (P-46), R-592 (P-48), R-1175 (P-48); 108 of the ledger's 1,235 rows do. I read the gate's "entry" as a FACTS entry, as GOAL.md uses the word; `resort.md` says a row points to no FACTS or POSITIONS entry. Holding these rows would bring back their FACTS numbers, two of them merged (F-55, F-143), so no hold repairs it either way.
- F-364 keeps "so a program for both paths writes the argument there (R-1008)", R-1008's workaround in general words, as the entry's meaning for the work; the old entry had it.
- F-141 keeps R-663's example (`pick((1, 2))`) as the contested limit, which `resort.md` allows for a `CONTESTED` row.

## Gate 5, true: PASS

Each flagged claim is settled in the new text:

- F-59, "Table 2" (stale-claims): now "its table "Option A on the checker"", the bold line in section 5 of `reviews/sum-replacement-judgement.md` (:291).
- F-78, `Functionals.scala:962-966` (stale-claims): now the list `attempts`; read at `scala_src/typechecker/impls/Functionals.scala:1027-1031`, which also holds the added "with no expected type, subtyping, then coercion".
- F-87, "The expected type" (stale-claims): now section "The Static Arguments of a Call" (`inference.tex:45`), paragraph `\emph{The expected type.}` (:129).
- F-114 (stale-claims; MAP section 8): "pass only because walk leaves that parameter open" replaced by the join, read in the examples and marked so. The five are `Overview.Expression.big.fss:18`, `Overview.factorial.fss:19`, `Generators.ReductionClass.fss:28`, `OprDecl.Bracketing.fss:21`, `OprDecl.Postfix.fss:19`; none has a declared type that directs it.
- F-144, R-665 (stale-claims; MAP section 8): R-665's check, "does not define an abstract method", is the refusal that `ReductionSimpleJoinAtAnyWalk.test` asserts, and it skips generic objects; the new text says so and marks the stop as read, not run.
- F-285, "twelve components" (stale-claims): now fourteen; `tools/distance/run.sh` lists 14.
- F-173, R-442 (MAP section 8, by F-138): R-442's claim holds `NN32` into `ZZ64`, and its reproducer is `XXXInferPromoteNN32`.
- F-248, claim 3 (MAP section 8): cut as history; R-21 is `FIXED`.
- F-365, `instantiatedReference` (MAP section 8): `Functionals.scala:746`.
- F-28, claim 3 with no row (MAP section 8): `MakeInferenceSpecific.defaultCase` calls `bug(... "Missing visitor for " ...)`, and the visitor runs on the declared return type (`EvaluatorBase.java:697-698`); R-26 holds dimensions as not evaluable under walk.
- F-137, claim 7 (no row, `remains.md`): kept as it stood, marked reasoned and not measured, its question in `queue.md`, as `resort.md` asks where no read settles it.

Changed claims checked at their source: F-59's witness, `__thrower[\T\]` and fallbacks (`Library/FortressLibrary.fss:3660-3690`), R-436, `matOffset` (`MicroGptFlat.fss:38`); F-60's meaning (`reviews/max-min-identities-judgement.md` section 1); F-85's precedent (`rung-generator-slips/REPORT.md`, "Maybe's `map` and `ivmap`") and both tests calling `__bigOperator2`; F-137's R-509 (`deliberate (walk)`); F-228's coordinator's call (`rung-walk-elements/REPORT.md` section 1) and R-717; F-242's catch-all `distribute(r: Any)` at the team's last commit and `distribute[\K\]` now (`FortressLibrary.fss:3530`); F-344's seven number objects (F-379) and `LanguageTypes.java`, which lists the four string objects only; F-365's `checkCoercion` (`CoercionOracle.scala:292`) and R-1010; F-367's `OverloadedFunction.type()`, R-1176 and R-1036; F-271's added meaning (`research/extracts/ParkPOPL2019-extract.md` section 8, "F-bounded functions in the library"); F-273's section "Overloading Resolution" with its `revival-dispatch` callout (`overloading.tex:291`, `:333`); F-173's `revival-inference` callouts; F-251's sentence (R-799).

Outside the gate, found in passing: R-717's notes, which this chunk rewrites only by cutting "(F-228)", say that "a value of the five native number objects or the four string objects is read at its trait (`LanguageTypes.java`)"; `LanguageTypes.java` maps the four string objects only, as F-344 says.

## Gate 6, the opening: PASS

No Fable judgement of the form exists yet (`judge/` is empty; R03 waits on this check), so the openings are judged by `resort.md`, "The shape of an entry", as it stands. Each new opening states one claim in the subject's words, with no row and no defect; the openings that held a second claim (F-59, F-60, F-78, F-85, F-141, F-242, F-271, F-285, F-344, F-364, F-365, and F-87's relative list) now hold one, and the second is in the body. Two doubtful points, each carried from the old opening: F-137's "by P-74's promotion" names a decision in the opening, and F-228's "where an F-bounded parameter stays open" is the rule's last step or a limit.

## Gate 7, the checks: PASS

On a scratch worktree of `main` at `e4aedbdbd`, `/home/user/fortress-k-inference` (removed after), `tests/pilot-1/apply.sh /home/user/fortress-k-inference`, tried twice from a clean tree, the second time in its final form:

- `ledger-clarity/apply.py` rewrote the nine rows; `record.py apply` of the adjusted file: 7 merges, F-300 removed, 22 chunk entries, F-250 and F-251, and F-253's pointer to F-248 moved to F-242 by the merge; the nine repoints of `final-repoint.md`, by their words; `ledger.py check`: 1,235 rows, 0 fail the template.
- `record.py check --base HEAD`: FACTS.md 340 entries, 0 failures; reported: from 34, size 2, as at the base.
- `ledger.py landing-check HEAD`: no finding.
- `check-index.sh` before and after: the same lists (it exits 1 on notes without a line, before and after).
- Run a second time on the applied tree, the script stops before writing and names every entry and row changed since `5efc43139`.

`apply.sh` guards the applier: it stops before writing anything if an entry, a row or a repointed line that it changes no longer stands as at `5efc43139`. Paths to commit: FACTS.md and FACTS-history.md, the ledger and its history, `review-queue.md`, `tools/orientation/regression/key.md`, `.claude/skills/fortress-repo/references/sources.md`, the chunk folder without logs and this folder.

## The holds

- **F-408, F-342, F-65** (chunks export and numerals): their new lines are not written; their old lines stay, and F-73 (claims 3, 5) and F-365 (claim 7) keep the claims. This keeps nothing duplicated: each of the three claims stands once, in its giver, until its receiver's chunk lands.
- No entry of the chunk is held: every other block of `final.apply` applies as the judge ruled.

What stands twice after the apply, by tonight's rule: F-131's claims 9 and 10 (F-131, and F-228 and F-59) until integers lands.

## For the applier and the coordinator

- F-250 and F-251 are entries of the chunk comprises, written here (F-250's pointer for the fallbacks' casts, F-85 to F-59; F-251's one sentence with R-799). Comprises' run reads them at its own start; when it lands after this chunk, its F-250 and F-251 lines must keep these two changes. F-253 (overloading) points to F-242 after the merge; a later F-253 line must too.
- `sources.md` is a skill file, which the skills branch of L04 also edits.
- The judge's notes stand: `references/interpreter.md:18` still names R-1019 (fixed); `queue.md` holds three questions (F-114 and P-124, F-137's numeral case, R-825's place of the stop).

## The measures

From the scratch copy, against `main` at `e4aedbdbd` (FACTS as at the night's base `b12d2112b`):

- FACTS: 440,961 bytes to 437,699 (−3,262); 440,812 characters to 437,550; 348 entries to 340.
- Openings, `facts-extract.sh 'titles:'`: 64,021 bytes to 61,345 (−2,676); bold titles 61,649 characters to 59,026. The chunk's openings: 5,672 characters in 30 entries to 3,049 in 22.
- The chunk's lines: 38,207 characters in 30 entries to 34,860 in 22. F-73 and F-365 are 478 and 178 characters longer than the judge's lines by the kept claims. The outside entries written (F-250, F-251, F-253): +93.
- Claims: 233; 178 kept (3 of them bound for export and numerals), 34 moved, 3 sent to a row, 18 removed. Rows rewritten: 9; rows added: 0.
- Entries over 600 characters: 311 to 306 in FACTS; in the chunk, 26 of 30 to 21 of 22.
