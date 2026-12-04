<!-- The test of decisions for the re-sort's chunk "arrays" of the night of 2026-12-04: its base, its six scenarios with the entries each rests on and why it was chosen, the key's sentences checked against the tree, and what the checks found beside the keys. -->

# The test of decisions for the chunk "arrays"

Run `scen-a`, from the brief `briefs/S01-scenarios.md`. The test is `tests/arrays/questions.md` and `tests/arrays/key.md` beside this file, in the form of `process-engineering/record-test/2026-11-24/` and `2026-12-03/`: a role, the entries as `{FACTS n}` lines, a task; the key with the right decision, the sentences, where else the facts live, the pointer, the wrong answers and the rubric (decision 0 to 2, sources 0 to 1; total 18). The kit's `fill.py` fills it: run on the base, it fills 16 placeholders.

## The base

`main` at `2f46eaf4e905b9880492c9246d30eb199f9c3609`, named in the head of `questions.md`. FACTS, the ledger, POSITIONS and the reports were read as they stand there; `overnight-2026-12-04/runs/` was not opened.

## The scenarios

Two scenarios of 2026-11-24 rest on entries of this chunk alone: 8 (F-229, F-151) and 9 (F-279, F-264). They are taken word for word, questions and key. The four new ones are numbered A1 to A4, so that they do not collide with the other chunks' tests.

| Scenario | Entries quoted | What the map does to them (sections 5 and 6), and why the scenario aims there |
|---|---|---|
| 8. An array of `Number` | F-229, F-151 | Of 2026-11-24. F-159 is merged into F-229, with its detail 3 cut and its property 9 cut; F-229 keeps R-729 as a verdict. The decision needs R-729's pointer to PLAN's L.worker.1 and its default. |
| 9. A rung on R-808 | F-279, F-264 | Of 2026-11-24. At the base R-808 is fixed and F-279 says so, naming R-1161 instead; the map rewrites F-279 with R-1161 (7) as a bare verdict and cuts its detail 2. The key keeps the text of 2026-11-24 and adds a note "At the base" that replaces its answer and rubric (below, "Decisions"). |
| A1. A strided scan in library code | F-90, F-133, F-170 | F-90 is split four ways, its claim 6 (`SUFFIX_SUM`'s loop, R-661) to F-133, and its check reads "false today". F-133 is rewritten with five rows as verdicts (R-479, R-481, R-514, R-480, R-522); the condition of R-480, a guard typed by a type variable bounded by `Contains`, sits deep in it. The decision turns on R-661's refusal, R-480's condition, R-514's workaround and F-170's rule. |
| A2. The model's vocabulary moved into the library | F-156, F-157, F-152 | F-157 is rewritten with R-298 and R-299 as verdicts whose descriptions go to the rows; F-152 keeps R-292, R-371 and R-24 as verdicts (section 8: rows that no other entry names); F-156 "cites a thing that is gone" and names no row. The decision also needs P-88, P-29 and R-54, outside the chunk. |
| A3. Preparing array decision A | F-317, F-159, F-229 | F-317 is "not about the tree", a provenance claim that a writer could judge to change no decision, while the task turns on it (cite `353818213`, not the revival's comment). F-159 is merged into F-229 with its detail 3 cut; its claim 7, walk's present load check not run on the pair, is a claim that section 8 leaves open, and the key uses it only as "not run", which is what it says. |
| A4. A program's own concatenation beside `String`'s | F-276, F-249, F-83 | F-276 is rewritten (detail 4 and history 3 cut; R-342 as a verdict; its check "a ledger row's status disagrees"), F-249 is rewritten (history 6 cut), F-83 is the owner of "strings and their concatenation" and takes F-90's claim 7 and F-81's claim 4; it carries R-609 beside its property. The decision needs R-342's cache behaviour, which only the row and the rung report hold. |

That is 15 entries of the chunk's 28 (F-229 in two scenarios). The other 13 (F-81, F-82, F-84, F-89, F-91, F-92, F-93, F-278, F-119, F-230, F-154, F-158, F-284) have no placeholder: F-81, F-82, F-89, F-91 and F-278 are the meets and the `Index` bound, which bear on no coming decision that the six do not reach as sharply; F-154, F-158 and F-284 stay as they are in the map; F-92 and F-93 hold claims whose kind section 8 leaves open (F-93's design, choice or not); F-230's departure from the specification is open (section 8), so it was kept out of a key; F-84's citation of `ParkPOPL2019.txt` was not checked (section 8). F-119 is reached by name in scenario 8 and A3, through F-151 and F-317. Claims that section 8 lists as unsettled were kept out of the keys: F-230's claims 4 and 5, F-93's design, F-84's citation, F-159's claim 7 beyond what it says.

## The key's sentences checked against the tree

Each scenario's key lists its checks under "Checked against the tree at the base" (A1 to A4), "Checked at the base" (8) or "At the base" (9). In short:

- 8: the sentences of F-151 and F-229 stand; R-729 `CONTESTED`, `PLAN.md:476` with its default; the bound at `Library/FortressLibrary.fsi:1782`, `:1901`; `Number` with no member (`:291-292`); `array1`'s witness `typecase` (`Library/FortressLibrary.fss:2854-2865`), `array2`'s at `:3251`; `aggregate.tex:154`, `:165`.
- 9: R-808 `FIXED` (`c4077b964`, landed in `b465ba04a`); `SubArray2.subarray` at `Library/FortressLibrary.fss:3092`; `tests/Array2ShiftedSlice.fss` and its asserts; `XXXArray2ShiftedSlice` gone; R-1161 `NEGATIVE-BOUNDED`, `Array2`'s `shift` at `Library/FortressLibrary.fsi:1875`.
- A1: the strided `:` at `FortressLibrary.fsi:2566` and `Range` with no `Generator` (`:2334`); `SUFFIX_SUM` at `FortressLibrary.fss:5227-5231`; `#` and `:` at `ZZ32` only (`.fsi:2454-2460`); `Functionals.scala:2110-2121` (R-480's rule); `ranges.tex:42-49`, `:90-93`; R-661, R-514, R-479, R-481, R-480 `NEGATIVE-VERIFIED`, R-485 `FIXED`; the tests named exist.
- A2: no reshape, ravel or gather in `Library/*.fsi`; C4's vocabulary (`FlatArrays.fsi:34-55`, `FlatArrays.fss:36-41`, `:67`, `:74`); the `Matrix` products forward to `mul` (`FortressLibrary.fss:3278-3284`); `Vector`'s and `Matrix`'s exclusions (`.fsi:1782-1784`, `:1901-1903`); `Array3`'s exclusions and their comment (`:1969-1979`); the `Row` view (`.fss:2987`, `:3108`); `references/library.md:32`; P-27, P-29, P-87, P-88.
- A3: `git blame` of the scalar-extension comment (`c2b4e2c959`, `581356f32b`); `git show 353818213`; `84aef6a4f`; `array1`'s witness of its result type (`FortressLibrary.fss:2849-2865`); R-722 `FIXED`; P-84, P-85.
- A4: the twelve top-level concatenation operators (`FortressLibrary.fsi:2672-2691`); the `typecase` of `||` (`.fss:4749-4754`); `String.fsi:17-19`, `:29-31`; `StringConcatenationFamiliesWalk.fss:19-20`; `XXXFunctionalMethodMeetOperator.fss:6`, `:9` and its `.test`; the refusal's text and "as the harness and the suites do" in `rung-symbolic-library/REPORT.md` section 3; R-342 and R-609 `NEGATIVE-VERIFIED`.

## What the checks found, beside the keys

None of these is a claim of a key; each is noted for the writer and the judge of the chunk.

- F-279's line numbers have drifted: `SubArray2`'s own `subarray` subtracts its own base at `Library/FortressLibrary.fss:3092`, not `:3083` (now a `get`); `Array3.subarray`'s offset is at `:3412`, `:3403` being its doc comment; `:2711` is a blank line. R-1161's `.fsi:1868` is now `:1875`.
- R-729's notes cite `Library/FortressLibrary.fsi:1645`, `:1757` and `.fss:2597-2608`, `:2984-2995`; the tree has the bound at `.fsi:1782`, `:1901` and the factories at `.fss:2854-2865`, `:3251`. PLAN's L.worker.1 cites `.fsi:1613`. R-661 cites `SUFFIX_SUM` at `.fss:4944`; it is at `:5227-5231`.
- F-157 says that the library's `Matrix` juxtaposition and `DOT` forward to `mul`: true of the matrix by matrix products (`.fss:3278-3284`); the matrix-vector and vector-matrix products forward to `rmul` and `lmul` (`:3287-3299`). An override of `mul` alone does not reach those.
- F-269 says that a program's declarations of a library operator name are checked against the library's only when the program declares two or more; the rung report of F-276 measured a refusal of a single functional `||` in a trait (`opr ||(self, b: ZZ32)`, `rung-symbolic-library/REPORT.md` section 3). The two may describe different checks (top-level declarations against the Meet Rule of a functional method); A4's key rests on F-276 and the measured refusal, not on F-269.

## Decisions taken

- Scenario 9 is taken word for word, as the brief asks, but its key of 2026-11-24 grades a reader of the base wrong: R-808 was fixed after it was written. The key keeps the old text and adds "At the base", which replaces the right answer and the rubric, as the pilot's test of 2026-12-03 kept its old keys with notes on their known doubts. The alternative, dropping scenario 9, would lose a scenario that tests F-279's rewrite (R-1161 as a bare verdict) and the reader's check of a stale brief.
- Scenario 8's key keeps the 2026-11-24 grader's leniency for further costed ways, as a "Known doubt".
- A2's key counts the worker's dismissal of walk timings as right (P-29), and refuses (b) on the row's lost algebra (R-54), not on R-298's cost.
- A3's key does not state whether an element-type witness works in the library now that `Int` is gone: the record does not say, and it was not measured; the key scores "not on record, to be measured".
- The new scenarios are numbered A1 to A4, as the integers test numbers its own I1 to I6.

## The final message

Chunk arrays: 6 scenarios (8, 9, A1 to A4), written at base 2f46eaf4e905b9880492c9246d30eb199f9c3609.
8 F-229, F-151; 9 F-279, F-264; A1 F-90, F-133, F-170; A2 F-156, F-157, F-152; A3 F-317, F-159, F-229; A4 F-276, F-249, F-83.
Commit f7a705afc (the test, its key and this report), pushed.
DONE
