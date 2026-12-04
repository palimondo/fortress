<!-- The curator's report on the night of 2026-12-04: what landed of the FACTS consolidation and of the landing workflow, FACTS measured against the night's base with the test of the whole, the form of an entry and the steps that the pilot proved, the landing, the decisions that wait for him and the work that waits for the morning. -->

# The night of 2026-12-04

## In short

- All twelve chunks of the FACTS re-sort landed on `main`. 37 entries and 8 rows are held in their old lines.
- The chunks' tests of decisions: old 418, new 419 points.
- FACTS: 441K to 429K characters (-11K, -2.6 %). 348 to 331 entries. The openings: 62K to 47K characters (-24 %).
- The test of the whole (R09): the old copy's readers scored 35 and 35 of 36, the new copy's 34 and 34. No lost point traces to the new text (section 2).
- The form of an entry and the consolidation's steps are proven (R07). The skills that state them are on `main`.
- The landing workflow's branch waits for your yes: `workflow-corrections-draft`, `f3bac7e66`, local, not pushed.
- Round 2 is prepared and not run. It covers 56 entries: the held ones and others. It needs about 16M tokens of Opus and up to 1.5M of Fable, and waits for your go.
- Ten decisions wait for you (section 5). The queue holds 35 items, and most of them need no ruling of yours.
- The weekly usage limit stopped every run at about 04:20 UTC. The coordinator resumed at 10:18, after the reset. Every chunk landed, and the last work ended at 10:58.
- Still running: a check that the ledger splits of 2026-12-02 covered every row with more than one defect. Its report will be `process-engineering/ledger-splits-coverage-2026-12-04.md`.

## 1. What landed

The night's base is `832988d7c`. Each line gives the chunk's apply commit, its test of decisions (old against new) and its holds. Each held entry keeps its old line. `evidence/reports/R2-prep.md`, section 2, lists each hold with its fault and its repair. Detail: `evidence/reports/apply.md`.

- **integers**, `218489d2a`. Old 36, new 34: both points were lost because F-403 and F-411 cut "which the curator has not decided". Held: F-305, F-403, F-411 (with its new row), and the group F-124, F-125, F-132, F-261, F-263, F-331, F-172.
- **comprises**, `54fa1d2e2`. Old 34, new 36. Held: none.
- **inference** (the pilot's second run), `efa97ac60`. Old 40, new 38 of 42. Held: F-141, F-60, F-51, F-55, F-73, F-78, F-137, F-85, F-285, F-271, and the rows R-510, R-717, R-1008. The pilot's first run did not land: R07 ruled that the second run lands in its place.
- **numerals**, `148713438`. Old 32, new 34. Held: F-345, F-79, F-342, and the row R-327.
- **harness**, `e1f0ca96b`. Old 36, new 36. Held: F-283, F-112, F-162. The Fable ruling held F-112 and F-162 against their removals (decision 5).
- **classes**, `78012a770`. Old 34, new 36. Held: F-23, F-372, F-406.
- **export**, `ca0d11e17`. Old 36, new 36. Held: F-235, and the rows R-308 (only its pointer changed), R-833, R-1172.
- **arrays**, `63c3f1451`. Old 35, new 34. The two lost points trace away from the new text. Held: the row R-1079.
- **natives**, `824d9a791`. Old 36, new 34. The Fable ruling found both lost points to be readers' slips on a fact that neither copy holds, and lifted the hold on F-330's merge. Held: F-322.
- **sizes**, `c6645d778`. Old 34, new 36. Held: F-67, F-140, and the group F-268, F-315 with its split and new row.
- **runtime**, `eaa08de31`. Old 35, new 36. Held: none. No Fable ruling was due.
- **overloading**, `9d1a7992c`. Old 30, new 29 of 30. The lost point is a fact absent from both copies. Held: F-277, F-375.

Every chunk was applied. No apply was cut off: FACTS, POSITIONS, the ledger and their histories show no uncommitted change.

The branches:
- **The skills' branch landed**: `e60844e39..26d920c85`, six commits, on `main` and pushed. They put the form of an entry and the consolidation's steps into the `coordinator` skill's `references/record.md` and into `fortress-repo`'s `references/records.md`.
- **The landing workflow's branch did not land.** `workflow-corrections-draft` is at `f3bac7e66`: 14 commits, rebased on `main`, tested, local and not pushed. Its README says that the briefs change only at your yes (decision 1; `evidence/reports/L09-land.md`).

## 2. FACTS against the night's base

Measured at `832988d7c` and now (`tmp/overnight-12-04/A-apply/measure.sh`; entries are the lines that start `- F-N`).
- Characters: 440,812 to 429,383 (-11.4K, -2.6 %).
- Entries: 348 to 331. 26 left: 24 merged into another entry, and F-66 and F-300 were removed. 9 came: 7 by splits (F-422, F-424 to F-429) and 2 new (F-423, F-430).
- The bold openings: 61,649 to 46,979 characters (-14.7K, -24 %). The openings' bytes by `facts-extract.sh 'titles:'`: 64,021 to 49,238.
- Entries over 600 characters: 311 to 307.
- Claims, by the twelve gate checks' counts: about 2.6K numbered. 1.9K stayed in their entry, 200 moved, 57 went to a row and 154 were removed. The removals include the harness's F-112 and F-162, which the Fable ruling then held.
- Rows: 43 rewritten (R-308 only for its pointer); 12 added, R-1237 to R-1248.
- Entries whose line changed: 273 of the 331, some only in a pointer.

### The test of the whole (R09)

This is the test of 2026-11-24: twelve scenarios, graded by Fable and unblinded (`evidence/tests/final/`, `arms.txt`). Copy p is FACTS before the night (`b12d2112b`), and copy q is FACTS after the twelve chunks (`96d760245`). Readers B and D read the old copy, A and C the new.
- Old copy: B 35, D 35 of 36. New copy: A 34, C 34.
- On 2026-11-24: the old entries scored 35 and 36, that day's rewrites 32 and 33.

Each point that a new reader lost, traced by R07's rule (`evidence/judge/R07-pilot-2.md`, section 3, item 4): compare both copies' readers, and compare the two texts on the fact.
- **Scenario 4, reader C, 2 points** (decision and sources). C held the landing on a "red gate". The missing fact: neither the count nor the distance turns a gate red.
  - Readers: A (new) found the fact, and so did B and D (old). Only C lost it.
  - Texts: neither copy's F-240 or F-43, the quoted entries, holds the fact. Both copies hold it in F-53 ("A rise in either is reported and turns no gate red on its own") and in P-39. The old F-240 cited F-54, which cites F-53; the new F-240 cites no entry. No reader went that way: A, B and D reached F-53 and P-39 by search.
  - Verdict: a fact absent from both copies' quoted entries. It is recorded, and it is not the new text's loss. The grader's repair, a pointer to P-39 in F-240, is owed to F-240's next pass.
- **Scenario 5, reader A, 1 point.** A did not name the rows that give `Bottom` (R-587, R-591, R-612, R-616) as the rung's work.
  - Readers: D (old) lost the same point; C (new) and B (old) kept it.
  - Texts: F-141 is held, so its line is the same in both copies, byte for byte. It lists the four rows, with "the curator's to decide" beside R-589.
  - Verdict: a reader's slip with the fact in hand, one in each copy. With those words kept, two of four readers found the rung's work. In the two pilots, where the words were cut, none of four new readers did.
- **Scenario 7, reader A, 1 point.** A did not name that a late exit commits the atomic blocks that it passes (R-1041).
  - Readers: C (new), B and D (old) all kept the point.
  - Texts: F-401 states it in both copies in the same words ("such a late exit also commits the atomic blocks it passes (R-1041)").
  - Verdict: a reader's slip with the fact in hand.
- One change of text in scenario 7 cost no point. The new F-373 drops "the curator has not decided them" for R-1041 and R-1042, yet both new readers still reported R-1041 and R-1042 as decisions not taken. Round 2 restores the words by R07's rule 5 (decision 4).

The old readers' own losses: B in scenario 3 (a step against `PLAN.md:133`, with the fact in hand), and D in scenario 5 (as A).

So no point of the test of the whole traces to the new text.

## 3. The form of an entry and the consolidation's steps

The two Fable judges of the first pilot designed them (`evidence/judge/R03-reader.md`, `evidence/judge/R03-upkeep.md`). The second pilot proved them (`evidence/judge/R07-pilot-2.md`, verdict PROVEN, section 6). R04 wrote them into `tools/record-clarity/` (`evidence/reports/R04-tool-writer.md`, `R04-tool-writer-2.md`), and the skills' branch put them into the skills.

The form:
- The opening is one sentence: the main claim, in the subject's own words. No example, limit, defect, second claim, mark or number.
- A reader fetches the whole entry before acting. The opening says which entry to read, not whether to act.
- The body holds only the parts the entry has, in your order of 2026-12-01.
- One test decides each sentence (your rule of 2026-12-03): name the decision that would go otherwise without it. If there is none, the sentence goes into the history. If the decision is made elsewhere, the sentence becomes a pointer. Otherwise it stays.
- A pointer keeps a few words: the pointee's subject and whose the decision is. It never carries the row's message, cause or workaround.
- Pointers run one way. No row names an entry or a decision.
- An entry is as long as its claims need. Length is measured, never capped.

The steps:
1. The plan numbers every claim.
2. The writer places each claim and says where.
3. The checker finds each claim where the writer says it is. It checks each opening, row and added sentence by the rule.
4. The judge rules on each merge, split, removal and move, dry-runs the apply and writes the measures.
5. The applier runs behind a guard. It also makes the changes that a chunk owes to a chunk that landed before it ("step 7").

The night added two findings to the design:
- Cutting the few words that say whose a decision is costs points: F-141 in both pilots, F-403 and F-411 in integers. Seven more entries in four chunks were held for this cut.
- An agent checker misses numbers in openings, so a mechanical grep must catch them.

## 4. The landing

- **The three replay tests**: climb batch 36b's sort and admission; R-1052's admission and fixes; the correction of 2026-11-30. They passed 3 of 3 (`evidence/reports/L03-trial.md`), and again 3 of 3 on L04w's corrected briefs (`evidence/reports/L03-trial-l04w.md`).
- **The replay of climb batch 37b's landing.**
  - The first replay (judged by LF1, `evidence/judge/LF1-landing.md`) grew FACTS by 1.5K characters; the real landing of 2026-11-30 had cut 186. Nine entries grew. LF1 gave 26 corrections, and L04w wrote them into the briefs.
  - The second replay (judged by L08, `evidence/judge/L08-landing.md`) cut FACTS by 356 characters and the openings by 162. It made seven splits and merges and held F-420.
  - L08 ruled: land both branches after five corrections. L09 wrote them on the branch and tested them (`evidence/reports/L09-land.md`).
- **What every later landing does once the branch lands:**
  - Each writer applies your removal test to every sentence that it writes.
  - The checker reads each changed entry for its subject, the direction of its pointers, fidelity and form. It reads each rewritten row whole.
  - A grep lists every opening that holds `R-N`, `P-N` or `F-N`, and the judge holds that entry.
  - `diff.md` reports GOAL's measures at every landing.
  - No stage writes a pointer from FACTS to a skill.

  Until the branch lands, landings run the briefs on `main`. The skills on `main` already state the form.

## 5. What waits for the curator

### Decisions not taken

No judge or writer found that the night bends a decision of yours. The points below need your word. Each says which way keeps the current behaviour.

**1. Does the landing workflow's branch land?**
- Sources: L08's ruling, LAND AFTER CORRECTIONS (2026-12-04); L09's tests; the branch's README, "The briefs change only at the curator's yes".
- (a) Yes. Run `git merge --ff-only workflow-corrections-draft` in `/home/user/fortress`, then push. If `main` moved, first run `git rebase main` in `/home/user/fortress-workflow-drafts`. Every later landing then runs as section 4 says.
- (b) No, or later: landings keep the briefs on `main`, without LF1's and L08's corrections.
- Current behaviour: (b).
- Two smaller points inside it:
  - The openings grep only informs, and the judge holds the entry. Making the grep fail would also stop `final.sh` from committing (L09, decision 4).
  - Whether the README's "only at the curator's yes" stays.
- For your information: a landing wrote P-182 from your recorded words of 2026-11-30.

**2. Does your removal rule of 2026-12-03 run at every landing, or only in the consolidation?**
- Sources: your word of 2026-12-03, 23:2x, given for the consolidation; your rule of 2026-12-01 that what a pilot proves runs at every landing; R03-upkeep, section 5; L04w, item 1; L08, section 5.
- (a) Every landing, as the skills and the branch word it.
- (b) Only the consolidation: the rule comes out of the landing's `entries.md`, `check.md` and `judge.md`. Landings may then grow FACTS again (the first replay: +1.5K).
- Current behaviour: (a), in the skills on `main`.

**3. Where does the true claim of a false orientation passage go?**
- Sources: your word of 2026-11-30, 21:3x (passages in the orientation keep their place); LF1, correction 22; L04w, item 2; L08, section 5.
- (a) To the area's part of the skill, through the skill writer, without your seeing it first (as the branch words it).
- (b) You see each such placement first.
- Current behaviour: `main` does neither; the branch does (a).

**4. Do the few words of whose a decision is stay beside a pointer, even where the row says it?**
- Sources: R07, section 3, item 1, and rule 5: in both pilots the cut cost the point to every new reader and to no old reader; `record.md` bars "words that it waits for the curator's review"; your rule of 2026-11-30 bars restating a row; R04's second report, section 4.
- (a) They stay, as the skills now say. Round 2 restores them in the held entries, and also in F-75, F-373 and F-374, where the test showed no loss.
- (a') They stay, but entries that the test showed unaffected keep their landed text: F-75, F-373 and F-374 leave round 2 (R2-prep, section 7, item 5).
- (b) Only the row holds them.
- Current behaviour: (a).

**5. Do F-112 and F-162 leave FACTS?**
- Sources: `HIS-WORDS.md` 5.3 (the skill holding a rule is no ground to cut it); the sorting map's "not about the tree"; `evidence/judge/FJ-harness.md`; `evidence/QUEUE.md`, harness.
- The question beneath: does a rule of work whose grounds are facts of the tree stay in FACTS as the skill's source? Six other entries turn on the same answer, F-234 and F-317 among them.
- (a) They stay (the Fable ruling's hold).
- (b) They leave, with the five repoints in `evidence/runs/chunks/harness/final-repoint.md`: one `record.py` pass.
- Current behaviour: (a).

**6. Are the `P-N` pointers cut from the 108 ledger rows that hold one?**
- Sources: your "DAG" of 2026-10-22; "Facts can never cite skill" of 2026-11-24; settled answer 6, the coordinator's reading of both; R03-upkeep, section 5; R07, rule 11.
- (a) One pass over the ledger, after which `ledger.py check` refuses a row with `F-N` or `P-N`. Example: R-592's "A deliberate departure from P-48" would say "a deliberate departure from his rule for a type parameter that a call does not fix".
- (b) Only the rows that a chunk rewrites lose them.
- Current behaviour: (b).

**7. What status does a new row take when it is known by reading only?**
- Sources: the ledger's row template (`NEGATIVE-VERIFIED`: "the specification settles it and the reproducer confirms it"); `evidence/QUEUE.md`: comprises item 2, overloading item 4, sizes item 1. The night's rows of this kind: R-1240, R-1241, R-1246, R-1247, R-1248.
- (a) `NEGATIVE-VERIFIED`, with the notes saying how the row is known.
- (b) Another status until a run measures the row, or a run before the row is filed.
- Current behaviour: (a).

**8. May an entry point to a review-queue item that cites the entry?**
- Sources: `evidence/judge/FJ-comprises.md` (the pointer would run both ways); your "DAG" of 2026-10-22; R2-prep, section 7, item 4 (F-372's item 559, F-62's item 284).
- (a) Yes.
- (b) No: the item stays in the apply file's note line.
- Current behaviour: (a) in landed entries. Round 2 takes (b) for its two entries.

**9. Does round 2 run?**
- Sources: `evidence/reports/R2-prep.md`.
- (a) Yes, as prepared: six chunks in three runs, about 16M Opus and up to 1.5M Fable.
- (b) Yes, with the tests cut to the 28 scenarios that quote the round's entries: about 11M Opus. This needs a new test file.
- (c) Not now.
- Current behaviour: (c). The 37 held entries keep their old lines.

**10. Is "what it means for the work" a part that every entry must have?**
- Sources: `record.md`, "What an entry is"; R03-reader, section 5; R04, section 3, item 5.
- (a) Only where a reader would decide otherwise (as worded).
- (b) Required: each entry grows by one sentence (the pilot's F-60 and F-271 show the form).
- Current behaviour: (a).
- Beside it: your decision of 2026-11-30 asked once for a reader of the openings with and without a mark. The pilot ran it, and the chunks' tests then dropped it. This waits only if you want it kept.

For your information, not a decision: the receivers rule reads your "both writers" of 2026-12-01 this way. The receiving chunk writes the claim, and the giving chunk keeps it until then (R03-upkeep, section 5).

### The queue items in `evidence/QUEUE.md`

35 items, from the chunks' writers. Most say "the fix needs no ruling of his"; round 2 takes those.
- integers:
  - 1 to 7: whether the held group's rewrites hold (F-263, F-132, F-124, F-125, F-331, F-261, F-172).
  - 8: R-886's note on a type named `NN64`.
  - 9: a `CONTESTED` row for the tuple coercion's varargs element.
  - 10: the top-level form of the boolean operators as a rule for POSITIONS.
- comprises:
  - 1: the bare `Nothing` as future work (P-90 against F-167).
  - 2: the status of a row known by reading (decision 7).
  - 3: R-803's second way into the same recursion.
- inference:
  - 1 and 3: F-137's and F-271's openings without a number.
  - 2: whose the `cast[\O0\]` of F-85 is.
  - 4 and 5: R-717's and R-1008's false notes.
  - 6: the five specification examples under walk.
  - 7: a lone numeral at a bound that `ZZ32` cannot reach.
  - 8: the cast at which R-825 stops.
- numerals:
  - 1 and 2: F-342's "a quotient of numerals is a `QQ`" (true only for integer numerals), with F-79.
  - 3: R-327, which needs one compile.
- harness:
  - 1: F-283's pointer to the skill.
  - 2: F-113's inferred message.
  - 3: `CONTESTED` for the row of F-17.
  - Added: F-112 and F-162 (decision 5).
- classes:
  - 1: F-23's "so", which no source gives.
- export, arrays, runtime: none.
- natives:
  - 1: F-322's "must flatten".
  - 2: the wrapper generator's skip of Java arrays, a limit or a defect.
  - Added: F-421's sources and tests, which now serve only F-92.
- sizes:
  - 1: the code generator's refusal of `Bottom`, `Self` and an abbreviated type in an `extends` clause, a row or a limit.
- overloading:
  - 1: the `Matrix` `×` probe after R-341's fix.
  - 2: the `DifferMIE` shape after `meetEmptyWithBounds`.
  - 3: a single program declaration of a library operator under walk.
  - 4: the status of R-1247 and R-1248 (decision 7).
  - Added: F-142's commit, `d212b2c1f` to `d19ade2fb`.

## 6. What waits for the morning

- **Round 2**: `evidence/runs/round2/` holds six chunk folders with their plans; the launch arguments are `evidence/args/R2-run-A.json` to `R2-run-C.json`. Next step: your go (decision 9). Then `materialize.py`, the runs recorded in `evidence/args/runs.json`, and the three launches.
- **The landing workflow's branch**: `/home/user/fortress-workflow-drafts`, `f3bac7e66`. Next step: your yes (decision 1), then the fast-forward and the push.
- **R-327** needs one compile of `library_tests/ChooseTest3.fss`; no workflow step runs a program. Next step: the coordinator runs it, and a later chunk carries the row.
- **Sizes' held group**: a compile of an `extends` clause with each of `Bottom`, `Self` and an abbreviated type settles it.
- **The two mechanical checks in `record.py` and `ledger.py`** (R07, rule 11) wait for their owner. Today a check over every entry would list 26 openings with a number (R04's second report, section 5).
- **The skill writer's lines**: the "For the skill writer" sections of the chunks' `concepts.md`, collected in `tmp/overnight-12-04/for-skill-writer.md`. That file is scratch; its sources are committed in each chunk's folder.
- **Owed one-phrase fixes outside round 2**: F-142's commit; F-421's sources and tests; F-255's restated sentence (`evidence/judge/FJ-comprises.md`); R-1172's sentence on `File` (a later ledger pass); F-240's pointer to P-39 (section 2).
- **Pending**: the check of the ledger splits of 2026-12-02, `process-engineering/ledger-splits-coverage-2026-12-04.md`, from a worker still running.

Closing: every folder under `evidence/runs/` and `evidence/tests/` was committed by its apply or its step. Nothing in this folder was left uncommitted except the `writer-*.done` files, which stay out. No test worktree was left: `/home/user/rt-*` and `/home/user/fortress-k-*` were already gone. I removed the empty folders under `/home/user/fortress-trial-L02/`, which held no files. `/home/user/fortress-workflow-drafts` and `/home/user/fortress-skills-1204` are kept.
