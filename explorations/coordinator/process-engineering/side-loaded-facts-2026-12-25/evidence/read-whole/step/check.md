<!-- The check of the re-sort of the chunk "step" of FACTS (F-489, F-491, F-497, F-498, F-502, F-519), 2026-12-25, at `b4129dfb62`: each new line against its sources and the code, the cold reader's answers against the source meaning, the coverage of every claim of plan.md, the rules of resort.md, and what the new text adds. -->

# The check of the chunk "step"

The short names of the sources are those of `proposals.md`: MC, US, S2, S3, SH, UP, BM, D3. D1 is `representation-design/01-table-and-codegen.md`. "The base" is `6f6a87fc66`; "`main` now" is `b4129dfb62`, which holds the code of climb batch 46. I read the code at both. I ran no Fortress program: only reads, greps, the mechanical checks, and `record.py apply` and `check` on a scratch copy.

## In short

| Entry | Fidelity | Comprehension | Coverage | Rule |
|---|---|---|---|---|
| F-489 | 3 small failures | 4 wordings, 1 concept | pass | pass |
| F-491 | 1 small failure | 1 wrong reading, 3 wordings | pass | pass |
| F-497 | 1 failure | 1 double reading, 3 wordings | 1 failure | pass |
| F-498 | 2 failures | 1 double reading, 1 wording, 1 concept | pass | pass |
| F-502 | 1 failure on `main` now, 1 small | 2 small wordings | pass | pass |
| F-519 | the base line is false on `main` now; the line for after the landing holds | 1 wrong reading, 2 wordings | pass | pass |

The four that matter most:

1. **F-498 misstates the design.** It says that the transaction question is asked "once for each method, not at each access". The design document says that it is asked at each call of an array's `get` or `put`, and why.
2. **F-502 is false on `main` now**, and `proposals.md` says that it holds. `d53c2829b9` took the team's comment out of `CodeGen`.
3. **F-519: apply the line for after the landing, not the one in `proposals.apply`.** I read it against the landed code.
4. **F-497 drops the claim that two live lines cite it for** (PLAN and the rung table: "the store alone makes the step slower"). `repoint.md` lists them, but gives no new words.

## The mechanical checks

- An opening that holds `R-N`, `P-N` or `F-N`: none printed.
- `proposals.rewrite`, `proposals.add` and `splits/`: none exist, and none is needed. No row names one of the six.
- `clean.txt` holds the same six lines as `proposals.apply`. No line number stands in them.
- On a scratch copy, `record.py apply` took `proposals.apply` whole, six entries rewritten, and `record.py check` gave 0 failures. The writer could not run either.
- Each report section that the entries cite exists under its title.

## F-489

**Fidelity.** Every figure holds: MC sections 1, 3 and 4; US section 4 (9.4 and 14.6 %, 52.1 and 61.0 %); S3 and SH section 7 for F1 (product 66.2, 54.6, 54.7, 49.9; store 29.7, 27.7, 23.3, 23.0; boxes 19.3, 16.4, 29.1, 24.5; lookup and task code at most 1.8). I looked for a nearer split than F1's and found none. The runs are of 11 December, the headers of 15 December. Three small failures:

1. "By difference, in pairs of runs with and without it, the lookup took 21 %". No run was without the lookup. The pair was with and without a patch that keeps the table of instances from call to call (MC, section 3, `cc`), and one that makes the checks answer "no transaction" (`notx`). Proposed: "By difference, in pairs of runs with and without a patch that removes the cost, the lookup took 21 % of C4's step and nothing of C5's, and the transaction checks took 2.7 % of each."
2. "an arm that does not fork makes no task object (F-507)" is broader than F-507 and F-350: an arm that holds a `try`, `label` or `atomic` makes one in every case. Proposed: "where a split of the product does not fork, its two halves run in line and make no task object (F-507, the arms run in line)". This also answers the reader's question on "arm".
3. "F1, which has these three changes". F1's product stops at 16 multiply-adds, not at the knob's block (UP, section 2). Proposed: "which has the three changes, the first with a smaller block".

**Comprehension.** The reader has the source meaning. Wording:

- The list by the innermost frame adds up to 67 % for him, since the recursion's own 30 and 33 % stand two sentences earlier. He guessed right. Proposed: end the earlier sentence at "It recursed down to single elements.", and begin the list with "the code of that recursion alone 30 and 33 %; the array store 13 and 16 %; ...". Then it adds up to 97 and 98 %.
- "blocks of the grain knob": "stops its split at blocks of at most `FORTRESS_LOOP_CHUNK` elements in each dimension, 16 where unset (F-506, the grain knob)".
- "the share of the type tests is a floor", beside "the scratch floor F1": "is a lower bound".
- "so 20 to 30 MB a step": the figures give 27 and 24. Keep the old "about".

**Concept:** "a size opened at run time". `concepts.md` has it, but names no place in the skill. It belongs in `references/compiler.md`.

**Coverage: pass.** C9's "18 to 25 % slower" stands in F-488 as the two times. C10's words are in no live line. One clause of C3 is not accounted for in `proposals.md`: "mainly `TransposedMatrix.get`". No decision turns on it, and MC section 4 has it.

**Rule: pass.** The opening names a commit, and needs it: the claim holds of no other.

## F-491

**Fidelity.** The gate's lines in the summaries of climb batches 41 to 45 all say `passed=3 of 3`, link 0, one thread. "It only reports them" is `mg-compiled.sh`'s header and `batch-roles/gate.md` ("They are told and never red"). 40, 40 and 14, and the runs at four threads, are BM sections 2 and 3. I found no compiled run of the APL program at four threads either. One small failure:

1. "each line of the three quick checks was the same as under walk". The lines hold times, which differ. The source says "Every check line equals the walk check's", with the losses and the gradient's difference. Proposed: "There too, every value in the check lines of the three quick checks was the one that walk prints, the losses and the greatest difference of the gradient from its reference included. So where the two paths print different values now, a change since that commit made the difference."

**Comprehension.** One wrong reading. "with the reference losses at steps 1 and 2" made him think that only these two steps have a reference. `losses_batch1_5steps.txt` has five; these runs were compared at two (BM, section 3). Proposed: "each ran 300 training steps on that commit, five times. Their losses were compared at steps 1 and 2 alone, and were the reference's (F-508, the steady step's time)."

Wording, small:

- "its `# microgpt-compiled` lines": "the `# microgpt-compiled` lines of the gate's `summary.txt`".
- "the gradient's difference" and "is a change": the wording under 1 answers both.

**Coverage: pass.** The four fixes of C4 are in F-490, F-474, F-492 and F-493 with their tests. No live line cites F-491 for them. The three reports cut from C6 do show the programs at their walls.

**Rule: pass, with a debt.** Three sentences are about the revival's own gate, which belongs in a skill. No part of `fortress-repo` says it, so they stay until one does, as `concepts.md` says. Add to its list: `references/gate.md:41` names this check among the gate's jobs, and `:3` says that the gate is green "if every step passes". A worker takes a green gate for three passing programs.

## F-497

**Fidelity.** These hold: the two places, the 25 against 10 MB, six of eight timings, C4 slower with the store in `mem` in every round (S2), C5 faster at four threads in every round (SH), the lower medians with plain access (S3, first table), the keying (the array review, 1g), and the seven patches of F1 (UP, section 2). The tree's leaf is one block of at most 16 in each dimension since `b8fccfd90d`: read in `Library/FortressLibrary.fss` there. One failure:

1. "Unboxed arithmetic on the elements gains more (F-500, its prototypes)". Not every prototype does. One gained nothing that was seen (the code generator's rule within a method), and the store's natives gained 3 to 8 %. The loader's pass was never timed beside plain access. Only the Java product was, in S3. Proposed: "What unboxed arithmetic on the elements adds differs by prototype, from nothing seen to 68 % of the step on F1 at one thread (F-500)."

**Comprehension.** One double reading, which the reader himself reports: "both drop three semantics of the boxed store: an access inside a transaction is refused, ...". The list after the colon reads as the boxed store's semantics. It is what the patches do. Proposed, from D3 section 4.4 and US section 3: "In three ways both behave otherwise than the boxed store. They refuse an access inside a transaction, where the boxed store takes part in it. A second initialisation of an element writes, where the boxed store keeps the first value. An element never written reads 0.0, where the boxed store raises an error."

Wording:

- "way A4 of array decision A" leads nowhere, since the pointer to P-85 left. Proposed: "(way A4 of array decision A, how such an array gets its unboxed store: P-85)".
- "in that session its medians were below ...; the paired difference between those two was not computed". Proposed: "In that session the loader's field with plain access also had lower medians than the boxed store, for both programs, at one thread and at four. Nobody computed the paired difference of these two, so this shows no gain yet."
- F1's definition stands unmarked in the middle, and nine entries send a reader there. Proposed: move it behind the limits, and begin it "What the scratch floor F1 is, for the entries that point here: ...". It needs no entry of its own: a reader comes to it by a pointer and by number.

**Coverage: 1 failure, C8.** The old entry said that on an earlier tree "the store in the field made the step slower". Two live lines cite F-497 for that: `explorations/coordinator/PLAN.md:158` ("since the store alone makes the step slower (F-497)") and `explorations/representation-design/00-rungs.md:19` ("The store alone makes the step slower (F-497)"). The claim itself is rightly removed: later rounds on F1 decide it, and the designed store has plain access. But after the change the two lines cite an entry that no longer says it. `repoint.md` lists them as "not repointed" and proposes nothing. Proposed for both: "the store alone, with the boxed store's volatile access, makes the step no faster (F-497)". The order that they give a reason for is the coordinator's, so it is his to say whether the reason still carries it.

**Rule: pass.** The opening leaves out the thread count, as the rule for openings asks. The body has the one exception, C5 at four threads.

## F-498

**Fidelity.** The shares, the rounds, the two forms and the 2.7 % hold (S3 sections 1 and 2; D3 section 4.1). "The training step opens no transaction" is right: C5 opens blocks only while it reads its data. Two failures:

1. "outside a transaction the access is plain, and the question is asked once for each method, not at each access". The determination was worded so (D3, section 1, 3b). The design as it stands says otherwise, in section 4.1, which the entry cites: "So 'once per method' is once per accessor call, as before", and "each accessor call pays one load of the count". Whether the question is asked once at a caller's entry is open too: review-queue item 687, with the coordinator's default, copy no code. A worker who follows the entry builds the wrong thing, or thinks that the question's cost is gone. Proposed:

   > What the design makes of it (`representation-design/03-store-and-semantics.md`, sections 4.1 and 4.2; not built): outside a transaction the access is not volatile. Each call of an array's `get` or `put` still asks the question, but by one load of a count of the live transactions. This is the coordinator's determination, told to the curator, who did not object. That the access is then plain, and not in the JVM's opaque mode, is the coordinator's default, which the curator has not decided.

   This also settles the reader's double reading, that plain access is decided in one sentence and open in the next.
2. The opening: "plain access to a `double[]` array store is faster than the boxed store's volatile access". The reader takes it as `double[]` against the boxed store, a pair that F-497 says was not computed. Both forms ran on the same `double[]`. Proposed: "**In microGPT's compiled step, a `double[]` array store is faster with plain element access than with volatile access and a transaction check at each access.**"

**Comprehension.** Wording, small: "What the design makes of it" did not say which design; the wording above names it first.

**Concept:** "opaque", a mode of the JVM's `VarHandle`. Not in `concepts.md`. Where: `references/compiler.md`, beside the array store's decisions.

**Coverage: pass.** F-517's pointer is in `repoint.md`. Its new words there hold.

## F-502

**Fidelity.** The table, the appendix, the reach of the inlining, the failures in the one run (SH, section 3) and the empty branch hold, at the base and on `main` now. The removal of boxes: the call is live at `26718e298b` and commented out at `712a2969aa`. Two failures:

1. **On `main` now:** "The comment stands in `CodeGen`, where an object factory loads its parameters". `d53c2829b9` replaced those lines by `factory.slots().loadFrom(mv, 0)`, and the comment went with them: a search of `ProjectFortress/` finds it nowhere. `proposals.md` ("The base") says that F-502 holds at this commit. It does not. It stays as evidence of the team's intent, since P-191 rests on it. Proposed: "The comment stood in the team's `CodeGen`, where an object factory loads its parameters: "when we unbox, this will be type-dependent". It went with those lines in `d53c2829b9`."
   Two consequences for the coordinator: `explorations/coordinator/pages/arrays-in-fortress.html:233` says the same in the present tense, and belongs in `repoint.md`; and the commit removed a comment of the team that a decision, P-191, rests on, so P-210, the team's work is kept, may bear on it.
2. Small: "No source read states a design in which the class loader unboxes: ... under `Papers/` the folders ...". Five of the six folders were searched for four words, not read (UP, section 5: "searched for "unbox", "boxed", "specializ", "representation""). Proposed: "No source states a design in which the class loader unboxes, as far as the search went: the code, that appendix and the encoding paper in `Papers/Implementation` were read, and `RuntimeInstantiation`, `Dispatch`, `Types`, `Variance` and `Welterweight` were searched for "unbox", "boxed", "specializ" and "representation"."

**Comprehension.** The reader has the source meaning. Wording, small:

- "an object's unboxed fields": "an object whose fields can be unboxed".
- "nor of generics but for that one word": "and of generics only that a singleton must not be generic".

**Coverage and rule: pass.** The folder `optimizedbytecode_cache` is F-591's.

## F-519

**Which line to apply.** The line in `proposals.apply` is right for the base: I read the twelve places, the fourteen helpers, the rows that the two copies disagree in, `FVector` and the two further files there. On `main` now it is false in the five ways that `proposals.md` lists. The line for after the landing holds on `main` now, by my reading of `NativeTypes`, `NamingCzar`, `runtimeSystem/Naming`, `CodeGen`, `NumeralCoercionFold`, `MethodInstantiater`, `CoercionOracle`, `equalityRule` and `LibraryNames`:

- eleven places, ten of them live;
- "No place takes its rows from another" holds for `NativeTypes` too, which `proposals.md` left open. It has two lists of rows of its own, and asks `NamingCzar` only for a wrapper's descriptor;
- the new classes of the code generator (`Slots`, `Conversion`, `Wanted`, `Left`) hold no copy by type;
- `perf-probes/native-node/REPORT.md` is on `main`.

So that line goes into the apply file, with the two wordings below, and P-204's "written in twelve places (F-519)" is owed its number. The cold reader has not seen that line. Only its place (4) and its Detail are new, and I found nothing in them that he would lack.

**Comprehension.** One wrong reading, which the entry causes. From "The numeral emitters read a type by its bare name, where `payloadObjects` also checks the api" he concludes that a program's own type with a built-in type's name could be taken for the built-in one. It cannot: the emitters see only a numeral that `CoercionDesugarer.foldsTo` typed, and that asks for one of the three library apis first (read in the code, at both commits). Proposed: "The numeral emitters read a type by its bare name, since the desugarer hands them a numeral only at a library's type (`CoercionDesugarer.foldsTo`); `payloadObjects` checks the api itself (`inSelectedLibrary`)."

Wording:

- "P-193, no change forecloses the high-performance path, refuses a new copy": the reader does not see why. Proposed, in P-193's words: "P-193, no change puts knowledge of representations anywhere but that table, refuses a new copy".
- "the numeral fold": "the fold of a numeral's coercion to a constant".

**Coverage: pass.** P-204 has its number. The count of twelve one-library types with a JVM primitive is cut, and D1 section 2.1 has the rows.

**Rule: pass.** The two sentences of code that no run shows are listed under "For a worker to run", as the rule asks.

## What the new text adds

| Entry | Old, characters | New | Opening, old and new |
|---|---|---|---|
| F-489 | 3,965 | 3,423 | 169, 108 |
| F-491 | 1,995 | 1,344 | 142, 126 |
| F-497 | 3,838 | 3,637 | 258, 151 |
| F-498 | 1,665 | 1,990 | 195, 146 |
| F-502 | 2,649 | 2,740 | 190, 192 |
| F-519 | 3,631 | 3,190 | 115, 115 |
| all | 17,743 | 16,324 | 1,069, 838 |

Each sentence that is new, by the test and at its source:

| Entry | The sentence | Verdict |
|---|---|---|
| F-489 | the shares are not the tree's, and the three changes | stays: which part of the step to attack; corrected by fidelity 2 |
| F-489 | the split on F1 | stays: PLAN takes 10 and 15 % for what an unboxing can remove; corrected by fidelity 3 |
| F-489 | the headers were off | stays: P-193 takes the bytes from here |
| F-491 | the gate runs the three and only reports them | stays until the skill has it |
| F-491 | walk's values; the runs at four threads; no such run of the APL program | stay, two reworded |
| F-497 | each access asks for the current transaction | stays: the condition of the claim |
| F-497 | with plain access the store may gain by itself | stays: the designed store has plain access |
| F-497 | unboxed arithmetic gains more | says more than its source: fidelity 1 |
| F-497 | how F1 differs from the tree; the headers | stay: nine entries point here for F1 |
| F-498 | the figure is the two costs together, most of it the volatile access (inferred) | stays: what dropping the question alone would give |
| F-498 | what the design makes of it, and whose it is | stays for whose it is; corrected by fidelity 1 |
| F-498 | not measured on the tree's own step | stays: a limit |
| F-502 | the call of the removal is commented out | stays: why the optimizer is no base |
| F-502 | the note's number, its answer for a trait type | stays: a design of unboxed fields meets that case |
| F-502 | the sources that were searched | stays, corrected by fidelity 2 |
| F-502 | not known whether it reads classes of version 69 | stays: a limit |
| F-519 | the two files that a new number type also needs | stays: which files to edit; `e143d45f00` edited both |
| F-519 | `FVector`, and the rows of the prelude's two vectors | stays: a defect that only a reading shows |

## Concepts

- `concepts.md` is right on C2, the scratch floor, the leaf, the store, the round and the payload class. Add "opaque" (F-498) and "arm" for a part of `do … also do` (F-497), both to `references/compiler.md`. The skill uses "arm" only of a `typecase`.
- For the core of `fortress-repo`: a report's path in FACTS starts at `explorations/`, a Java path at `ProjectFortress/src/com/sun/fortress/`. The reader found only the second, and assumed the first in all six entries.
- For the skill writer, beside its two lines: `references/gate.md:3` and `:41`, as under F-491.

## What the landing had let through

For the comparison that this run was made for. In all six entries this workflow found more than line numbers and machine lines. These faults of meaning stand in FACTS today:

- F-489: shares of a past commit that read as the tree's.
- F-491: "observed once each", false since the gate runs the three; three reports cited that show the programs failing.
- F-497: "gains only with unboxed arithmetic", more than was measured.
- F-498: a decision given to the curator that is the coordinator's by now.
- F-502: two sentences that contradict each other on the removal of boxes.
- F-519: "None ... reads another" and "a size's `ZZ32`", both wrong in the code.

This run also brought in two faults of its own: F-498's sentence on the design, and F-497's on unboxed arithmetic.
