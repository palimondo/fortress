<!-- The re-sort's chunk "natives", night of 2026-12-04: the judge's verdict on each of its 30 entries after the second cold read, with the source checked; each merge, split and move ruled as one group; the scratch run of the final files; the chunk's measures; and the lines for the chunks that follow. 29 apply, 1 hold (F-322). -->

# Chunk "natives": judgement

Base: `main` at `204fb4175`. FACTS, POSITIONS, the ledger, PLAN and the review queue last changed at `ac4e608ff`, before the chunk's assessor ran, so the writer's base is the judge's. Read: `proposals.md`, `proposals.apply`, `clean.txt`, `splits/`, `proposals.rewrite`, `repoint.md`, `concepts.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (its head and each entry's claims), `resort.md`, `GOAL.md`; each entry's old line; the rows R-75, R-368, R-408, R-845, R-849, R-865, R-882, R-885, R-928, R-1082; P-170; review-queue items 310, 319, 360, 364 and 402; the other chunks' judgements that name an entry of this one (numerals, comprises, integers); the code, tests, reports and skill lines named below.

**Verdicts: 29 apply, 1 hold.** Held: F-322 alone, for a sentence that states a consequence of a design option that was not taken (queue item 1). Every other entry applies, with its group.

`final.apply` is every block of `proposals.apply` but F-322's, in its order. `final.rewrite` is both lines of `proposals.rewrite` (R-845, R-885). There is no `proposals.add`, so no `final.add`. `final-splits/` is a copy of both folders of `splits/`, and `final-repoint.md` every line of `repoint.md`: each names an applied entry. `concepts.md` gains six terms from the second cold read.

## The groups

- **G1, F-299's split and the count: F-299 keeps the loader; its claims 2 and 10 (373 of 401 name a helper; the other 28 are `Reflect`'s glue) go to F-32; its claim 9's string family becomes the new entry of the string natives (`final-splits/F-299/new-1.md`), its table of the 373 by type removed; F-307's claim 6 is removed, since the new entry holds it.** With it go the cuts of "F-299 counts the bindings" in F-303, F-310, F-323, F-327, F-332 and F-333 (F-32 holds the count, and a worker who changes one family's binding does not need it); R-885's rewrite, which cuts "(F-299)"; the split's repoints (P-162, `PLAN.md:66`, `review-queue.md:842`, `:848`, `:881`, `:1342`); and the chunk's repoints of the count (`revival-page/update.py` and its README, `interpreter.md:116`, `PLAN.md:65`, `:66`'s first citation, `review-queue.md:860`, `plan-consolidate/brief-A.md:16`, `brief-common.md:24`). F-32 cannot take the count apart from F-299's cut, nor F-307 lose its claim 6 apart from the new entry. Applied.
- **G2, F-308's split and the division by zero: F-308 keeps the transfers; its claims 2, 5 and 7 and the first half of 6 become the new entry of `NN32`'s, `NN64`'s and `Char`'s bindings (`final-splits/F-308/new-1.md`); `NN64`'s getter `asRR64` (claim 7) goes to F-311; `NN32`'s and `NN64`'s `DIV`, `REM` and `MOD` by zero (claim 6's second half) and F-306's claims 3 and 6 (`ZZ64`'s and `ZZ`'s `DIV` by zero) go to F-312; F-24 points to F-312 for the five types.** The split's repoints (`PLAN.md:642`, `review-queue.md:1343`, `brief-A.md:17`) go with it, and R-885's rewrite, which also cuts "as F-308 states it". F-312 cannot take the claims apart from F-306's and F-308's cuts. Applied.
- **G3, F-330 merged into F-332.** Each of F-330's claims but its line citations is a sentence of F-332 (read against old F-330 one by one: the carrier, the natives on `fileOps`, the walk-world table, `FileNotFoundException`, the unbuffered `BufferedWriter` marked as a worker's choice with its report, `FileWriteStream`, the tests and `rung-io-writer/REPORT.md`). The repoints `PLAN.md:71`, `review-queue.md:863`, `:876` go with it, and P-164's two pointers by `record.py merge`. Applied.
- **G4, F-321's claim 5 into F-293.** `Library/CompilerSystem.fss` imports `systemOps`' `getArgs` and `getProperty` (read). Applied.
- **G5, R-845 with F-180.** R-845 loses "F-180's gap 3" for "Gap 3 of `perf-probes/prelude/natives-shape.md`, section 1" and "as P-58 takes for the library" for "the library's form"; F-180 names R-845 as claim 1's row. Applied.
- **Claims kept for a receiver's chunk:** F-301's claims 6 and 7 (F-11), F-328's 3 to 5 (F-123), F-333's 4 (F-351), F-421's 1 (F-92) and 4 (F-21, which does not take it: "For the chunks that follow"). Each stays as a sentence of its own; applied with its giver.
- **F-322, alone:** held. No row, repoint or other entry depends on its final text.

## Each entry

- **F-24: apply, G2.** "`DIV`, `REM` and `MOD` by zero on the five integer types raise `DivisionByZero` under walk (F-312)", as the check asked; R-347's number is cut as a closed row, its tests stay. Checked: old F-24, F-312's final text, `check.md` F-24.
- **F-301: apply.** The opening's unmeasured inlining moved to the body beside its limit ("Observed once, while the prelude declared the number types as traits and not since"); the second reader read the limit right, that a worker who relies on it measures again. Claim 4, the trait era's call chain, is removed: no live file names the springboard (the check's grep). Claims 6 and 7 stay word for word for F-11. Checked: old F-301, `check.md` F-301.
- **F-395: apply.** The R-1082 sentence now says what the refusal is (R-1082: a built-in number type named as a value does not compile), and the opening says "needs to name". `isNativeNumberObject` is a method of `BuildEnvironments.java`. "Native component" is in `concepts.md`. Checked: old F-395, R-1082.
- **F-32: apply, G1.** The check's coverage failure is closed: the 449's split stands whole as one measurement at `a1f8c4b8b`, which `PLAN.md:65` cites. The count of 373 of 401 is dated by `a2fdc0b4b`, the last commit that touched `Library/` or `ProjectFortress/LibraryBuiltin/` (`git log -1`), with what the count reads, the assessor's count (`assessment.md`, "Points for the whole chunk"). `args` is built in Fortress (P-170, read) over `programArgs` (F-337). The second reader's "live" is in `concepts.md`. Checked: old F-32 and F-299, P-170, `git log`.
- **F-293: apply, G4.** "That waits on the curator (review-queue item 319), and until then nothing deletes it" is item 319's default, word for word in substance ("nothing deletes `CompilerSystem` on P-37's strength until he answers"). Checked: old F-293 and F-321, `review-queue.md` item 319, `Library/CompilerSystem.fss`.
- **F-298: apply.** "`fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882)" keeps R-882's condition; the static flag is R-882's. R-849 is `CONTESTED`, class `deliberate`, and the entry says the choice is open. Checked: old F-298, R-849, R-865, R-882.
- **F-299: apply, G1.** The kept line names the loader's departures as the skill's `interpreter.md`, "Natives", names them (R-864, R-928, R-846, R-877; read), and `NativeHelperNonFlatStringWalk` is back among its refusals. Checked: old F-299, `interpreter.md` "Natives", R-928.
- **F-299's new entry, the string natives: apply, G1.** The `typecase` with a `fail` in its `String` arm is `rung-string-natives/REPORT.md`, "Decisions" 1 (fork 19), marked as a default that can be undone, as review-queue item 310 has it. `CLIMB-BATCH-26.md` calls it "the Fable judge's default", where the entry says "the rung's judge"; the mark tells a worker the same thing, that it is no ruling of the curator's. Its opening names the five natives that a search looks for. Checked: the report's "Decisions", `CLIMB-BATCH-26.md` section 1, review-queue items 310 and 402.
- **F-303: apply, G1.** The 61 are listed in `rung-number-objects/REPORT.md`, "What changed and why" (its `RR64` item, read), and the object holds 61 strings (counted). The `Float` sentence says that the name is gone and a binding over it is refused at load. Checked: old F-303, the report, `Library/FortressLibrary.fss`'s `RR64`.
- **F-306: apply, G2.** I settled the writer's question on the count by reading the objects: `ZZ64`'s 26 are the integers rung's 20 (`rung-natives-integers/REPORT.md`, "What changed and why") and `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` and `partitionL`; `ZZ`'s 22 are its 16 and `cmp`, `REM`, `MOD`, `GCD`, `LCM` and `CHOOSE`; 29 existing helpers and 11 new, as the entry says. So the count holds and needs no queue item. The opening's "the arithmetic, comparison and bit bindings" is the check's label for the 48 and is loose: the 48 include `ZZ64`'s `narrow`, `unsigned` and `big`, and leave out the shifts and the power, which are F-327's. The opening's claim still holds of every binding that it names (F-327 holds the shifts and powers, which name helpers and keep the glue's values), and no worker decides otherwise by it; "For the coordinator" gives the exact set for the next pass. Checked: old F-306, the objects `ZZ64` and `ZZ` in `Library/FortressLibrary.fss`, the integers report.
- **F-307: apply, G1.** Claim 6 is removed; F-299's new entry holds the natives over `FlatString`. `review-queue.md:328` cites F-307 with R-857, which stays. Checked: old F-307, `check.md` F-307.
- **F-308: apply, G2.** The kept line names its four compiled guards, so it needs no number written in after the split, and the generic owner's limit says why no binding meets it (`BuiltinPrimitiveRewriter.header`, the check's reading). Checked: old F-308, `check.md` F-308.
- **F-308's new entry, `NN32`'s, `NN64`'s and `Char`'s bindings: apply, G2.** Counted today in the objects: `NN32` 31, `NN64` 32, `Char` 41; less F-307's three and `NN64`'s `asNN32` (F-331), 100, of which the guards check 93, as the old text and `climb-batch-27/RECORD.md` give. "Under walk the 93 that the guards check" restores the old scope. Its opening leads a search for `NN32`'s bindings, which F-323's would not. Checked: the objects in `FortressBuiltin.fss` and `FortressLibrary.fss`.
- **F-309: apply.** The check passed it; the opening's second claim is in the body. Checked: old F-309 by word diff.
- **F-310: apply, G1.** The check passed it; 51 strings in `RR32` (counted). Claim 4 is removed: no live file names the shared helpers (the check's grep). Checked: old F-310.
- **F-311: apply, G2.** The opening names its six types: `RR64`'s getter is `self` and `QQ`'s is Fortress, so the old "each number type" would have been false. `NN64`'s getter names `simpleUnsignedLongArith.unsignedLongToDouble` (read in `NN64`), and `tests/NativeHelperFamilyUnsignedWalk.fss` asserts it (its header and the assertions "asRR64 of 0" onward); the `NN64` guards do not name it. Claim 3 cites `numbers.tex`, "Rational Numbers", the revival's text after P-165. Checked: old F-311 and F-308, the objects, the two Unsigned tests.
- **F-312: apply, G2.** `DIV` by zero is scoped to walk and names all five types, `ZZ32`'s with `tests/ZZ32DivisionByZeroWalk.fss` (it exists, and stays in F-299 too). The 626 pairs say what was printed. The second reader asked whether `DIV` raises on the compiled path; the sentence "A compiled helper raises `DivisionByZero` by its simple name ..." answers it for the helpers, as the integers rung's compiled guard asserts for `longOverflowingDiv` and `div` (`rung-natives-integers/REPORT.md`, "The tests"). Checked: old F-312, F-306, F-308, the ten `<type>DivisionByZeroWalk` and `<type>RemainderByZeroWalk` files.
- **F-314: apply.** The R-75 sentence is R-75's verdict: the prelude's `CompilerBuiltin.fsi` declares `nanoTime(): RR64`, the one library `ZZ64` (read in R-75). "In the one library" and "none of which holds static state" are in. Checked: old F-314, R-75.
- **F-321: apply, G4.** "every public method": `ForeignJava.recurOnClass` keeps a method only `if (isPublic(access))`, and `ForeignJava.java`'s only commit is the team's `5a68404fd` (2012). So the whole-class reading is the team's, a limit with no row. Checked: `ForeignJava.java`, `git log`.
- **F-322: hold.** The added last sentence, "After the switch-over the compiled code needs a Java string out of the one library's values, so the compiled path must flatten as walk does; that is neither designed nor probed", cites `reviews/string-natives-2026-11-05.md`, item 15 and "finding 6". Item 15 gives the need only: the compiled code needs a Java string out of the one library's values. Point 6 of section 6 (a) is a consequence of option (a), "The loader flattens every string argument, once, in one place", which was not taken: the built loader refuses a helper parameter declared `String`, and the library flattens in Fortress (`rung-string-natives/REPORT.md`, "Decisions" 1 and 2; F-299's new entry). So walk does not flatten, and F-396 has the compiled path carry the one library's `FlatString` over a payload class today, so "neither designed nor probed" may be false too. The second reader read "as walk does" two ways; a worker at the switch-over could build a flattening into the compiled rewrite that no design asks for. The check passed it, so the fix round did not touch it. Queue item 1. Checked: old F-322, the review's item 15 and section 6, the rung's "Decisions", F-396.
- **F-323: apply, G1.** The opening says what the natives share, P-162's: no bare helper reaches them. The power over `AnyIntegral` is corrected from the library: its `typecase` calls `self^(c.asRR64)`, `RR64`'s `^` at `RR64`, and the bare `^` at `ZZ32` on `doublePowInt` is a declaration beside it (`Library/FortressLibrary.fss`, `RR64`'s `opr ^`, read). Checked: old F-323, the library's `RR64`.
- **F-327: apply, G1.** `shiftCount` and `powCount` are methods of the glue class `interpreter/glue/prim/ZZ32.java` (read). Claim 4's helper counts and claim 5's pointer to the count are removed. Checked: old F-327, `ZZ32.java`.
- **F-328: apply.** The check passed it; `ObjectPrims.java`'s line numbers are cut. Its claims 3 to 5 stay as their own sentences for F-123; the numerals judge takes 3 and 4 only ("For the chunks that follow"). Checked: old F-328, `numerals/judgement.md`, F-123's line.
- **F-330: apply, G3** (merged into F-332).
- **F-332: apply, G3.** The compiled half is scoped to its tests: against the prelude, `FileOpsRaiseCaughtCompiled` holds `IOFailure` and `HelperRaiseMessageCompiled` `FileNotFoundException` (grep); under the selection, `OneLibraryCatchHelperRaises` holds `IntegerOverflow` and `FileNotFoundException` only (read). The second reader's "worker's choice" and "judge" are in `concepts.md`. Checked: old F-330 and F-332, the three tests.
- **F-333: apply, G1.** "Walk's former glue classes of the three arrays" and "a second initialisation of an element", as the check asked. Claim 4 stays as its own sentence for F-351. Checked: `check.md` F-333.
- **F-336: apply.** `Utility.singletonException` exists; "as the tests show" scopes the list. Checked: `Utility.java`.
- **F-337: apply.** `InstantiatingClassloader.mustUseSystemLoader` exists. Checked by grep.
- **F-106: apply.** The check passed it. The skill's `compiler.md:129` says the opposite of its claim 2, and `concepts.md`, "For the skill writer", lists it, with the gating test; the second reader's conflict is the skill's fault, not the entry's. Checked: R-368's notes.
- **F-421: apply.** Its opening states `DIVREM` and `DIVMOD`. Claims 1 and 4 stay as their own sentences; claim 4 has no receiver ("For the chunks that follow"). Checked: old F-421, `comprises/judgement.md`, `arrays/proposals.md`.
- **F-180: apply, G5.** The check passed it; the gap-5 patch is at `fc89ee7a5^` (`git show` prints it). Claim 6 (a raise named by a prelude class, against F-336) and claim 9 (a count read before `simpleIntLiteralArith.java` was deleted) are removed, as the map says. Checked: `git show`, R-845 old and new.
- **F-183: apply.** The added sentence on the one library's arrays now follows the vectors' sentences, so "Each access of these vectors' elements is boxed" keeps its subject. Claim 5 stays a limit with "(F-106, the team's limit)": the skip is the team's `SignatureParser.unsayable`, whose comment reads "We can't represent bytes, shorts or arrays yet" (read). Whether that "yet" asks for the case is the writer's open question: queue item 2. Checked: `SignatureParser.java`, F-106.

Every removal passes the test of "What stays, and what is removed": F-301's 4 (the trait-era call chain), F-303's 5 and 6 (the report lists the 61; the count's pointer), F-307's 6 (F-299's new entry), F-310's 4 and 7 (the report; the count's pointer), F-311's 4 and 5 (the team's `asFloat` and the new helpers, history), F-323's 9 and F-327's 5 (the count's pointer), F-327's 4 (the helper counts, history), F-330's 8 (line numbers), F-180's 6 and 9 (F-336 holds the raise; a stale count), and F-299's table of the 373 by type (each family's entry gives its own). `proposals.md` names the decision looked for in each; the checker searched for live citers and found none but those that `repoint.md` and the splits' files move.

## Rows

`final.rewrite` is both lines of `proposals.rewrite`. Neither names an `F-N` or a `P-N`. R-845 keeps its claim, status and class; "F-180's gap 3" becomes "Gap 3 of `perf-probes/prelude/natives-shape.md`, section 1", and "as P-58 takes for the library" becomes "the library's form"; three paths are shortened to `interpreter/...` and `compiler/...` to keep the notes under 700. R-885 loses "(F-299)" and ", as F-308 states it". Lengths with `wc -c`, row and notes cell: R-845 1,029 and 618; R-885 990 and 517. Both under 1,200 and 700.

## The scratch run

On a copy of `HEAD`'s tracked files at `/home/user/fortress/tmp/judge-natives/` (`git archive HEAD`, so that the splits write their repoints into copies, not through links into `main`), with `--root`:
- `ledger-clarity/apply.py` on this folder: "row 845: rewritten (1029 characters)", "row 885: rewritten (990 characters)", "apply.py: 2 changes".
- `record.py apply final.apply --by 'the re-sort, chunk natives'`: the 26 lines rewritten, "F-330: merged into F-332", "F-330: pointers rewritten in F-299, P-164".
- `record.py split F-299` with `final-splits/F-299/`: the dry run listed 1,676 lines that cite F-299 (244 more in the histories). I judged six as the new entry, by `final-splits/F-299/repoint.md` (P-162, `PLAN.md:66`, `review-queue.md:842`, `:848`, `:881`, `:1342`), and kept the rest. "F-299: split; F-422 new; 6 pointers repointed, 1670 kept". The tool repoints every citation of a line, so `PLAN.md:66`'s first F-299 also became F-422; `final-repoint.md` sends that one to F-32 by hand.
- `record.py split F-308` with `final-splits/F-308/`: 648 lines; three judged as the new entry (`PLAN.md:642`, `review-queue.md:1343`, `brief-A.md:17`). "F-308: split; F-423 new; 3 pointers repointed, 645 kept". Both new entries stand in "The checker and the one library", their givers' section.
- `record.py check` and `record.py check --base HEAD`: "FACTS.md 349 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same report as `main`'s (348 entries). `ledger.py check`: 1,235 rows, "0 fail the template". `ledger.py landing-check 204fb4175` with the copy's FACTS and POSITIONS: "no finding". `check-index.sh` reads `INDEX.md` against the tree, and the chunk's changes touch neither.
- P-164's "(F-330, F-332)" became "(F-332, F-332)" under the merge; the applier may write it "(F-332)".

Nothing on `main` was changed but this folder: `git status` shows no tracked file changed.

## Measures

- **Entries:** 30 at the base; 31 after (F-330 merged; F-422 and F-423 split off F-299 and F-308; F-322 held unchanged).
- **Characters:** 42,027 become 41,423. **Openings:** 5,586 become 4,633. Python `len` of each line, old at `main`, new from the scratch copy.
- **Claims** (248 in `plan.md` for the 30 entries): kept 198; moved 19; sent to a row 1; kept for a receiver's chunk 8; removed 14; gone at the base 2; held 6.
  - Moved: F-299's 2 and 10 (F-32) and 9's string family (F-422); F-306's 3 and 6 (F-312); F-308's 2, 5, 6 and 7 (F-423; 7's `asRR64` to F-311, 6's division by zero to F-312); F-321's 5 (F-293); F-330's 1 to 7, 9 and 10 (F-332).
  - Sent to a row, a bare verdict kept: F-298's 7 (R-882 holds the static flag).
  - For a receiver: F-301's 6 and 7; F-328's 3, 4 and 5; F-333's 4; F-421's 1 and 4.
  - Removed: F-301's 4; F-303's 5 and 6; F-307's 6; F-310's 4 and 7; F-311's 4 and 5; F-323's 9; F-327's 4 and 5; F-330's 8; F-180's 6 and 9. Gone at the base: F-323's 4 and 7. Held: F-322's 1 to 6.
  - From givers outside the chunk: none.
- **Rows:** 2 rewritten (R-845, R-885), 0 added.
- **Entries over 600 characters:** 30 of 30 old; 31 of 31 new.
- **Tokens that the writer stream wrote:** 150,354 (`writer-1.log`, context 386,762) and 76,525 (`writer-2.log`, context 244,325), 226,879 in all.
- **Each entry's length, old and new, and its opening's.** "Check" is the checker's table in `check.md`, on the text before the fix round; "New" is the final text, from the scratch copy.

| Entry | Old | Check | New | Opening old | Opening new |
|---|---|---|---|---|---|
| F-24 | 1,035 | 1,013 | 1,026 | 83 | 81 |
| F-301 | 1,768 | 1,447 | 1,466 | 186 | 96 |
| F-395 | 1,247 | 1,253 | 1,301 | 164 | 172 |
| F-32 | 1,895 | 2,080 | 2,233 | 134 | 177 |
| F-293 | 640 | 773 | 931 | 119 | 119 |
| F-298 | 2,075 | 2,058 | 2,085 | 136 | 136 |
| F-299 | 3,245 | 1,770 | 1,849 | 167 | 110 |
| F-299's new entry (F-422) | | 816 | 845 | | 251 |
| F-303 | 1,485 | 911 | 1,027 | 270 | 104 |
| F-306 | 1,305 | 1,032 | 1,073 | 200 | 163 |
| F-307 | 1,104 | 884 | 927 | 241 | 162 |
| F-308 | 2,090 | 1,225 | 1,337 | 309 | 175 |
| F-308's new entry (F-423) | | 1,140 | 1,225 | | 97 |
| F-309 | 981 | 981 | 981 | 259 | 131 |
| F-310 | 945 | 756 | 756 | 129 | 79 |
| F-311 | 718 | 821 | 866 | 259 | 124 |
| F-312 | 1,375 | 1,604 | 1,720 | 192 | 107 |
| F-314 | 1,059 | 1,219 | 1,247 | 301 | 222 |
| F-321 | 1,593 | 1,620 | 1,627 | 160 | 168 |
| F-322 | 855 | 1,042 | 855 (held) | 198 | 198 |
| F-323 | 1,183 | 1,253 | 1,298 | 136 | 188 |
| F-327 | 1,232 | 1,228 | 1,289 | 143 | 143 |
| F-328 | 1,004 | 1,006 | 1,006 | 101 | 101 |
| F-330 | 1,362 | merged | merged | 179 | |
| F-332 | 1,606 | 2,234 | 2,421 | 253 | 131 |
| F-333 | 1,757 | 1,805 | 1,822 | 126 | 126 |
| F-336 | 1,639 | 1,618 | 1,638 | 154 | 154 |
| F-337 | 1,176 | 1,143 | 1,143 | 202 | 202 |
| F-106 | 1,155 | 1,107 | 1,107 | 391 | 284 |
| F-421 | 1,286 | 1,343 | 1,343 | 95 | 106 |
| F-180 | 2,335 | 1,936 | 1,936 | 127 | 122 |
| F-183 | 877 | 1,024 | 1,043 | 172 | 204 |
| Total | 42,027 | 40,142 | 41,423 | 5,586 | 4,633 |

## For the coordinator

- **`revival-page/update.py` must change in the landing that applies G1.** It reads the count from F-299's opening (`and (\d+) of the one library's (\d+) live bindings name one\.$`) and stops with an error once F-299's split is applied. `final-repoint.md` gives the change: fetch F-32 and read the count from its body (`(\d+) of the one library's (\d+) live bindings name a helper\.`, which matches the scratch copy's F-32); the glue pattern matches F-32's body as it is. Keeping the count in F-299 instead would undo G1.
- **F-306's opening** names "the arithmetic, comparison and bit bindings"; the 48 that its body counts are the integers rung's 36 (with `ZZ64`'s `narrow`, `unsigned` and `big`) and `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `partitionL` of `ZZ64` and `cmp`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` of `ZZ`; the shifts and the power are F-327's. A later pass can name that set in the opening. No action turns on it.
- **The new entries' numbers** are F-422 and F-423 on the scratch copy, split in this order; on `main` they take the numbers that the landing's order gives (the chunk classes also adds two).
- `review-queue.md:1332` (item 307) and `:1438` (item 363), both closed, keep "F-299" for a count and for the string family; `final-repoint.md` gives the numbers if a closed item is repointed like a live line.
- The writer's question on F-306's count is settled by reading (above) and gets no queue item.

## For the chunks that follow

- **Kept in a giver for a receiver's chunk** (the applier cuts each sentence from the giver once its receiver's chunk lands, and repoints each line that cites the giver for it):
  - F-301's claims 6 and 7, "Escape analysis then removes every temporary box, a helper's result passed into another helper among them, and one box stays per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`." and "The library's form and the prelude's allocate the same.", for F-11, chunk runtime, which takes them with a copy of claim 8 (`runtime/proposals.md`, F-11). F-301's sentence "Observed once, ..." stays. F-40 and F-11 cite F-301 for these.
  - F-328's claims 3 and 4, "`Object.asString` is `self.ilkName`." and "Walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java`)", for F-123, chunk numerals, whose judge applied them there (`numerals/judgement.md`, G7). This chunk's writer put claim 5 in the same sentence as claim 4, to go with it; the numerals judge takes 3 and 4 only, and claim 5 stays in F-328. So the applier cuts claim 3's sentence and claim 4's words only, and keeps claim 5 as a sentence of its own with the frame it needs, for example "Walk's ilk gives `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64`, objects of those names (F-379), their own names, and a string object its own name, though walk instantiates a generic at its trait (F-344)."
  - F-333's claim 4, "The compiled transaction keys an element of `FortressArrayStore` by array and index (`TXReadSlot`, `TXWriteSlot`).", for F-351, chunk runtime (`runtime/proposals.md`, F-351), with `ArrayStoreJUTest` and `rung-array-store/REPORT.md` copied.
  - F-421's claim 1, "The one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table: a total comparison gives itself, and `EqualTo` gives `Unordered`.", for F-92, chunk arrays (`arrays/proposals.md`, F-92), with `comparison.tex`, `tests/LexicoUnorderedWalk.fss` and the report copied.
  - F-421's claim 4, "`Maybe` has the getter `isNothing`, as the specification gives.", has no receiver: the comprises judge did not take it into F-21 and left its home to this chunk (`comprises/judgement.md`, F-21). It stays in F-421 with `tests/MaybeIsNothingWalk.fss`, off F-421's subject, and is cut at no landing; the next pass of F-421 gives it an entry of its own or removes it by the decision test.
- **Claims of a giver outside the chunk that now stand in this chunk too:** none.
- **Claims whose home departs from the map or lies outside the chunk:** F-308's bindings in the new entry F-423, not F-323; F-312's claims 1, 3 and 6 stay in F-312, not F-323; `NN64`'s `asRR64` in F-311; F-299's claim 9's string family in the new entry F-422, where the map cuts it; F-32's claims 3 and 4 kept, where the map cuts them; F-321's claim 2 and F-183's claim 5 limits with no row, where the map files rows; F-322's claim 3 (held) stays as the base has it, and the map's new row for it waits for F-322's next pass; F-328's claim 5 (above).
- **`repoint.md`'s part for the applier**, applied (`final-repoint.md`): F-331 (chunk integers, held there at its base text) says "F-299 counts the bindings": cite F-32, or cut the sentence by its chunk's test. F-111 (chunk export) and P-169 cite F-299 for the loader and keep it. P-164's pointers go by `record.py merge` (tidy "(F-332, F-332)"), P-162's by `record.py split`. Outside the record: `revival-page/update.py` and `README.md:39`, `interpreter.md:116`, `PLAN.md:65`, `PLAN.md:66`'s first citation (after the split's tool), `review-queue.md:860`, `brief-A.md:16` and `brief-common.md:24` to F-32; `PLAN.md:71`, `review-queue.md:863` and `:876` to F-332.
- **For the skill writer** (`concepts.md`, "For the skill writer"): `compiler.md:129` (the private methods), `interpreter.md:116` (the count) and `library.md:23` (`asFloat`) are false.
