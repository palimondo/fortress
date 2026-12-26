<!-- The judgement of the re-sort's chunk "step" of FACTS (F-489, F-491, F-497, F-498, F-502, F-519), 2026-12-25, after the second cold read: the verdict on each entry with the source checked; 5 apply, F-498 held for one sentence on whose a decision is; the trial on a scratch copy, the measures, what the record landings had left in these entries, and what waits on the applier. -->

# Chunk "step": judgement

Base: the six lines of FACTS are the same at `686e65dc2a`, the plan's commit, and at `c2b0374e03`, `main`'s head now. I read the code at that head. The short names of the sources are those of `proposals.md`. Nothing was compiled or run.

**Verdicts: 5 apply, 1 hold.** `final.apply` is `proposals.apply` without the block of F-498. Each entry stands alone: no merge, split, removal, new entry or row. I read each sentence of the fix round at its source, as if its wording had none yet.

**F-502 and F-519 wait for the landing of climb batch 46.** Their texts describe the code of that batch (`d51a5be512`, `d53c2829b9`). It is on `main`, but no gate has passed it yet, and `d53c2829b9` can still drop out alone. See "For the coordinator".

## Each entry

- **F-489: apply.** All three failures of the check are settled. The pairs ran with and without a patch that removes the cost (MC, section 3: `notx`, `cc`). The task object is said of a split of the product that does not fork, which F-507 holds. F1 has the first change "with a smaller block" (UP, section 2, and `matrix-leaf.patch`). The shares by the innermost frame now add up to 97 and 98 %, and each is MC's, section 4. The split on F1 is S3's and SH's, section 7: the product 66.2, 54.6, 54.7 and 49.9 %, the store 29.7, 27.7, 23.3 and 23.0, the boxes 19.3, 16.4, 29.1 and 24.5. It changes a decision: PLAN takes 10 and 15 % for what an unboxing can remove. The removal of C10 passes, since the shares say it. What P-186, P-193 and the pointing entries take is still there.
- **F-491: apply.** The gate has compiled and run the three at each landing since climb batch 41 and only reports them (the `# microgpt-compiled` lines of the summaries; `mg-compiled.sh`, its header). That every value equals walk's: `reviews/batch-41-review.md`, the section named, and the line for the gradient is its greatest difference from the reference (`MicroGptFlatQuick.fss`). 40, 40, 14 and the runs at four threads: BM, sections 2 and 3. The three sentences on the gate are about the revival's own tool, and `gate.md` and `interpreter.md` do not have them, so they stay until the skill does. The removal of the four fixes passes: F-490, F-474, F-492 and F-493 hold them, and no live line cites F-491 for them.
- **F-497: apply.** The one failure is settled. "From nothing seen to 68 % off the step, the store included" holds: S2's option against F1 has mixed signs in both programs at one thread, and S3's Java product takes 68.2 % off C4's. The three semantics are now said for both stores: US, section 3; D3, section 4.4. The sessions: S2, S3 and SH, section 1, each pair. The lower medians with plain access: S3's first table, in all four columns. The keying: the array review, 1g. F1's seven patches: UP, section 2; the tree's leaf, 16 in each dimension: `Library/FortressLibrary.fss` at `b8fccfd90d`. The removal of C8 passes, and its two live lines now have new words in `final-repoint.md`.
- **F-498: hold,** for one sentence, which came from a wording of `check.md`. The rest holds at S3, sections 1 and 2, and D3, section 4.1.
  - The entry says that each call of `get` or `put` still asks the question, by one load of a count of the live transactions. Then: "This is the coordinator's determination, told to the curator, who did not object."
  - What he was told at 22:00 UTC on 2026-12-13 is determination 3b: the question once for each method, and plain access outside a transaction (D3, section 1; review-queue-history, item 661).
  - That the question is asked at each call, and not once at the caller's entry, is a default of the coordinator's that was never put to him. Review-queue item 687 says so: "this one never did". The item is open.
  - The count came later still. It is a design of document 3, from its revision of 23:28 UTC that day (`e29e8afd38`).
  - So a worker would take an open question for one that the curator let pass. Whose a decision is, is what the re-sort's rule keeps. The old text errs the other way: it calls the whole a choice of the curator's to decide. `queue.md` has the sentence that sets it right.
  - No applied entry needs the new text: F-497 cites F-498 for the 11 to 14 %, which the old text has.
- **F-502: apply.** The comment is in no file of `ProjectFortress/` now, and `d53c2829b9` took its lines. The removal of boxes: live at `26718e298b`, commented out at `712a2969aa`, and so today (`DefUseChains.optimize`). The inlining follows only `fortress/CompilerBuiltin` and `fortress/CompilerLibrary` (`Inlining`). The one run: SH, section 3. The appendix: `future.tex`, its item on note 82, word for word. What was read and what was only searched: UP, section 5. P-191's three traces and P-192's note are all there.
- **F-519: apply.** I read the eleven places in the code and searched for a twelfth by the names of the payload classes and of the number types: none on the compiled path. `NativeTypes` has two lists of rows of its own, and no test compares two of the places. The rows that differ: `NamingCzar` has the prelude's `NN32`, `NN64`, `ZZ32Vector` and `StringVector`, `runtimeSystem/Naming` has `Vector` with `FVector`, and no such class is in `runtimeValues`. The emitters' bare name: `CoercionDesugarer.foldsTo` asks for one of three library apis first. The two further files: `equalityRule.sEquiv`, and `LibraryNames.numberObjectClass`, whose default is `FortressLibrary`; `e143d45f00` edited both. The index of a varargs argument: `CodeGen.emitVarargsArray`. The removal of walk's copy passes, since `javaFor` is gone.

## Small points that stay

None changes what a worker does, so none holds its entry. They are for whoever next edits these entries.

- F-489: the 16 and 2 % of the lookup count each sample that has `RTHelpers.loadClosureClass` anywhere on its stack, not only innermost (MC, section 4). The old text said the same.
- F-489: "which boxes C2 removes" stands beside the programs C4 and C5. "The JVM's compiler C2" would settle it, until the skill has the word.
- F-497: the opening has one exception, C5 at four threads in one session. The body gives it.
- F-502: the inlining stopped because it looks for the prelude's jars at a relative path, not because of the class. The conclusion rests on what the code shows, not on that run.
- F-519: "also needs" is not a whole list. A new integer type needs its range too, in `Naming.integerRange`, which `foldsTo` asks.
- F-519: that the one table is not built stands in the skill, not in the entry. The second reader stumbled there.

## Repoints, queue and concepts

No row changes, so no `final.rewrite`, `final.add` or `final-splits/`. `final-repoint.md` holds the lines of `repoint.md` for F-497, F-502 and F-519. I read each cited line: its words and numbers are right today. The two lines for F-498 stay out with it (`pages/arrays-in-fortress.html:1401`; F-517's words on it). `queue.md` holds one item, F-498. `proposals.md` writes no question for the curator. `concepts.md`: I added one line for the skill writer, on P-193, which stopped the second reader.

## The mechanical checks and the trial

- An opening that holds `R-N`, `P-N` or `F-N`: none printed. A row that names an entry or a decision: no row files. A line number in an applied line: none.
- `clean.txt` and `proposals.apply` hold the same six lines, and `final.apply` five of them, letter for letter.
- On a scratch copy of FACTS, POSITIONS, the ledger and their histories at `c2b0374e03`, the rest of the tree linked in, with `--root`: `ledger-clarity/apply.py`, "0 changes"; `record.py apply final.apply`, exit 0, five entries "rewritten"; `record.py check`, and with `--base HEAD`, "FACTS.md 523 entries, POSITIONS.md 136 entries; 0 failures", with the reports that it gave before (from 125, section 2, size 2). Each of the five lines stood in the copy letter for letter, and every other line was unchanged. The copy is deleted, and `md5sum` shows the six files of `main` unchanged.

## Measures

- **Entries:** 6 old, 6 new, of which F-498 stays old.
- **Characters:** 17,743 old, 16,915 new. **Openings:** 1,069 old, 887 new.
- **Claims** (62 in `plan.md`): 51 kept in their entry, many corrected or shortened; 0 moved; 0 sent to a row; 0 kept for a receiver's chunk; 3 removed whole (F-489's C10, F-497's C8, F-519's C7, which is false now); 8 held (F-498's). Of kept claims, a part is removed from F-489's C3 and C9, F-491's C4 and F-497's C2.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 6 old, 6 new.
- **Tokens that the writer stream wrote:** 319,665 (`writer-1.log`) and 63,023 (`writer-2.log`, context 382,688).
- **Each entry's length**, in characters. "Check" is the checker's table, on the text before the fix round. The last column is `wc -c` of the new line with its newline.

| Entry | Old | Check | Final | Opening old | Opening final | `wc -c` |
|---|---|---|---|---|---|---|
| F-489 | 3,965 | 3,423 | 3,627 | 169 | 108 | 3,628 |
| F-491 | 1,995 | 1,344 | 1,496 | 142 | 126 | 1,497 |
| F-497 | 3,838 | 3,637 | 4,064 | 258 | 151 | 4,069 |
| F-498 | 1,665 | 1,990 | held: 1,665 (the new text 2,114) | 195 | 195 (155) | |
| F-502 | 2,649 | 2,740 | 2,920 | 190 | 192 | 2,921 |
| F-519 | 3,631 | 3,190 | 3,143 | 115 | 115 | 3,144 |
| Total | 17,743 | 16,324 | 16,915 | 1,069 | 887 | |

## For the coordinator

- **What this run found that the record landings had left.** Beside the line numbers and the machine lines, each of the six has a fault of meaning in FACTS today. I read each at its source.
  - F-489: shares of a past commit that read as the tree's, though the lookup and the task objects are gone and the recursion is cut short.
  - F-491: "observed once each", false since the gate runs the three; a limit on four threads that later runs had lifted; and three of its four reports, which show some of the programs stopped at their walls.
  - F-497: "a `double[]` store gains only with unboxed arithmetic", more than was measured.
  - F-498: a decision given whole to the curator, of which one part is the coordinator's determination by now.
  - F-502: two sentences that contradict each other on whether the optimizer removes boxes.
  - F-519: "None of the eleven live places reads another", and "a size's `ZZ32`", both wrong in the code.
  - Two more were made false by climb batch 46 alone, whose record is not written yet: F-519's twelve places, and F-502's comment in the present tense. They are no fault of a landing.
- **F-498 needs one sentence, not a decision.** The sources settle it (`queue.md`).
- **F-502 and F-519, at the landing of climb batch 46.** Apply them with or after its record, if both `d51a5be512` and `d53c2829b9` land. If `d53c2829b9` drops out, F-502's comment stands in `CodeGen` again. The record writer has the probe's note on F-519 (`perf-probes/native-node/REPORT.md`, section 8), which names the foreign tables and walk's copy but not `FortressMethodAdapter.initializeTables`. By that note alone the count would stay at twelve. It is eleven.
- **The team's comment that P-191 rests on** left the code in `d53c2829b9`. Whether P-210, the team's work is kept, asks for it back is the coordinator's to say.
- **PLAN `:158` and `00-rungs.md:19`** give F-497 as the reason for an order, that no store lands before its reads. With the new words the reason is weaker: the designed store has plain access, which nobody has compared with the boxed store in pairs. Whether it still carries the order is the coordinator's to say.
- **Four design lines count twelve places and cite or repeat F-519:** `representation-design/00-rungs.md:40` and `:48`, and `01-table-and-codegen.md:167` and `:538`. After climb batch 46, `NativeTypes` stands in place of two of the twelve, so what rungs C1 and K5 take over changes.
- **Lines out of step that `repoint.md` lists and nobody repoints:** `representation-design/02-loader-pass.md:186`; PLAN `:154`, 10 and 15 % for the boxes; P-186, two thirds for "the split to single elements", which is the product whole; `pages/arrays-in-fortress.html:1353`, `:1234`, `:1577`, `:1633`, `:1890` and `:2095`.
- **Runs to give out** (`proposals.md`): the prelude's `NN32` as a static argument in a small compiled program, for the rows that `runtimeSystem/Naming` lacks; a profile of the tree's own step; the loader's field with plain access against the boxed store in pairs.

## For the chunks that follow

- Claims kept in a giver for another chunk, and claims of a giver outside the chunk: none. Homes that depart from the plan: none.
- For the applier (`final-repoint.md`): with F-497, PLAN `:158`, `00-rungs.md:19` and F-333's words; with F-502, `pages/arrays-in-fortress.html:233`; with F-519, P-204's number.
- With F-498, once its sentence is settled: `pages/arrays-in-fortress.html:1401`, F-498 kept and the report added for the milliseconds; F-517, "the curator's to decide" corrected.
