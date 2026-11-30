<!-- The entries writer's report for the record-landing of climb batch 37b: each change of owed.md whose writer is entries, what was written for it, and why. -->

# The entries writer's report, climb batch 37b

## The fix round

- C29, coverage: `record.apply` gave F-363 a change and a separate `note F-363` block, so `record.py apply` refused the whole file. The note block is gone; its words now close the `note:` of F-363's change line. F-363 has one block.
- C29, fidelity: the note no longer gives `x!!` as an example of the refused form. It says that the worker's `x!!` may not show the form, since `!!` is itself an operator name (review finding 2).
- C19, fidelity: F-323 now reads "except that `flatConcat` at a `Char` past U+FFFF follows F-420 (one code point on both paths)", as `check.md` corrects it. The exception names `flatConcat` again, so it does not reach `=`.
- Cold read, in the passages that this run wrote:
  - F-314's head: "which share no state and keep every value the glue classes gave, except that of `ZZ`'s `CHOOSE` out of range". "share no state" no longer reads as part of the exception. Meaning: unchanged.
  - F-316: "what `ZZ`'s `CHOOSE` should answer at a negative `n` is an open question, review-queue item 333". "holds" no longer reads two ways. Meaning: unchanged; the review keeps item 333 open.
  - F-363: "walk still refuses it, though it compiles (row 1163)". Row 1163's claim says that the compiled path runs `a[1]^2!`.
  - F-418: "`Thread`'s `wait`, `ready`, `stop` and `val`" in place of "`Thread`'s four methods", from F-335's list.
  - F-420: "reads a short name that begins with two hexadecimal digits, as `'BETA'`, as the name, not as a hexadecimal code" in place of "before a hexadecimal code"; and "at a value that is no valid code point, negative or past U+10FFFF, each keeps the low 16 bits, as before" in place of "at an invalid code point each keeps one 16-bit unit". Source: the rung's report, "What changed and why" (rows 925 and 872: `Character.isValidCodePoint`, "else today's `(char)` form"). Meaning: unchanged, now stated.
  - F-421: `LEXICO`'s answers back in a short parenthesis, "(a total comparison gives itself, `EqualTo` gives `Unordered`)"; "defines `DIVREM` and `DIVMOD` with their bodies" in place of "declares"; each test with its `tests/` folder. Source: the rung's report, rows 457 and 881. Meaning: unchanged.
- Cold read, kept as it is:
  - F-420's evidence names one test of five. C41 moved the list to the report section, which gives each test by row; the reader can find them there.
  - F-417 and the skill: the reader found that `references/compiler.md:156` says that a tuple pattern with an untyped binder stops the code generator (row 964), while F-417 and F-384 say that both paths bind by position. This is for the skill writer: the skill's sentence may be out of date since F-384's repair.
  - The other points of the cold read are on sentences that this run did not change: F-316's head, F-323, F-329, F-363's older sentences, F-367, F-417's "plain pattern", F-418's "ends at one thread and at four", and P-174. They are for a later pass. P-174's points (three numbers against four, the `NN32` bound, which calls a coercion's body may make) touch what the curator decided, so its text stays until he is asked.

The files: `record.apply` (ten FACTS entries and one POSITIONS entry), `rows.rewrite` (row 1163), `cut-only.txt` (P-174), `clean.txt` (the eleven new entries).

For each changed entry, "Old" and "New" give the sentences that changed. The rest of the line is the same as at AT (`fc9b75abb`). The whole new line is in `record.apply` and in `clean.txt`. The sizes are from `entries.md` for the old line; the new sizes are counted by hand, so take `record.py check`'s figures as exact.

## The changes with a line

### C17, F-314

- Old: "`ZZ`'s `CHOOSE` answers the specification's 0 at `k < 0`, or `k > n` for a natural `n`, where walk's former glue `BigNum.choose` gave 1."
- New: "Out of range, `ZZ`'s `CHOOSE` answers as F-316 states for the five integer types."
- Meaning: unchanged. F-316 is now the one home of `CHOOSE` out of range.
- Not done as owed: the head keeps "but `ZZ`'s `CHOOSE` out of range". Without it, the head says that every glue value is kept, which is false for that case. The head must claim no more than the body (writer.md, rule 1).
- Size: 1106 to about 1030. Past 600: the test and the "Detail" pointer (question 1: they say where the evidence is). The list of the five classes is unchanged from AT.

### C18, F-316

- Old: "On `ZZ` too, `CHOOSE` answers 0 for `k < 0`, or `k > n` at a natural `n` (`tests/ChooseZZOutOfRangeWalk.fss`); at a negative `n` it is review-queue item 333's."
- New: "`tests/ChooseZZOutOfRangeWalk.fss` gates `ZZ`'s case; what `ZZ`'s `CHOOSE` should answer at a negative `n` is an open question, review-queue item 333."
- Meaning: unchanged.
- Size: 1003 to about 990. Past 600: the sentences on the sign of `LCM`, `RangePrototype.fss` and the two gating tests, unchanged from AT (question 1: a worker who takes a direction from `LCM` must compute the sign).

### C19, F-323

- Old: "..., except that `flatConcat` at a `Char` past U+FFFF appends the whole character."
- New: "..., except that `flatConcat` at a `Char` past U+FFFF follows F-420 (one code point on both paths)."
- Meaning: unchanged. F-420 says the same of `||` at such a `Char`.
- Size: 1166 to about 1160. Past 600: unchanged from AT.

### C23, F-329

- Old: "A character past U+FFFF written as itself, alone or followed by its code, parses as that character."
- New: "F-420 gives how the parser reads a character past U+FFFF written as itself."
- Meaning: unchanged. The re-map to `Literal.rats:467-473` stands.
- Size: 857 to about 810. Past 600: the tests and the "Detail" pointer (question 1).

### C28, F-363

- Old: no sentence on an unparenthesised postfix operator after an exponentiation.
- New, after the sentence on walk's postfix branch: "Without parentheses, a postfix operator after an exponentiation applies to the power under walk as compiled, so `n^2!` runs (`tests/PostfixAfterExponentiation.fss`); after the exponentiation of a subscripted element, `a[1]^2!`, walk still refuses it, though it compiles (row 1163), so write `(a[1]^2)!`."
- Meaning: changed, by the ground of review finding 1. The entry now states that walk runs `n^2!` (row 1006's fix, `a66192a107`) and still refuses `a[1]^2!` (row 1163). Checked at `fc9b75abb`: `Evaluator.java:957-962` holds the parenthesised branch, and `:1255-1259` holds the refusal of row 1163. The test holds `n^2!` = 1009 and `n^T!` = 1103.
- The team's 2008 rule, its two commits, and P-26 with the dates went to the provenance note, not to the entry. "What an entry is" says: "Never give a rule that holds for every decision, such as the team's later word (P-26)", as an entry's reason.
- Size: 1880 to about 2130. The new sentence passes question 1: without it, a worker reads `(a^b)!` as the only form that runs, and writes parentheses that are not needed, or does not know that `a[1]^2!` fails. The rest past 600 is unchanged from AT.

### C29, F-363's history only

- In the `note:` of F-363's change line, since one apply file writes one block per entry: the helper `isExponentiation` answered true for a postfix application from `db28b3291e` (2008-01-17), so walk refused a postfix operator after an unparenthesised postfix application. Rung W deleted the helper with row 1006's fix. By P-26 that refusal goes too. No row or test holds it. The worker's `x!!` may not show the form, since `!!` is itself an operator name.
- Its ground: rung W's REPORT.md, "What changed and why", named in the note, and review finding 2.
- Meaning of F-363: unchanged.

### C30, F-367

- Old: "..., a local variable declared with an arrow type, and a variable of arrow type at an assignment, a mutable top-level variable among them, receive ..." and "An immutable top-level variable declared with an arrow type receives the instance too (`tests/GenericFunctionTopLevelVariableWalk.fss`)."
- New: "..., a local variable declared with an arrow type, a top-level variable of arrow type, mutable or not, and a variable of arrow type at an assignment receive ..."; the second sentence is cut. Its test stays in the list of tests.
- Meaning: unchanged.
- Size: 2176 to about 2160. Past 600: unchanged from AT.

### C37, F-417

- New words: "each plain pattern's name binds to its own element, as the compiled path does (F-384), a type pattern ...".
- Meaning: unchanged. F-384 says that `forTypecase` binds each name of a tuple pattern to its element on the compiled path. F-382's tuple of names, the undefined-name case, stays apart.
- Size: 816 to about 850. Past 600: the `_` sentence (question 1: a worker otherwise expects two `_` names to work; row 1164), the source and the tests (question 1).

### C38, F-418

- Old: "The compiled path gives a spawned thread no methods (row 82)."
- New: "On the compiled path `spawn` does not compile, and `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` until it does (F-335, row 82)."
- Meaning: changed, by F-335's text. The old sentence was inexact: the methods exist and raise `FailCalled`.
- Size: 639 to about 700. Past 600: the test and the "Detail" pointer (question 1).

### C40 and C41, F-420

- Old: the "Source:" list of seven files and the list of ten tests.
- New: "Evidence: observed in five walk tests, among them `tests/CharLiteralSupplementary.fss`, and their compiled twins in `compiler_tests/`. Detail, with the grammar rules, the helpers and each test: `compile-ladder/rung-characters-past-ffff/REPORT.md`, \"What changed and why\"." The section's table gives each row's files and its two tests (question 4). One semicolon became a full stop.
- Meaning: unchanged. F-420 is now the one home of a character past U+FFFF (C19, C23).
- Size: 1162 to about 870. Past 600: the sentence on rows 912 and 931 (question 2: without it, a reader takes "one code point" to hold for string indexing and for a reader too), and the evidence (question 1).

### C42 and C43, F-421

- Old head: "The one library's comparisons, integer pairs and `Maybe` follow the specification: `CMP` agrees with `<`, `LEXICO` follows its table at `Unordered`, `Integral` has `DIVREM` and `DIVMOD`, `Maybe` has `isNothing`."
- New head: "The one library's `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the specification." The specification's rules are one sentence, with the two sections that state them.
- Cut, since the specification states them: the answers of `LessThan`'s and `GreaterThan`'s `CMP`, the answers of `LEXICO Unordered`, the body of `DIVREM`, the body of `isNothing`, and the source list's `LessThan`, `GreaterThan` and `Maybe`.
- Kept, since no text states them: `DIVMOD`'s body and where it overflows, `DivisionByZero` at a zero divisor, and that the compiler's prelude declares neither pair. Checked at `fc9b75abb`: `Library/FortressLibrary.fss:787-791` holds the body; `tests/DivRemDivModWalk.fss:46-47` asserts `DivisionByZero`; `ProjectFortress/LibraryBuiltin/` holds no `DIVMOD` or `DIVREM`.
- "The prelude" became "The compiler's prelude". Without the word, a reader can take it for the interpreter's prelude, which is the one library.
- Meaning: unchanged.
- Size: 1444 to about 1270. Past 600: `DIVMOD`'s overflow (question 1: a worker otherwise guards a pair that cannot overflow), `DivisionByZero`, the prelude (question 1: a worker otherwise looks for the pair in the prelude), the tests and the two "Detail" pointers (question 1).

### C44, P-174

- Old: "... (P-172). Row 1135 holds where the tree departs: walk loading a numeral type written as a static parameter's bound or a `typecase` arm's type. The tree departs too on the compiled path, ..."
- New: "... (P-172). The tree departs on the compiled path, ..."
- Cut only.
- The decision, before and after: a numeral's type exists only at compile time, as `NaturalNumeral` or `RadixPointNumeral` with four static numbers, and every number type takes a numeral through a coercion over those numbers. Unchanged.
- Its reach, before and after: every number type, the library's too. Unchanged.
- Its requirement, before and after: a coercion's body is computed at compile time; a numeral type is written only as a coercion's or an operator's parameter type. Unchanged.
- Why the sentence was false: rung L's fix `7ae58b5ef` closed row 1135, and walk refuses both forms at load (`BuildEnvironments.java:1229-1239`; `tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`). Rows 1132 and 1131 stay.
- The landing report names this change with its old and its new words, under the curator's rule of 2026-10-31.

### C45, row 1163

- Old notes: "... row 1006's reading of `a^b!`, which the section's fork W1 kept as one of \"the two refusals of that rule\", though the rule (`juxtameaning.tex:150-151`) names only a subscripting or an exponentiation after an exponentiation. ..."
- New notes: "... (`interpreter/evaluator/Evaluator.java:1255-1259`, at `fc9b75abb`). The team made this refusal a rule in `d115a03b46`, beside `db28b3291e`'s `a^b!` (both 2008-01-17); its later word refuses only a subscripting or an exponentiation after an exponentiation (`juxtameaning.tex:150-151`, 2009; the checker, 2011; the 2012 restart), so by P-26 it goes, as row 1006's did. ..."
- The commit that the line numbers are true at changed from "the rung's head" to `fc9b75abb`, where I read them.
- Status, claim and the other cells: unchanged. The notes are about 645 characters, under 700; the row is 1,134 characters.
- Meaning: the ground changed, from fork W1's misreading to the team's two commits and P-26, as review finding 1 gives. The claim and the open status are unchanged.

## The changes with no line: keep

- C1 to C16, C20, C22, C24, C25, C27, C32, C34, C35 (F-19, F-35, F-53, F-63, F-79, F-85, F-175, F-240, F-276, F-279, F-285, F-286, F-303, F-305, F-306, F-312, F-324, F-327, F-330, F-332, F-356, F-379, F-397, F-398): keep. The gather re-mapped citations only, or the commit stage wrote the gate's figures (F-53, F-240), and no stage named a sentence false.
- C21, F-325: keep. Row 920's sentence is already one clause with its test.
- C26, F-341: keep. Row 1135's departure is already the last two places of the load check's list, with their tests.
- C31, F-368: keep. Rows 1022's and 1024's sentences already state the fixed behaviour with their tests.
- C33, F-383: keep. Changed after the landing at the curator's ruling on row 932.
- C36, F-415: keep removed, at the curator's ruling on row 932. Nothing names it.
- C39, F-419: keep. No other entry holds a cyclic hierarchy. Past 600 (684): the generic pair that still loads (question 2: without it, a reader takes every cycle as refused).
- C46: no entry to change, as owed.md says.

## Decisions not taken

- C17: cut the head's exception, as owed.md says. Alternatives: keep it, as I did, so that the head claims no more than the body; or keep it as "but one (F-316)". I kept the plain words.
- C18: the entry keeps "review-queue item 333", as owed.md says. "What an entry is" says that an entry holds no review-queue item. Alternatives: keep it, as I did; or say "at a negative `n` the answer is open" and let the queue name F-316. The coordinator can choose.
- C28: P-26 and the team's 2008 commits in F-363's text, as owed.md lists them. I put them in the provenance note, by "What an entry is". Alternative: one clause in F-363, "the team's 2008 rule, which P-26 overrules", if the coordinator holds that a worker would otherwise restore the rule (question 1).
- No entry was rewritten whole to 600 characters. Each owed change has weight "none" or "low", except C28 and C44, and a full rewrite of entries near 2,000 characters would change much that no change names.

## For the skill writer

- Nothing new. The postfix rule (`n^2!` runs, `a[1]^2!` refused until row 1163's fix) belongs in the skill's walk notes if the skill lists walk's postfix forms; I did not check whether it does.

## Questions for the curator

- None. No change touches what he decided, where it applies, or what it requires. P-174's cut is told to him in the landing's one line.
