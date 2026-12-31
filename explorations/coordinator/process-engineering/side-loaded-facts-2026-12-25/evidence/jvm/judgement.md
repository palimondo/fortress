<!-- The judgement of the re-sort's chunk "jvm" of FACTS (F-530, F-545, F-546, F-531, F-533, F-544, F-541, F-543, F-542, F-535), 2026-12-25: the verdict on each entry after the second cold read, with the source checked; all 10 apply (5 lines, 3 merges, 2 removals); the trial on a scratch copy, the measures, and what waits on the applier. -->

# Chunk "jvm": judgement

Base: the ten lines of FACTS are the same at `08c51ab680`, the plan's commit, and at `7431e18c23`, `main`'s head now. "EA" is `perf-probes/valhalla-ea/REPORT.md`, "MIX" `perf-probes/valhalla-mixed/REPORT.md`, "OV" `reviews/value-types-overview-2026-12-17.md`, "INV" `reviews/specified-types-inventory-2026-12-17.md`; "D1", "D2" and "D3" are the documents 01, 02 and 03 of `representation-design/`. No Fortress program was run; one small Java program was, on this machine's JDK 25, in a scratch folder.

**Verdicts: 10 apply, 0 hold.** `final.apply` is `proposals.apply` whole: F-530, F-531, F-533, F-544 and F-543 rewritten, F-545 and F-546 merged into F-530, F-541 into F-544, F-542 and F-535 removed.

## The groups

- **G1, applied together: F-530, F-545, F-546.** One question: when an array of a value class is flat, and how large an element is.
- **G2, applied together: F-544, F-541, F-543.** F-544 takes F-541 and gives F-543 how a load from a small array extends the value.
- **Applied alone:** F-531, F-533, F-542, F-535.

## Each entry

- **F-530: apply, G1.** The three failures of the first check are settled. The non-atomic factory: EA 3.3, the `CV` array from the null-restricted atomic factory is not flat; MIX 3.5, "The atomic arrays of every class above 8 bytes are references". The reason why the design's own store stays needed is now EA 5.1's, "only through internal API and only non-atomic". The one boot is back (EA 2, MIX 2). The rest at its source: at most 7 bytes of fields in a plain array, MIX 3.1; 32 against 21 bytes, MIX 3.3; twice the bytes, MIX 3.2; 6 times in the loop, MIX 6 (5.3 against 0.9 ms); the 32-byte object and the same speed, EA 3.4. The correction of the old opening is right: `VB`, `VBI` and `VISB` are flat in plain arrays. The added sentences pass the test. D2, section 4.2, recommends the layout and sends a later switch to the curator; D3, section 2.2, has one array for each kind. "Above 8 bytes the JVM's flat array exists only ..." repeats the rule, and stays: without it the "So" after it takes the bytes for the reason, which was the check's second failure. The second reader read all of it as meant.
- **F-545, F-546: apply, the merges into F-530, G1.** Their claims stand there. That the null-restricted array of a `byte` class ran as fast as a `byte[]` is held by "at best equals it".
- **F-531: apply.** The time is now set against the loop that makes no call (EA 3.5: 10.2 and 28.0 against 9.0 ms, "the scalar kernel (d)"). One or two objects a call: EA 3.5, two; MIX 4, one. What "concrete" asks: `FRR64` is an abstract class (its source), and HotSpot's `SignatureStream::as_value_klass` answers a class only where `is_value_klass()`, which `instanceKlass.cpp` makes for `is_concrete_value_class()` alone; I read both at `jdk-28+28`. The added claim on a program's own value object: `reviews/valhalla-state-2026-12-14.md`, 5.3, and `javap` on the compiled `CC64MandelbrotStored`, whose top-level functions take and return `LCC64MandelbrotStored$CC64;`. It changes a decision, since the sentence before it makes the descriptor a condition. "Only for" gives conditions that are needed, not all that a conversion takes; see "For the coordinator".
- **F-533: apply.** Both failures are settled. The median, 73.1 ms, lies in the unconverted range of 56.1 to 81.3, where one converted process has 133.3 (EA 4.4). The opening says what the one benchmark showed. The one object a step and the shares are marked as inferred and as the unconverted program's (EA 4.4); the 24 bytes with their null marker, EA 4.3 and 5.3. "Worth measuring again only once" is the probe's own conclusion (EA, "For FACTS", 2). The removal of the variant with `LoadableDescriptors` passes: its times lie in the same range and its lowest allocation is a tenth higher too, so the entry's result covers it, and the section that the entry names holds it.
- **F-544: apply, G2.** The opening now names the `MemorySegment`, and the refusal at a misaligned place is back (OV, P3, offset 13). The six access modes: INV, Q6. That the view has plain access alone: my program lists `GET` and `SET` and no other. A plain read of a `double` at offset 13 of the segment is refused too, which answers the second reader. An acquire read and a volatile write: D3, section 3.2, "The read" and "The commit". The conclusion is bounded to the ways tried and to each field. The cut half of the old conclusion is false today: D1, section 2.1, "The reading belongs to the kind", which it calls the coordinator's choice.
- **F-541: apply, the merge into F-544, G2.**
- **F-543: apply, G2.** The letters, the `int` instructions and `bastore`: OV, R1. The narrowing as `javac`'s: P2 and R1. The loads, the masks and -56: INV, Q6. `NN16` as `char`: D1, section 2.1, "These two choices are the coordinator's". The opening's `char` goes past the two reports for a field, a descriptor and a computation; I checked it by `javap`: descriptors `C` and `(CC)C`, `iadd`, `i2c`, `castore`. So the opening is true as it stands. The removal of the old conclusion (a `byte` or `short` kind of the same sort as `Z`) passes: D1, section 2.1, has such a value travel as `I`, where a `boolean` travels as `Z`.
- **F-542: apply, removed.** I looked for a decision on a 16-bit float type or on how a program's own one computes. The first is the curator's, and PLAN sends its reader to OV's decision 8; OV, section 2.8 and receipt P2, hold every claim of the entry. The entry's cost of an operation was never timed. No live file cites it; the finished reports that do keep their citations.
- **F-535: apply, removed.** Its point is that no raise of the class-file version is needed, and every class is written at 69 now (F-521, P-199), where `invokedynamic` is open. Who weighs dispatch comes by review-queue item 688 to the dossier's section 4: 4.3 has the probe with its limits, 4.4 this route (R4) beside the others. Its one live citation, in `sources.md`, is in `final-repoint.md`.

## Small points that stay

None changes what a worker does, so none holds its entry. They are for whoever next edits these entries.

- F-530, "gives up atomicity": the entry does not say that a reader can then see half of an old element and half of a new one (MIX 5). "Atomicity" is the JVM's word here, not Fortress's `atomic`.
- F-530, "is flat, at 16 bytes an element, only there": "there" points back over one sentence.
- F-533, "the lowest of ten": ten processes.
- F-544, `boolean[]` was not among the arrays that the probe asked.
- F-543, the letter `C` and `i2c` are not named; my `javap` run above shows both.

## Rows and repoints

No row changes: no `proposals.rewrite` and no `proposals.add`, so no `final.rewrite` and no `final.add`. No row names an entry of the chunk. No `splits/`. `final-repoint.md` holds every line of `repoint.md`; I read each cited line, and its words and number are right today. A search of the tracked files finds no other live citation of the ten.

`concepts.md`: I added one term from the second cold read, "stamped class".

## The mechanical checks and the trial

- An opening that holds `R-N`, `P-N` or `F-N`: none printed. A row that names an entry or a decision: no row files. A line number in an applied line: none.
- `clean.txt`, `proposals.md` and `final.apply` hold the same five lines.
- On a scratch copy of FACTS, POSITIONS, the ledger and their histories, the rest of the tree linked in, with `--root`: `ledger-clarity/apply.py`, "0 changes"; `record.py apply final.apply`, exit 0, five entries rewritten, F-545 and F-546 "merged into F-530", F-541 "merged into F-544", F-542 and F-535 "removed"; `record.py check`, and with `--base HEAD`, "FACTS.md 528 entries, POSITIONS.md 136 entries; 0 failures", with the reports that it gave before (121 and 1); `ledger.py landing-check HEAD`, "no finding". POSITIONS is unchanged, and each of the five lines stands in FACTS letter for letter. The copy is deleted, and `md5sum` shows `main`'s files unchanged.

## Measures

- **Entries:** 10 old, 5 new.
- **Characters:** 10,810 old, 9,469 new. **Openings:** 2,245 old, 709 new.
- **Claims** (71 in `plan.md`): 34 kept in their entry, 18 moved, 0 sent to a row, 0 kept for a receiver's chunk, 19 removed whole. Moved: F-545's C1 to C6 and F-546's C1 to C6 to F-530; F-541's C1 to C3, C5 and C6 to F-544; F-544's C2, with the second half of its C1, to F-543. Removed: "a property of the JVM (or the JDK), not of the tree" as a whole claim in F-530, F-544, F-541 and F-543; F-543's C3; the six of F-542; the eight of F-535. Halves removed: F-531's C7, the same words; F-544's C3, the reading of an unsigned value. Many of the kept and moved claims lost figures, the machine or names that the reports hold.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 10 old, 5 new.
- **Tokens that the writer stream wrote:** 78,754 (`writer-1.log`) and 50,628 (`writer-2.log`).
- **Each entry's length**, in characters; the last column is `wc -c` of the applied line with its newline:

| Entry | Old | Checker's new | Final | Opening old | Opening final | `wc -c` |
|---|---|---|---|---|---|---|
| F-530 | 2,124 | 2,671 | 3,094 | 313 | 159 | 3,095 |
| F-545 | 1,073 | merged | merged | 257 | | |
| F-546 | 751 | merged | merged | 227 | | |
| F-531 | 1,369 | 1,727 | 2,046 | 192 | 111 | 2,047 |
| F-533 | 1,175 | 1,119 | 1,233 | 152 | 93 | 1,234 |
| F-544 | 882 | 1,337 | 1,663 | 252 | 195 | 1,664 |
| F-541 | 752 | merged | merged | 203 | | |
| F-543 | 800 | 1,371 | 1,433 | 191 | 151 | 1,434 |
| F-542 | 650 | removed | removed | 204 | | |
| F-535 | 1,234 | removed | removed | 254 | | |

## For the coordinator

- **`LoadableDescriptors` leaves FACTS with this chunk.** Its one mention was F-533's. `reviews/valhalla-state-2026-12-14.md`, section 4.2, item 4, says that every class whose descriptors name a value class should list it there, since the JVM may otherwise not know, when it sets up a call, that the class is a value class; EA 4.2, item 6, calls it optional. It matters only to a worker who converts a value object once its fields are primitive. Its home would be F-532, the conversion, outside this chunk: a few words there at its next edit. Neither the old nor the new F-531 says it.

## For the chunks that follow

- Claims kept in a giver for another chunk, and claims of a giver outside the chunk: none.
- Homes that depart from the plan: none. Two claims that the plan kept are cut, F-543's C3 and the second half of F-544's C3, since the design that they state changed on 2026-12-22.
- For the applier (`final-repoint.md`): `explorations/representation-design/00-rungs.md:70`, F-545 to F-530; `01-table-and-codegen.md:88`, F-543 added for the mask; `02-loader-pass.md:378`, F-543 added; `.claude/skills/fortress-repo/references/sources.md:2307`, F-535 cut. The first goes with G1, the next two with G2, the last with F-535.
