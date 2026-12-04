OPEN, 2-7 PASS WITH HOLDS F-60, F-51, F-55, F-73, F-78, F-137, F-85, F-285, F-271
FABLE yes

<!-- The K check of the night of 2026-12-04 on the re-sort pilot's second run, chunk "inference" (run wf_873f8fd2-d16 from 832988d7c, output runs/pilot-2/inference/): each gate of GOAL.md with its verdict and evidence, the holds, the apply tried on a scratch worktree of main at 58a8739b9, the measures, and the measures beside the first run's. -->

# The pilot's second run, chunk "inference": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`. The old entries are FACTS at `832988d7c`, the run's start; FACTS, POSITIONS, the ledger, the skills and `review-queue.md` are the same at `main`'s head `58a8739b9` (`git diff 832988d7c HEAD` on them is empty), and no chunk of the re-sort has landed on `main` yet. The new texts are the judge's `final.apply`, `final.rewrite`, `final-splits/F-144/` and `final-repoint.md`. The judge applied 22 entries and held eight in three parts: G1 (F-51, F-55, F-73, F-78, F-137, with R-510 and `sources.md:795`), G4 (F-85, F-285) and F-271, and the rows R-717 and R-1008; `final.apply` already leaves them out. This check confirms each of those holds and holds one entry more, F-60. Every read below is bounded; nothing was run but the record's tools on the scratch copy.

The first line lists every entry that the apply leaves at its old line: F-60 is this check's hold, the other eight the judge's.

## Gate 1, decisions: OPEN

Left open, as the launch message says: a Fable judge rules on the decisions (R07). At 03:37 UTC the test was running: `grade/` held three answer files and no `grades.md`, and `tmp/overnight-12-04/arms/` held no `pilot-2.txt`. The test was not unblinded, and no `arms.txt` was copied here, so that nothing in this folder can unblind its grader.

## Gate 2, no claim lost: PASS, with the holds

Each of the 234 claims of `plan.md` (the map's claims files, word for word) was read against the old line at `832988d7c` and the new line (a word diff per entry). With the holds: 135 kept, 19 moved, 1 sent to a row, 2 kept for a receiver's chunk, 14 removed, 1 gone at the base, 62 held (G1's 33, G4's 18, F-271's 6, F-60's 5).

- **Kept in their entry**, some reworded, a line number replaced by its class, method, case or section, a closed row's number cut with its property kept: F-28 1 to 4 (3 kept as a limit under R-26, walk's missing visitor cases being only the dimension types; the count "11 of 18" cut; R-157 fixed); F-59 1 to 7 (2 to 4 one sentence of pointers to F-364, F-221 and F-228, which state them); F-87 1 to 5, 7; F-221 1 to 7; F-242 1 to 6, 8; F-344 1 to 8; F-364 1 to 12; F-365 1 to 6, 8 to 12 (5 and 9's half on R-1010 one sentence that tells the applied case from the unapplied one); F-114 1 to 5 (4 corrected, gate 5); F-141 1 to 5, 8 to 13, 15, 16 (3's definition of a lone type parameter left to F-137's line, held, and `concepts.md`; 8 marked deliberate with R-592); F-143 1, 4 to 8 (the cast's site in 6 cut, a line number and R-825's cause); F-144 2, 3, 5 to 9 (3 tied to R-665's cause, the check that skips generic objects); F-228 1 to 12 (7 with R-718's number cut; 9's condition now R-717's own); F-367 1 to 6, 8 to 12; F-173 1 to 10; F-273 1 to 9.
- **Moved**, each found at its destination with its conditions, tests and report section: F-56 1 to 3 into F-87 (the `SJuxt` case whose `fnApp` flag is true, read at `Operators.scala`'s `case SJuxt(info, multi, infix, front::rest, true, true)` and `Fortress.ast`'s `Juxt(..., boolean fnApp, boolean tight)`; `InferCoercionShapes`; `measure-D.md` section 1); F-220 1 into F-228 (not F-285 as the map gives: a disclosed departure, F-285's opening being the library's written arguments); F-248 1, 2, 5, 6 into F-242, and 4 to F-253, which states it at the base with `NestedReductionFusion` among its tests; F-243 2 to F-242, 4 and the probe's A.4 to F-59 with A.2.3 (not F-242 as the map gives), 5 to F-255, which states it at the base; F-141 6 and 7 into F-228, the choice cited at `rung-walk-elements/REPORT.md` section 1; F-143 2 and 3 into F-228 (3's description is R-716's own); F-144 1 and 4 to the new entry F-422 (the split's NEW1), with the two tests and the report's sections copied (not F-59 as the map gives: F-59's opening could hold them only as a second claim).
- **Sent to a row**: F-141 14, in R-589's notes, "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load".
- **Kept for a receiver's chunk**: F-365 7, the memo of normalized arrow types, for F-65 (chunk export), in the words that `judgement.md` quotes; F-243 3, as F-243's one line, for F-251 (chunk comprises), whose run already states it with R-799.
- **Removed**, each with the decision looked for and found not to turn on it: F-87 6 (pointers to F-226 and F-70, which their own openings index; no claim of F-87 rests on them); F-220 2 (a copied value of the distance and the count, F-53's), 3 (a pointer to F-228, moot by the merge) and 4 (section 6, the evidence of 2); F-242 7 (R-433 fixed; the entry now names its gates, the distance stage and `GeneratorDeclarations`); F-243 1 (the 13 errors cleared, history: the distance's value is F-53's) and 6 (the probe's counterfactual: both forms are built and P-151 keeps the fusion); F-248 3 (false today: R-21 is `FIXED`); F-300 1 to 6 (where the POPL 2019 paper and its sources lie, and their licences: `Papers/Variance/README.md`, "Permission and licence", holds them beside the files; `git grep -w F-300` finds no skill, test, tool, PLAN, review-queue, POSITIONS or ledger line, only finished reviews and landing logs). F-59's old detail pointer, `reviews/sum-replacement-judgement.md` section 5, "Table 2", whose own line marked it as measured before P-48 and before F-364's inference, is removed too: no claim rests on it, its three gates carry the claim, and no live file cites it.
- **Gone at the base**: F-367 7.
- **Held**, each claim standing in its old line: G1, G4, F-271 and F-60 (see "The holds").
- **Coming in**: the giver F-131's claims 9 and 10 (chunk integers) stand in F-59, not F-228 as the map gives: 10 is the identity's fallback, R-436's cause; 9 is `SUM e` over a collection, which F-59 covers and F-228's clause-form rule does not. K integers keeps them in F-131 until both chunks land; then the applier cuts them from F-131 (`apply.sh` reports it).
- **Bound for chunks not applied**: the map sends only F-73's claims 3 and 5 (F-408, F-342) and F-365's claim 7 (F-65) out of the chunk. F-73 is held, so its old line keeps both; F-365's new line keeps its sentence. F-51's claim 2 (to F-119 and F-151, chunk arrays, against the map) stays in F-51's old line, held with G1.
- **Live citations**: `final-repoint.md`'s four lines (`sources.md:728`, `regression/key.md:141`, review-queue items 255 and 123) and F-85's pointer to F-144, which the split gives the new entry, as the split's `repoint.md` says (F-85 is held: its old line changes by that number only). `sources.md:795` (F-55) stays out with G1. Item 188 (`review-queue.md:545`, `:547`, `:548`) keeps F-243 until comprises lands. `sources.md:796` keeps F-144 among the sources of "Reductions and comprehensions".
- **The holds against the moves**: no applied entry takes a claim from a held entry, and no held entry takes one from an applied entry; each pointer between them still finds its claim (F-137's to F-141's bound rule, F-55's to F-87's contexts, F-141's to F-137's lone parameter, F-59's and F-364's to F-285's written sites).

## Gate 3, one subject per entry: PASS

Each applied entry answers one question. F-87 holds the expected type's contexts with `f(x)` (F-56 merged); F-228 walk's instance of a clause form, with `__bigOperator`'s local `body` (F-220 merged); F-242 the fusion through `distribute`, with walk's generic `distribute` (F-248 merged); F-59 the identities, their fallbacks and the sums that need no argument; F-422 the library's lifted type, apart from walk's F-144. Two hold a claim of another subject only until its receiver lands: F-365 (the arrow memo, F-65) and F-243, whose one line is F-251's.

## Gate 4, pointers, not restatements: PASS

The six rewritten rows (R-592, R-825, R-589, R-1175, R-663, R-716) name no FACTS or POSITIONS entry: a grep of `final.rewrite` finds `F-55` and `F-137` only in its header comment. Each word diff against the row at `main` is the entry numbers cut, with R-592's P-48, R-589's P-46 and F-141's claim 14, and R-1175's P-48 put in words. Lengths by `ledger.py rewrite` on the scratch copy: the longest row 1,191 characters (R-589), its notes cell 691; `ledger.py check`: 0 rows fail the template. The held rows R-510, R-717 and R-1008 keep their entry numbers; the chunk does not write them. No new line names a skill. For the second reader:

- F-59 ends its fallback sentence with "So under walk an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError` (R-436)", R-436's claim cell nearly word for word: the condition that says which task meets the row, and its message. The fallback itself is F-59's own route (the giver F-131's claim 10 said "dies (R-436)").
- F-364 keeps "so a program for both paths writes the argument there (R-1008)", R-1008's workaround in general words, as the old line had it.
- F-367 tells R-1018's case from the row lift by "walk fixes it at that value's run-time object type", which is R-1018's cause; the old line had "fixed only by a value's run-time type".
- F-243's line is R-799's claim, a `CONTESTED` row's behaviour, which `resort.md` keeps as a limit; F-143 keeps R-663 and R-825 so, without their examples and the cast's site.

## Gate 5, true: PASS, with the hold of F-60

Each flagged claim of the applied entries is settled in the new text:

- F-59, "Table 2" (stale-claims): the pointer is removed (gate 2).
- F-87, "The expected type" (stale-claims): now "section "The Static Arguments of a Call", the paragraph "The expected type"".
- F-114 and F-228 (stale-claims; MAP section 8): the five examples are nonempty clause forms whose elements are `ZZ32` and whose value no declared type directs (`PROD[i <- 1:n] i` in `Overview.Expression.big`, `Overview.factorial` and `OprDecl.Postfix`, each called at 5; `SUM [x <- 1#100] 3 x + 2` in `Generators.ReductionClass`; `SUM[i <- x.indices()]x[i] DOT y[i]` over two `ZZ32` vectors in `OprDecl.Bracketing`), so F-228's join reaches them; the entry marks it "read in the five examples' source; no run traced their instance".
- F-144, R-665 (stale-claims; MAP section 8): R-665's claim is the load check of an inherited abstract method that skips generic objects; the kept line says that the reduction with static parameters escapes the refusal through that skip.
- F-248, claim 3 (MAP section 8): removed; R-21 is `FIXED`.
- F-365, `instantiatedReference` (MAP section 8): `private def instantiatedReference` in `Functionals.scala`.
- F-173, R-442 (MAP section 8, by F-138): R-442's claim is the prelude's missing conversion of `NN32` into `ZZ64`, its reproducer `XXXInferPromoteNN32`; the answer `ZZ` is now cited to `rung-inference-checker/REPORT.md` section 5.
- F-28, claim 3 with no row (MAP section 8; `remains.md`): kept as a limit under R-26.
- F-364 claims 6 to 8 and F-365 claims 9 and 10 (MAP section 8, rows no other entry names): bare verdicts with their rows.
- Unsettled in the held lines, as they stand today: F-78's `Functionals.scala:962-966` and F-285's "twelve components" (stale-claims), and F-137's claim 7 (`remains.md`). Their held new lines settle them.

Changed claims checked at their source: F-59's fallbacks, `else => cast[\T\](0)` and `else => cast[\T\](1)` in `additiveIdentity` and `multiplicativeIdentity` (`Library/FortressLibrary.fss`), A.2.3's "What it clears. Both errors." (the cast is for the compiled checker), R-436's claim, and `matOffset(i: ZZ32): ZZ32 = ∑[j <- 0#i] matCount(j)` (`MicroGptFlat.fss`); F-242's commented `r.distribute[\L1\](q)` in `Library/Generator2.fss` and R-744; F-228's R-717 verdict against R-717's claim ("inside another clause form whose instance a declared type fixes"); F-365's `normalizeArrowTypeMemo` in `TypeAnalyzer.scala` and `XXXGenericFunctionAsValueUntypedCompiled.test`, which asserts the refusal of the applied call, beside R-1010 for the unapplied one; F-422's `trait AssociativeReduction[\R\] extends ActualReduction[\R,Maybe[\R\]\]` with `Just[\R\](simpleJoin(av,bv))`; F-85's held sentence on the cast, which `rung-body-arguments/REPORT.md` section 3 gives to climb batch 22's rung R ("`cast[\O0\]` (taken, the coordinator's call on item 46)"), not to the generator-slips rung, whose section 8 lists R-632 "For Pavol": the judge's hold of G4 stands.

**F-60 fails this gate, and is held.** Its new sentence "So the coercions need no rule about identities: where a sum's zero is converted, as at `s: ZZ64 = SUM[j <- 0#0] j`, it is the wider type's zero, and a converted one is the wider type's one" gives as a place where the zero is converted an example that its source measured on the compiled path only: `reviews/max-min-identities-judgement.md` section 1, "On the compiled path, where the coercion is real (`MaxComp.comp.txt`): `s: ZZ64 = SUM[j <- 0#0] j` converts `ZZ32`'s zero into `ZZ64` at the typed binding". Under walk the local variable's type directs the sum (F-228), and with the one library the compiled checker writes `ZZ64` from the expected type (F-364; the one library's `opr SUM[\T extends AdditiveGroup[\T\]\]()` is self-bounded), so there nothing is converted; only the compiler's library, whose `opr BIG +(): ReductionZZ32` has no static parameter (`Library/CompilerLibrary.fsi`), keeps the `ZZ32` sum and converts it. The second cold reader read it so (`cold-read-2.md`, F-60: "the example may not show what it claims"), and R03-reader named the first run's example in this place as one that "meets the rule and clouds the claim". The judge kept it because the value is `ZZ64`'s zero either way, so no action changes; by the removal rule that is a reason for the example to go, not to stay. The repair is one phrase: drop the example, or write "as on the compiled path with the compiler's library at ...".

## Gate 6, the opening: PASS

Judged by the form that the pilot's two Fable judgements settle and agree on (`judge/R03-reader.md` section 2, "The opening", the later file; `R03-upkeep.md` section 2): one sentence, the entry's main claim in the subject's own words, naming the thing by the names a search uses, with no example, pointer, row or decision number, limit or mark, and no term that only a pointer defines. Each applied opening meets it: none holds a number, an example or a defect; F-59, F-87, F-141, F-144, F-228, F-242, F-344 and F-364 moved their second claim, limit or fallback into the body. The judge's two holds for the opening stand: F-137's ("..., by P-74's promotion, also for the declaration that an overloaded call chooses (P-46)") and F-271's ("... gives P-48's instance rule: ...") each hold a decision's number. Doubtful, each carried from the old opening: F-365's joins two claims of one subject (instantiates, refuses); F-221's and F-364's end with the condition of the claim; F-87's is its list of contexts, 406 characters; F-114's carries its counts. F-243's opening is R-799's claim, in a line kept only until comprises lands.

## Gate 7, the checks: PASS

On a scratch worktree of `main` at `58a8739b9`, `/home/user/fortress-k-inference` (`git worktree add --detach`, removed after), from a clean tree, with the script in its final form:

- `bash explorations/coordinator/check-index.sh` before: exit 1, 270 lines (the notes without a line).
- `tests/pilot-2/apply.sh /home/user/fortress-k-inference`: "guard: 23 entries and 6 rows as at 832988d7c; 5 repointed lines once each; held: F-60"; `ledger-clarity/apply.py`: rows 592, 825, 589, 1175, 663, 716 rewritten, "apply.py: 6 changes"; `record.py apply` of `final.apply` without F-60's block: 16 lines rewritten, "F-56: merged into F-87", "F-220: merged into F-228", "F-248: merged into F-242", "F-300: removed", "F-248: pointers rewritten in F-253"; the split: "split repoint file: F-85 -> F-422; 489 citations of F-144 kept", "F-144: F-422 split off, rewritten", "F-144: pointers repointed to F-422 in F-85"; the repoints: "written: 4 repoints in 3 files"; `ledger.py check`: "1235 rows, 0 fail the template"; step 7: "nothing owed yet".
- `python3 explorations/coordinator/tools/record.py check --base HEAD --root /home/user/fortress-k-inference`: "FACTS.md 345 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same reports as `main`'s check (348 entries).
- `python3 explorations/coordinator/tools/ledger.py landing-check HEAD --root /home/user/fortress-k-inference`: "58a8739b9..HEAD: no finding".
- `check-index.sh` after: exit 1, the same 270 lines (`diff` empty).
- Only the chunk's entries, F-85's and F-253's pointers changed in FACTS; F-422 stands last in "The checker and the one library", where F-59 is. Run a second time on the applied tree, the guard stops before writing and names every entry, row and repointed line that the first run changed.

`apply.sh` takes the first line of the split's `kept.md` and `new-1.md`, which `record.py split` needs ("an entry is one line"), with their provenance notes as `--note` and `--by 'the re-sort, chunk inference'`, as the judge's "For the coordinator" says. It reports, last, each line of `judgement.md`'s "For the chunks that follow" whose other chunk has landed when it runs (step 7 of the README), read as the receiver's or giver's line changed since `832988d7c`: F-65 and F-408 (export), F-342 (numerals), F-251 (comprises), F-131 (integers). Paths to commit: FACTS.md and FACTS-history.md, the ledger and its history, `review-queue.md`, `tools/orientation/regression/key.md`, `.claude/skills/fortress-repo/references/sources.md`, the chunk folder without logs, and this folder.

## The holds

- **F-60** (this check, gate 5): its old line stays. Nothing moves into or out of it, so nothing stands twice and no other move breaks; the old line keeps its two-claim opening ("..., but not a maximum's identity") and its "into every wider type", which the new line narrowed to "each type that they convert into". P-78 cites F-60 for the maximum's identity, which the old line states. To apply F-60 after all, empty `HOLD` in `apply.sh`.
- **G1** (the judge's: F-51, F-55, F-73, F-78, F-137, with R-510 and `sources.md:795`), checked and kept: F-137's opening fails gate 6, and the group cannot be split, since F-51's walk half has no home but F-137's new line, F-73 takes F-51's and F-55's claims, F-78 takes F-55's claim 5, and R-510's rewrite cuts F-55. Held whole, it keeps today's state: F-51 and F-55 stay apart from F-73, F-73 keeps its claims for export and numerals, and F-78's and F-137's flagged claims stand as today.
- **G4** (the judge's: F-85, F-285), checked and kept: F-85's "Each form follows a precedent of the library, the generator-slips rung's choice" covers the fused branch's cast, which climb batch 22's rung R took (gate 5). F-285 holds with it, since F-85 takes F-285's claims 2 and 6. Held, F-85 and F-285 stay two entries on the fused arm's cast, as today, and F-285 keeps "twelve components".
- **F-271** (the judge's): its opening holds P-48 (gate 6).
- **R-717 and R-1008** (the judge's): each keeps a note that its sources contradict (R-717's "five native number objects ... read at its trait", which `LanguageTypes.java`'s four string objects refute; R-1008's "converts after", which R-387 and F-128 refute at a method's return); the chunk's entries need neither rewrite.

## For the applier and the coordinator

- A Fable ruling on the pilot (`judge/R07-pilot-2.md`) overrides these holds.
- The judge's notes stand: `queue.md` (the corrections of R-717 and R-1008, F-137's and F-271's openings, F-85's choice); `concepts.md`'s lines for the skill writer (`references/interpreter.md:18` still names R-1019, fixed; `sources.md:802` gives F-59 a rule that F-59 does not state). Add: `sources.md:796` cites F-144 among the sources of "Reductions and comprehensions"; the lifted type it may mean is F-422's now.
- After this apply, F-243 is one line that only waits for comprises; F-131's SUM sentence stands in F-131 and F-59 until integers lands; F-365's memo sentence waits for export. `apply.sh`'s step 7 names each when its chunk has landed.

## The measures

From the scratch copy, against `main` at `58a8739b9` (FACTS as at `832988d7c`), with the nine entries held:

- FACTS: 440,961 bytes to 438,867 (−2,094); 440,812 characters to 438,718; 348 entries to 345.
- Openings, `facts-extract.sh 'titles:'`: 64,021 bytes to 62,869 (−1,152); bold titles 61,649 characters to 60,517. The chunk's openings: 5,672 characters in 30 entries to 4,540 in 27; the 21 entries that apply (with F-56, F-220, F-248 and F-300): 3,871 to 2,739 in 18 lines.
- The chunk's lines: 38,207 characters in 30 entries to 36,116 in 27; the 21 that apply: 27,781 to 25,690 in 18. The entries outside the chunk written: F-85 and F-253, one pointer each, ±0.
- Claims: 234; 135 kept, 19 moved, 1 sent to a row, 2 kept for a receiver's chunk, 14 removed, 1 gone at the base, 62 held. Rows rewritten: 6 (9 proposed); rows added: 0.
- Entries over 600 characters: 311 to 310 in FACTS; in the chunk, 26 of 30 to 25 of 27.
- Tokens that the writer stream wrote: 333,940 (277,446 new and 56,494 resumed).

**Beside the first run** (`tests/pilot-1/gate.md`, "The measures", from the same old entries):

| | First run, as K applied it | Second run, as applied here |
|---|---|---|
| Entries of the chunk held | none (3 receivers outside it) | 9, and 3 rows |
| FACTS | −3,262 bytes; 348 to 340 entries | −2,094 bytes; 348 to 345 entries |
| Openings (`titles:`) | −2,676 bytes | −1,152 bytes |
| The chunk's lines | 38,207 in 30 to 34,860 in 22 | 38,207 in 30 to 36,116 in 27 |
| The chunk's openings | 5,672 to 3,049 | 5,672 to 4,540 |
| Claims | 233: 178 kept, 34 moved, 3 to a row, 18 removed | 234: 135 kept, 19 moved, 1 to a row, 2 for receivers, 14 removed, 62 held |
| Rows rewritten | 9 | 6 |
| Over 600, FACTS; chunk | 311 to 306; 26 of 30 to 21 of 22 | 311 to 310; 26 of 30 to 25 of 27 |
| Writer stream's tokens | 332,619 | 333,940 |
| Test of decisions | old 40, new 38 (openings readers 19, 19, 20) | not graded yet |

The holds explain part of the second run's smaller cut. The nine held entries keep 10,426 characters of old lines, their openings 1,801. As written, the eight that the judge held would have become 8,582 characters in seven lines (−1,147), their openings 1,661 to 1,026 (−635), and F-60 would have grown from 697 to 1,015 (its opening −28). Released, the run as written would cut about 2,920 characters of FACTS and 1,800 of its bold titles, against the first run's 3,262 and 2,623. On the 14 entries that both runs rewrote in place and that apply here (F-28, F-59, F-87, F-114, F-141, F-173, F-221, F-228, F-242, F-273, F-344, F-364, F-365, F-367), the old 20,688 characters became 24,000 in the first run and 22,387 in the second, and their openings 2,708 became 1,766 and 2,178; the first run's merges took more claims into them (F-143 into F-141, F-243 into F-242, F-144's lifted type into F-59), and the second run's openings keep more of the subject's names (F-59's identity functions, F-228's "clause form, a reduction or a comprehension").
