<!-- The writer's proposals for the re-sort chunk "step" (F-489, F-491, F-497, F-498, F-502, F-519), 2026-12-25, after the fix round: for each entry where each claim of plan.md now stands, each change of meaning and each added sentence with its source, and the questions. -->

# The chunk "step": the writer's proposals

The clean lines are in `clean.txt` and `proposals.apply`, in the order below. "C1" is the claim's number in `plan.md`. "The assessment" is `assessment.md` in this folder. "Removed" names the decision that I looked for.

All six entries are rewritten in place. There is no split, no new entry, no merge and no removal of an entry. No ledger row names one of the six, so `proposals.rewrite`, `proposals.add` and `splits/` do not exist.

**In every entry** the processor, boot, load, priority, JDK build, scripts and line numbers are cut. The decision would be whether to compare a new timing with the old one. The rule for that is in `fortress-repo`, `references/records.md`, and the report that the entry names has the machine.

**The base.** The plan asks for the entries as of its base. Climb batch 46 landed its code while I wrote, so F-502 and F-519 are now written for `d53c2829b9`, the newest commit that changes `ProjectFortress/src`. The other four hold there: none states a thing that the batch changed, by a search for the names that they use.

**Sources, in short.** MC is `perf-probes/microgpt-compiled/REPORT.md`; US `perf-probes/unboxed-store/REPORT.md`; S2, S3 and SH the reports of `perf-probes/unboxing-slice2`, `-slice3` and `-sliceH`; UP `perf-probes/unboxing-plan/PLAN.md`; BM `compile-ladder/plan-42/probes/base-measures/REPORT.md`; D3 `representation-design/03-store-and-semantics.md`.

## The fix round, from `check.md` and `cold-read.md`

Every failure and every wording of `check.md` is taken. I opened the source of each wording that it proposed. In three places my words differ from its words:

- F-497, unboxed arithmetic. `check.md` has "adds ... 68 % of the step". The 68 % is the Java product against F1, so it holds the store's part too (S3, section 1, "N on the floor"). The entry says "brings ... off the step, the store included".
- F-498, the count of live transactions. `check.md` has "by one load of a count". By D3, section 4.1, that is the whole question only where the count is zero. Above zero the task's transaction is read too. The entry says "where no transaction is live".
- F-519, "of either": the reader guessed what it means. The entry says "of these differences or of the missing class".

A line of the cold read that changes no entry: "session" and "spread of the rounds" are terms for the skill (`concepts.md`, "round").

## F-489

Meaning: changed in two places. The shares are now those of one past commit, and the entry says that they are not the tree's.

- C1: the opening. That the product recursed to single elements is in the body.
- C2: stays (MC, section 1). The recursion's own share now stands in the split by the innermost frame, where it belongs (MC, section 4, "mulrec"), so the list adds up to 97 and 98 %. Six boxed indices for each call and a task object for each split stand once, with the boxes. The changes since are one sentence, with F-507 and F-506.
- C3: stays, each part once (MC, section 4). The shares by difference are one sentence: each pair ran with and without a patch, one that keeps the table of instances, one that makes the checks answer "no transaction" (MC, section 3). F-350, F-11, F-460 and F-498 leave as pointers: no reader of the split needs them. "Mainly `TransposedMatrix.get`" is removed: no choice turns on it, and MC, section 4, has it.
- C4: stays (MC, section 4, "Allocation").
- C5: a clause of the evidence (US, section 4: 9.4 and 14.6 %, 52.1 and 61.0 %).
- C6, C7, C8: stay. C8 is one with C11's first limit.
- C9: the share of the fork/join code at four threads stays, as rough. "18 to 25 % slower than at one" is removed. The decision would be whether to run at four threads. F-488 has the two times, and F-508 the later step.
- C10: removed. The decision would be which part to attack first, and the shares say it. It was true of a commit whose lookup, task objects and recursion have gone.
- C11: the innermost frame, one recording and the changed line of the vocabulary stay. F-491 goes, since only F-488 names the walls. C12, C13: the kind of evidence and the sections stay.

Added:

- Compact object headers were off (`fd49387e8b`, which turned them on, is of 2026-12-15; the runs are of 2026-12-11; F-534). Without it a reader compares 20 to 30 MB with a new recording.
- F-456 as the third change. Without it a reader looks for a lookup that is gone. The sentence on the arms is bounded to the product's splits (F-507: an arm that holds a `try`, `label` or `atomic` always makes a task).
- The split on the scratch floor F1 (S3 and SH, section 7): the product 66.2 and 54.6 % in C4, 54.7 and 49.9 % in C5; the store 29.7 and 27.7, 23.3 and 23.0; boxes 19.3 and 16.4, 29.1 and 24.5; the lookup and the task code at most 1.8 %. F1's block is smaller than the tree's (UP, section 2). Without it a reader takes 10 and 15 % for what an unboxing can remove.

Question: none for the curator. A run would show how the tree's own step divides since `b8fccfd90d`.

## F-491

Meaning: changed in two places, from the sources.

- C1: the opening, with the three programs' names. 7 of 7 and one thread are in the body.
- C2: "links with no error" stays, since F-58 and F-492 cite it. "No workaround" is "as written".
- C3: stays, at its commit (BM, section 2). C5's quick check at four threads is replaced by the runs of C4 and C5 on the landed tree.
- C4, the four fixes: removed. The decision would be which change can break the programs. The gate's run answers that, and F-490, F-474, F-492 and F-493 each have tests. The limit on four threads was out of date. F-508 stays as a pointer.
- C5: "observed once each" was false for the quick checks. The summaries of the gates of climb batches 41 to 45 each say `passed=3 of 3`. The verdict lines, the other trees and the scripts are removed: no choice turns on them.
- C6: two sections stay. The other three show programs stopped at their walls.

Added:

- The gate only reports the three (`mg-compiled.sh`, its header: "it turns nothing red"), and its lines show a failure. Without it a worker trusts a green gate. This is a fact about the revival's own tool, so it is listed in `concepts.md` for the skill.
- The 300 steps at four threads, five times, with the losses compared at steps 1 and 2 (BM, section 3).
- No compiled run of the APL program at four threads is on record (the assessment and the check; two searches).
- The values in the compiled check lines equal walk's (`reviews/batch-41-review.md`, the section named). The lines' times differ, so the entry says "every value". It decides how to read a difference between the paths.

Question: none.

## F-497

Meaning: changed in one place. The claim is bounded to a store that keeps volatile access.

- C1: the opening, with that bound. The two places, the thread count and the boxes are in the body. "Way A4 of array decision A" stands once, since F-18 and P-84 use it, with P-85 for what the decision is about.
- C2, C12: one sentence, that the design is P-192's and that no build is measured. That decision A is decided is removed: P-85 and P-192 say it.
- C3: stays, without ASM. C4: stays; it shows that a layout can change under the same type (S3, section 2).
- C5, C6, C7: stay (S3, sections 1 and 5; S2 and SH, section 1). "In every round" for C5 at four threads is SH's row "L on F1".
- C8: removed. The decision would be whether to land the store alone, and C7's result on the later floor decides it. Two live lines cite F-497 for "slower": PLAN `:158` and `00-rungs.md:19`. `repoint.md` has their new words.
- C9: narrowed. It said that a `double[]` store gains only with unboxed arithmetic. That was not measured: in S3's table the loader's field with plain access has lower medians than F1 in all four columns (12.02 against 12.73, 14.55 against 17.53, 11.28 against 12.86, 11.74 against 14.39 ms). S3 gives no paired difference for it, so the entry says "may" and "no gain yet". What unboxed arithmetic brings is F-500's range: nothing seen for the code generator's rule within a method (S2, section 1), 68 % for C4 with the Java product (S3, section 1).
- C10: stays. The three semantics are said for both sides: the boxed store takes part in a transaction, keeps the first value, and raises an error at an unwritten element (US, section 3; D3, section 4.4). F1's definition is completed, and stands behind the limits.
- C11: stays, in two sentences. C13: the paired rounds, the quick checks and `StoreCheck.fss`. C14: stays.

Added:

- How F1 differs from the tree (UP, section 2; `matrix-leaf.patch`; `reviews/batch-41-review.md`; F-506), and that the headers were off. Entries outside the chunk point here for F1. Without it a reader takes a share on F1 for the tree's.
- Each access asks for the current transaction, also in the timed form (US, section 3; S3, section 2, "Lv").

I did not take F1's definition into an entry of its own. A reader comes to it by a pointer to F-497, as the assessment and the check say.

Question: none for the curator. A paired run of the loader's field with plain access against the boxed store would settle "may".

## F-498

Meaning: changed in three places: whose the decision is, what the design does, and the scope of the shares.

- C1: the opening, without the share, which stood there without its floor. P-193 finds it in the body. It names the pair that was timed, two accesses on one `double[]` store. The boxed store itself was not in that pair (S3, section 2, "Lv" and "Lp").
- C2, C3: stay, as shares (S3, section 1: 14.4 and 11.0 %, at four threads 7.7 %).
- C4: stays for what it shows, that most of the figure is the access and not the question (D3, section 4.1, as inferred).
- C5: corrected. D3, section 1 (determination 3b, told to the curator with no objection), and section 4.2, whose open question is review-queue item 686. What the design does is from section 4.1: "So 'once per method' is once per accessor call, as before", and "each accessor call pays one load of the count". My first round had the determination's own words, which a reader takes for less than the design asks.
- C6: "the programs open none" is "the training step opens no transaction". By D3, section 4.1, C5 opens `atomic` blocks while it reads its data.
- C7, C8: the kind of evidence and the sections stay.

Added: the tree's own share is not measured (F1's leaf is smaller).

Question: none that is new. Items 686 and 687 are open, 687 on whether the question is copied to a caller's entry.

## F-502

Meaning: changed in one place by climb batch 46, and one contradiction is settled.

- C1: the opening, with the specification's note as the fourth trace. The optimizer's failure is in the body. P-191's "three traces" are the first three.
- C2: stays. That no code calls the table is by a search of `ProjectFortress/src` and `src-one`, so F-129 is cut. That a singleton must not be generic is the header's own word, "(non-generic)".
- C3: in the past tense. `d53c2829b9` replaced the lines in `CodeGen` that held the comment, and a search of `ProjectFortress/` finds it nowhere. It stays as evidence of the team's intent, since P-191 rests on it. My first round said that F-502 held at that commit, which was wrong.
- C4 and C5 contradicted each other: one said that the optimizer removes the boxes, the other that its removal is commented out. The code of `DefUseChains.optimize` and the history settle it. The call was live at `26718e298b` (2011-12-06) and is commented out at `712a2969aa` (2012-01-20, David Chase).
- C5: two parts now. The inlining's reach and the removal that is off are read in the code, and hold for every class. The failures are one run's (SH, "The mechanism").
- C6: stays, as no trace. F-18 cites it. C7: stays, in the appendix's words, with its answer for a trait type.
- C8: stays, with what was read and what was searched for four words (UP, section 5). C9: stays. C10, C11: stay.

Question: none.

## F-519

Meaning: changed by climb batch 46, and in two places from the code. The entry is written for `d53c2829b9`. The text of my first round, for the base, is not to be applied.

- C1: the opening, with eleven places. The batch put two of the twelve into one, `compiler/NativeTypes`: `FortressMethodAdapter.initializeTables`, and `NamingCzar`'s tables from Java types with their two chains and `BuiltinPrimitiveRewriter`'s part. P-204's "twelve places" is owed its number (`repoint.md`).
- C2, C3: the list, one part for each place, numbered. "Payload class" is the one name, which the skill defines.
- C4: narrowed. "None reads another" was too strong: `CodeGen.convertNumber` first asks `payloadObjects`. No place takes its rows from another. By the check's reading that holds for `NativeTypes` too, which has rows of its own; I found one use of `NamingCzar` in it, for a descriptor.
- C5: stays, with the prelude's two vectors and `FVector`. The second row for `FVector` went with `initializeTables`.
- C6: stays, with why it does no harm: the emitters see a numeral only at a type that `CoercionDesugarer.foldsTo` took, and that asks first for one of the three library apis (read in the code). Without it the cold reader inferred a fault that is not there.
- C7: removed. The batch took walk's copy away; walk reads `NativeTypes`.
- C8: stays, with P-193's own words for what it refuses. C9: read at `6f6a87fc66` and again at `d53c2829b9`. C10: two sections stay, said to be from before `NativeTypes`. The third counted the checker's place, which the list has.
- "A size's `ZZ32`" is corrected: `CodeGen.emitVarargsArray` boxes an argument's index.

Added: the two files that a new number type also needs (`e143d45f00`, which added `ZZ8` to `NN16`, edits both). Read in both: `sEquiv` tests each payload class by name, and `numberObjectClass` answers `FortressLibrary` for a name that it does not list. It decides which files to edit.

### For a worker to run

- The run time's maps lack the prelude's `NN32` and `NN64`, and name a payload class that is not there. The code: `runtimeSystem/Naming`, the rows for `COMPILER_BUILTIN`, against `NamingCzar`'s rows for `fortLib`. A small compiled program with the prelude's `NN32` as a static argument, whose descriptor the class loader reads, would show whether it matters. The ledger has no row for it (`ledger-find` with `NN32 descriptor`, `Naming specialFortressTypes` and `FVector`: none).

Question: none for the curator.
