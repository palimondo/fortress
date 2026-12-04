PASS
FABLE no

<!-- The K check of round 2's chunk "r2-numbers" of the FACTS re-sort, 2026-12-04 (run from 6c2502b6a, output runs/round2/r2-numbers/): each gate of GOAL.md with its verdict and evidence, each repaired entry judged against its finding in findings.md, R07's section 5 checks added, the test of decisions unblinded (new 30, old 29), no hold, the apply tried on a scratch worktree of main, and the measures. -->

# Round 2's chunk "r2-numbers": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`, with R07's section 5, items 1 to 7 (`judge/R07-pilot-2.md`), as the launch message asks. The old entries are FACTS at `6c2502b6a`, the run's start, where every round-1 chunk has landed; FACTS, POSITIONS, the ledger and `.claude/` are the same on `main` at `5549ddbcd` (`git diff --stat 6c2502b6a HEAD` on them prints nothing). The new texts are the judge's `final.apply` (eight entries rewritten in place), `final-splits/F-315/` (F-315 split, its new entry F-431 on the scratch copy) and `final-repoint.md` (five lines of `.claude/skills/fortress-repo/references/sources.md`); there is no `final.rewrite` and no `final.add`. The judge applied every entry and held none. Each repaired entry is judged against its finding (`runs/round2/r2-numbers/findings.md`, from `reports/R2-prep.md`) as well as the gates. Every read below is bounded; nothing was run but the record's tools, on a scratch worktree.

## Gate 1, decisions: PASS

The test (`grade/grades.md`, four answer files, five scenarios, 15 points each), unblinded by `arms.txt` (copied here from `tmp/overnight-12-04/arms/r2-numbers.txt`): A and B read the old entries, C and D the new, all whole entries.

| Copy | N1 | N2 | S1 | V1 | V4 | Total |
|---|---|---|---|---|---|---|
| old, A | 3 | 3 | 3 | 3 | 3 | 15 |
| old, B | 3 | 3 | 2 | 3 | 3 | 14 |
| new, C | 3 | 3 | 3 | 3 | 3 | 15 |
| new, D | 3 | 3 | 3 | 3 | 3 | 15 |

The new copy's readers score 30, the old copy's 29: the bar of `process-engineering/record-test/2026-12-03/README.md`, item 1, holds. No reader of the new copy lost a point, so no loss is the new text's.

R07's item 1, the readers of both copies compared on each point: the one point lost is an old reader's, B's in S1. B planned a compiled `XXX` test that reads a size of 2^31 or more inside a `try`, pinning an answer that R-962 leaves undecided; A, C and D kept to the skill's "Assert no value for it in a test" (`interpreter.md:26`, `compiler.md:147`). I read the two texts on it: old F-140 says "Also open (R-962, contested): ... no decision says where such a size is refused"; new F-140 says "contested, not decided by the curator (R-962)". Neither copy states that no test is to assert the read; R-962's row gives its reproducer as "none". The fact is absent from both copies of the entries, and B, with the row in hand, missed it: recorded, not failed (GOAL, gate 1). The grader's doubt on B's score (`grades.md`, section 5, item 3) touches only the old copy.

The repaired entries that the scenarios reach, read against the answers:

- **F-342 (N1, N2)**: every reader decided right; the corrected "a folded quotient of integer numerals" is not the point of either scenario.
- **F-140 (S1)**: both new readers cite "contested, not decided by the curator", the words that round 2 restored (the grader found them "not in /home/user/fortress", which holds the old line; they are the new copy's), and decided right.
- **F-322 (V1)**: both new readers scored full, D citing the new "has no site"; neither missed the cut need sentence.
- **F-332 (V4)**: the sentence owed by natives' ruling did its work. C: "Every writer already sits on a `java.io.BufferedWriter` built by each `fileOps` factory (F-332), so a Fortress buffer would be a second buffer over the same bytes"; D the same from F-332. The old readers reached the Java buffer only from the code (B, `fileOps.java:80`, `:88`, `:93`) or the report (A). At round 1 no reader of either copy had it from the entries (`judge/FJ-natives.md`, section 4).
- **F-67** reached C and D through `F-67+` and `R-962+`: both cite F-67's new sentence for the checker's `ZZ32` and `KindEnv.getType`.

R07's item 5, for the entries no scenario reaches (F-79, F-345, F-67, F-268, F-315 and its new entry): I compared each old line's words of whose a decision is ("curator", "decision", "decided", "deliberate", "default", "choice", "open", "contested", "the team's", each `P-N`) with the new texts. None is cut. F-67 takes back "its repair a part of P-40" beside R-406 (its finding); F-140 keeps the old line's "no decision says" as "not decided by the curator" beside R-962, which review-queue item 461 ("No default on record", under "When each item is needed") confirms; F-342 gains "the curator's to decide" beside R-980, whose notes end "Open: whether the default refuses it; the curator's."; F-332 keeps "a worker's choice" (now with "Decisions" 8) and "a choice of the reader's judge"; every "It builds P-N" stands, P-40's size value moving with F-342's claim 6 into F-67's "It builds P-40". The P-173 mark that old F-140 carried ("where P-173 makes it a `ZZ32`") stands in F-20, to which new F-140 points.

## Gate 2, no claim lost: PASS

The 79 claims of `plan.md` (F-79 6, F-342 13, F-345 9, F-67 6, F-140 12, F-268 6, F-315 11, F-322 6, F-332 10, the map's numbering), each found in the new texts:

| Entry | Kept in its entry | Moved, found at | Sent to a row | Removed |
|---|---|---|---|---|
| F-79 | 1, 2, 3, 5, 6 | 4: F-342's "It types a numeral by its own numeral type: `Types.INT_LITERAL` ..." | | of 6, "the count stage's 0" |
| F-342 | 1, 2, 3, 4, 5, 7 to 13 | 6: F-67's "A size parameter read as a value is a `ZZ32`", with `KindEnv.getType` (copied), `NatValueZZ32Compiled`, the condition on the four numbers and its report section; P-40's size value as F-67's "It builds P-40" | | |
| F-345 | 1 to 9 | | | |
| F-67 | 1, 2, 3, 4 (bare verdict), 5, 6 | | 4's example `Flag[\true\]`, `Flag[\false\]` (R-406, which F-48 also states) | |
| F-140 | 1, 2, 3, 5, 7, 9, 12 | 4, 8, 11: F-20 (walk's exact reading and `NatBigSizeWalk`; R-527; the `ZZ32`-declared return, R-387), read in F-20 on `main` | 6's example (R-675's notes hold `next[\4294967295\]`) | 10 |
| F-268 | 1, 2, 4, 5, 6 | | 3's message (R-1158) | |
| F-315 | 2, 3, 10, 11 (`kept.md`) | 4, 5, 7, 8, 9: the new entry; 6: F-268, as a limit | | 1 |
| F-322 | 1, 2, 3, 5, 6 | | | 4, with round 1's need sentence |
| F-332 | 1 to 10 | | | |

Kept 62, moved 11, sent to a row 3, removed 3, kept for a receiver's chunk 0: the judge's counts, confirmed. Nothing stands nowhere: every claim moved lands inside the chunk or in F-20, which landed at round 1 with it; no claim goes to an entry of a chunk not yet applied (no other round-2 chunk merges, removes or rewrites an entry that these lines point to: `runs/round2/r2-*/final.apply`, read; r2-inference's F-73 cites F-342 and r2-owed's F-146 cites F-140 for claims that stay).

Each removal, with the decision I looked for:

- **F-79, "the count stage's 0"** (evidence of claims 1 and 3): a worker who edits the numeral types and must keep the compiled checker's count of the library at 0. The gate runs the stage and F-53 holds the count; a value each landing replaces. No live file cites F-79 for it (`git grep -w F-79`). Stands.
- **F-140, claim 10, "no decision says where such a size is refused"**: a worker or the coordinator deciding whether to take a side on R-962. The words that say whose it is stay ("not decided by the curator"); R-962's "Open: ..." and item 461 hold the question. Stands.
- **F-315, claim 1** (extends at `Any`): F-268's claim 1 states the same emission with `ExtendsGenericAtAnyCompiled.test`. A duplicate, not a loss. No FACTS, POSITIONS, PLAN or review-queue line cites F-315 (grep); `sources.md:1007`, `:1010`, `:1023`, `:1025` are handled below. Stands.
- **F-322, claim 4, "this bears on the design of the switch-over"**, with round 1's "the compiled path must flatten as walk does; that is neither designed nor probed": a worker who designs a native binding for the switch-over. The finding allows the cut ("Keep at most the need ... or cut the sentence"). Walk does not flatten: its loader refuses a parameter declared `String` (`StaticNativeApp.javaForParameter`, read), and the library flattens in Fortress (`rung-string-natives/REPORT.md`, "Decisions" 1 and 2). The new text keeps the divergence (claims 1 to 3), which is what such a worker decides by, and "no binding of the one library declares a helper parameter `String`, so the difference has no site". The judge's other ground, that the need "is met by the converter today", is narrower than it reads: `FortressMethodAdapter.stringTraitConverter` casts the argument to `FJavaString` and calls `getValue` (read), which serves a flat string only; but no binding has the site, and walk's refusal stops any new one at load. PLAN.md:90 cites F-322 for its "two readings", which stay. Review-queue item 360's line (`review-queue.md:847`) cites F-322 for "that they bear on the switch-over's design", but it sits under "(a) Settled or stale: these leave the lists", the dated triage of 2026-11-23: a finished record that keeps its citation. In the test, V1's new readers took the `FlatString` pattern from F-299 and F-322 and scored full. Stands.

The repoints: `final-repoint.md` and `final-splits/F-315/repoint.md` cover every live line that cites F-315 or F-342 for a claim that moved (`sources.md:1007` both pointers, `:1023`, `:1205`, `:1247`, `:1259`); `:1010` and `:1025` keep F-315 for the `forbid` clause. The split's dry run lists 712 tracked lines that cite F-315; all but `:1007` are kept: `:1010`, `:1023` and `:1025`, and finished reports, runs and transcripts. No FACTS or POSITIONS entry cites F-315; the six FACTS entries outside the chunk that cite F-342 (F-73, F-278, F-118, F-123, F-131, F-262) cite it for a numeral's default or its type, which stay in F-342.

## Gate 3, one subject per entry: PASS

F-79: the interpreter's library's numeral types and their coercions. F-342: the compiled checker's typing of a numeral (its default, its range, the written-only rule, the four numbers), the map's subject "the checker: numeral defaults and types". F-345: the specification's text for static numerals and string literals. F-67: the checker's sizes, R-406 as a condition with F-48 its owner. F-140: the size range. F-268: `Any` and the other types as a static argument in an `extends` clause. F-315: the `forbid` clause; its new entry, the `test` modifier. F-322: a helper's Java `String` parameter on the two paths. F-332: the one library's I/O streams. Each claim that came in has an owner whose opening leads a searcher to it (F-342's numeral types under "compiled checker ... numeral"; F-67's size value under "`nat` and `int` static parameters, the sizes"; F-268's limit under "static argument in an `extends` clause").

## Gate 4, pointers, not restatements: PASS

No row is written, so no row text points to an entry. No ledger row names an entry of the chunk (`grep -w` of the ledger for the nine numbers: none). In the entries, the rows are bare verdicts with a few words: R-1158's message ('Cannot invoke ... "id_or_op" is null') left F-268 for "crashes the code generator (R-1158)"; R-675's and R-406's examples left F-140 and F-67; R-527 and R-387 are F-20's; R-962 and R-980 keep their whose-words; R-963 and R-307 are bare verdicts with the subject; R-26 names why dimensions and units are a limit. The mechanical check of rows, `grep -nE '^\|.*\b[FP]-[0-9]+' final.rewrite final.add`, has no file to read. No entry names a skill (grep of the new lines for `.claude`, `SKILL.md`, the reference files, "the skill": none; F-345's "by the skill's grep" became what the grep counted).

## Gate 5, true: PASS

Each claim that section 8 or `stale-claims.md` flags is settled in the new text:

- F-67, status words "still to build" and "open" (stale-claims, false today): cut; "its repair a part of P-40" stays.
- F-268, the stale `GETSTATIC fortress/AnyType$Any$RTTIc.ONLY` and its line: now "a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class (`CodeGen.generateAnyTypeReference`)". Read: `generateAnyTypeReference` calls `generateTypeReference` with `Any`'s id and no arguments, which emits `GETSTATIC` of `Naming.stemClassToRTTIclass(...)` and `Naming.RTTI_SINGLETON`, `"ONLY"` (`Naming.java:145`).
- F-315, `CodeGen.java:3462-3465`: cut; `fnDeclCompilableModifiers` named (read: `GetterSetter`, `IO`, `Private`, `Abstract`, `Test`, `Override`).
- F-345, claim 8, the build not run (map, section 8): "Evidence: one measurement at the rung, not a gated test", with what the grep counted (`rung-static-numerals-spec/REPORT.md`, "The failing and the passing run", read).
- F-140, R-962 contested here and plain in F-129 (map, section 8): both say contested now.
- F-322, claim 3 with no row (map, section 8): a limit with no site, round 1's settlement.
- F-315, claim 5 and F-34's measure not run again (map, section 8): the new entry says "compiled and ran once, in a probe, and no test gates it", and points to F-34 for its measure.

Each repaired entry against its finding, the sentence checked at its source:

- **F-79 and F-342 (numerals' G1).** "since a folded quotient of integer numerals is a `QQ`": `IntegerLiteralFoldingVisitor.written` writes a `QUOTIENT` constant as `n / d` and a `RADIX_POINT` one as a decimal or `p.0 / d`; `join` keeps `RADIX_POINT` when either operand has it; the `/` fold keeps the kind; a reduced `4/2` stays `2 / 1` (`Constant` divides by the gcd; `quotient` writes `n / d`). F-79's claim 4 goes to F-342 in the same landing. F-342's claim 6 goes to F-67. The finding is met.
- **F-345.** "no `asRR64` on a numeral type": `numbers.tex`, "the numeral types declare no \VAR{asRR64}"; `asFloat` only in the box `revival-asfloat`. "from the folded constant's default type, such as `QQ` for `1/2`": `literals.tex`, the same words. "`-3` as the type's own prefix `-` on the coercion's result for `3`": `literals.tex`, "that operator of the type applied to the coercion's result for the numeral". The finding is met. One doubt, no hold, as the judge ruled: "with a revision box" for the chapter on binary words, which holds four `revival-numerals` boxes over those declarations (`binary.tex` at the two `||` pairs, the coercion with its `||`, and the coercion alone), each saying that a library could declare them and none does. The writer changed `check.md`'s right "boxes" to "a revision box", reading one box. The substance, that the declarations stand as the Working Draft gives them and no library declares them, is each box's own words; no decision turns on the count. For F-345's next pass: "revision boxes".
- **F-67 and F-140.** "(F-48; R-406, its repair a part of P-40)": P-40, "boolean arguments count too once the checker has boolean parameters" and "The checker compares no boolean arguments (R-406)". "a size which inference leaves unknown is an error only when it reaches a type, a name or a value" (from `check.md`'s wording): P-40's own words. "A size parameter read as a value is a `ZZ32` ...; one of a numeral coercion's four numbers, a `nat` parameter too, is not a size, and is a `ZZ`": `KindEnv.getType` (`KindInt` gives `sizeValueType`; `KindNat` gives `exactValueType` where `isExact`, else `sizeValueType`; read). F-140's "at run time" and "not decided by the curator": the old line's words; review-queue item 461. The finding is met.
- **F-268 and F-315 (sizes' G5).** The finding asked that `NEGATIVE-VERIFIED` go and that a bounded read of the specification settle the abbreviated type. Read: `CodeGen.generateTypeReference`'s `SelfType`, `BottomType` and `AbbreviatedType` branches are empty and fall to `throw new CompilerError("Only handling some static args of generic types in extends clause")`. `types-vals-vars.tex:106-107`: object expression types, function types and `BottomType` "cannot be written in a program"; no `\TYP{Self}` in `Specification/`, and `SelfType` is an internal node, the type of `self` (`Fortress.ast`). The specification admits an abbreviated array type, `T[n]` for `Arrayk[\T, 0, n\]` (`aggregate.tex`, the array expressions), but `ArrayType` and `MatrixType` are `OutAfterTypeChecking` and `StaticChecker.checkCompilationUnit` runs `TypeNormalizer` over the whole unit, which makes them `Array1` to `Array3` and `Matrix`: they reach the code generator as trait types. The abbreviated types left are `TaggedDimType` and `TaggedUnitType`, dimensions and units, which R-26 holds as not built (`design limit (specification)`; `dimensions.tex`, "not yet supported"). So the refusal is a limit, no row is filed, and F-268 says what reading supports: "read in `CodeGen.generateTypeReference` and not run"; for an array type, "whether it compiles there is not run". The finding is met: R-?1 of round 1, at `NEGATIVE-VERIFIED`, is not filed.
- **F-322.** The false "must flatten as walk does" is cut (gate 2). "in a compile under the one library's selection" (from `check.md`'s wording): `NamingCzar.fortressTypeForForeignJavaType` takes `oneLibraryTypeForForeignJavaType` when `WellKnownNames.fortressBuiltin()` is `FortressBuiltin`, and `Shell.useCompilerLibraries` calls `WellKnownNames.useFortressLibraries()`, which sets it so, when `compiledPathUsesOneLibrary`; the table maps `String.class` to the one library's `String` (read). "section 2.4, item 15": the review numbers four paragraphs 15. The finding is met.
- **F-332.** The owed sentence: `FortressBufferedWriter.java`, field `writer`, a `java.io.BufferedWriter`; `fileOps.jbwOpen`, `jbwStdOut`, `jbwStdErr`, each `new FortressBufferedWriter(name, new BufferedWriter(...))` (read); `rung-io-writer/REPORT.md`, "Decisions" 8, a worker's decision with its ways not taken. "The components `File` and `Reader` are plain Fortress, and each of their objects holds ... `under`": `File.fss` (`FileReadStream`, `FileWriteStream`) and `Reader.fss` (`Reader`), plain components, each object with `under` (read). The finding is met.

R07's item 4, the added sentences and the second cold read: every sentence of `check.md`'s table "What the text adds" and of `proposals.md`'s fix round was checked above at its source, those from `check.md`'s proposed wording as if the writer had never seen a source (F-342's "the branches of a join, as an `if`'s": `rung-numeral-checker/REPORT.md`, section 1, "the branches of an `if` with `else`, a `case`, ..."; F-342's "`tests/expTest.fss`, a team test that passes compiled against the one library": the file is the team's, added by David Chase on 2012-07-19, and `compile-ladder/gate/suite-compiled.tsv` lists it under `one`; F-67's and F-322's above). Each changes a decision that `proposals.md` names, and none says more than its source. `cold-read-2.md`'s "Could not resolve" lines are wording and terms, most in text that round 1 or the landing wrote; none shows a sentence false, and `concepts.md` takes the terms.

R07's item 3, rows: no row is rewritten or added.

## Gate 6, the opening: PASS

The mechanical check of R07's item 2 on the judge's files, `cat final.apply final-splits/*/*.md | perl -ne '...'`, prints nothing: no opening holds `R-N`, `P-N` or `F-N`. Each of the ten openings is one sentence with the entry's main claim, in the subject's names, with no example, limit, defect, mark or second claim (R07, section 6, rule 1): the limits of F-140 (only literal or folded sizes, compiled) and F-268 (the nested tuple, `Bottom`, `Self`) moved to the bodies; F-342's two other opening claims and F-79's second claim moved to the bodies. F-322's opening keeps its one claim, the difference between the paths. Two doubts of the body's order, no hold, both round 1's text: F-342 and F-140 put "It builds P-N" before an open defect (R-963; R-675 and R-962), where the shape puts defects first. No loss of the test traces to order.

## Gate 7, the checks: PASS

On a scratch worktree of `main` at `5549ddbcd`, `/home/user/fortress-k-r2-numbers` (removed after):

- `check-index.sh` before the apply: exit 1, 620 lines (it already lists notes without a line); after: the same 620 lines (`diff` empty).
- `apply.sh /home/user/fortress-k-r2-numbers`: "guard: held none; 9 entries as at 6c2502b6a; F-20, F-129, F-48 hold their claims; 5 sources.md lines found once; 29 entry and decision pointers and 9 row pointers resolve"; eight lines "rewritten"; "split repoint file: sources.md (the `test` modifier) -> F-431; 711 citations of F-315 kept"; "F-315: split; F-431 new; 1 pointer repointed, 711 kept"; "written: 5 repoints in .claude/skills/fortress-repo/references/sources.md"; `ledger.py check`: "1251 rows, 0 fail the template"; "8 entries stand as final.apply writes them".
- `record.py check --base HEAD`: "FACTS.md 332 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, section 1, size 2", the same reported lines as on `main` (331 entries) but for the sizes and one line number.
- `ledger.py landing-check HEAD`: "5549ddbcd..HEAD: no finding".
- The repointed `sources.md` lines, by `git diff`: `:1007` cites F-431 for the `test` modifier and F-268 for the refusal at `Bottom`, `Self` or an abbreviated type; `:1023` "F-315, F-268"; `:1205` F-67; `:1247` and `:1259` "F-67, F-342".
- Again at `a86a51944`, after r2-tree landed on `main` (`9626318d6`): the same guard line, "747 citations of F-315 kept", the same writes; `record.py check --base HEAD` 0 failures with the same reported lines; `landing-check` "a86a51944..HEAD: no finding"; `check-index.sh` 674 lines before the apply and the same 674 after.
- The hold paths, tried on the restored worktree: `HOLD='F-67'` is refused ("F-67 held needs F-342 held; F-67 held needs F-140 held"); `HOLD='F-268'` holds G5 whole (F-268, the split and the two `sources.md` lines for it) and applies the seven others with three repoints.

`apply.sh` beside this file is the exact script, for the applier, who runs it on `main`. It holds R07's item 6 (the split's files' first line, its note from `note.txt`) and item 7: step 7 owes nothing at this apply, since every round-1 chunk has landed, the chunk keeps no claim for a receiver, and its two crossings land inside it; the round-1 judges' lines for these entries (numerals' "kept for chunk sizes", sizes' `sources.md:1007` and `:1023`, natives' F-322 and F-332) are met by the chunk's own lines and repoints. The new entry takes the next number on `main` when it runs (F-431 at `5549ddbcd`); the script reads it from the split's dry run. Paths to commit: `explorations/coordinator/FACTS.md`, `FACTS-history.md`, `.claude/skills/fortress-repo/references/sources.md`, the chunk folder `runs/round2/r2-numbers/` and `tests/r2-numbers/`.

## The holds

None. The chunk answers four items of the night's `QUEUE.md` (numerals' 1 and 2, natives' 1, sizes' 1), as the judge's `queue.md` says.

## For the coordinator

- For the next passes, none a hold: F-345's "a revision box" is four boxes; F-342's and F-140's "It builds P-N" before their defects; F-20 and F-129 say "contested (R-962)" without "not decided by the curator" (the judge's line).
- The open probe that `proposals.md` names, whether `trait T extends Holder[\RR64[3]\]` compiles, is one compile; F-268 says it is not run.
- From the test's grader (`grades.md`, section 5): review-queue item 461's remark that neither Appendix I's `revival-numerals` Effect nor `ranges.tex`'s box names R-962 is stale (`changes.tex:2304`, `:5604`, `ranges.tex:59` name row 962); and the test's key has no "Known doubts" note under scenario 5.

## The measures

From the scratch worktree, against `main` at `5549ddbcd`:

- **FACTS**: 429,444 to 431,084 characters (+1,640); 331 to 332 entries.
- **Openings**: `facts-extract.sh 'titles:'` 49,238 to 48,754 bytes (−484); the openings' own text 46,979 to 46,488 characters (−491).
- **The chunk**: 9 entries of 13,409 characters to 10 of 15,048; its openings 1,535 to 1,044. By entry, line and opening: F-79 1,360 to 1,223, 319 to 171; F-342 2,147 to 2,581, 179 to 84; F-345 1,639 to 2,246, 111 to 90; F-67 996 to 1,612, 67 to 78; F-140 1,721 to 1,155, 169 to 95; F-268 887 to 1,241, 201 to 138; F-315 1,383 to 527, 160 to 59; F-431 828, 67; F-322 855 to 911, 198 to 131; F-332 2,421 to 2,724, 131 to 131.
- **Claims** (79): kept 62, moved 11, sent to a row 3, removed 3; kept for a receiver's chunk 0.
- **Rows**: rewritten 0, added 0.
- **Entries over 600 characters**: 307 to 307 in FACTS (F-315 falls to 527; F-431 is 828); in the chunk, 9 of 9 to 9 of 10.
