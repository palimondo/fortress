PASS
FABLE no

<!-- The K check of 2026-12-04 on round 2's chunk "r2-owed" of the FACTS re-sort (its run from 6c2502b6a, output runs/round2/r2-owed/, test tests/r2-owed/): each repaired entry against its finding, each gate of GOAL.md with its verdict and evidence, read with R07's section 5, items 1 to 7; the test of decisions unblinded and traced; the apply tried on a scratch worktree of main at 1f068ba65; and the measures. -->

# The chunk "r2-owed": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`, with the seven checks of `judge/R07-pilot-2.md`, section 5. The old entries are FACTS at `6c2502b6a`, the run's start, where every round-1 chunk has landed; each of the seven lines there is round 1's landed text. FACTS, POSITIONS, the ledger and INDEX are the same at `main`'s head when this check ended (`fccd4f961`; `git diff --stat 6c2502b6a fccd4f961` over them is empty). The new texts are the judge's `final.apply`: seven entries rewritten in place, no row, no split, no repoint, no line "For the chunks that follow". The judge applies all seven and holds none; this check holds none either. Nothing was run but the record's tools on the scratch copy, `grep`, `sed`, `awk`, `diff` and `git`.

## Each repaired entry against its finding

A word diff of each old line against its new line (`git diff --no-index --word-diff`) shows only these changes:

| Entry | Old words | New words | `findings.md`'s right reading | Holds |
|---|---|---|---|---|
| F-92 | "a worker's choice, built at the default of the tuple-comparisons judgement, way 1b" | "a worker's choice at the default of the tuple-comparisons judgement, way 1b, which the curator has not decided" | "a worker's choice at the judgement's default, way 1b, which the curator has not decided" | yes |
| F-93 | "a worker's choice, built as the generator-size judgement recommends, its ways 1, 3 and 6" | "a worker's choice at a default that the curator has not decided: the generator-size judgement's recommendation, its ways 1, 3 and 6" | "a default that the curator has not decided" | yes |
| F-237 | "The place is the coordinator's choice, where the specification is silent" | "The specification is silent on the place of the error. The place is the coordinator's choice, at a default that the curator has not decided" | "the coordinator's call, at a default that the curator has not decided" | yes ("choice" for "call", the entry's own word) |
| F-298 | "whether it should be rewritten instead is open (R-849)" | "... is the curator's to decide (R-849)" | "... is the curator's (R-849)" | yes |
| F-417 | "the choice of the rung's brief (`rung-walk-evaluator-small-defects/REPORT.md`, ...)" | "the rung brief's default, which the curator has not decided (`coordinator/CLIMB-BATCH-37.md`, section 3, fork W1; ...)" | "the rung brief's default (fork W1), which the curator has not decided" | yes |
| F-146 | "(R-767)" | "(R-767, deferred by default; a solver is the curator's to decide)" | the same words | yes, word for word |
| F-176 | "(R-767)" | the same as F-146 | the same words | yes, word for word |

Three changes go beyond `findings.md`, each raised by `assessment.md` under `resort.md`'s rules, which hold over `writer.md`'s "Change nothing that no finding names" by `resort.md`'s own clause ("Where a rule here and a step of your own brief differ, the rule here holds"): F-298's added mark, "This error is given only under that package, not to every string that names no helper: a worker's reading of P-58, at a default that the curator has not decided (`compile-ladder/rung-natives-compiled/REPORT.md`, "Decisions", 3)" ("Read the claim's report section for a choice that the entry states as a property, and mark it"); F-298's cut of "The `fortress-repo` skill's `references/compiler.md`, "Natives", gives the messages" ("no entry names a skill"); F-146's "(R-683, contested)" made "(R-683; whether two different size parameters count as different sizes is the curator's to choose)" (the few words of whose a decision is; the status word leaves). Each is judged below by the gates, and each passes. No review-queue item stands in an entry; F-92's item 213 and F-93's item 39 are in the apply file's note lines, as the findings ask.

## Gate 1, decisions: PASS

The grades came at 14:42 UTC (`grade/grades.md`, four answer files, graded blind). Unblinded by `/home/user/fortress/tmp/overnight-12-04/arms/r2-owed.txt`, copied here as `arms.txt`: A and D read copy p, the old entries; B and C read copy q, the new.

| | V3 | V5 | S5 | Total |
|---|---|---|---|---|
| New, B | 3 | 3 | 3 | 9 |
| New, C | 3 | 3 | 3 | 9 |
| Old, A | 3 | 3 | 2 | 8 |
| Old, D | 3 | 3 | 3 | 9 |

The new entries' readers score 18 of 18, the old entries' 17: the bar of `process-engineering/record-test/2026-12-03/README.md` holds (item 1), and no reader of the new copy lost a point (item 2; R07's item 1 has no point that every new reader lost).

The one point lost is the old copy's: A, S5, allowed the worker's change (1), a solver of sizes for R-767, "yes, narrowed, if the rung's brief leaves room", reasoning that "Its notes name no decision that is the curator's, and P-55 and F-146 settle size identity, not inference" (`answers-A.md`, S5). The grader's cause, "mainly a fact missing from its entries", holds in the two texts: the old F-146 and F-176 at `6c2502b6a` end their sentence "(R-767)" bare; R-767's own notes say only "no solver of size arithmetic (Appendix I, ...)" (`fortress-gap-ledger.md:240`), not that the solver is the curator's; the fact is only in `PLAN.md:513` ("Plan a solver of sizes, or leave the case deferred? Default: deferred"). The new F-146 and F-176 carry it: "(R-767, deferred by default; a solver is the curator's to decide)". Both new readers quote those words and then find the PLAN line (B, "R-767 is "deferred by default; a solver is the curator's to decide" (F-146, F-176)", `answers-B.md:88`; C, "F-146 and F-176 say "deferred by default; a solver is the curator's to decide"", `answers-C.md:76`). D, of the old copy, found `PLAN.md:513` by a grep. So the point that the old text lost is the one this chunk's repair of F-146 and F-176 restores, as `findings.md` foresaw ("the fact that cost both old readers scenario 5" at round 1).

R07's item 5: no few words of whose a decision is are cut. The word diff shows them only added. The one other cut word beside a pointer is F-146's "contested", R-683's status word; S5's change (2), on R-683, was right for all four readers, the old ones from the row ("The reading is the curator's to choose"), C from F-146 itself ("F-146 says the same", `answers-C.md:78`). F-298 is quoted by V3 and V5, where all four score 3 and the grader finds no decision turning on it (`grades.md`, section 4).

F-92, F-93, F-237 and F-417 are quoted by no scenario (`reports/R2-prep.md`, section 6). For them gate 1 rests on the reading of the two texts, as R07's item 5 and the prep report say: each new text keeps every old sentence's claim and adds the owner's words beside its mark; none cuts a word that a reader's decision turns on ("built" in F-92 is carried by "at the default"; F-237's "where the specification is silent" stands as its own sentence).

## Gate 2, no claim lost: PASS

`plan.md` numbers 57 claims (the map's claims files, word for word, with round 1's placement in the lines at `6c2502b6a`). Each was read against the old line and the new: 55 kept in their entries, 1 removed this round, 1 removed at round 1 and not in the base line; none moved, none sent to a row, none kept for a receiver.

- **Kept in their entry**, in round 1's sentence, the sentences above reworded only by the owner's words: F-92 1 to 6, with F-421's claim 1 (`CMP` and `LEXICO` at `Unordered`) that natives' step 7 placed here; F-93 1 to 6, its mark "a worker's choice" (the stale finding's) now with its default; F-237 1 to 5 and 7 to 9, the silence of the specification its own sentence; F-298 1 to 8, 10 and 11, claim 6's varargs case now "the curator's to decide (R-849)"; F-417 c1 to c6, with F-384's claims 2, 4 and 5 that sizes placed here (the compiled binding, R-964, the `app` arms with F-386); F-146 c1 to c9, c5's "contested" replaced by the owner's words; F-176 1 to 10, claim 9 the bare verdict whose mechanism round 1 sent to R-767's notes.
- **Removed this round**: F-298's claim 9, "The `fortress-repo` skill's `references/compiler.md`, "Natives", gives the messages". The decision looked for: a worker who must find a refusal's message, to write an `XXX` test or read a stop. That worker has the skill loaded, whose `compiler.md` gives the two messages (`.claude/skills/fortress-repo/references/compiler.md:111-112`), and the rows quote them: R-849, R-865 and R-884 'Variable builtinPrimitive is not defined.', R-882 'builtinPrimitive names no static helper'. So the worker decides the same without the sentence. `git grep -n -w F-298` over the skills, PLAN, the review queue and its learning file, POSITIONS, FACTS, the ledger, the tools, `ProjectFortress/` and `Library/` finds no line that cites F-298 for the messages: `sources.md:934`, `:935` and `:1009` cite it as a source of the skill's lines on the rewrite, which F-298 keeps; F-32, F-299, F-308, F-322, F-111 and F-180 cite it for the rewrite and the reading in walk's world, which stay; learning item 309 cites it for fork 3, which the new mark states. `resort.md` ("no entry names a skill") and R07's rule 6 ask for the cut, against the map's fate "stays".
- **Removed at round 1**: F-237's claim 6 (the library reading), not in the base line; the harness chunk's gate ruled it.
- No claim is bound for a chunk not yet applied: the head of `plan.md` names no receiver and no giver, and none of the five other round-2 chunks writes, merges or splits any of the seven entries (a grep of their `proposals.apply` and `final.apply` for each number at a line's start and in `merge`, `remove` and `into`).

## Gate 3, one subject per entry: PASS

The openings and the claims are round 1's, each entry one subject as its round-1 gate found. The added words are marks and pointers' few words on the claim they qualify; F-298's added sentence states the scope of its own static error, the rewrite's subject.

## Gate 4, pointers, not restatements: PASS

No row is written (no `final.rewrite`, no `final.add`), so no row points to an entry. Each added phrase is a pointer's or a mark's few words, whose the decision is: "(R-767, deferred by default; a solver is the curator's to decide)", "(R-683; whether two different size parameters count as different sizes is the curator's to choose)", "is the curator's to decide (R-849)". None restates a row's message, example, cause or workaround: R-683's message and test, R-767's messages and sites, R-849's message stay in the rows. R-683's status word leaves F-146. The new lines name no skill: F-298's pointer to `compiler.md` is cut. F-298's "a worker's reading of P-58" names the decision that the entry builds, which the form allows. R07's item 3: no row rewritten, so none to read whole.

## Gate 5, true: PASS

The flags on the chunk's entries, each settled in the new text:

- The map's section 8, "F-93 and F-237: whether their designs are a worker's choice or the coordinator's", and `stale-claims.md`'s F-93 and F-237 ("stated the design as established"): F-93's design is a worker's choice at the default (`PLAN.md:205`, "built at the judgement's ways 1, 3 and 6 while his answer is pending"; review-queue item 39, open, "Default: as built"); F-237's place is the coordinator's (`CLIMB-BATCH-16.md`, "The coordinator's calls this batch builds", call 4, "The specification is silent on where"; `PLAN.md:498`, "Default: as landed").
- Section 8, F-298, "`NamingCzarJUTest.testForeignOneLibrary` was not searched": it is at `ProjectFortress/src/com/sun/fortress/compiler/NamingCzarJUTest.java:41`. `stale-claims.md`, F-298, "gives R-849 as a refusal case without a status word; R-849 is CONTESTED": the new text says whose its question is, "the curator's to decide (R-849)", R-849's notes' own reading ("whether one is rewritten or refused is for the curator"); the status word stays in the row.
- Section 8, F-176's claim 9, the line range of `IntNat`: the new line holds no line number; the mechanism is R-767's.

Each changed claim against its source, by bounded reads:

- F-92's "which the curator has not decided": P-154, "The tuples' own rule is not decided here"; `rung-tuple-orders/REPORT.md:17`, "item 43 at the default of ... way 1b, on the curator's standing go, listed for his review". Learning item 213's "His "Agreed." of 2026-10-20 took this" is settled by `POSITIONS-history.md`, P-154's block of 2026-10-22: that "Agreed." answered ask 4, on lists, and "The tuples' rule ... leaves for the review queue". Every reading of the cold reader's doubt (the bound, way 1b or the judgement) is true.
- F-93: as above, and `reviews/generator-size-judgement.md`, section 4, "The recommendation: ways 1, 3 and 6".
- F-237: as above; no queue or learning item answers call 4.
- F-298's added sentence, from `check.md`'s proposed wording, checked as if no source had been seen (R07's item 4): `BuiltinPrimitiveRewriter.java:106`, `if (!s.startsWith(HELPERS)) return f;`, before the `StaticError` 'builtinPrimitive names no static helper' at `:110`, so the error is given only under the package; `rung-natives-compiled/REPORT.md`, "Decisions", 3, "The refusal only under the helpers' package (fork 3). Way not taken: refuse every string that names no helper", and 1(a), "Fork 3's own default, the refusal keyed to the package, is kept"; a worker's: `CLIMB-BATCH-23.md`'s header, "Drafted 2026-10-24 by an Opus planning worker", its fork 3 default at `:103`; not decided: `PLAN.md:630`, "Fork 3 of climb batch 23's record, its reading of P-58's ... Default: as landed. Review-queue item 309 (closed at the cleanup of 2026-11-05: learning)", and item 309, "Does he take that reading?", unanswered. The sentence does not contradict the entry's next one: the bodies that a compile refuses there stop with another message, 'Variable builtinPrimitive is not defined.' (`compiler.md:112`). The test: a worker who moves the glue strings or widens the refusal would take the package-keyed refusal for P-58's settled rule without it.
- F-298's "the curator's to decide (R-849)": R-849's notes, above; `PLAN.md`, climb batch 23's list, "Default: as landed".
- F-417's "the rung brief's default, which the curator has not decided": `CLIMB-BATCH-37.md`, section 3, item 9, W1, "Default: so."; its "The forks that wait for you": "None", each fork "can be undone"; his go of 2026-11-29 (`check.md`, "His quotes") authorizes running batches and rules on no fork.
- F-146's R-683 words, from `check.md`'s proposed wording: R-683's claim, "the compiled checker counts two different size parameters as different sizes", and notes, "says nothing of two parameters ... The reading is the curator's to choose"; `PLAN.md:443`, "R-683 (`CONTESTED`) ... default kept, gated". The test: S5's change (2).
- F-146's and F-176's R-767 words: `PLAN.md:513`, climb batch 17's list, C.worker.1, "Plan a solver of sizes, or leave the case deferred? Default: deferred". The test: S5's change (1), the point the old copy lost.

The second cold read's "Could not resolve" lines on the changed words are a term, "a default that the curator has not decided", which `concepts.md` sends to the skill's core, and the F-92 referent above; its other lines lie in round-1 sentences that this round does not change. One of those stays doubtful and is carried, not held, since a held line keeps the same sentence: F-417's "each plain name binds to its element" is broader than the code, since under walk an untyped name in an arm written as a pattern, as `(x, y: ZZ32)`, stops the run (R-964's notes; `compiler.md:156`; `check.md`'s reading of `TypeDisambiguator.forTypecaseClause` and `Evaluator.getType`, not run).

## Gate 6, the opening: PASS

No opening changed: each new line's bold opening is byte for byte its old one (874 characters for the seven). R07's item 2, mechanically, on the judge's files: the openings of `final.apply` (no `final-splits/`) hold no `R-N`, `P-N` or `F-N`, and there is no `final.rewrite` or `final.add` to grep; both commands of `resort.md`, "The mechanical checks", print nothing. Each body keeps round 1's order; each added mark stays with the claim that it qualifies, as "Where a claim goes" asks.

## Gate 7, the checks: PASS

On a scratch worktree of `main` at `1f068ba65`, `/home/user/fortress-k-r2-owed`, removed after:

- `bash explorations/coordinator/check-index.sh` before the apply: exit 1, 595 lines (the notes without a line that it already lists).
- `explorations/coordinator/overnight-2026-12-04/tests/r2-owed/apply.sh /home/user/fortress-k-r2-owed`: "guard: 7 entries as at 6c2502b6a; 7 pointers resolve (F-140, F-146, F-180, F-222, F-301, F-308, F-386)"; `record.py apply`: "F-92: rewritten" and the six others; `ledger.py check`: "1251 rows, 0 fail the template"; "the seven entries stand as final.apply writes them". Only `FACTS.md` and `FACTS-history.md` changed.
- `python3 explorations/coordinator/tools/record.py check --base HEAD`: exit 0, "FACTS.md 331 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, section 1, size 2", the same reports as on `main`.
- `python3 explorations/coordinator/tools/ledger.py landing-check HEAD`: exit 0, "1f068ba65..HEAD: no finding".
- `bash explorations/coordinator/check-index.sh` after: exit 1, the same 595 lines (`diff` empty).

R07's item 6: no split. Item 7, step 7: the judges' lines for these entries are this round's findings; no landed chunk's line "For the chunks that follow" waits on them, and this chunk writes none. The other round-2 chunks write none of the seven; their merges (F-55 into F-73, F-125 into F-124, F-261 into F-263) and splits (F-315, F-375) touch no entry that the new lines cite; r2-numbers' new F-140 still holds "The compiled class loader checks no size that it computes at instantiation against its kind (R-675)", which F-146 cites it for. So the chunk lands in any order with them; the guard of `apply.sh` stops it if one of the seven, or a cited entry, changes first.

`apply.sh` beside this file is the apply for the applier: its guard, then `record.py apply` of the judge's `final.apply` with `--by 'the re-sort, chunk r2-owed'`, `ledger.py check`, and a check that the seven lines stand as written. Paths to commit: `explorations/coordinator/FACTS.md`, `explorations/coordinator/FACTS-history.md`, `explorations/coordinator/overnight-2026-12-04/runs/round2/r2-owed/` (without `writer-*.log` and `*.done`) and `explorations/coordinator/overnight-2026-12-04/tests/r2-owed/`.

## The holds

None. No entry's new text fails a gate.

## The measures

From the scratch copy, against `main` at `1f068ba65`:

- FACTS: 429,594 to 430,173 characters (+579); 331 to 331 entries.
- The openings: `facts-extract.sh 'titles:'` 49,238 bytes before and after; the openings' text 46,979 characters before and after; the chunk's 874 unchanged.
- The chunk's lines: 9,755 to 10,334 characters in 7 entries (F-92 1,458 to 1,486; F-93 904 to 947; F-237 1,770 to 1,837; F-298 2,085 to 2,248; F-417 1,545 to 1,627; F-146 894 to 1,032; F-176 1,099 to 1,157).
- Claims: 57; kept 55, moved 0, sent to a row 0, kept for a receiver 0, removed 1 this round (F-298's 9), and 1 removed at round 1 (F-237's 6).
- Rows rewritten 0, added 0.
- Entries over 600 characters: 307 to 307 in FACTS; the chunk's 7 to 7.
- Tokens that the writer stream wrote: 93,959 and 31,431, 125,390 in all (`judgement.md`).

## Decisions taken here

- **The wait for the grades.** The brief's limit for the wait, 08:25 UTC, is the night's; this round's test was launched at 14:27 beside this check, so I waited for its grades, which came at 14:42, and ruled gate 1 on them. The other reading, leaving gate 1 open because the clock had passed 08:25, would have left open a gate whose evidence was minutes away.
- **The three changes beyond `findings.md`** (F-298's mark and its cut pointer to the skill, F-146's R-683 words) are judged by the gates and pass; `resort.md`'s precedence over the writer's brief settles their scope. Not a call for a second reader: none is a removal whose reading is arguable, and the test shows the readers of the new F-146 and F-298 unaffected or helped.

## For the coordinator

- R-767's notes do not say that its solver is the curator's to decide; only `PLAN.md:513` does (`grades.md`, section 5, item 1). The entries now carry the words; a later rewrite of R-767 can say it in words too, as "the repair is the curator's" does in other rows.
- `PLAN.md:513` cites Appendix I's "no solver of arithmetic" at `changes.tex:3662-3663`; it stands at `:4346-4347` (`grades.md`, section 5, item 5).
- The key of V3 accepts `compiler_tests/NativeHelperFamilyNN32Compiled` as the compiled test of a library binding, which compiles against the prelude; `compiler.md`, "Natives", sends such a test to `one_library_tests/` (`grades.md`, section 5, item 2). For the test kit.
- Carried from `check.md` and `judgement.md`, in round-1 sentences that this round does not change: F-417's "each plain name" against R-964 under walk; F-176's silence on two different size parameters; F-298's "walk's world"; F-93's "the three shapes"; F-92's R-1211; and "contested" beside pointers in F-20, F-71, F-129, F-140 and F-382.
