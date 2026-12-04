<!-- The re-sort's chunk "classes", night of 2026-12-04: the judge's verdict on each of its 28 entries after the second cold read, with the source checked; each merge, split and move ruled as one group; the scratch run of the final files; the chunk's measures; and the lines for the chunks that follow. 27 apply, 1 hold (F-23). -->

# Chunk "classes": judgement

Base: `main` at `835caab15`. FACTS, POSITIONS and the ledger are unchanged since the assessor's `a8e937ab8` (`git diff a8e937ab8 HEAD` on the three files is empty). Read: `proposals.md`, `proposals.apply`, `clean.txt`, `splits/`, `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (its head and each entry's claims), `resort.md`, `GOAL.md`; each entry's old line, by a word diff against its final line; each row named below; P-38; the code, reports and skill lines named below. F-233 and F-389 are not in this run: the assessor kept them as they stand.

**Verdicts: 27 apply, 1 hold.** Held: F-23 alone, for a cause that its final text states and no source gives (queue item 1). Every other entry applies, with its group.

`final.apply` is every block of `proposals.apply` but F-23's, in its order. `final.rewrite` is every line of `proposals.rewrite`, `final.add` every row of `proposals.add` with its section and label lines, `final-splits/` a copy of both folders of `splits/`, and `final-repoint.md` every line of `repoint.md`: each names an applied entry. `concepts.md` gains eight terms from the second cold read.

## The groups

- **G1, the math items and the tuple binding: F-387 into F-363; F-398's claims 1 and 2 into F-363 and claims 3 to 12 into F-369, F-398 merged into F-369.** F-363 states F-387 whole and walk's subscript, with F-398's walk test and report copied; F-369 states walk's tuple binding at the top level and as a field. The repoints `sources.md:1435` and `review-queue.md:991` (F-387 to F-363) go with it. F-398's claims 1 and 2 and F-387 cannot land apart from F-363, nor F-398's other claims apart from F-369, so the four entries are one group. Applied.
- **G2, the `override` modifier: F-400's claims 4, 6 and 7 into F-88.** F-88 holds the checker's reading of what an `override` overrides and its refusals (R-1107, R-1108), with `XXXOverrideNothingCompiled`; F-400 keeps the code generator's `override` and points to F-88. The repoints `sources.md:1567` and `key.md:166`, `:167`, `:168`, `:170`, `:172`, `:173`, and F-292's pointer for the applier, go with it. Applied.
- **G3, the type assumption and the trait table: F-391's claims 4 and 5 into F-325; F-352's claim 8 into F-391; R-1089 without "F-391" and "P-38".** The repoints `sources.md:1465` and `review-queue.md:995` (F-391 to F-325) go with it. Applied.
- **G4, F-362's split:** F-362 keeps the two operator forms; its claim 6, the regenerated parsers, becomes a new entry in "The harness and the gate", against the map. Applied.
- **G5, F-416's split:** F-416 keeps the front end's scopes, and claims 7 and 8 for their receivers' chunks; claims 1 and 2, a `dim` without its `default` clause, become a new entry beside it, not F-182 as the map gives (the harness chunk agrees, `harness/proposals.md`, its F-182 lines). Applied.
- **G6, rows of single entries:** R-701 (F-181), R-1171 (F-378), the new rows R-?1 (F-267), R-?2 (F-409) and R-?3 (F-368). Applied with their entries.
- **F-23, alone:** held. No row, repoint or other entry depends on its final text.

## Each entry

- **F-22: apply.** The check's coverage failure is closed: "The link step rewrites such a reference to the component only when the repository names it" is back, word for word from the old line, so the repair's one place stays the repository. `linker/LinkShell.java` exists with `alink` and `clink`; walk refuses "at load", since it generates no code. The messages and the workaround stand in R-320. The second reader's doubt on "it" in "names it" is the old text's and changes no action. Checked: old F-22, R-320, `check.md` F-22.
- **F-23: hold.** The final text turns the old "and" into "so": "`createSpan` steps back over spaces only, so a declaration that ends in `end` is unaffected". R-359 and the report's D1 give the stepping over spaces only as the cause of the comment that stays in the span, and say that which productions take in the comment was not traced; nothing gives a cause for the `end` exemption. The entry would say more than its source (gate 5), and the second reader stopped on the same "so". The check passed it, so the fix round did not touch it. Queue item 1. Checked: old F-23, R-359, `rung-library-comments/REPORT.md` section 6, D1.
- **F-39: apply.** The fix is in, from its source's words: the compiled path writes the operator's name into the mangled names of the class and its methods, once, at instantiation, and "On neither path does code read the operator at run time" (`perf-probes/nat/opr-kind-history.md` section 3, as the check quotes it). "only test files declare one" replaces the false count of nine (twelve by the assessor's strict grep). The second reader's two readings of R-1157's form are the row's to settle. Checked: old F-39, `check.md` F-39, `assessment.md` settlement 1.
- **F-88: apply, G2.** "equal parameter types included" is now "one at an inherited declaration's own parameter types, which overrides nothing", which is the report's "Equal parameter types override nothing" (`rung-override-compiled/REPORT.md`, "The checker (fork O2)"). R-1107's sentence reads as the row says: the override overrides `A`'s `f` only by the `where` clause's bound, and the checker refuses it; the second reader took that reading. Its "override" and "`XXX`" questions are terms, added to `concepts.md`. Checked: old F-88 and F-400, R-1107, R-1108, the report's section.
- **F-226: apply.** The check passed it; only the closed rows R-561 and R-627 are cut, and the named tests hold the properties. Checked: old F-226 by word diff.
- **F-267: apply, G6.** "a subtrait" is corrected to an object below the trait, since `AbstractMethodChecker.check()` visits object declarations and object expressions only (the check read the code); the evidence reads "read in the code (R-?1 gives the commit)", as the check asked. The message and the probes' names and commit are R-?1's. Checked: old F-267, R-?1 in `final.add`, `assessment.md` settlement 2.
- **F-320: apply.** The check passed it. Claim 5, a measure of one day on `dbf4825e0`, is removed: F-34 holds the present count, none refused, and no live file cites F-320 for it. Each refused form names its row (R-304, R-1203, R-1204). Checked: old F-320, F-34.
- **F-325: apply, G3.** The dropped condition is back: "of an overloaded method whose receiver is assumed too", from the old line and `XXXAsIfPartialReceiverCompiled`; "among them" leaves the list open, as the skill's `compiler.md` refuses one more form. F-391's claims 4 and 5 hold for any trait, not only an api's: R-1088 gives the same stop "at a local trait". The tuple under an assumption is a property with its test (`tests/AsIfTupleWalk.fss`). Checked: old F-325 and F-391, R-1088, `rung-api-method-index/REPORT.md`, "What changed and why", item 3.
- **F-338: apply.** Claim 3 stays against the map's cut, marked as the worker's choice ("Decisions" 5 of `rung-api-method-index/REPORT.md`, which I read: "`CodeGen.firstSupertraitMethods` left as it is"). The test's folder is named. "A worker's choice" is in `concepts.md`. Checked: old F-338, the report's "Decisions".
- **F-391: apply, G3.** The search is said in full and the arrow as the one that `OverloadingOracle.lteq` compares, from the report. F-352's claim 8, that the search stays, is here, not in the map's F-372, beside this entry's own claim that no compiled test reaches it (`assessment.md` settlement 12; "Decisions" 4: "it goes with the prelude"). The second reader's "the prelude's four components" against the skill's three files: the search answers from `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra` and `GeneratorLibrary` (`scala_src/typechecker/TraitTable.scala`), and the report calls them the prelude's names; the term is added to `concepts.md`, and no action turns on the count (see "For the coordinator"). Checked: old F-391, `TraitTable.scala`, the report's section "The trait table's search by the prelude's names" and its "Decisions".
- **F-392: apply.** The check passed it; R-1093's notes hold the code generator's half (`CodeGen.typeVariableMethodOwner`). Checked: old F-392 by word diff.
- **F-393: apply.** R-983's pointer now says what stays open, "which a task still captures and never reads", as R-983 says ("the extra value is passed to the task and never read"). Claims 3 and 4, one scratch-copy run, are removed against the map: F-396 holds the present run with the verifier on and R-1054 the two `RangeInternals` methods; no live file cites F-393 for them. The coercion parameter `r` is added to `concepts.md`. Checked: old F-393, R-983, F-396, R-1054.
- **F-394: apply.** "to the distance or the checker count (F-53)" keeps both measures; P-146 has its words. The second reader's "the same parameter types" is the old text's. Checked: old F-394, `check.md` F-394.
- **F-409: apply, G6.** R-?2's claim now says that the class writer does not see the case, as `SKEPTIC.md`, "The failure-mode question", says; `CONTESTED` with reproducer `none` fits an unobserved limit. Checked: old F-409, R-?2, `check.md` F-409 and its rows.
- **F-362: apply, G4.** The kept line holds the two operator forms with the files for the line numbers. The new entry's opening holds one claim, and the commit of the parsers is marked as a worker's choice with its reason, as the check's second way gives it. The check's first way was to remove it, since the skill's `references/toolchain.md`, "Generated sources", already says that the parsers are committed. The entry is the old line's claim 6, moved, not a new sentence, and it adds what the skill's line lacks: the two files and why a branch commits them before its gather ("Decisions" 5 of `rung-parser-declarations/REPORT.md`, which I read: "the build decides by file dates, so a fresh checkout would run the base's parser"). That changes what a worker does after a grammar edit on a branch, so it passes the test. Checked: old F-362, the report's "Decisions" 5 and "Points to report reached" 7, `toolchain.md:12-15`.
- **F-363: apply, G1.** The coverage failure is closed: "of these, only a subscript is compiled by a test, `Maker.f()[5]^2`". "may write a subscript and the math items after it without parentheses, as `x[5]^2`, `g[1][2]` and `x[5]k`" restores F-387's "may" and its antecedent. "a call in parentheses, as `(f(x))`" in the opening keeps a reader from taking `f(x)^T` for a form that compiles; it spells the construct, as the check asked. R-1114 holds the selector after a superscript. Checked: old F-363, F-387, F-398, R-1114, R-1163.
- **F-369: apply, G1.** The two sentences that the first reader could not read are said plainly, the second from `Decls.scala`'s comment and its `checkExpr` against the tuple of the names' types (the check read them). The wildcard case is marked as "Decisions" 3 of `rung-tuple-binding/REPORT.md`, which I read ("a binding of wildcards only emits nothing ... never evaluated"); R-1011 stays as the first-read rule's defect, which its claim is. The walk message is marked with "Decisions" of `rung-walk-subscript-tuple-binding/REPORT.md`, whose decision 3 builds the reference that it names. Claim 8 is removed: F-58 holds the model's site at line 72. Checked: old F-369 and F-398, R-1011, both reports' "Decisions", F-58.
- **F-372: apply.** "Both readings" are named, and the two-path case says that the code generator writes the lower declaration by the first reading, from "What the specification settles" of `rung-method-forwarders/REPORT.md`. R-1037's scope is the row's, "where the traits have static parameters". The second reader's question of what a worker's choice binds is in `concepts.md`; `review-queue.md` item 559 already asks the curator about the two-path case. Checked: old F-372, R-1037, `check.md` F-372.
- **F-378: apply, G6.** The check passed it. The plan word "only after the switch-over" is replaced by what holds now, R-1171 and R-1054, from R-1171's notes; R-1171 loses "(F-378)" for words. Checked: old F-378, R-1171 old and new.
- **F-387 (merge into F-363): apply, G1.** All five claims stand in F-363; its live citers are repointed.
- **F-398 (merge into F-369): apply, G1.** Claims 1 and 2 stand in F-363, 3 to 12 in F-369, and 10 to 12 are copied to F-363. No live file cites it.
- **F-399: apply.** The check passed it; only line numbers are cut, and `compiler/OverloadSet.java` stays named.
- **F-400: apply, G2.** The check passed it. Each wall names its own row (R-1230, R-1106); "a valid `override`" with the pointer to F-88 keeps a reader from taking every `override` as accepted. Checked: old F-400 by word diff.
- **F-406: apply.** "the dotted call `c.t(v)`, which carries no arrow, the type that the checker gives every other call" is the report's section 1; "the batch plan's default (fork M2)" names whose default it is. Claim 7 stays as its own sentence, with its corrected evidence, until the chunk comprises lands; its judge applied it into F-225. The second reader's "fork", "principal member" and "worker's choice" are in `concepts.md`. Checked: old F-406, `check.md` F-406, `comprises/judgement.md`, G6.
- **F-414: apply.** The check passed it. Claim 3 stays as its own sentence until the chunk runtime lands, then F-117 (`runtime/proposals.md`, F-117).
- **F-416: apply, G5.** The kept line's front end is in `concepts.md`. Claims 7 and 8 stay as their own sentences, with their tests, for their receivers. The new `dim` entry departs from F-182 rightly: walk loads `dim Length`, and only the compiled checker refuses a `dim` (R-26), where F-182's forms stop both paths in the index builder. Checked: old F-416, `assessment.md` settlement 9, `harness/proposals.md`, `overloading/proposals.md`.
- **F-368: apply, G6.** R-?3 holds the code generator's missing case for an array literal by reading (`CodeGen` has no `ArrayElements` case, as the check found), `CONTESTED`; the skill's false line on R-1024 is listed for the skill writer, and "paste" is in `concepts.md`. Checked: old F-368, R-?3, R-1024 (`FIXED`), `tests/ArrayLiteralLocalVar.fss` as the check read it.
- **F-181: apply, G6.** The check passed it. Claim 6 is R-701's claim; claim 9 is F-320's; claim 8 stays until the chunk runtime lands. R-701 loses only "F-181.". Checked: old F-181, R-701 old and new.

Every removal passes the test of "What stays, and what is removed": F-22's claim 7 (the report's two unbuilt repairs, a plan; the entry says that the missing step is the repository's), F-320's 5 (F-34), F-393's 2 to 6 (history of the fixed R-1078; F-396 and R-1054; a line number), F-369's 8 (F-58), F-399's 3 and F-181's 9 (a line number; F-320). The checker searched for live citers of each and found none.

## Rows

`final.rewrite` and `final.add` are every line of their proposals. No row names an `F-N` or a `P-N`. R-701 and R-1171 differ from their rows, by word diff, only in the entry number cut (R-1171's "(F-378)" said in words). R-1089 also says P-38's substance in words: "The prelude's text is not repaired, by the curator's decision; the placeholder goes with the prelude at the switch-over", which is P-38's opening ("The compiler prelude's own text is not repaired: its defects go with it at the switch-over"). Lengths with `wc -c`, row and notes cell: R-701 1,107 and 625; R-1089 1,098 and 691; R-1171 872 and 405; R-?1 1,078 and 624; R-?2 822 and 417; R-?3 743 and 392. All under 1,200 and 700. Applied entry lines with `wc -c`, in bytes: F-22 1,146, F-39 1,324, F-88 1,424, F-226 1,208, F-267 842, F-320 1,434, F-325 2,578, F-338 711, F-391 1,247, F-392 707, F-393 632, F-394 1,466, F-409 1,084, F-363 3,089, F-369 2,976, F-372 1,865, F-378 1,444, F-399 1,315, F-400 1,103, F-406 2,146, F-414 521, F-368 1,336, F-181 1,457; the splits' F-362 1,135 and its new entry 547, F-416 1,679 and its new entry 363.

## The scratch run

On a copy at `/home/user/fortress/tmp/judge-classes/` (FACTS, POSITIONS, the ledger and their histories copied at their paths; the rest of the tree linked in), with `--root`:
- `ledger.py add` of `final.add`'s three rows: rows 1237 (section 2), 1238 and 1239 (section 12). I replaced `R-?1`, `R-?2` and `R-?3` by those numbers in a copy of `final.apply`; the real numbers are the ones that the landing gives.
- `ledger-clarity/apply.py` on this folder: "row 701: rewritten (1107 characters)", 1089 (1,098), 1171 (868); "apply.py: 3 changes".
- `record.py apply --by 'the re-sort, chunk classes'`: the 23 lines rewritten, "F-387: merged into F-363", "F-398: merged into F-369".
- `record.py split` of `final-splits/F-362` with its `section.txt`, then of `final-splits/F-416`: the dry runs listed 4 and 5 citations outside the parts (review-queue items 544 and its neighbours for F-362; `CLIMB-BATCH-37.md`, F-403, `climb-batch-workflow.js` and `record-consolidation-plan.md` for F-416), each for a claim that the kept line holds, so each was kept; "F-362: split; F-422 new; 0 pointers repointed, 4 kept" and "F-416: split; F-423 new; 0 pointers repointed, 5 kept".
- `record.py check` and `record.py check --base HEAD`: "FACTS.md 348 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same as `main`'s check. `ledger.py check`: 1,238 rows, "0 fail the template". `ledger.py landing-check a8e937ab8`: "no finding". The copy's FACTS holds no pointer to F-387 or F-398.

Nothing on `main` was changed: `git status` shows no tracked file changed.

## Measures

- **Entries:** 28 at the base; 28 after (F-387 and F-398 merged; two new entries split off F-362 and F-416; F-23 held unchanged).
- **Characters:** 37,606 become 37,313. **Openings:** 5,006 become 4,123. Python `len` of each line, old at `main`, new from the scratch copy.
- **Claims** (245 in `plan.md` for the 28 entries): kept 189; moved 25; sent to a row 11; kept for a receiver's chunk 5; removed 10; gone at the base 2; held 3.
  - Moved: F-391's 4 and 5 (F-325); F-362's 6 (its new entry); F-387's 1 to 5 (F-363); F-398's 1 and 2 (F-363) and 3 to 12 (F-369, with 10 to 12 copied to F-363); F-400's 4, 6 and 7 (F-88); F-416's 1 and 2 (its new entry).
  - Sent to a row, a bare verdict kept: F-22's 5 and 8 (R-320); F-267's 1 (R-?1); F-325's 6 and 7 (R-818, R-1216, R-1217); F-392's 3 (R-1093); F-394's 3 (R-1094); F-409's 6 (R-?2); F-363's 14 (R-1163's workaround); F-368's 5 (R-?3); F-181's 6 (R-701).
  - For a receiver: F-406's 7, F-414's 3, F-416's 7 and 8, F-181's 8.
  - Removed: F-22's 7, F-320's 5, F-393's 2 to 6, F-369's 8, F-399's 3, F-181's 9. Gone at the base: F-39's 5 and 6. Held: F-23's 1 to 3.
  - From a giver outside the chunk: F-352's claim 8, placed in F-391.
- **Rows:** 3 rewritten (R-701, R-1089, R-1171), 3 added (R-?1, R-?2, R-?3).
- **Entries over 600 characters:** 23 of 28 old; 24 of 28 new (F-23, F-414 and the two new entries are under).
- **Tokens that the writer stream wrote:** 261,314 (`writer-1.log`, context 261,314) and 68,962 (`writer-2.log`, context 278,349), 330,276 in all.
- **Each entry's length, old and new, and its opening's.** "Check" is the checker's table in `check.md`, on the text before the fix round; "New" is the final text, from the scratch copy.

| Entry | Old | Check | New | Opening old | Opening new |
|---|---|---|---|---|---|
| F-22 | 1,480 | 1,045 | 1,146 | 139 | 139 |
| F-23 | 524 | 668 | 524 (held) | 176 | 176 |
| F-39 | 1,217 | 1,238 | 1,324 | 157 | 127 |
| F-88 | 594 | 1,348 | 1,424 | 176 | 130 |
| F-226 | 1,224 | 1,208 | 1,208 | 245 | 245 |
| F-267 | 544 | 833 | 846 | 185 | 166 |
| F-320 | 1,532 | 1,408 | 1,434 | 133 | 136 |
| F-325 | 2,692 | 2,537 | 2,578 | 443 | 137 |
| F-338 | 585 | 696 | 711 | 154 | 154 |
| F-391 | 1,246 | 1,154 | 1,247 | 245 | 167 |
| F-392 | 683 | 707 | 707 | 91 | 91 |
| F-393 | 1,244 | 587 | 632 | 194 | 195 |
| F-394 | 1,489 | 1,376 | 1,466 | 185 | 143 |
| F-409 | 1,076 | 1,084 | 1,086 | 316 | 85 |
| F-362 | 1,338 | 1,125 | 1,125 | 108 | 151 |
| F-362's new entry | | 389 | 553 | | 153 |
| F-363 | 2,182 | 2,952 | 3,089 | 77 | 224 |
| F-369 | 2,000 | 2,898 | 2,976 | 161 | 116 |
| F-372 | 1,819 | 1,747 | 1,865 | 206 | 191 |
| F-378 | 1,323 | 1,424 | 1,444 | 127 | 138 |
| F-387 | 757 | merged | merged | 226 | |
| F-398 | 1,774 | merged | merged | 132 | |
| F-399 | 1,357 | 1,315 | 1,315 | 125 | 125 |
| F-400 | 1,789 | 1,103 | 1,103 | 184 | 122 |
| F-406 | 1,842 | 2,086 | 2,146 | 153 | 203 |
| F-414 | 507 | 521 | 521 | 119 | 79 |
| F-416 | 1,795 | 1,679 | 1,679 | 203 | 174 |
| F-416's new entry | | 363 | 369 | | 71 |
| F-368 | 1,374 | 1,336 | 1,338 | 127 | 127 |
| F-181 | 1,619 | 1,457 | 1,457 | 219 | 158 |
| Total | 37,606 | 36,284 | 37,313 | 5,006 | 4,123 |

## For the coordinator

- F-391's "the prelude's four components" follows its report, which calls the four apis of the search the prelude's names; the skill's prelude is three files, and the fourth api is `GeneratorLibrary`. No action turns on it: the search goes with the prelude (the report's "Decisions" 4). A later pass may name the four apis in the entry; `concepts.md` now gives them.
- F-362's new entry restates in part the skill's `references/toolchain.md`, "Generated sources" ("These generated sources are committed: ... The parser grammars generate the parsers"). What it adds is the two files and the reason a branch commits them before its gather. A skill-writer pass that writes that reason into `toolchain.md` makes the entry removable at the next re-sort.
- The new rows are labelled R-?1 to R-?3 in `final.add` and in the entries that cite them (F-267, F-409, F-368); the coordinator numbers them when he applies `final.add` with `ledger.py add`, and replaces the labels in `final.apply` before `record.py apply`. The split's new entries take their numbers from `record.py split` (F-422 and F-423 on the copy).
- F-23's held text, with "and" in place of "so", would apply as it stands; queue item 1 says so.

## For the chunks that follow

- **Kept in a giver for a receiver's chunk** (the applier cuts each sentence from the giver once its receiver's chunk lands):
  - F-406's claim 7, "The checker accepts a comprised object's functional method at a narrower return type than its trait's, since the signatures read `self` at the trait (F-408; `compiler_tests/ComprisesFunctionalMethodNarrowedReturn`; `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why", item 1).", for F-225, chunk comprises, whose judge applied it there. F-225's sentence cites F-408, which lists the test, so nothing is lost with the cut. The assessor's other home, F-408 (chunk export), is not needed.
  - F-414's claim 3, "The compiled path runs a local `var` of a tuple type: `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back.", for F-117, chunk runtime, with `TupleLocalVarCompiled` and the report pointer copied there (`runtime/proposals.md`, F-117).
  - F-416's claim 7, "Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.'", for the new entry F-?1 of the chunk overloading, not F-419 as the map and `proposals.md` give it (`overloading/proposals.md`, its F-416 line). Its test `tests/UndeclaredChainOperatorWalk.fss` and the words "for the chain operator" leave F-416's test list with it.
    F-403 (chunk integers) points to F-416 for this claim at the base ("is refused at load under walk (F-416)"); the integers judge applied the cut of that sentence (`integers/judgement.md`, measures: "F-403's 10 (F-416 holds it)"). If F-403 still cites F-416 for it when the claim moves, the applier repoints it to the overloading chunk's new entry.
  - F-416's claim 8, "`RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one.", for the new entry F-?1 of the chunk harness, in "The harness and the gate", not F-100 (`harness/proposals.md`, its F-416 line). Its test `RatsTempDirJUTest.java` and the words "for the parser's folder" leave with it.
  - F-181's claim 8, "An array comprehension has no case either.", for the chunk runtime, which files it as its new row R-?1 (sibling R-50), not into F-34 (`runtime/proposals.md`, F-34). Once that chunk lands, the applier cuts the sentence from F-181; the runtime chunk's judge says whether F-181 keeps a bare verdict with the new row.
- **Claims of a giver outside the chunk that now stand in this chunk too:** F-352's claim 8, the trait table's search stays, now in F-391, not F-372 as the map gives and as `runtime/proposals.md` (F-352) expects. When the chunk runtime retires F-352 into F-396, its note says that claim 8 went to F-391; F-372 takes nothing.
- **Claims whose home departs from the map or lies outside the chunk:** F-352's claim 8 in F-391 (above). F-416's claims 1 and 2 in a new entry, not F-182; the harness chunk adds nothing to F-182 for them. F-362's claim 6 in a new entry, not kept in F-362. F-406's claim 7 in F-225; F-416's claims 7 and 8 and F-181's claim 8 as above. F-338's claim 3 stays against the map's cut; F-393's claims 3 and 4 are removed against the map's "stays"; F-325's claim 8 holds a property, not a defect.
- **`repoint.md`'s part for the applier**, applied (`final-repoint.md`): F-292 (chunk harness) cites F-400 for "its override overrides nothing, which the checker refuses"; it should cite F-88, which now holds the checker's refusal. The lines outside FACTS in `final-repoint.md` (`sources.md:1435`, `:1465`, `:1567`; `review-queue.md:991`, `:995`; `key.md:166`, `:167`, `:168`, `:170`, `:172`, `:173`) are repointed when this chunk lands.
- **For the skill writer** (`concepts.md`, "For the skill writer"): `interpreter.md:34` on R-1024 and `build-and-caches.md:13` on the parser's folder are false; `sources.md:1435`'s "walk still fails" is stale.
