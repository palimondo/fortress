<!-- The record-landing judge's account of climb batch 37b's landing (base 39d771869, landing d56b64bcb, worktree at fc9b75abb): one line per change that changed a file, by home, with its change number from owed.md; every change applied, none held. -->

# The record after climb batch 37b's landing

## FACTS

- C17, F-314, the pass: the sentence on `ZZ`'s `CHOOSE` out of range becomes a pointer to F-316; the head keeps its exception so that it claims no more than the body. Ground: F-316; row 887 closed by `8eb16ab54`; review process finding 4.
- C18, F-316, the pass: the sentence that repeated the head ("On `ZZ` too ...") goes; its test and item 333's pointer stay. Ground: F-316's head, the five integer types.
- C19, F-323, the pass: "`flatConcat` at a `Char` past U+FFFF appends the whole character" becomes "follows F-420 (one code point on both paths)"; the exception still names `flatConcat` alone (check.md's failure, settled; read). Ground: F-420; row 872 closed by `8eb16ab54`.
- C23, F-329, the pass: its sentence on a character past U+FFFF written as itself becomes a pointer to F-420; the `Literal.rats:467-473` re-map stands. Ground: F-420; row 924 closed by `8eb16ab54`.
- C28, F-363, the pass: adds that `n^2!` runs under walk as compiled (`tests/PostfixAfterExponentiation.fss`) and that walk still refuses `a[1]^2!`, which compiles (row 1163); write `(a[1]^2)!`. Checked at fc9b75abb: `Evaluator.java:957-962` and `:1255-1259`. Ground: review finding 1; rows 1006 and 1163.
- C29, F-363's history only: a note that the helper `isExponentiation` refused a postfix operator after an unparenthesised postfix application since `db28b3291e` (2008-01-17), gone with row 1006's fix by P-26; no row or test holds it, and the worker's `x!!` may not show it. Now one block with C28 (check.md's coverage and fidelity failures, settled; read). Ground: review finding 2; rung W's REPORT.md.
- C30, F-367, the pass: the immutable top-level variable's sentence folds into the list as "a top-level variable of arrow type, mutable or not"; its test stays. Ground: row 1019 closed by `7ae58b5ef`.
- C37, F-417, the pass: adds "as the compiled path does (F-384)". Ground: F-384 (`forTypecase`).
- C38, F-418, the pass: "The compiled path gives a spawned thread no methods (row 82)" becomes "`spawn` does not compile, and `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` until it does (F-335, row 82)". Ground: F-335.
- C40, C41, F-420, the pass and past 600: the one home of a character past U+FFFF; its seven source files and ten tests go to the rung's report section; an invalid code point now reads "negative or past U+10FFFF, each keeps the low 16 bits" (read: the report's row 872, `isValidCodePoint`, else the `(char)` form). 1,162 to 899 characters. Ground: `rung-characters-past-ffff/REPORT.md`, "What changed and why".
- C42, C43, F-421, the pass and past 600: cut to what no text states, `DIVMOD`'s body and where it overflows, `DivisionByZero`, the compiler's prelude declaring neither pair; the specification's rules stay as one sentence with their sections. 1,444 to 1,286 characters. Read: `Library/FortressLibrary.fss:786-791`. Ground: review process finding 4; the rung's REPORT.md and SKEPTIC.md.

## POSITIONS

- C44, P-174, made false, cut only: "Row 1135 holds where the tree departs: walk loading a numeral type written as a static parameter's bound or a `typecase` arm's type." goes, and "The tree departs too on the compiled path" becomes "The tree departs on the compiled path"; decision unchanged (its reach and requirement too). Ground: rung L's fix `7ae58b5ef` closed row 1135; walk refuses both at load (`interpreter/evaluator/BuildEnvironments.java:1229-1239`, read; `tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`); rows 1132 and 1131 stay. Under his rule of 2026-10-31.

## The ledger

- C45, row 1163, the pass: its notes cite the team's rule of `d115a03b46` beside `db28b3291e` (2008-01-17) and P-26 with the team's later word (`juxtameaning.tex:150-151`, 2009; the checker, 2011; the 2012 restart) in place of fork W1's reading; claim and status unchanged. Ground: review finding 1.

## PLAN

`routing-report.md` holds each line; every line that left or changed stands word for word in PLAN-history, "Climb batch 37b's landing, 2026-11-30".

- Stale, rewritten: 9 (C48, C49, C50, C51, C53, C54, C64, C65, C75).
- New: 1 (C52, climb batch 37b's line in phase 4).
- Built, rewritten in place: 6 (C55, C56, C57, C58, C59, C61). Built, moved to PLAN-history: 3 (C60, C62, C63).
- Answered, rewritten in place: 1 (C66). Answered, moved to PLAN-history: 4 (C67, C68, C69, C70: the group "Climb batch 37b, listed for his review", heading and three items).
- Cut to a pointer: 0.
- To read in full: C51, `PLAN.md` "Next.": no batch is planned; the next base build follows the removal of `/home/user/fortress-base37b` (9.58 GiB free, under 10 GiB). C67 moved W.skeptic.1's line word for word, with P-26 and row 1006's dates as its ground in the PLAN-history section's lead bullet, not in the line.

## The review queue

- C76, item 409, moved to (a), "Answered by a landed fix or a closed row": the right shift of `c94f7cefc` keeps every value of `genZZ.perturb` without raising; row 431 closed.
- C77, item 592, stays open: row 1065 leaves its head and body (walk now binds by position, F-417).
- C78, item 593, stays open, narrowed to the specification's text: V.skeptic.1's question is answered, row 1068's test promoted (`6fdfb985d`).
- No new item.

## INDEX and the other notes

- None changed (C80: no line owed).

## Held

- None.

## For the curator

- P-174 (C44), cut under his rule of 2026-10-31. Old: "... (P-172). Row 1135 holds where the tree departs: walk loading a numeral type written as a static parameter's bound or a `typecase` arm's type. The tree departs too on the compiled path, ..." New: "... (P-172). The tree departs on the compiled path, ...". Decision unchanged.
- His list's three items settled: W.skeptic.1 by P-26 with row 1006's dates; N.judge.1 with N.reserved.1 as landed; L.skeptic.1 by P-174's cut. Row 887's default of climb batch 25 ("as landed, the glue's 1") is reversed by rung U's fix, which gives the specification's 0.
- No new default, no "Needed by" and no kind set by this workflow; item 409 went to (a) by a landed fix, citing no word of his.

## For the coordinator

- From `owed.md`: the skill's sentences that the batch made false (`interpreter.md` on a block `var` bound to an array literal, an immutable top-level variable of arrow type, a numeral type as a bound or a `typecase` arm's type; `revival-changes.md`'s row 1006 entry, to name the team's 2008 rule and P-26), and the skill's update for the two landings before this batch, not yet run; `compoundArray` (review finding 4): the team's four products of 2007, `72ae6881b1`, before `687db24e1e`; the review's process findings 1 to 6 and finding 7; the next base build waits for the removal of `/home/user/fortress-base37b`.
- From the entries report: `references/compiler.md:156` (row 964, a tuple pattern with an untyped binder stops the code generator) may be out of date beside F-417 and F-384, for the skill writer; the cold read's points on P-174 (three numbers against four, the `NN32` bound, which calls a coercion's body may make) touch his decision and stay for a question to him.
- The routing report names nothing for the boot note or the held list: `fc9b75abb` corrected them already.

## Checks

- reset: the six record files at fc9b75abb
- cut-only.txt: 1 of the 1 entries that it names has a line in the apply file
- words-subset.py, the cut-only lines (P-174): pass
- words-subset.py, every POSITIONS line of final.apply: pass
- record.py apply final.apply: pass
- ledger-clarity/apply.py final.rewrite: pass
- ledger.py add: no rows.add, no row added
- record.py check --base fc9b75abb: pass
- ledger.py check: pass
- ledger.py landing-check 39d771869: pass
- check-index.sh: pass
- plan-moves.py: pass (2 LOOK lines, `PLAN.md:102` and `:246`, kept by C71 and C72)
- queue-check.py: pass
- lengths.py: pass (already over 600, and grew: F-323 +17, F-363 +304, F-417 +35, F-418 +84)
- git diff --stat fc9b75abb: pass

## Next

- The two commits: the workflow result's `land.commits` gives them as landed on `main`.
- `Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/orientation/orientation.js', args: { mode: 'update', out: '/home/user/fortress/explorations/compile-ladder/climb-batch-37b/orientation/', stream: 'orientation-b37b', facts: ['F-314', 'F-316', 'F-323', 'F-325', 'F-329', 'F-341', 'F-363', 'F-367', 'F-368', 'F-383', 'F-415', 'F-417', 'F-418', 'F-419', 'F-420', 'F-421', 'P-174'] } })`
