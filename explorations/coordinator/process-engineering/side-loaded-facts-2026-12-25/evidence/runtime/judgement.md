<!-- The judge's verdict on each of the ten entries of the clarity workflow's chunk "runtime" (re-sort mode), 2026-12-25, after the second cold read, with the source checked; the scratch run of the final files; the chunk's measures; and the lines for the coordinator. 10 apply, 0 hold. -->

# Chunk "runtime": judgement

Base: `main` at `7431e18c23`. FACTS, POSITIONS and the ledger are unchanged since `08c51ab680`, the plan's base. The blocks of `proposals.apply` and the lines of `clean.txt` are the same text.

**Verdicts: 10 apply, 0 hold.** I read each point that `check.md` named as a fidelity failure in the final text and at its source, as if the wording had no source yet: all are closed. The entries stand alone: no merge, split, removal, row or repoint. `final.apply` is every block of `proposals.apply`, in its order. So there is no `final.rewrite`, `final.add`, `final-splits/` or `final-repoint.md`. `queue.md` holds no item. `concepts.md` gains one term from the second cold read, the opened size.

## Each entry

- **F-523: apply.** The clause that repeated the sentences before it is gone, and "asks for no check" is marked as the report's reading, which item 675's way (b) disputes. The raise is bounded to an array that a factory makes. Checked: `memory-model.tex`, "Principles"; `arrays-distributed.tex`, the paragraph and its footnote; the comment on `init` in `FortressLibrary.fsi`; `uninit-read-peers-2026-12-14.md`, sections 2, 3 and 7; R-1478.
- **F-524: apply.** What each draft declares is right now: `Fortress.Core.fsi` both on `Any`, `Fortress.Standard.fsi` a `hashCode` on `BooleanInterval`. The search for "hash", run again, finds nothing else but `SkipList`'s comment. PLAN's item still finds what it cites the entry for. Checked: both drafts, trait `Any` in `objects.tex`, `AnyType.fss`, `Map.fss`, `Set.fss`, `IntMap.fss`.
- **F-584: apply.** "Mostly a matter of forwarders" is gone, and "is owed to these forwarding methods too" is G4's "Each one with a flat type in its signature gets a twin". `CodeGen` calls `forwardingMethod` at four places, so what it writes is in the count. One slip in the text, a missing space, for the applier (below). Checked: `codegen.md`, G4 and the appendix's output and program; the seven writers in `CodeGen.java`.
- **F-585: apply.** The shares are 34 of 115 and 8 of 135. `CodeGen.openedSizeCall` calls `RTHelpers.loadClosureClass`, so the new limit on the count is true, and it bounds the share. That HotSpot does not inline these methods stands as inferred. Checked: `codegen.md`, G5 and the appendix; `openedSizeCall`; F-302, F-456, F-501.
- **F-593: apply.** The false sentence on the lowest instance is replaced by what the code does: `CodeGen.RttiClassAndInterface` gives each getter one direct supertrait to ask, the generic itself where it is one, and compares no instances. The operator parameters are left out there, and every writer of the `.xlation` number writes 0. The second reader asked whether "lacks one thing" leaves out the choice of an instance. It does not mislead: the three sentences before it state that choice and say that the checker refuses the case today, and he drew both consequences. Checked: that method whole; `RTTI`, `TupleRTTI`, `ArrowRTTI`; each `Triple` made in `Naming.java` and `NamingCzar.java`; `RttiProbe.java` and `run.sh` (the prelude); `05-variance.md`, 2.3 and 5.3; `MethodMapping.tex`; R-850, P-62, F-592.
- **F-597: apply.** "Generic code over `Integral`" is the report's. The share stands as that of `e95e207f4e`, which is before `82a6177fb4`. That a repair of R-487 would refuse the type is item 710's sentence and P-44's hole. The two missing rules are said of the zero, the one and the array factory alone, where the report found them. The other four refusals of the trial copy come from a missing getter, and R-1625 holds that repair. How a program gets a vector of its own type, which the second reader missed, is in the report's table and changes no action here. Checked: `library-special-cases-2026-12-22.md`, section 3; `openings.patch`; `NumberEqualityOwnTypeWalk.fss`; R-436, R-487, R-1356, R-1624, R-1625; P-44, P-174; item 710.
- **F-622: apply.** P-209 rests on it, and each condition stands. `SEQV` is said of the general `=` alone, and the times of numbers typed `Any`: 105 and 700 milliseconds against 5. `equalNumbers` compares two floats as floats and any other two library numbers in `QQ`. An own `=` serves a library number in the two ways that the entry names. The removal of the 23 places passes the test. Climb batch 44b's record kept them as "what the slower comparison can touch", but the entry says where the general `=` runs, and who changes it or looks for its cost times the library as it then is. The study's section 12 holds the count, of a copy of the library at `5f8704a944`, and no live file cites it. Checked: `FortressLibrary.fss`, the general `=`, `equalNumbers` and `exactValue`; `NumberMixedEqualityWalk.fss`, `NumberEqualityOwnTypeWalk.fss`, `OwnEquals.fss`; the rung's report, sections 1 and 5; `equality-across-types-2026-12-23.md`, sections 3, 4 and 12; R-1016, R-1437, P-74, P-165, P-209.
- **F-625: apply.** The compiled half and the warning on the switch are pointers to R-375, which holds both; the switch keeps its name for a search. Checked: `DesugarerVisitor.forObjectExpr`, R-375, F-442, F-654, the report's section 3, item 1.
- **F-627: apply.** Each row has its operation. What `linker/` took over and what it left is the report's 3.6, with 3.6's history for the table. "`linker/`" is the Java folder `ProjectFortress/src/com/sun/fortress/linker/`, as the skill's rule for paths reads it. Checked: `REPORT.md`, 3.6; `component-system.patch`; `bin/comp/`; R-1033, R-1223, R-1224, R-1225.
- **F-628: apply.** The fault at a declaration is stated for both forms and bounded to the names that the rule renames at a use. Both forms are the run's: `helper` comes back as it was, and `Greeter.greet` becomes `Gary?Ralph?greet` at a declaration and `Gary?Greeter?greet` at a use. Checked: `replaceAtDecl`, `replaceAtUse` and `walk` in `HygienicRenamer.scala`; `renamer.txt`; `REPORT.md`, 3.1.

**What the second cold reader still raises** is a term (stamping, generic arm, opened size, `SEQV`) or a small point of wording that changes no action. The first three are in `concepts.md`; `SEQV` is defined in `revival-changes.md`, "Traits and objects", which he could not open.

**Removals.** Two claims go whole, and both pass the test: F-585's C3, the median and the largest size, where the share over the limit decides; and F-622's C10, the 23 places. The parts that `proposals.md` lists as removed (days, line numbers, constants, a second jar, counts of patch lines) change no decision, and each stands in the report that the entry names. No word that says whose a decision is was cut: F-523 (R-1478), F-597 (P-44), F-622 (P-165, and R-1016 with P-209).

## The scratch run

On a copy at `tmp/judge-sl-runtime/` (FACTS, POSITIONS, the ledger and their histories copied at their paths, the rest of the tree linked in; removed afterwards), with `--root`:

- `record.py apply final.apply --by 'the re-sort, chunk runtime'`: the ten lines "rewritten". Each block's own `by: the clarity pass` is what the history gets, not the `--by`. `unpassed.py` takes that label: none of the ten was on its list afterwards.
- `record.py check`, and with `--base HEAD`: "FACTS.md 533 entries, POSITIONS.md 136 entries; 0 failures", exit 0. It reports two lines more than `main`'s check, neither a failure. F-593's quotation after `MethodMapping.tex` is read as a section's heading, and the words "from `scala_src/linker/HygienicRenamer.scala`" in F-628's note are read as a provenance path.
- `ledger-clarity/apply.py` had nothing to do: the chunk changes no row. `ledger.py check`: "1798 rows, 0 fail the template".
- The two mechanical checks on `final.apply`: nothing printed. No line number stands in the ten entries.

Nothing on `main` was changed.

## Measures

- **Entries:** 10 at the base, 10 after.
- **Characters:** 13,284 become 16,328. **Openings:** 1,663 become 1,087.
- **Claims** (85 in `plan.md`): kept 81, some corrected or shortened; moved to another entry 0; cut to a pointer 2 (F-597's C6 to F-622, F-625's C4 to R-375); kept for a receiver's chunk 0; removed 2 (F-585's C3, F-622's C10); held 0.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 10 old, 10 new.
- **Tokens that the writer stream wrote:** 228,083 (`writer-1.log`) and 69,268 (`writer-2.log`, context 414,696), 297,351 in all.
- **Each entry's length.** "Check" is the checker's table, on the text before the fix round; "New" is the final text. "Bytes" is `wc -c` of the new line with its newline.

| Entry | Old | Check | New | Bytes | Opening old | Opening new |
|---|---|---|---|---|---|---|
| F-523 | 1,882 | 1,621 | 1,588 | 1,589 | 273 | 104 |
| F-524 | 1,036 | 769 | 833 | 834 | 126 | 102 |
| F-584 | 1,140 | 1,122 | 1,107 | 1,108 | 102 | 102 |
| F-585 | 1,321 | 1,495 | 1,557 | 1,558 | 165 | 157 |
| F-593 | 1,281 | 2,147 | 2,499 | 2,500 | 268 | 178 |
| F-597 | 2,013 | 2,060 | 2,230 | 2,231 | 221 | 91 |
| F-622 | 2,045 | 2,689 | 2,856 | 2,857 | 132 | 99 |
| F-625 | 732 | 698 | 698 | 699 | 107 | 101 |
| F-627 | 1,048 | 1,500 | 1,593 | 1,594 | 165 | 96 |
| F-628 | 786 | 1,192 | 1,367 | 1,368 | 104 | 57 |
| Total | 13,284 | 15,293 | 16,328 | 16,338 | 1,663 | 1,087 |

## For the coordinator

- **F-584, at the landing:** put a space into "at several places:`InstantiatingClassloader.forwardingMethod`", after the colon. `final.apply` holds the writer's text unchanged.
- **F-584, once climb batch 46 has landed:** strike `tupleElementsMethods` and `genericNarrowingFinder`. Both are gone on `origin/wip/46-m-hand`, and `forwardingMethod`, `tupleElementsBridge`, `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal` stand there. If this chunk lands after that batch, strike them in the same step. The names in the code that F-585, F-593, F-625 and F-628 give stand there too (by a search for the names).
- **Runs to give out** (`proposals.md`, "For a worker to run"): F-524's two methods called in a program, under walk and compiled, after which a ledger row is owed if they fail, since the specification declares them and no row holds the gap; F-597's 76 things on today's build; F-622's `=` between a library number and a program's type that has an `=` and no coercion from the number's type; F-585's share of methods that only open a size.
- **`representation-design/05-variance.md`, 5.3,** says "So the descriptor's one getter for each stem answers the lowest instance". By reading, `CodeGen.RttiClassAndInterface` does not do that.
- **`explorations/coordinator/tools/orientation/regression/key.md:231`,** "compares by `SEQV`, unless it declares an `=` (F-622)", is too wide: `concepts.md`, "For the skill writer", has the right form. The file is the orientation workflow's.

## For the chunks that follow

None. No claim of this chunk waits for another chunk, none came in from one, and no pointer outside the chunk is made wrong.
