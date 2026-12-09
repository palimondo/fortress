<!-- The orientation workflow's preservation check, update mode, for climb batch 39b's landing: the one admitted change (R-1008's workaround cut on F-228's ground) checked against the current part, the admission, F-228, R-1008 and the cut sentence's destinations; no failure. -->

# Preservation check: climb batch 39b

**Inputs.** The skill's current part, `.claude/skills/fortress-repo/references/revival-changes.md` (last changed at `657ea59a34`, 122 lines, 17,822 bytes); `orientation.md` in this folder (122 lines, 17,760 bytes); `admission.md` and `sources-mapping.md` in this folder; F-228 (`FACTS.md:250`), R-1008 (`fortress-gap-ledger.md:965`) and P-180 (`POSITIONS.md:32`), each read whole with `facts-extract.sh`; `compile-ladder/rung-walk-numeral-places/REPORT.md`, section 9, decision 2; the core, `SKILL.md:133`; `library.md:26`; `sources.md:1310` and `:1809`; the regression quiz's case 8 (`regression/questions.md:44-46`, `key.md:136-146`).

## Failures

None.

## What was checked

`diff` of the current part against `orientation.md`: one line differs, `:114`, and only by its last sentence. No heading, section or other line changed.

**The admitted finding: F-228, the ground of passage 1 ("Reductions and comprehensions", `:114`, the R-1008 line).**

- **The rule is in the new text.** The cut is the admission's, word for word. Old: "… A field, a top-level variable and an assignment differ in the same way. In a program for both paths, write the static argument there." New: "… A field, a top-level variable and an assignment differ in the same way." The line keeps its row (R-1008, `NEGATIVE-VERIFIED`) and its effect, as home 1's exception asks, and P-180 ("the `fortress-repo` skill drops each passage that taught a worker to live with one") grounds the cut.
- **The removed sentence has a destination in each place the admission names.**
  - R-1008's notes: "Workaround: `SUM[\RR64\]`." Found.
  - `library.md:26`: "In the library, write it, as its own sites do." Found; the library's rule (P-78) stays.
  - `sources.md:1809`: "R-1008's remedy (R14)", the sentence's provenance. Found. `sources.md:1310` holds the rule's sources ("the four places where the checker reads a declared type that does not direct walk (R-1008)").
- **Each condition and path difference is kept.** The four kept sentences, against their sources:
  - "without a written static argument, the checker takes the expected type of the place": `library.md:26`, "For a call without it, the checker takes the reduction's expected type, or else its body's type"; R-1008, "The checker gives the reduction its expected type there and sums in `RR64`".
  - "Walk takes only the declared type of a local variable or of a top-level or local function's return": F-228, "The declared type is a local variable's, or a top-level or local function's declared return type"; core `SKILL.md:133` says the same. Rung W left this unchanged (decision 2: "R-1008 stays as it is"); F-137's new expected-type sources serve a call, not a reduction.
  - "`meth(): RR64 = SUM[j <- 0#4] huge(j)` raises `IntegerOverflow` under walk only": R-1008's claim and its reproducer, `tests/XXXReductionDeclaredTypeMethodWalk.fss`.
  - "A field, a top-level variable and an assignment differ in the same way": F-228, "A method's return type, a top-level variable, a field, an assignment … do not direct it".
- **No sentence says more than its source.** The line is shorter than the old one and adds no word.
- **The orientation's rows.** The 12 rows the new text cites (R-405, R-416, R-609, R-774, R-777, R-893, R-918, R-923, R-1008, R-1017, R-1064, R-1313) are open (`ledger.py heads`: R-1064 `CONTESTED`, the rest `NEGATIVE-VERIFIED`).
- **`sources-mapping.md`** matches the diff and names the ground (F-228, R-1008, rung W's decision 2, `sources.md`'s R14 entries).

## Notes, not failures

- **Quiz case 8(b)** asks for a program that gives one result on both paths, and its key expects `SUM[\RR64\]` or a local `s: RR64` binding, which is R-1008's workaround. After the cut, both answers can still be derived: the line limits the difference to a reduction "without a written static argument", and it and the core name the local variable as a place walk reads. The admission leaves the case to the quiz author. Grading will show whether a reader still writes the argument.
- **Pre-existing, outside this change.** R-1008's notes say that under walk "a top-level variable stops the load". The kept sentence "A field, a top-level variable and an assignment differ in the same way" sits under a "Silent defect" heading, but at a top-level variable the failure is a stopped load, which is not silent. `library.md:26`, "Walk runs such a call at its value's declared type", leaves out F-228's limit to a local variable and a top-level or local function's return. The orientation's line states that limit. Both points are for the skill writer, and neither came from this update.

## Count

1 admitted finding checked (F-228, passage 1): 1 cut sentence with 3 named destinations, 4 kept sentences, and 12 cited rows. 0 failures.
