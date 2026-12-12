<!-- The orientation workflow's preservation check, update mode, for climb batch 41's landing: the one admitted change (F-83 and F-91 ground the removal of "Implementation limits"' R-609 silent-defect line) checked against the new text, its sources and the skill's other parts; no failure; three notes for the writer, the skill writer and the quiz author. -->

# Preservation check: climb batch 41

**Inputs.** The skill's current part, `.claude/skills/fortress-repo/references/revival-changes.md` (last changed at `e4c7f1e27d`, 20,752 bytes, 124 lines), against `orientation.md` in this folder (20,487 bytes, 122 lines); `admission.md` and `sources-mapping.md` here. Base `main` at `945c1cfb93`.

**Method.** A `diff` of the two files; each admitted entry read whole (`facts-extract.sh 'F-83'`, `'F-91'`, `'R-609'`) and against its text at `e4c7f1e27d`; the destinations and the skill's other parts searched for the removed rule and for references to the removed line (`git grep` over `.claude/` for `R-609`, `strided subscript`, `implicit range`, `[:b`, `Implementation limits`); the evidence opened (`ProjectFortress/tests/SubscriptImplicitStridedRange.fss`, `Specification/basic/expressions/ranges.tex:60-126`, `compile-ladder/climb-batch-41/RECORD.md:54`, `:101`, `:301`, `:315`).

## Failures

None.

## The admitted change, checked

**Passage 1, "Implementation limits", the R-609 silent-defect line: removed.** Grounded by F-83 and F-91 (admitted as the ground of a passage removed).

- **The diff.** Lines 123-124 of the old part (the blank line and the paragraph) are gone; nothing else differs. The removed words are exactly the admission's:

  > **Silent defect (R-609): walk counts an implicit strided subscript from the wrong end.** `[:b:c]`, with the upper bound `b` and the stride `c`, counts from the left end of the axis, so `"abcdef"[:3:2]` is `"ac"`. Walk gives `"bd"` on an array, a list or a string.

  "Implementation limits" keeps its one paragraph, "**Write every parameter type.** ...", unchanged.
- **The ground holds.** R-609 is `FIXED` ("fixed `47804212c`"), its reproducer renamed `tests/SubscriptImplicitStridedRange.fss`. F-91 now reads "`narrowToRange` completes an implicit strided subscript `[:b:c]` as `l:b:c` from the axis's left end, as the specification gives, at each rank, so an array's of rank 1 to 3, a list's and a string's", gated by that test. F-83 at `e4c7f1e27d` read "A string's implicit strided subscript `[:b:c]`, as an array's or a list's, is completed by counting back from `b` in steps of `c`, not from the axis's left end (R-609 ...)"; now "A string's implicit strided subscript `[:b:c]` is completed as an array's is (F-91, ...)". The test asserts `arr[:3:2]` from `arr[0]`, two elements, `l[:3:2]` is `<|"a","c"|>` and `"abcdef"[:3:2]` is `"ac"` (`:9-12`), and passed under walk on the merged tree (`RECORD.md:54`, 'OK (17 tests)'; `:101`, G's tests). So the line's departure, "Walk gives `"bd"`", is false, and it rests on a closed row (P-180).
- **Its two claims, each placed.**
  - Walk's departure: false, so dropped with no destination; correct.
  - The rule, "`[:b:c]` ... counts from the left end of the axis": dropped from the orientation by the admission's decision (a model's default: regression case 17's **Trap**), with `library.md` (the ranges) named as its home "if the skill writer wants it at all". `library.md` does not hold it (no `implicit`, `:b:c` or `narrowToRange` in it), nor does any other part. Not a failure: the drop is a decision with a stated reason, not a loss. See note 1.
- **Path differences.** The old line named walk only. The compiled path's run of the gate test stops loudly (one library: R-1245, 'Can't compile ArrayElements'; the prelude: R-71; `RECORD.md:315`), the compiled area's. No path difference that the old text gave is lost.
- **References to the removed line.** None in the core or in another part: `git grep` over `.claude/` finds `R-609` and "strided subscript" only in the old line itself and in `references/sources.md:1731`, `:1752`, `:1937` (its source entries, which `sources-mapping.md`'s dated line follows). The core's description of the part (`SKILL.md:195`) names no strided subscript.
- **Says more than its source?** The orientation adds no words. `sources-mapping.md`'s sentences match F-91, F-83, R-609, the test and the record, but for note 2.

## The rest of the part

The other 121 lines are verbatim, among them every passage that `admission.md`, "Passages checked and kept", keeps (`:5`, `:7`, `:11`, `:15`, `:32`, `:36`, `:49`, `:62-78`, `:94`, `:98`, `:116`). No entry outside the admitted two has the orientation as its home, and none changed it.

## Notes (not failures)

1. **The left-end rule is now in no part of the skill.** Only F-91, the specification and the test hold it. The admission leaves its placement in `library.md` to the skill writer ("Outside the orientation", item 9, lists R-609 among `library.md`'s closed rows). Consequence for a worker: small, since walk now gives the specification's and Python's answer at a positive stride; but see note 2.
2. **The Python ground holds at a positive stride only.** `sources-mapping.md`'s line for `sources.md`, "No line replaces it: the left-end rule is Python's slice default", and its "Why" ("is also Python's slice default. A model already expects it") say more than their source. The specification treats `:b:c` as `l:b:c` at any nonzero `c` (`ranges.tex:125-126`), and `l:b:c` at a negative `c` counts down from `l` (`:70-72`), where Python's `xs[:stop:step]` at a negative step starts at the end. By the specification's formula (not run), `xs[:2:-1]` is empty in Fortress and is the elements after index 2, reversed, in Python. The old passage did not cover this either (it called `b` "the upper bound"), so the orientation loses nothing; the fix is two words in the sources line, "at a positive stride".
3. **For the quiz author.** Regression case 17 (b) rests on the removed line (its **Skill** cites "Silent defect (R-609) ..."; its **Evidence**, R-609 `NEGATIVE-VERIFIED` and `XXXSubscriptImplicitStridedRange.fss`). Graded with the current key (`regression/key.md:267-273`), a reader of this orientation who answers `"ac"` and a plain test, now right, is marked wrong. The admission flags it ("For the quiz author"); it must be updated before the quiz is graded.

## Count

Admitted entries checked: 2 (F-83, F-91), grounding 1 passage (removed). Rows of the passage's content checked: 2 (the rule, walk's departure). Kept passages confirmed verbatim: 11. Failures: 0.
