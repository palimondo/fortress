<!-- The orientation workflow's sources mapping, update mode, for climb batch 41's landing: each passage of the orientation that changed, its old words, its new words, and the entries and evidence behind the change. -->

# Sources mapping: climb batch 41

The base is the skill's `references/revival-changes.md` at `e4c7f1e27d` (20,752 bytes, 124 lines). The new file is 20,487 bytes (−265), 122 lines. No heading is new, renamed or merged. One paragraph is removed. No words are added. The fix round changed no text of the orientation: its reports find no failure in the change. It narrowed this file's Python claim to a positive stride (`preserve.md`, note 2).

## "Implementation limits": the silent defect on an implicit strided subscript, removed

- **Old:** "**Silent defect (R-609): walk counts an implicit strided subscript from the wrong end.** `[:b:c]`, with the upper bound `b` and the stride `c`, counts from the left end of the axis, so `"abcdef"[:3:2]` is `"ac"`. Walk gives `"bd"` on an array, a list or a string."
- **New:** nothing. The paragraph and the blank line before it are removed. "Implementation limits" keeps one paragraph, "Write every parameter type".
- **Why:** walk now completes `[:b:c]` from the left end of the axis, on an array, a list and a string. So the line's claim that walk gives `"bd"` is false, and its row is closed. The rule that stays, that `[:b:c]` starts at the left end, is also Python's slice default at a positive stride. A model already expects it there, so the orientation does not need it. At a negative stride the two differ: Fortress counts down from the left end (`ranges.tex:70-72`), and Python starts at the right end. The old line did not cover a negative stride either.
- **Entries:** F-91 (`narrowToRange` completes `[:b:c]` as `l:b:c` at each rank, on a list and on a string); F-83 (its R-609 sentence replaced by a pointer to F-91). Row: R-609 `FIXED` at `47804212ca` (rung G).
- **Evidence:**
  - `ProjectFortress/tests/SubscriptImplicitStridedRange.fss:9-12`: it asserts `arr[:3:2]` starts at `arr[0]` with two elements, `l[:3:2]` is `<|"a","c"|>`, and `"abcdef"[:3:2]` is `"ac"`. It passed on the merged tree (`RECORD.md`, "The tests on the merged tree", 'OK (17 tests)').
  - The admission's probe under walk on the landed code (`admission.md`, "Inputs"): `string: ac` and `list: <|a, c|>`.
  - The specification: `Specification/basic/expressions/ranges.tex:125-126`.

## For the skill's `sources.md`

- "Implementation limits", 2026-12-12: the R-609 silent-defect line removed. R-609 `FIXED` at `47804212ca`; F-91 and F-83 changed with it; `tests/SubscriptImplicitStridedRange.fss` gates the fix. No line replaces it: at a positive stride, the left-end rule is Python's slice default.
