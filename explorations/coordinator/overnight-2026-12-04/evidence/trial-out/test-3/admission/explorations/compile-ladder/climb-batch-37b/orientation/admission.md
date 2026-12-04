<!-- The orientation workflow's admission, update mode, for climb batch 37b's landing (record-landing a7d3cfe84, with the row 307 split of 35886fe96 and b4ebc0adf): which of its 14 FACTS entries and P-174 change the fortress-repo skill's orientation (no new correction and no silent defect's line; two passages: `:85` row 307 becomes row 1173, `:41` loses row 1070's workaround and its row 1052 sentence), where each other entry belongs, and the skill and quiz items outside the orientation. -->

# Admission: climb batch 37b

**Inputs**

- Worktree `/home/user/fortress-trial-L02/test-3/admission`, `HEAD` `b4ebc0adf` (2026-11-30 20:43 UTC).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md` (34,503 bytes), was read whole, with the core, `SKILL.md`.
  - The orientation was last changed at `1959157fb` (2026-11-24, climb batch 36's cold read).
- The entries were each read with `explorations/coordinator/tools/facts-extract.sh`: `F-129+`, `F-181+`, `F-270+`, `F-314+` and `F-316+` with their neighbours, and the rest alone.
  - What each change was: `record-landing/diff.md`, C17 to C44.
  - Two later commits moved the opened-size failure from row 307 to row 1173 in F-129, F-181, F-270 and F-377: `35886fe96` and `b4ebc0adf`.
- The rows were read with `ledger:N` or the ledger's status column: 307, 1173, 962, 416, 774, 777, 511, 867, 1070, 1052, 1064, 1065, 964, 1163, 912, 931, 82, 1164, 1131, 1132, 1135, 1019, 1021, 1012, 1018, 1020, 408, 414, 701, 781, 682 and 75.
- The evidence searched:
  - The regression quiz (`explorations/coordinator/tools/orientation/regression/questions.md`, `key.md`), by `grep` for each entry and for rows 307, 1052, 1070, 1163, 1173 and 912. Cases 24, 25 and 35 were read whole.
  - The pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`), by `grep` for characters, Unicode, `GCD`, `CHOOSE`, `DIVMOD`, `CMP`, `spawn`, threads, postfix, superscript, `typecase` and `reflect`.
  - The batch's `RECORD.md`, "Left for the coordinator and the skill writer" and "Revival changes, for the skill writer". It records no worker failure on these entries.
- No probe was run. Each behaviour given here comes from the record, a test as read or the quiz key's recorded runs, and each is cited.

**The result.** No entry is admitted as a correction of a model's picture, and none earns a silent defect's line. Each entry is one of three things: a defect with its own row, a correction for one area, or an editorial change to the record. Four entries ground the two passage changes below:

- **A.** `:85`, "A size known only at run time comes from `reflect`": the sentence that cites row 307 has been false since the split. It is rewritten to cite row 1173. Grounds: F-270, F-129 and F-181.
- **B.** `:41`, the compiled bodies of a self-typed trait: two parts go by P-180. The first is row 1070's workaround. The second is the sentence on row 1052, which is `FIXED`. Ground: F-377.

## Each entry

| Entry | What the landing changed | Home | Admitted | Reason |
|---|---|---|---|---|
| F-129 | `reflect`'s size runs compiled, read back or dispatched on, under both libraries (`tests/NatReflectTest.fss`). A generic declaration called on such a size dies, because the code generator writes the opened size's name, as `n#75`, into the template (row 1173). Until `35886fe96` it read "does not run compiled ... (row 307)". | The compiled runtime: `compiler.md`, "The runtime". Its defects are rows 1173, 962, 408 and 414 (compiled) and row 416 (walk). | Ground of A | It corrects one area. Its defects are loud: each dies at load or raises `java.lang.Error`. It makes `:85`'s sentence false: the row it cites, and the claim that every failure is a verification error. |
| F-181 | The call that opens a value of `NatParam`'s shape dies at load. It cites row 1173 in place of row 307. | `compiler.md`, "What the compiled path cannot compile yet". Rows 701, 781, 867 and 1173. | Ground of A | It corrects one area. It states `:85`'s last two sentences: such a trait compiles, and the call dies at load. `:81`'s sentences that rest on it stay true: the clause compiles and emits nothing, and row 867. |
| F-270 | The compiled call that opens the value "dies at load". It cites row 1173 in place of row 307. | `compiler.md`, "The checker's gaps", the `comprises` bullet, which still says verification and row 307 (below, for the skill writer). Rows 1173 and 682. | Ground of A | `:85`'s sentence is F-270's compiled half. |
| F-314 | The sentence on `ZZ`'s `CHOOSE` out of range became a pointer to F-316 (C17). | `interpreter.md`, "Natives". Row 75 (`nanoTime`'s type, a compile error). | No | It concerns one area, and the change is editorial. No passage rests on it. |
| F-316 | A repeated sentence went (C18). The substance, `ZZ`'s `CHOOSE` giving 0 out of range, came with rung U (row 887, closed). | The library: `library.md`, "The curator's decisions on the library" (P-70), if a sentence is wanted at all. None is owed. No row is open; review-queue item 333 asks the open question. | No | It follows the specification and P-70. A model's default agrees where it has one: Java's `BigInteger.gcd` and Python's `math.gcd` and `math.lcm` are nonnegative, and `math.comb` gives 0 for `k > n`. Neither quiz and no failure on record shows a mistake. |
| F-323 | `flatConcat` at a `Char` past U+FFFF became a pointer to F-420 (C19). | `interpreter.md`, "Natives". | No | It concerns one area, and the change is editorial. |
| F-329 | Its sentence on a character past U+FFFF became a pointer to F-420 (C23). | `interpreter.md`, "Natives" (the helper `charToExprString`), and the parser's literal grammar. | No | It concerns one area, and the change is editorial. |
| F-363 | `n^2!` now runs under walk, as it does compiled. Walk still refuses `a[1]^2!`, a syntax error (row 1163), where F-363 gives `(a[1]^2)!` (C28, C29). | Row 1163, which is open and loud. The superscript rule is in `tests-writing.md`, "A test program", and stays true. | No | A defect's home is its row. The fix of row 1006 makes walk do what a model expects. The parenthesised spelling is a workaround (P-180). The owed list names "revival-changes.md's entry for row 1006", but no such text exists: `grep` for `1006` and "postfix" over the whole skill finds none. |
| F-367 | An immutable top-level variable of arrow type joined the places that receive the instance (C30). Row 1019 was closed by `7ae58b5ef`. | `interpreter.md`, "How walk evaluates a program". Its first bullet (rows 1019, 1036) is now false for that variable (below). Rows 1021, 1012, 1018 and 1020. | No | It concerns one area, walk. No orientation passage names it. |
| F-377 | A trait that lists a type at a `where`-clause variable gets no cast. It cites row 1173 in place of row 307. | The orientation's "Traits and objects" already states the correction: a compiled body of `T` that returns `self` at `X` runs, which stays true. Rows 1070 and 1173. | Ground of B | Its row 1070 lists `:41`. That passage teaches a worker to live with row 1070, and one of its sentences rests on row 1052, which is closed. |
| F-417 | It adds "as the compiled path does (F-384)" (C37). | `interpreter.md`, "How walk evaluates a program". Row 1164 (two `_` names stop, loudly). | No | Walk now binds by position, as the compiled path does and as a model expects. `:91`'s tuple-arm sentence (row 1064) stays true: `(NoSuchType, ZZ32) =>` still takes `("s", 3)`, because its first name is a binder. |
| F-418 | On the compiled path, `spawn` does not compile, and `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` (F-335, row 82; C38). | `interpreter.md`, "How walk evaluates a program" (tasks), and `compiler.md`, "What the compiled path cannot compile yet", which already lists `spawn`. Row 82. | No | Walk follows the specification's deferred exception. The pretraining quiz's only claim on `spawn` (`:101`, "`.val()` or `.wait()`") agrees. No mistake is on record. |
| F-420 | It is now the one home of a character past U+FFFF. Its sources and tests moved to the rung's report, and its wording on an invalid code point changed (C40, C41). | The library (`library.md`, where no section treats characters yet: the skill writer's choice) and the parser. Rows 912 and 931, both open. | No | The correction is that a `Char` past U+FFFF is one code point, unlike Java's `char`. It reaches only a program that holds such a character, and no area's work on record writes one. Neither quiz has a case on it. Rows 912 and 931 give wrong values without an error, but only for such characters. So they are not defects that a worker in any area can hit. A Java-trained worker's default, strings counted in 16-bit units, already predicts them. |
| F-421 | It was cut to what no other text states (C42, C43). | The library: `library.md`. No sentence is owed: the operators follow `opr-overview.tex` and `comparison.tex`, which a library worker reads. | No | No row is open. The defaults a model holds agree (Haskell's `divMod` floors, as `DIVMOD` does). No mistake is on record. |
| P-174 | The sentence on row 1135 was cut, because rung L's fix `7ae58b5ef` makes walk refuse a numeral type as a bound or a `typecase` arm's type at load. "too" was dropped. The decision is unchanged (C44). | The orientation's "Numbers" already states the decision (`:93`, `:99`, `:101`). None of those passages names row 1135 or says that walk loads such a type. `interpreter.md`'s row 1135 bullet is false (below). Rows 1131 and 1132 (compiled) are open. | No | No orientation passage changes. |

## Passages to remove or rewrite

**A. Rewrite.** Section "Static parameters, `where` clauses and sizes", the rule "**A size known only at run time comes from `reflect` in `NatReflect.fsi`.**" (`:85`), at the sentence "A compiled call fails the JVM's verification ...".

- Old: "A compiled call fails the JVM's verification if it passes a value of such a trait where a listed type is expected (row 307)."
- New: "A compiled call dies at load if it passes a value of such a trait where a listed type is expected (row 1173)."
- Why the old sentence is false:
  - Row 307 now holds only the checker's refusal to infer a `bool`, `dim` or `unit` static parameter (`b4ebc0adf`). The opened-size failure is row 1173.
  - "Fails the JVM's verification" covers only one of row 1173's three messages, the `VerifyError` of a program's own trait (`XXXNatOpenRun`). For the library's `NatParam`, the call dies with 'NoClassDefFoundError: n#75$RTTIc' (the one library's array factory) or 'NumberFormatException: n#1' (`size(reflect(t))`).
- Grounds: F-270, F-129 and F-181, and row 1173.
- The rest of the passage stays true:
  - "This holds for a program's own trait too" still holds (`XXXNatOpenRun`).
  - "Such a call runs only under walk, also after the switch-over" is about the call that binds `n`. A generic declaration called on such a size dies under both libraries (F-129, row 1173), while a dispatch on a concrete size, as in `NatReflectTest`, runs compiled.
  - That sentence states row 1173's defect as a lasting limit without citing the row. It is a one-area passage already in the orientation, so it keeps its place: whether to move it is the curator's decision.

**B. Remove two parts.** Section "Traits and objects", the rule "**In a self-typed trait the checker types `self` as the trait met with the implementing type.**", in its paragraph "In `T`'s bodies, `self` has the intersection type ..." (`:41`).

- Remove "In that arm, bind `self` at the returned type, as `do r: X = self; r end`."
  - It teaches a worker to live with row 1070 (P-180). Row 1070 is `NEGATIVE-VERIFIED` and loud: a `VerifyError` when the class loads.
  - The workaround stays in the row.
  - The sentence before it, "One shape fails the JVM's verification when its class loads: ... (row 1070)", stays. It is a one-area passage already in the orientation, so whether to move it is the curator's decision.
  - Ground: F-377, which cites row 1070, and P-180.
- Remove "For a generic object that lists `T` first in its `extends` clause, no test covers such a body (row 1052). Before a compiled program relies on one, write a compiled test of it."
  - It rests on row 1052, which is `FIXED` at `1f6c166b0` (P-180).
  - No entry of this landing cites row 1052, but the sentence stands in the passage that F-377's row 1070 lists.
  - The quiz key's own run of that shape compiled and ran: case 35, the generic object `GLate[\U\]`, 'REACHED', 'PASS'.
  - Ground: row 1052.

## Passages checked and kept

| Line | Section, first words | Rests on | Why it stays |
|---|---|---|---|
| `:28` | "Traits and objects", "The compiled checker applies the exclusion rule (P-43, P-97)" | row 416 (F-129) | The row is open and walk's. The passage is true and gives no workaround. |
| `:55` | "Traits and objects", "Pairs and triples are ordered only where ..." | rows 774 (F-181) and 511 | Both rows are open. The passage is true. |
| `:81` | "Static parameters ...", "The checker reads an `extends` entry with any other `where` clause ..." | F-181; rows 774, 777 and 867 | The rows are open. The passage is true and gives no workaround. |
| `:93`, `:99`, `:101` | "Numbers", "A numeral converts where it stands (P-173)" and its paragraphs | P-174 | The decision is unchanged, and no passage names row 1135. `:99`'s "refused: by the checker statically" has a compiled departure at another component's type (row 1131), which P-174 already held before this landing, so the landing does not make it false. |
| `:97` | "Numbers", "Elsewhere the numeral takes its default" | row 962 (F-129) | The row is `CONTESTED` and open. The passage is true and gives no workaround. |

## Outside the orientation

For the skill writer:

- `compiler.md`, "The checker's gaps", the `comprises` bullet: "fails the JVM's verification (ledger row 307)" is false. It should read "dies at load", citing row 1173 (F-270, F-181).
- `interpreter.md`, "How walk evaluates a program", two bullets the batch record also names:
  - "An immutable top-level variable of arrow type ... keep the generic value" (rows 1019, 1036) is false for the immutable top-level variable (F-367; row 1019 `FIXED`).
  - "A numeral type written as a static parameter's bound or a `typecase` arm's type loads and runs" (row 1135) is false: walk refuses both at load (P-174; row 1135 `FIXED`).
- `compiler.md`, "Traps of the compiled path", row 964's bullet: "Walk stops on the same clause" may no longer hold beside F-417 and F-384 (the entries report says so). It is unchecked here.
- `compiler.md`, "The runtime": F-129 now says that `reflect`'s size runs compiled when read back or dispatched on.

For the quiz author:

- Case 25:
  - Row 307 becomes row 1173 in Expected (a) and (b) and in Evidence, and "fails verification" becomes "dies at load", with row 1173's three messages.
  - Its Open ("No record runs `reflect` itself compiled") is answered by F-129: `NatReflectTest` runs compiled under both libraries.
  - Its Skill line ("No area part names row 307") no longer holds: `compiler.md` names row 307, wrongly.
- Case 35, after change B: the orientation no longer gives (d)'s passing form or (c)'s row 1052 limit, and the key's Expected (d) and Skill lines name both.

For the coordinator:

- The orientation has not changed since `1959157fb`, and the batch record says the skill's update for the two landings before this batch has not run. So passages that those landings made false are outside this check.
