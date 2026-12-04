PASS WITH HOLDS F-277, F-375
FABLE yes

<!-- The K check of the night of 2026-12-04 on the re-sort's chunk "overloading" (its run from 832988d7c, output runs/chunks/overloading/, test tests/overloading/): each gate of GOAL.md with its verdict and evidence, read with R07's section 5 for the chunks already running; the holds; the apply tried on a scratch worktree of main at 728f85df4, after eight chunks landed; and the measures. -->

# Chunk "overloading": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`, with the seven checks of `judge/R07-pilot-2.md`, section 5. The old entries are FACTS at `832988d7c`, the run's start. The new texts are the judge's `final.apply`, `final.rewrite`, `final.add`, `final-splits/F-281/` and `final-repoint.md`; the judge applied every group and held nothing (`judgement.md`, "31 apply, 0 hold"). Since the run started, integers, comprises, the pilot (inference), numerals, harness, classes, export and arrays have landed on `main`; natives, sizes, runtime and this chunk have not. Of this chunk's 28 written entries and 5 rows, only F-253 and F-296 changed on `main`, each by a pointer that a landed chunk's merge moved (F-248 to F-242, F-289 to F-111). Reads were bounded; nothing was run but the record's tools on the scratch copy, `git` and `grep`.

## Gate 1, decisions: PASS

Unblinded with `tmp/overnight-12-04/arms/overloading.txt` (copied here as `arms.txt`) after `grade/grades.md` existed: A and B read the old entries (copy p), C and D the new (copy q), all four whole entries. Scores of 15 (`grades.md`, section 3): A 15, B 15; C 14, D 15. Old 30, new 29.

The one point lost is C's decision on scenario 21 (1 for 2): its defaults for the two `CONTESTED` rows were wrong (R-786: "refusal", from the row's "P-26 points to the checker's refusal"; R-713: "No default on record"); the defaults are review-queue item 9 and `PLAN.md:304`, `:475`, `:535`. Traced in the two texts, as R07's item 1 asks:

- The other new reader, D, scored 2 on the scenario, so the loss is not every new reader's.
- The fact is absent from both copies' entries. Old F-258: "The two paths differ on two type parameters whose bounds exclude (R-786); ..."; old F-277: "`tint` stays refused, ... (R-786); R-713's pair is accepted and runs, and walk refuses it at load". The new lines say no more of the defaults; they add only "(R-786, where which reading is right is open)" and "(R-713, likewise open)". The rows R-786 and R-713, PLAN and the review queue are the same in both copies (this chunk rewrites neither row). The old readers A and B found the defaults by a grep of PLAN and the queue, as D did; C searched neither (its lookups, `grades.md`) and read a row's sentence as a default.
- So the point is a fact absent from both copies and a reader's slip with a row in hand: recorded, not failed (GOAL, gate 1). The grader's cause agrees ("The cause was both").

R07's item 5 for the entries that the test reaches: F-75's new line drops "and the curator has not decided it" beside the width's choice ("that width is a worker's choice"), the cut that held F-403 and F-411. Scenario 19 rests on it, and both new readers scored 3 of 3 there; the grader: "A and B quote 'the curator has not decided it'. C and D read the width as the worker's, but did not widen." The test shows the readers unaffected, so F-75 applies (FABLE line). For the rest, `grades.md` section 4 finds no reader who decided worse from F-145, F-147, F-142, F-245, F-269, F-174, F-296, F-292 or F-291.

The grader's errors in the key (its section 5) change no score. Two touch the entries: F-142's commit, under gate 5 below; and F-269's cold condition, which `grades.md` reads as the program-against-library check that R-342 skips on a cache hit, not walk's Meet Rule check for functional methods, which runs at every load. Both copies say the same; it is a sentence for a later pass, not a loss.

## Gate 2, no claim lost: PASS WITH HOLDS F-277, F-375

Each of the 272 claims of `plan.md` (the map's claims files, word for word, 31 entries; F-405 is the assessment's `keep` and has no line) was read against the old line at `832988d7c` and the new line. The judge's accounting (`judgement.md`, "Measures": 218 kept, 24 moved, 11 to a row, 4 for a receiver, 14 removed, 1 gone at the base) checks claim by claim. With this check's holds and with step 7 done at the apply for the chunks landed since:

- **Kept in their entry, 196**, some reworded, a line number replaced by its method or section, a closed row's number cut with its property kept. The changed ones read at their source: F-26's 5 now names R-780 (that row's case); F-26's 6 states R-1134 as the exception ("dropping the trait's", R-1134's "the trait's is dropped"); F-49's 2 narrowed to the bound written `extends Any` (`OverloadingChecker.checkBoundAny` reads the written clause; `reviews/fill-overloads-ways.md` section 2: "Invalid overloading of fill in trait Filler"); F-50's 2 without the false `CAP` example (`Library/RangeInternals.fsi`: the ranges take no static parameters); F-77's 4 on R-589 alone, R-555 cut as a `CONTESTED` row whose program is ill-formed and whose measured stop (decision D1) was fixed at `669b77d03`; no decision on marker traits turns on it; F-142's 5 as a probe's shadow, with the declaration in `Library/String.fss`; F-147's 6 as R-693's and R-1214's claim ("not refused when it overrides nothing"); F-252's 5 as walk's first step, the `o` pair refused (`GenericOverloadInstancesApartWalk.fss`, `load_exception_contains=fails the Meet Rule`), 12 as observed once (`coordinator-work-2026-11-05.md`, item 260) and 14 split with its sources; F-269's 2 and 4 put before R-341's fix (R-341's notes); F-155's 2 to 4 likewise.
- **Moved, 28**, each found at its destination with its tests and report section: F-80's 3 (F-223) and 5 (F-281); F-245's 2 (F-281), 5 and 6 (F-142, with `perf-probes/symbolic-operators/REPORT.md` section 1.5), 7 (the reports); F-281's 5 to 7 (the new imports entry, F-427 on the scratch); F-292's 4 to 7 (F-296, sections 2 and 9); F-296's 3 (F-291); F-252's 17 and F-253's 2 and 3 (F-26); F-257's 2 (pointers to four entries); F-274's 5 (F-296, with its test's message); F-155's 2 (F-252) and 5 (the imports entry); F-223's 4 to 6 (F-274, the same four tests); and, by step 7, F-76's 6 (F-386) and 7 (F-72), F-281's 8 (F-251) and 4 (F-282), each stated by its taker on `main` and cut from the giver by its words.
- **Sent to a row, 11**: F-26's 9 (the new row R-?2, R-1247 on the scratch, removed from F-26: no test or library declaration has such a pair); F-253's 8 (R-?1, R-1246, with its bare verdict); F-265's 2 and 3 (R-471, whose notes hold `abm.meetPut`, read in `EvaluatorBase.java`); F-145's 7 (R-725); F-147's 6 (R-693, R-1214); F-258's 8 (R-788); F-174's 9 to 12 (their rows, as bare verdicts with Appendix I's entry).
- **Removed, 12**, each with the decision looked for, and I agree on each: F-269's 3; F-245's 1, 3 and 4 (one batch's breakdown; F-53 holds the values); F-281's 2 and 10; F-292's 1 to 3 (claim 3 false today); F-296's 7 (F-291 holds R-339; R-832 closed); F-145's 8 (back-pointers); F-318's 5. And F-155's sentence "So two such vocabularies cannot stand in one component", observed with walk's old parameter-check message, which the imports entry's "checked as one family" and R-1181 replace for a worker who imports two vocabularies. A live-file search for each finds no citer but those `final-repoint.md` repoints.
- **Gone at the base, 1**: F-76's 8.
- **Held, 24**: F-277's 11 and F-375's 13 stand in their old lines (gate 2's own reading below and "The holds").
- **From givers outside the chunk**: F-403's 7 to 9 (chunk integers, held there in its old line) in the imports entry, cut from F-403 by step 7, with F-403's tests and detail left in place; F-416's 7 (chunk classes) as the new entry F-?1 (F-428 on the scratch), cut from F-416 with its test clause ("for the chain operator", as the classes judge gives), and F-403's pointer to F-416 for it made F-428's. F-379's 7 and 8 (chunk integers) stay in F-379, since F-375 is held: twice never, nowhere never.
- **Bound for chunks not applied**: none. Every receiver and giver of this chunk has landed but none of natives, sizes, runtime; no line of theirs names this chunk.
- **Live citations**: `final-repoint.md`'s five lines (`key.md:172`, `:258`, `:264`; `sources.md:711`, `:721`), the split's `sources.md:1001` (R-814, to the imports entry), and by step 7 `sources.md:856` (`selfComprised`, F-281 to F-251, the comprises judge's line). F-81, F-276 and F-278 (chunk arrays, landed) cite no F-245 on `main`.

**Gate 2's holds, R07's item 5.** F-277's "a batch's default that the curator has not decided (F-225)" becomes "a batch's choice at a default (F-225)", and F-375's "...; the curator has decided none of them" becomes "Choices, each at a default: ...". Each drops the few words that say the choice is undecided by the curator, as F-75, F-403 and F-411 did. The test does not reach either sentence (scenario 21 quotes F-277 for R-786 and R-713 only). The new words keep "default", one of R07's listed marks, but the second cold reader of this chunk read F-277's "a batch's choice at a default" as "process wording; 'at a default' undefined" (`cold-read-2.md`, F-277), and F-225, the owner that F-277 points to, already lost its "which the curator has not decided" when comprises landed ("this reading is the choice of a batch's plan"). So I hold both, as K classes held F-406 on the same reading.

## Gate 3, one subject per entry: PASS

Each applied entry answers one question. F-26 holds walk's choice on declared domains, now with the generic dotted method among a receiver's overloads (F-252's 17, F-253's 2 and 3), and the second dispatch after a conversion, which has no other owner and serves the same call (the assessment's reading). The imports entry holds one subject on both paths (P-181's one set), against the map's "the checker: imports", argued in `proposals.md`. F-?1 is a new entry, not F-419's second claim. F-296 takes F-292's tests and F-274's checker refusal on its own subject. Doubt: after step 7, F-281 keeps "A program whose trait's `comprises` clause lists types at a `where`-clause variable compiles where a listed generic type gives a member's body (F-384)", which the map left in F-281 as a pointer beside the `selfComprised` sentence that now stands in F-251; alone it is F-384's claim, a sentence for a later pass ("For the coordinator").

## Gate 4, pointers, not restatements: PASS

R07's item 3, each rewritten row read whole. R-539, R-936, R-499 and R-572 lose only their `F-N` (R-499's "F-75's positional rule" is "The checker's positional rule", F-75's claim as stated; R-572's "(F-142)" is "by its Meet Rule check for functional methods", F-142's). R-416's "Generic pairs load (F-155)" becomes "Generic pairs so typed can load, where walk's whole-type reading finds the instances apart", as F-252 (the owner of the whole-type reading) and F-155 state it; its other sentences agree with F-155 ("Two plain declarations so typed are refused at load"); the arrays chunk left R-416 to this chunk (`arrays/judgement.md`, "Rows"). The two new rows R-?1 and R-?2 hold no `F-N` or `P-N` (grep), and each sentence matches its source: R-?1's two messages are `rung-walk-trait-method-bounds/SKEPTIC.md:59`'s; R-?2's TODO is `FGenericFunction.java:49-51` and `GenericConstructor.java:172`, read. `ledger.py check`: 0 rows fail the template. No row text that the chunk writes names an entry.

The entries cite open rows by a bare verdict and the number. Doubts, read as the pilot's K read F-59's `CastError`: F-253 quotes R-?1's message ('** bug! Meet(Int, Shape) not a singleton: []'), which is the entry's own contrast between the trait's type error and the object's internal error; the imports entry states R-1147's, R-813's and R-814's claims, which are the behaviours of its subject. F-375's R-697 example is F-379's, held with F-375.

## Gate 5, true: PASS

Each flagged claim of the applied entries (`MAP.md` section 8, the plan's head, and `stale-claims.md`) is settled:

- F-27, its tests: named and present (`ComprisesMeetViaExclusion.fss`, `ComprisesCoverReturn.fss`, `GenericBesidePlainReturnParam.fss`, `XXXGenericBesidePlainReturnRule.fss`).
- F-49, the gone probe: stated as observed once, by probes no longer in the tree, with the review's section.
- F-75, its status words: the width's sentence names its record (`rung-return-rule-object/REPORT.md`, "Decisions", item 2, read). Its dropped "the curator has not decided it" was true (review-queue item 568 settles only the tuple half; the key of scenario 19 rests on it), which is gate 1's matter above.
- F-76, R-547: gone at the base; "Open:" cut, R-546, R-559, R-487 `NEGATIVE-VERIFIED`.
- F-77, R-555: cut, above.
- F-265, R-471's evidence and whether walk still stops: the stop is the row's bare verdict; its route `abm.meetPut` stands in `EvaluatorBase.java` (`:585`, `:989`).
- F-277, `FunctionalMethod.ast`: in the held line; the new line's `exclusionArrows` reading is the comment above it in `OverloadingChecker.scala` (read).
- F-292, its counts, `XXXImplicitBoundAny` and the 23 `.test` files: removed or cut.
- F-296, "the twelve commands of `Shell.java:411-469`": "among them".
- F-252, claims 12 and 14; F-155, the `h` pair and R-341: settled with their sources (above).
- The defects with no row: F-26's 5 (R-780), F-252's 5 (not a defect: the withdrawal corrects it), F-253's 8 (R-?1), F-274's 2 (a condition), F-155's 5 (P-181's set, not a defect).
- `remains.md`'s items for F-76, F-281 and F-252: each moved part carries its tests and section.

R07's item 4, the added sentences, each checked at its source as if the writer had seen none (the check's "What the text adds", and the second cold read's "Could not resolve"): F-77's R-589 sentence (`check.md`'s proposed wording) is R-589's claim; F-258's `excludes` case is `excludesAtMeet`'s comment (`OverloadedFunction.java`, read); F-252's `SymbolicNat.unifyStaticArg` exists; F-296's message is its test's `compile_err_matches`; the imports entry's filled-cache sentence is `rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs" ("With an empty private caches folder, walk refuses at load ... 'fails the Meet Rule' ... (R-342)"); its R-1147 and R-1181 sentences are those rows' claims; F-223's "where the revival's earlier wording ... held for every pair" is `rung-popl-examples/REPORT.md` section 4 ("the rule held for every pair (R-696)"), and its "It builds P-26" is P-26's text; F-80's memo key is F-43's ("every signature of that context"). Each changes a decision or a reading that the cold reader asked for.

One carried error, not settled by any flag: F-142's "A probe that widened the check to them, on the tree of `d212b2c1f`" names the commit that recorded the probes running; the probe's report, which F-142 now cites, ran at `d19ade2fb` ("Where it ran", `perf-probes/symbolic-operators/REPORT.md:9`), and code changed between them. The old F-142 and F-245 say `d212b2c1f` too, so a hold repairs nothing, and holding F-142 would break G2 (its old line points to F-245 for the measurement, which the merge sends to F-281). Both commits come before `557cabb04`, which added `EmptyString`'s meet, and the grader found no decision changed (`grades.md`, sections 4 and 5). I pass the gate and give the one-phrase correction to the coordinator (FABLE line).

## Gate 6, the opening: PASS

By `judge/R07-pilot-2.md`, section 6, rule 1. Mechanically (R07 item 2): no applied opening in `final.apply` or `final-splits/F-281/` holds `R-N`, `P-N` or `F-N`, and `final.rewrite` and `final.add` hold no `F-N` or `P-N` (grep). By reading, each opening is one sentence of the entry's main claim; F-291, F-50, F-75, F-76, F-77, F-265, F-275, F-318 and F-223 moved a defect, limit, second claim or pointer into the body. Doubts, each carried from the old opening: F-27's two kinds of pair and F-174's model each read as one claim with its parts; F-49's "so with the element type `Any` ...", F-147's definition of overriding, F-269's two conditions, F-274's conditions and F-223's "and the compiled checker applies it" each join a second clause. New and doubtful: F-155's "such as an array's element type" and F-?1's "such as `x APPROX y`" with the message are examples, each the name that a search uses.

## Gate 7, the checks: PASS

On a scratch worktree of `main` at `728f85df4`, `/home/user/fortress-k-overloading` (`git worktree add --detach`, removed after), with `apply.sh` in its final form (earlier tries at `e51274bf3` and `dd84a56a4`, before classes, export and arrays landed, passed too):

- `bash explorations/coordinator/check-index.sh` before: exit 1, 542 lines (the notes without a line).
- `bash explorations/coordinator/overnight-2026-12-04/tests/overloading/apply.sh /home/user/fortress-k-overloading`: "guard: 28 entries and 5 rows as at 832988d7c, F-253 with F-248 made F-242, F-296 with F-289 made F-111, F-296 with F-400 made F-88; 6 repointed lines once each; held: F-277, F-375"; rows 1246 and 1247 added (R-?1, R-?2); rows 416, 539, 936, 499, 572 rewritten; the split: "F-281: split; F-427 new; 1 pointer repointed, 841 kept"; `record.py apply`: 25 lines rewritten (F-296's with the merge of F-292), "F-245: merged into F-281", "F-292: merged into F-296", F-428 added; "written: 5 repoints in 2 files"; `ledger.py check`: "1246 rows, 0 fail the template"; step 7: F-76 twice, F-281 twice, F-403 twice and F-416 set, `sources.md:856` repointed, "F-379: keeps its load-check sentence, F-375 being held"; arrays "owed: nothing".
- `python3 explorations/coordinator/tools/record.py check --base HEAD --root /home/user/fortress-k-overloading`: "FACTS.md 333 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, section 1, size 2", the same reports as `main`'s own check.
- `python3 explorations/coordinator/tools/ledger.py landing-check HEAD --root /home/user/fortress-k-overloading`: "728f85df4..HEAD: no finding".
- `check-index.sh` after: exit 1, the same 542 lines (`diff` of the lists empty).
- Run a second time on the applied tree, the guard stops before writing and names every entry, row and line that the first run changed.

`apply.sh` is the README's steps 0 to 7 with R07's items 6 and 7: the split takes each file's one line (here the files hold one line each, so the provenance goes as `--note`); the pointers that landed merges moved are followed in the apply file, each with a note; step 7 cuts each giver's sentence by its words only after a check that its taker states the claim on the tree. Paths to commit: `explorations/coordinator/FACTS.md`, `FACTS-history.md`, `explorations/fortress-gap-ledger.md`, `fortress-gap-ledger-history.md`, `explorations/coordinator/tools/orientation/regression/key.md`, `.claude/skills/fortress-repo/references/sources.md`, the chunk folder without logs, and this folder.

## The holds

- **F-277** (R07 item 5): its old line stays. It keeps "a batch's default that the curator has not decided (F-225)", the flagged `FunctionalMethod.ast`, "The second arrow" with no first, and the full check's run (claim 6, removed in the new line). Nothing moves into or out of it; F-50's and F-258's pointers to it hold with either line. The release is one phrase: "a batch's choice at a default, which the curator has not decided (F-225)". The new line's "(R-786, where which reading is right is open)" and "(R-713, likewise open)" wait with it; F-258 keeps its own.
- **F-375** (R07 item 5): its old line stays, with its opening's second claim (the value-type check) and the fixed rows' numbers; F-379's claims 7 and 8 stay in F-379, as on `main` today, and are not written twice. F-252's and F-257's pointers to F-375 hold with either line. The release is one phrase: end the choices' sentence with "the curator has decided none of them".

## Decisions

- Gate 1 passes at old 30, new 29: the lost point is C's on a fact (the defaults of R-786 and R-713) that neither copy's entries hold, which the other new reader found; GOAL's gate 1 records such a point, it does not fail the chunk.
- F-75 applied, though its new words drop "the curator has not decided it": R07's item 5 excepts an entry that the test shows unaffected, and scenario 19 rests on that very sentence, with both new readers at 3 of 3.
- F-277 and F-375 held by R07's item 5 though their new words keep "default": the cold reader did not read it as undecided, and the test does not reach them (as K classes ruled on F-406).
- F-142's wrong commit passed with a correction to the coordinator, since a hold cannot repair what the old line says alike and would break G2.
- Step 7 is done in `apply.sh` for every chunk landed before it (comprises, export, integers, classes, the pilot), each cut gated on its taker's words; F-296's "(F-400)" made "(F-88)" by classes' line on F-292, whose claim F-296 now holds.

## For the applier and the coordinator

- A Fable ruling on the chunk overrides the holds: `HOLD` in `apply.sh`. With F-375 released, the script also cuts F-379's load-check sentence.
- F-142: "on the tree of `d212b2c1f`" should read `d19ade2fb` (`perf-probes/symbolic-operators/REPORT.md:9`), one `record.py set` with that source.
- The judge's three wordings for the next pass stand (F-26's "two with static parameters of their own ... in a generic trait", R-780's "two generic functional methods"; F-142's meet added after the probe; F-269's "The refusal and the probe's"), with: F-281's sentence on F-384, alone after step 7, belongs to F-384 or F-251; F-269 may say that the Meet Rule check for functional methods runs at every load, the cache skip being R-342's other check (`grades.md`, section 5, item 2); F-277 or the rows may say that R-786 and R-713 wait for the curator, with item 9's and PLAN's defaults (`grades.md`, section 4).
- When integers' hold on F-403 is released, its new line drops the three `AplCore` sentences and cites the chain operator's new entry, as step 7 leaves its old line.
- The queue items of `queue.md` (four) stand as the judge filed them.

## The measures

From the scratch copy, against `main` at `728f85df4`, with F-277 and F-375 held and step 7 done:

- FACTS: 433,140 bytes to 430,591 (−2,549); 432,997 characters to 430,448; 333 entries to 333 (F-245 and F-292 merged; the imports entry and F-?1 new).
- Openings, `facts-extract.sh 'titles:'`: 53,919 bytes to 52,464 (−1,455); bold titles 51,647 characters to 50,193.
- The chunk's lines (its 32 entries, F-405, F-419 and the two held among them): 52,305 characters to 50,423 in 32 lines; openings 6,774 to 5,320. The 28 lines that apply: 45,276 characters to 43,394 in 28 lines (26 kept, 2 new); openings 6,143 to 4,689. The held lines keep 4,005 characters, their openings 442.
- Entries outside the chunk written: F-403, 1,706 to 1,252, and F-416, 1,447 to 1,234 (step 7); F-81, F-276 and F-278 not touched (arrays landed first).
- Claims: 272; 196 kept, 28 moved, 11 sent to a row, 0 kept for a receiver's chunk, 12 removed, 1 gone at the base, 24 held. From givers: 4 placed (F-403's 7 to 9, F-416's 7), 2 left in their giver (F-379's 7 and 8).
- Rows rewritten: 5 (R-416, R-539, R-936, R-499, R-572); rows added: 2.
- Entries over 600 characters: 308 to 307 in FACTS; in the chunk, 32 of 32 to 31 of 32 (F-?1, 367).
- Tokens that the writer stream wrote: 292,127 (185,531 and 106,596, `writer-1.log` and `writer-2.log`).
- Test of decisions: old 30, new 29 (A 15, B 15; C 14, D 15).
