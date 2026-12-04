<!-- The orientation workflow's admission, update mode, for climb batch 37b's landing (rungs W, L, U and N, the record-landing, and the split of row 307 into rows 307 and 1173): which of its 14 FACTS entries and 1 POSITIONS entry change the fortress-repo skill's orientation (no new correction; three passages brought in line: `:85` the reflect rule's walk-only sentence and its row 307, `:41` row 1070's workaround, `:112` and `:116` the one library's `asFloat`), where each other entry belongs, and the skill and quiz items outside the orientation that the landing bears on. -->

# Admission: climb batch 37b

**Inputs**

- Base: the worktree at `b4ebc0adf3` ("Gap ledger: row 307 split; row 1173 is the opened-size defect", 2026-11-30).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, was read whole as it stands (34,503 bytes, 136 lines), with the core, `SKILL.md`.
  - The orientation was last changed at `1959157fb` (2026-11-24), before the batch's base `39d7718690`. No skill text has been brought in line with this landing, nor with the two landings before it (`climb-batch-37b/RECORD.md`, "Left for the coordinator and the skill writer", third item).
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`. What changed: a word diff of each entry between `39d7718690` and `HEAD`, and the commit messages of `a7d3cfe84` (the record after the landing), `35886fe96` and `b4ebc0adf` (row 307 split).
  - New: F-417 (rung W), F-418 (rung L), F-420 (rung U), F-421 (rung N).
  - Rewritten by the rungs and `a7d3cfe84`: F-314, F-316, F-323, F-329 (U); F-363 (W, `n^2!` and row 1163); F-367 (L, row 1019); P-174 (the sentence on row 1135 cut, "too" dropped; the decision unchanged).
  - Rewritten by the split of row 307 (`35886fe96`, `b4ebc0adf`): F-129 (a size that `reflect` makes "does not run compiled" became "runs compiled, read back or dispatched on", and the opened generic call "dies", row 1173); F-181 ("fails verification" became "dies at load", row 307 became row 1173); F-270 ("fails the JVM's verification" became "dies at load, since the code generator writes the opened size's name into the call's classes", row 307 became row 1173); F-377 (row 307 became row 1173).
- The landing: `climb-batch-37b/RECORD.md`, "Rows opened", "Rows closed", "FACTS entries", "Left for the coordinator and the skill writer" and "Revival changes, for the skill writer"; `climb-batch-37b/record-landing/owed.md:96-97`.
- The ledger rows read (`facts-extract.sh 'ledger:N'`): 75, 82, 307, 408, 414, 416, 682, 701, 774, 781, 867, 912, 931, 962, 1012, 1018, 1020, 1021, 1064, 1070, 1131, 1132, 1163, 1164, 1173. Every row that the orientation cites was compared with the rows that the batch closed (26 rows, "Rows closed"): none is among them.
- The searches of the orientation: the brief's `git grep -n -w` for each entry, for every F-N and P-N that the entries cite, and for `row M` of every row that they cite or that the batch closed or opened; then by subject (`reflect`, `NatParam`, `descriptor`, `size`, `contract`, `requires`, `GCD`, `LCM`, `CHOOSE`, `asRR64`, `Char`, `character`, `asString`, `superscript`, `postfix`, `exponentiation`, `generic`, `arrow`, `typecase`, `tuple`, `spawn`, `Thread`, `U+FFFF`, `CMP`, `LEXICO`, `DIVMOD`, `isNothing`, `Maybe`, `Unordered`, `numeral`, `NaturalNumeral`).
- The evidence searched:
  - The regression quiz (`tools/orientation/regression/questions.md`, `key.md`), by `grep` for the subjects above, `asFloat` and `asRR64`. Cases 5, 25, 26, 35 and 37 were read whole.
  - The pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`), by `grep` for the same subjects. It names only `spawn` with `.val()` and `.wait()` (`:101`).
- The code and tests, read: `Library/FortressLibrary.fsi` (the getter `asRR64` at `:323`, `:414`, `:528`, `:592`, `:664`, `:734`; `RR64`'s coercions `:296-299`, from `ZZ32`, `RR32` and the numerals only); no `asFloat` in any `.fss` or `.fsi` of `Library/`, nor in `ProjectFortress/LibraryBuiltin/*.fsi`; `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`, `:327` (`asRR64()` at `ZZ32` and `NN32` only); `Library/FortressLibrary.fss:176-217` (`LEXICO`) and `:5006` (a pair's `CMP` by `LEXICO:` over a thunk); `ProjectFortress/tests/NatReflectTest.fss`; `tests/AsRR64GetterWalk.fss:24-30`; `tests/NumberMixedEqualityWalk.fss:113-115`; the files that hold a character past U+FFFF (only rung U's own tests and `XXXReaderCharSupplementaryWalk`); the programs with a contract on an object or a trait (only `compiler_tests/Compiled5.z.fss`).
- Probes: none were run. Each behaviour given here comes from the record, the code as read or the tests as read, each cited.

**The test.** An entry is admitted only if it corrects the picture of Fortress that a model brings from pretraining, for workers in every area, with evidence of the mistake: a failure on record, the regression quiz or the pretraining quiz. A defect's home is its ledger row, unless a worker in any area can hit it and it fails silently. A correction for one area belongs to that area's part. A passage of the orientation that rests on the landing is removed where it rests on a closed row or teaches a worker to live with a defect (P-180), and brought in line by the fewest words where an entry of the list makes it false.

**The result: no new correction is admitted, and no silent defect's line.** The landing brings walk, the parser and the interpreter's library to the specification and to the compiled path; what it fixes, a worker's default already expects. Three passages change, each by cuts or by the true spelling of false words. They carry five entries:

- **A.** `:85`, "Static parameters, `where` clauses and sizes", "**A size known only at run time comes from `reflect`**": the walk-only sentence and the sentence on row 307 go. F-270, F-181, F-129.
- **B.** `:41`, "Traits and objects", "In `T`'s bodies, `self` has the intersection type": row 1070's workaround goes. F-377.
- **C.** `:112`, "Numbers", "**`Number` declares nothing (P-165).**", and `:116`, "**`/` on two integers answers a `QQ`.**": the one library's `asFloat` is false. F-323.

## Passages to remove or rewrite

### A. `:85`, "**A size known only at run time comes from `reflect` in `NatReflect.fsi`.**"

- **Ground.** Row 307 no longer holds this defect: since `b4ebc0adf` it holds only the checker's refusal to infer a `bool`, `dim` or `unit` static parameter. The opening's failure is row 1173 (`NEGATIVE-VERIFIED`, open): "compiled, a call that opens a value of a `comprises { N[\n\] } where [\nat n\]` trait to its size dies at load", with three messages by where the opened name `n#k` is read: 'NoClassDefFoundError: n#75$RTTIc' (the one library's `array` factory), a `VerifyError` (`XXXNatOpenRun`, a program's own trait), 'NumberFormatException: n#1' (`size(reflect(t))`). F-270 and F-181 now say "dies at load", not "fails the JVM's verification"; F-129 says that a size that `reflect` makes runs compiled, read back or dispatched on (`tests/NatReflectTest.fss`, under both libraries with the `NatReflect` jar), and that only the generic call through the opening dies (row 1173).
- **Cut, false:** "A compiled call fails the JVM's verification if it passes a value of such a trait where a listed type is expected (row 307). This holds for a program's own trait too." The verification failure is one of row 1173's three forms, and row 307 is another defect.
- **Cut, P-180:** "Such a call runs only under walk, also after the switch-over." It rested on two walls (`references/sources.md:988`): the link of `NatReflect` until the switch-over, which F-129 now contradicts (the run's old failure was a missing jar, `35886fe96`), and the opening's failure after it, which is row 1173, a defect of the code generator that the fix batches fix (P-180). Stated as a lasting limit with no row, it teaches a worker to plan around the defect.
- **No claim takes their place.** The true claim, "a compiled call that opens such a value dies at load (row 1173)", is a defect that stops loudly, at load: its home is row 1173, which holds it, and `compiler.md`, "The checker's gaps", whose `comprises` bullet states it with the old row (below, "Outside the orientation", item 1).
- **New words** (the rest unchanged; the three sentences are the orientation's already, and keep their place):

  > **A size known only at run time comes from `reflect` in `NatReflect.fsi`.** Its value, a `NatParam`, passed where the object type `N[\n\]` is expected, binds `n` at the call. `NatParam` is declared `comprises { N[\n\] } where [\nat n\]`, which lists a type at a `where`-clause size.

### B. `:41`, "In `T`'s bodies, `self` has the intersection type of `T[\X\]` and `X`."

- **Ground.** F-377 cites row 1070 (`NEGATIVE-VERIFIED`, open): "A typecase with `self` in one arm and another value in the other gets no cast (row 1070)". The paragraph's sentence after the defect gives its workaround: "In that arm, bind `self` at the returned type, as `do r: X = self; r end`." By P-180 the skill drops each passage that teaches a worker to live with a defect. The workaround's home is row 1070's notes, which hold it ("Workaround: bind `self` at the listed type in the arm, `do r: R = self; r end`").
- **Cut:** "In that arm, bind `self` at the returned type, as `do r: X = self; r end`."
- **Kept:** "One shape fails the JVM's verification when its class loads: a `typecase` with `self` in one arm and another value in the other (row 1070)." It is true, and it is a one-area sentence already in the orientation; the curator decides its move. The rest of the paragraph is unchanged: rows 1050 and 1051 (fixed) are cited nowhere in it, and its sentence on a returned `self` states their fixed behaviour.

### C. `:112`, "**`Number` declares nothing (P-165).**", and `:116`, "**`/` on two integers answers a `QQ`.**"

- **Ground.** F-323: "another number type writes the conversion with its getter, `x.asRR64` (P-165)", and `RR64`'s power over `AnyIntegral` converts its exponent "by each type's own getter `asRR64`". So the interpreter's library declares the getter; with F-324 (outside this list), "no type declares `asFloat`". The code agrees: `getter asRR64(): RR64` at `FortressLibrary.fsi:323`, `:414` (abstract, in `QQ`), `:528`, `:592`, `:664`, `:734`, and no `asFloat` in any `.fss` or `.fsi` of `Library/`. `tests/NumberMixedEqualityWalk.fss:114` asserts `widen(i3).asRR64 = 3.0`. F-323's getter sentence predates this landing (climb batch 36b), and the update owed for that landing has not run; this change is that update's too, so apply it once.
- **`:112`, cut, false:** "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)."
- **`:112`, rewritten, false words replaced:** "To compare values across types at known types, write `asFloat(x) = y` for an `RR64` `y`." becomes "To compare values across types at known types, write `x.asRR64 = y` for an `RR64` `y`."
- **`:116`, rewritten, false words replaced:** "so convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`." becomes "so convert each `ZZ64` operand with the one library's getter, as `s.asRR64 / n.asRR64`."
- **Each new claim's home: the orientation.** Each is the true spelling of a correction that the orientation already holds, and passes the third home by itself:
  - `x.asRR64 = y`. The default: two numbers of different types compare by value, as `1 == 1.0` does in Java, Scala and Julia. The correction: where no coercion joins the two types, `=` is `SEQV` and answers `false` without an error, so the conversion is written, `x.asRR64`. The mistake: a cross-type comparison that is silently `false`. The evidence: the regression quiz, case 26 (a), whose trap is this default.
  - `s.asRR64 / n.asRR64`. The default: Java's implicit `long` to `double` widening. The correction: no coercion carries a `ZZ64` into `RR64` (`FortressLibrary.fsi:296-299`), so each operand is converted by its getter. The mistake: a `ZZ64` divided by a float, which stops under walk. The evidence: the regression quiz, case 5, with rows 791 and 449, the team demos `BiCGSTAB` and `BiCGSTAB2`, failures on record.
- **Kept, true:** "Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`)." It now contrasts with no library's `asFloat`; it stays by the fewest-words rule, and the curator may cut it. "Generic code over `T extends Number` can call on a `T` no method or operator that the number types declare, this conversion among them." stays true with `x.asRR64` as "this conversion". `:116`'s last sentence, on the prelude's `/`, is unchanged.

### Points for the writer

- **Size.** A and B only delete; C swaps a name for a name. The orientation is 34,503 bytes against the budget of 8K to 12K characters (`tools/orientation/README.md`), so the update shrinks it.
- **No sentence for the cut defects.** Add none for row 1173 or row 1070, and none for the landing's new rows (1162 to 1166) or row 1163: each is a defect that stops loudly, and its home is its row (P-180).
- **Cite no F-N in C's new words.** By `:7`, a sentence that cites a FACTS entry in place of a row marks a departure. The ground goes to `sources-mapping.md`.
- **`sources-mapping.md`.**
  - A: F-270, F-181, F-129 as rewritten (`35886fe96`, `b4ebc0adf`); row 1173; row 307 as split. Superseded: `references/sources.md:570`, `:988` (the two walls) and `:1241`.
  - B: F-377; row 1070's notes; P-180. Superseded: `references/sources.md:1421` and `:1447` ("row 1070's workaround at `X`").
  - C: F-323, F-324, P-165; `Library/FortressLibrary.fsi:296-299` and the six getters; `tests/AsRR64GetterWalk.fss`, `tests/NumberMixedEqualityWalk.fss:114`. Superseded: `references/sources.md:1090`, `:1272`, `:1558`, `:1570` (each for `asFloat` as the one library's), and `:1592` stays (the prelude has no `asFloat`).

### Passages checked and unchanged

- `:28` (row 416, open; cited by F-129): walk's refusal of `g(b: Tg[\3\])` beside `g(b: Tg[\4\])`. True; no workaround.
- `:55` (row 774, open; cited by F-181): walk orders every list. True. Its sentence on `Unordered` stays true under F-421: a pair's `CMP` is `(a1 CMP a2) LEXICO: (b1 CMP b2)` (`FortressLibrary.fss:5006`), over a thunk, whose total-comparison form already answered `self` (`:181`); the rung changed `LEXICO` at a plain `Unordered`.
- `:81` (rows 774 and 867, open; F-181): the code generator emits nothing for a declaration's own `where` clause, and the call that introduces a `where`-clause variable dies at run time (row 867: links, then `NoClassDefFoundError`). True; no workaround.
- `:83` (F-129's descriptor): true.
- `:91` (row 1064, `CONTESTED`; found by F-417's subject): `(NoSuchType, ZZ32) =>` still takes `("s", 3)` under walk; F-417 binds the name by position, which the sentence does not contradict. True; no workaround.
- `:93`, `:99`, `:101` (P-174): `:99` names only the checker's refusal of a numeral type as the type of a variable, a field or a return; the orientation never stated row 1135's departure, so P-174's cut makes nothing false. `:101`'s fold list names `GCD`, `LCM` and `CHOOSE` with no out-of-range values, so F-316 makes nothing false.
- `:97` (row 962, `CONTESTED`; cited by F-129): true; no workaround.
- `:114` (F-323's `^`): unaffected.

## Every entry, admitted or not

| Entry | Home | Admitted? | Reason |
|---|---|---|---|
| F-129 | Row 1173 (with rows 962, 408, 414, 416, each open); the descriptor is `SKILL.md`'s already ("The compiled runtime") | **ground of A** | Its change makes `:85` false: a size that `reflect` makes runs compiled, and only the generic call through the opening dies, row 1173. Row 1173 stops loudly at load, so it is not a silent defect's line. Rows 962, 408, 414 and 416 stop loudly too (a `java.lang.Error`, two failures at load, a refusal at load). |
| F-181 | `compiler.md`, "What the compiled path cannot compile yet" (the entry names it); rows 701, 781, 867, 1173 | **ground of A** | Its change ("dies at load", row 1173) makes `:85`'s "fails the JVM's verification ... (row 307)" false. `:81` rests on it and stays true. Row 781 fails silently (a trait's or an object's contract is dropped on both paths), but a worker meets it only by writing such a contract, and no library file, model program or demo does; one team test does (`compiler_tests/Compiled5.z.fss`). Not a defect of every area: its home is row 781. |
| F-270 | `compiler.md`, "The checker's gaps" (the `comprises` bullet); rows 1173 and 682 | **ground of A** | Its change makes `:85` false, as F-181's does; it is the passage's own entry (`references/sources.md:988`). The checker's opening is already `compiler.md`'s. Row 682 (`CONTESTED`) is a refusal, not silent. |
| F-314 | `interpreter.md`, "Natives" | not admitted | Walk's helpers for `GCD`, `LCM`, `partitionL`, `CHOOSE`, `ZZ`'s `cmp` and `nanoTime`; its change makes F-316 the one home of `CHOOSE` out of range. One area, and no default to correct. Row 75 (`nanoTime`'s type differs by path) is refused at compile time, not silent: its home is row 75. |
| F-316 | `library.md`, if anywhere; it needs no sentence | not admitted | `GCD` and `LCM` nonnegative, `0 LCM 0` is 0, `n CHOOSE k` is 0 out of range, now at `ZZ` too. That is the specification's answer and a worker's default (`math.comb`, Haskell's `lcm`). No worker would act differently. |
| F-323 | `interpreter.md`, "Natives", for the helpers; the orientation for the getter | **ground of C** | Its change (`flatConcat` at a `Char` past U+FFFF follows F-420) touches no passage. Its getter sentence, "with its getter, `x.asRR64` (P-165)", makes `:112` and `:116` false. |
| F-329 | `interpreter.md`, "Natives" (`simpleChar.charToExprString`) | not admitted | A `Char`'s `asExprString` and its read-back: one area, a form that no pretraining holds, and no worker would act differently. |
| F-363 | `tests-writing.md`, "A test program" (`:34` gives the superscript after a dotted access or a subscript); row 1163 | not admitted | Its change: `n^2!` now runs under walk as compiled (row 1006 fixed), a worker's default. `a[1]^2!` refused under walk is row 1163, a syntax error at load, not silent: its home is row 1163, and the entry's workaround stays in FACTS. The orientation says nothing of superscripts or postfix operators. |
| F-367 | `interpreter.md`, "How walk evaluates a program" (`:16-20`); rows 1012, 1018, 1020, 1021 | not admitted | A generic function received at an arrow type takes its instance there, now at a top-level variable too (row 1019 fixed): Scala's and Java's default. Rows 1018 and 1020 are refusals, row 1012 a compiled crash, and row 1021 walk running what the checker refuses, which `SKILL.md` already states in general ("A program that runs under walk can be ill-typed"). `interpreter.md:18` is now false (below). |
| F-377 | `compiler.md`, "What the code generator does"; rows 1070 and 1173 | **ground of B** | Its change (row 1173) touches no passage. It cites row 1070, which `:41` cites with its workaround; P-180 drops the workaround. Row 1070 fails at load, not silent. |
| F-417 | `interpreter.md`, "How walk evaluates a program"; row 1164 | not admitted | A tuple pattern binds by position under walk, as compiled and as Scala's patterns do: the default. Row 1164 (two `_` in one pattern) stops with a message, not silent: its home is row 1164. `:91` stays true. |
| F-418 | `interpreter.md`, "How walk evaluates a program"; row 82 for the compiled path (`compiler.md`, "What the compiled path cannot compile yet", lists `spawn` at `:40`) | not admitted | A spawned thread's exception is deferred to `val`, as the specification gives and as Java's `Future.get` does; the pretraining quiz's `spawn` (`:101`) agrees. Row 82 raises `FailCalled`, not silent. |
| F-420 | Rows 912 and 931 | not admitted | A character past U+FFFF is one code point on both paths: the specification and the default. Rows 912 (a `String` sizes and indexes by 16-bit units) and 931 (a reader splits such a character) fail silently, but a worker meets them only with a string or file that holds a character past U+FFFF, and none of the library, the model programs or the demos holds one; of the tests, only rung U's own and row 931's `XXXReaderCharSupplementaryWalk` do. Not a defect of every area: each stays in its row. |
| F-421 | `library.md`; `compiler.md`, "The compiler's prelude, until the switch-over", for the prelude's lack of `DIVREM` and `DIVMOD` (P-37) | not admitted | `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the specification; `DIVREM` and `DIVMOD` are Haskell's `quotRem` and `divMod`. No worker would act differently. `DivisionByZero` where the integer chapter names `IntegerDivisionByZero` is row 792 (`CONTESTED`), a raised exception, not silent. |
| P-174 | The orientation already (`:93`, `:99`, `:101`) | not admitted | The orientation states the decision. Its change cut a sentence on row 1135 that no orientation passage states. `interpreter.md:29` teaches the closed row (below). |

## Outside the orientation, for the skill writer, the coordinator and the quiz author

None of these is this workflow's to change.

**The skill, false since the landing:**

1. `references/compiler.md:184`, "The checker's gaps", the `comprises` bullet: "a compiled call that passes a value of such a trait where a listed type is expected fails the JVM's verification (ledger row 307)". The row is row 1173, and the call dies at load, with one of the three messages above (F-270, F-181, F-129). After A, this bullet and row 1173 are the skill's only statement of the defect.
2. `references/interpreter.md:18`, "How walk evaluates a program": "An immutable top-level variable of arrow type ... keep[s] the generic value". False since row 1019's fix (F-367); the object's field and the declared arrow return type stay (row 1036). Already on the batch record's list.
3. `references/interpreter.md:29`, the same section: a numeral type as a bound or a `typecase` arm's type loading (row 1135, fixed; P-174). It goes. Already on the batch record's list.
4. `references/library.md:23`, "The curator's decisions on the library": "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." The conversion is the getter `asRR64` (F-323, F-324, P-165). Owed by climb batch 36b's update too.
5. `references/sources.md`: the superseded source lines of A, B and C (above, "Points for the writer").

**For the coordinator:**

- `climb-batch-37b/record-landing/owed.md:97` names F-419, F-325, F-341, F-368, F-383 and F-415 among the landing's entries. This launch's list does not hold them, and they are not assessed here.
- Row 1173 is the defect that A's cut sentences taught. Its cases include the one library's own `array[\ZZ32\](20000)` compiled, so the switch-over meets it.

**The regression quiz:**

- **Case 25 is made wrong by the split of row 307.** Its "Expected" cites row 307 for the opening's failure and gives it as the JVM's verification failure; it is row 1173, and for the library's `NatParam` the message differs (row 1173's notes). Its "Open" says that no record runs `reflect` compiled; F-129 now does (`tests/NatReflectTest.fss` under both libraries with the `NatReflect` jar). Its "Skill" line names the orientation's sentence on row 307 as the reader's only source; after A it is `compiler.md:184` with the corrected row.
- **Case 35 (d)** gives row 1070's workaround as the passing plain test. After B the orientation does not teach it; the key's expected answer rests on the `XXX` pair alone, or names the workaround by row 1070's notes.
- **Case 37's "Scope"** says that under walk `(first, ZZ32) =>` binds the name to the whole selector (row 1065). Row 1065 is fixed: it binds by position (F-417).
- **Cases 5 and 26** expect `asFloat(...)`. Since climb batch 36b the conversion is `x.asRR64` (F-323, F-324); case 26's key says the getter waits for its rung, which has landed. Owed by climb batch 36b's update too.
