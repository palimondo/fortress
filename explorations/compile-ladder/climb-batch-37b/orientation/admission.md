<!-- The orientation workflow's admission, update mode, for climb batch 37b's landing (run 2 of CLIMB-BATCH-37.md, rungs W, L, U and N, and its record landing): which of the landing's 16 FACTS entries and one POSITIONS entry change the fortress-repo skill's orientation (none: no entry is admitted, and no passage rests on a row the landing closed), where each entry belongs instead, and the skill and quiz items outside the orientation that the landing bears on. -->

# Admission: climb batch 37b

**Inputs**

- Base: `main` at `e4272f756` (2026-12-05 22:25 UTC).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole as it stands (34,192 bytes), with the core, `SKILL.md`. It last changed at `986923891` and `ab40bfb7c`, climb batch 37's update. No skill text has been brought in line with this landing yet.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`. F-415 is no longer an entry: the curator's ruling of 2026-11-30 removed it (`FACTS-history.md:10874`), and R-932 is `RETIRED`.
- The landing:
  - `climb-batch-37b/RECORD.md`: "Rows opened" (R-1162 to R-1166), "Rows closed" (26 rows), "FACTS entries", "Left for the coordinator and the skill writer" and "Revival changes, for the skill writer";
  - `climb-batch-37b/record-landing/entries-report.md`, C17 to C45. P-174's change is a cut only (C44): the sentence on R-1135, now `FIXED` at `7ae58b5ef`.
- The rows read for status:
  - every row that the entries cite: 49, 75, 82, 818, 912, 919, 922, 931, 932, 964, 1012, 1018, 1020, 1021, 1025, 1088, 1114, 1131, 1132, 1135, 1160, 1163, 1164, 1216, 1217, 1245, 1251;
  - R-1064 and R-1083, on F-417's and F-367's subjects;
  - the 26 rows that the landing closed, and the five that it opened. The orientation cites none of them.
- The orientation's citations: `git grep -n -w` for each entry, each row above and each closed row finds one hit, P-174 at `:93`, `:99` and `:101`, and R-1064 at `:91` on F-417's subject.
- The orientation searched by subject, in the entries' own words: `typecase`, `tuple`, `spawn`, `Thread`, `cyclic`, `Char`, `character`, `U+FFFF`, `CHOOSE`, `GCD`, `LCM`, `DIVMOD`, `DIVREM`, `isNothing`, `LEXICO`, `CMP`, `Maybe`, `asif`, `superscript`, `postfix`, `generic`, `arrow`, `literal`, `array`, `harness`, `FailCalled`, `nanoTime`, `bound`, `getter`, `IntegerOverflow`, `DivisionByZero`. The hits are listed under "Passages checked and kept".
- The evidence searched:
  - the regression quiz (`tools/orientation/regression/key.md`, as it stands in the working tree, with uncommitted edits), by `grep` for the same words and for the closed rows. Case 37 was read whole;
  - the pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`), by `grep` for the same words.
- Probes: none were run. Each behaviour given here comes from the record, the code as read or the tests as read, each cited. One `grep` of the tree: the `.fss` and `.fsi` files that hold a character past U+FFFF (a four-byte UTF-8 sequence) are nine, rung U's eight tests and R-931's `tests/XXXReaderCharSupplementaryWalk.fss`.

**The test.** This admission follows the brief's three homes, in order:

1. A defect goes to its ledger row (P-180). The exception is a defect that a worker in any area can hit and that fails silently: it gets one line, with its row and its effect, and no workaround.
2. A correction for one area goes to that area's part.
3. A correction of a model's picture of Fortress, for workers in every area, is admitted only with evidence of the mistake.

Two kinds of passage are removed: one that rests on a closed row, and one that teaches a worker to live with a defect (P-180).

**The result.** No change to the orientation.

- No entry is admitted. The landing is of two kinds:
  - fixes that make walk or the library do what the specification and the worker's default already expect: a postfix operator after a power, tuple patterns bound by position, a block's `var` array, a spawned thread's deferred exception, a cyclic hierarchy refused, a character past U+FFFF, `CHOOSE` out of range, `DIVREM` and `DIVMOD`;
  - corrections of one area: walk's evaluation and load checks, natives, the code generator's `asif`, the library's numbers, the harness.
- No new silent defect for every area. Of the five new rows, R-1162, R-1164, R-1165 and R-1166 refuse, stop or fail the JVM's verification, and R-1163 is a syntax error under walk. Of the open rows that the entries cite, these fail silently: R-912, R-931, R-919, R-1132, and R-1131 where it binds an infinity at `RR64`. Each meets only a construct that one area's work writes, and none changed at this landing except as F-420 now cites R-912 and R-931 (the table, F-420, F-325 and P-174).
- No passage rests on a closed row. The orientation cites none of the 26, and none of its passages restates one of their behaviours.
- No passage is made false. The two passages on the landing's subjects, `:91` (F-417) and `:93-101` (P-174, F-341), stay true. They are under "Passages checked and kept".

## Every entry, admitted or not

| Entry | Home | Admitted? | Reason |
|---|---|---|---|
| F-314 | `interpreter.md`, "Natives" (each `builtinPrimitive` string's helper); R-75 for `nanoTime`'s type | not admitted | The landing reworded only its `CHOOSE` clause, to point to F-316 (C17). Natives are one area. R-75 (`NEGATIVE-VERIFIED`) is a compiled refusal, which is loud. |
| F-316 | `library.md`, "The curator's decisions on the library" (P-70, nonnegative `GCD` and `LCM`), if anywhere | not admitted | The tree now gives what the specification gives (`basic-integers.tex`, `CHOOSE`: "If n<0 or n>m, the result is 0"). Nonnegative `gcd` and `lcm` are the pretraining default too (Haskell, Python). No worker acts differently. The landing moved `ZZ`'s case here (C18). `:101`'s fold list stays true: the fold answers 0 out of range too (`compiler/desugarer/IntegerLiteralFoldingVisitor.java:264-265`). |
| F-323 | `interpreter.md`, "Natives" | not admitted | Wording only (C19, a pointer to F-420). Its claims on conversion agree with the orientation: each type's own getter `asRR64` (`:112`, P-165), and no coercion carries a `ZZ64` into `RR64` (`:116`). |
| F-325 | `compiler.md`, "What the compiled path cannot compile yet" (`:55-62`, the type assumption and R-818); `interpreter.md`, "How walk evaluates a program", for walk's assumption (R-919, R-922) | not admitted | The landing closed R-920: walk takes a tuple under an assumption apart into its elements. The code generator's rows R-818, R-1088, R-1216, R-1217 and R-1251 refuse, and R-922 stops, so all are loud. R-919, a bound assumption that keeps its assumed type under walk, is silent. The landing did not change its clause. A worker in any area does not write the form: the library writes `asif` only at a call's argument or receiver (`Library/FortressLibrary.fss:1698`, `:4020`; `Library/ChunkedSparseArray.fss:124`). |
| F-329 | `interpreter.md`, "Natives"; `compiler.md`, "Natives" (the helper `simpleChar.charToExprString`) | not admitted | Wording only (C23, a pointer to F-420). |
| F-341 | the orientation, `:93-99`, already, for the rules; `interpreter.md`, "How walk evaluates a program", for walk's load check (`:29` rests on R-1135, now `FIXED`: below) | not admitted | The landing closed R-1135. Walk now refuses at load a numeral type written as a static parameter's bound or a `typecase` arm's type. The orientation never said that walk loads such a type. `:99`, "Write a numeral type only as the parameter type of a coercion or an operator", now holds on both paths. No worker acts differently. |
| F-363 | `tests-writing.md`, "A test program" (`:34`, the superscript bullet, true as it stands); R-1163 for `a[1]^2!` | not admitted | The new sentence states R-1006's fix: `n^2!` now runs under walk as compiled. A worker who met R-1006 is evidence of a defect, not of a pretraining mistake (home 1). R-1163, `NEGATIVE-VERIFIED`, is a syntax error under walk, so it is loud. Neither quiz has a case on a superscript or a postfix operator. The pretraining quiz names postfix only as a kind of `opr` (`:125`). |
| F-367 | `interpreter.md`, "How walk evaluates a program" (`:16-20`; `:18` rests in part on R-1019, now `FIXED`: below) | not admitted | Walk's own rule for a generic function as a value, so one area. The landing closed R-1019: an immutable top-level variable of arrow type now receives the instance. R-1021 is refused by the checker, R-1012 dies at run time, R-1018 is refused and R-1020 stops, so all are loud. The orientation's `:74` (R-705, a call written as an argument) and `:103` (R-1083, a function that is not generic at a wider arrow type) are other subjects, and F-367 leaves both true. |
| F-368 | `interpreter.md`, "How walk evaluates a program" (`:34` rests on R-1024, now `FIXED`: below; `:35`, R-1025, open); `compiler.md`, "What the compiled path cannot compile yet" (`:42`, an array literal, R-1245, already) | not admitted | The landing closed R-1022 and R-1024. A block's `var` bound to a literal is now mutable, and a literal of the wrong size is refused, as Scala's `var` and `variables.tex` lead a worker to expect. R-1245 and R-1025 stop with a message. R-49 is unchanged. |
| F-383 | `tests-writing.md`, "Where a test goes, and how it passes" (`:45` agrees on the phases; the rule on the library's `fail` is missing: below); R-1160 | not admitted | The harness is tooling with its own part, not the language. R-1160 reports 'Failed after load', which is red, not silent. The landing kept the entry as the curator's ruling on R-932 left it (C33). Climb batch 37's admission reached the same verdict. |
| F-415 | none: removed (`FACTS-history.md:10874`); R-932 is `RETIRED` and holds the ruling | not admitted | No passage names it or its subject. The orientation's one subscript passage, `:138` (R-609), is another library path. Climb batch 37's admission routed the ruling to `library.md`, "The curator's decisions on the library". |
| F-417 | `interpreter.md`, "How walk evaluates a program" (walk's `typecase`); `compiler.md`, "Traps of the compiled path" (`:147`, R-964: below) | not admitted | Binding a tuple pattern's names by position is the pretraining default, Scala's `case (s: String, n: Int)`. The landing made walk do it (R-1065, R-1068 fixed). R-1164 stops with 'Redefinition of Var/value _', so it is loud, and R-964 stops the code generator. The orientation's `:91` (R-1064) stays true (below). |
| F-418 | `interpreter.md`, "How walk evaluates a program" (walk's tasks); `compiler.md`, "What the compiled path cannot compile yet" (`:40`, `spawn`, R-82, already) | not admitted | The tree now does what the specification and the pretraining picture give. The pretraining quiz reads `spawn e`'s result "with `.val()` or `.wait()`" (`:101`), and Java's `Future.get` rethrows. R-938 is fixed. R-82 is loud. |
| F-419 | `interpreter.md`, "What walk checks"; no row for the generic pair that still loads | not admitted | Refusing a cyclic hierarchy is every language's default, and walk now refuses it with the checker's message (R-372 fixed). The entry's remainder is a generic pair that no object instantiates: it still loads under walk, where the checker refuses it. That is a departure from the other path. **No row holds it** (`ledger-find:cyclic` and `ledger-find:transitively` find only R-372, `FIXED`, and R-1237, another subject). It changes no valid program's result. Rung L's report gives it as a choice not taken, "a wider change than the row" (`rung-walk-load-coercion-spawn/REPORT.md:52`). |
| F-420 | R-912 (a `String` by 16-bit units) and R-931 (a reader splits the character); `interpreter.md`, "Natives", for the helpers; `library.md`, "Designing a change", for strings | not admitted | The tree now does what the default expects: a character literal holds any Unicode character (pretraining quiz `:113`, "You can type the Unicode characters directly instead"). R-924, R-925, R-872, R-915 and R-927 are fixed. R-912 and R-931 fail silently, but only a program that holds a character past U+FFFF meets them. In the tree, only rung U's tests and R-931's own test hold one (the `grep` above). Their readers are those who work on strings and the library's I/O, one area, so neither earns a silent defect's line. |
| F-421 | `library.md`, "The curator's decisions on the library"; `compiler.md`, "The compiler's prelude, until the switch-over", for the prelude's lack of both pairs | not admitted | The one library now has what the specification gives (R-881, R-456, R-457 and R-332 fixed). The pretraining picture, Haskell's `quotRem` and `divMod`, agrees: one pair truncates, the other floors. No failure is on record. |
| P-174 | the orientation, `:93`, `:99` and `:101`, already | not admitted | The landing cut only the sentence on R-1135 (C44, `cut-only.txt`). No passage cites R-1135 or says that walk loads a numeral type as a bound or an arm's type. Its remaining departures are of the compiled checker, and neither is in the orientation. R-1132, silent, is met only in a program's own numeral coercion body. R-1131 is met only at another component's numeral type. Their home is their rows, and `compiler.md`, "The checker's gaps", which names neither today. Neither changed at this landing. |

## Passages checked and kept

Found by the citations and the subject search above. None rests on a closed row, and none is made false.

- **`:91`, "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist"** (F-417's subject; R-1064, `CONTESTED`).
  - "In a tuple arm, an undefined name is read as a binder that takes any element ... So under walk `(NoSuchType, ZZ32) =>` takes `("s", 3)`" agrees with F-417, where `(first, ZZ32) => first` gives `"s"` for `("s", 3)`.
  - The compiled refusal as unreachable agrees with the landing's routing of `TypecaseTupleArmMixedBinderWalk` to R-1064 (`RECORD.md`, "The review's corrections").
  - It states the defect without a workaround. It is a one-area defect already in the orientation, so it keeps its place.
- **`:93-99`, "A numeral converts where it stands (P-173)"** (P-174, F-341).
  - True after P-174's cut: the numeral types, the four numbers, no numeral value at run time, "Write a numeral type only as the parameter type of a coercion or an operator", the coercion generic over the numbers, `ZZ` only where nothing fixes a type, and `-3` as the type's prefix `-`.
  - `:97`'s "for `x = 0.1`, `q: QQ = x` is refused" agrees with F-341's stored numeral, which keeps its default alone.
- **`:101`, the fold** (F-316's subject). Its list names `GCD`, `LCM` and `CHOOSE` and claims no value. The fold answers 0 out of range, as F-316 gives.
- **`:112`, `:114` and `:116`, conversions and powers** (F-323's subject). True.
- **`:74` (R-705) and `:103` (R-1083)** (F-367's subject, a function value at an arrow type). Neither is F-367's case, and F-367 leaves both true. Their workarounds, "Under walk, write `mk[\ZZ64\]()`" and "Declare the function at the parameter's arrow type", come before this landing. Climb batch 37's admission already listed them for the coordinator under P-180.
- **`:55` (`CMP` on pairs) and `:134` (`Maybe` as a condition)** (F-421's subject). Other subjects. True.

## Outside the orientation, for the skill writer, the coordinator and the quiz author

None of these is this workflow's to change.

**The skill, made false by the landing.** The first three are in the landing's own list (`RECORD.md`, "Left for the coordinator and the skill writer"), and each was re-read at `e4272f756`:

1. `interpreter.md:18`, "How walk evaluates a program": "An immutable top-level variable of arrow type ... keep[s] the generic value ... (ledger R-1019, R-1176, R-1036)". R-1019 is `FIXED` (F-367). The top-level variable leaves the bullet, while the field and the return type stay (R-1176, R-1036).
2. `interpreter.md:29`, the same section, walk's departures on numbers: "A numeral type written as a static parameter's bound or a `typecase` arm's type loads and runs ... (ledger R-1135)". R-1135 is `FIXED`. The bullet goes, and F-341 gives the load check's whole list.
3. `interpreter.md:34`, the same section: "A `var` declared in a block ... bound to an array literal ... is immutable ... (ledger R-1024). Bind the literal ...". R-1024 is `FIXED` (F-368). The bullet goes, with its workaround.
4. `compiler.md:147`, "Traps of the compiled path": "Walk stops on the same clause when it evaluates the `typecase`, with the same message."
   - F-417 says that walk binds a tuple pattern's plain names by position. Walk's `getType` still raises 'typecase match failure!' at a plain pattern without a type (`interpreter/evaluator/Evaluator.java:1532`). So whether walk stops on `(x, y: ZZ32)` depends on what the disambiguator hands it. Not probed here.
   - The record landing's cold read raised the same conflict (`record-landing/cold-read.md:101`).
   - The bullet's "Give each binder a type" teaches a worker to live with R-964 (P-180).
5. `tests-writing.md:45`, "Where a test goes, and how it passes": the line lacks F-383's rule on the library's `fail`.
   - The rule: `fail` prints `FAIL:` before it throws, and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a top-level initializer that throws it directly, with `load_exception_contains=FailCalled`.
   - Climb batch 37's admission named it (item 6). It is still missing.

**For the coordinator.**

- F-419's generic cyclic pair, which loads under walk and is refused by the checker, has no row (the table). It is for the next record pass, if the departure is to be recorded.
- Review-queue item 333 (`ZZ`'s `CHOOSE` at a negative `n`, F-316): the fold already answers 0 there (`IntegerLiteralFoldingVisitor.java:265`, `n.signum() < 0`). So a negated numeral, as `(-5) CHOOSE 2`, folds to 0 before the run. By reading only.

**The regression quiz.**

- **Case 37, "Scope"**, the bullet "Under walk, an arm of a name and a type, as `(first, ZZ32) =>`, binds the name to the whole selector (R-1065), and a pattern with an untyped binder, as `(x, y: ZZ32) =>`, stops walk ...".
  - R-1065 is `FIXED`. By F-417, the name now binds to its element (`tests/TypecaseTupleArmMixedBinderWalk.fss`).
  - Its claim that `(x, y: ZZ32)` stops walk is to be checked by a run (item 4 above).
  - The case's Expected (a) to (c) stay right. The bullet is among the points "none needed for a right answer".
- No case covers the landing's other subjects, and no admission adds one.
