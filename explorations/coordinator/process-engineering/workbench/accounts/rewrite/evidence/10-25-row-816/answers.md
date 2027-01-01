<!-- What the writer of the episode on gap ledger row 816 said at the end of each step. The episode was missing after the rewriting of the old ones, and was written by the same steps on 1 January 2027 (`go.py`). -->

# 10-25-row-816

## 10-25-check-weakened-by-a-misreading

**anew.** The missing episode is written at `/home/user/fortress/tmp/row816/episodes/10-25-check-weakened-by-a-misreading.yaml`, and `episode.py` calls it sound. Its fields of text hold some 1,400 words, so it still has to be cut to about 1,000. I committed nothing.

**What changed against the old accounts.** There was none, so everything is new. Three choices shaped it:
- It follows the note "Decision: none" from the worker on 20 October through both batches to the curator's reversal.
- The explanation that the curator finally understood stands as a `method` of its own.
- A `cause` field says that the cause first named, a misread sentence, was withdrawn on 26 October. The specification does allow what the batch did, and it is the team's later check that differs. The file's name still says "misreading", so `10-25-export-check-weakened` would fit better.

**Left out, and somebody may look for it:**
- the names of the 12 members and five traits (`reviews/phase3-exit/judgement.md`, 3.1);
- the other repairs to the export check in the same commit (`031c38bbcf`, rows 800 to 802);
- the second warning, by batch 22's skeptic on the part about `String`. The worker skill already said since 24 October that such members are to be declared (`1c10695d74`, `compile-ladder/rung-string-members/SKEPTIC.md`, section 6);
- the boot check agreed in the same messages, which `10-24-boot-skipped-again` has.

**About later days, for `later.yaml`:**
- **2026-10-28:** a briefing to the curator again gave a reading error as the cause (b165c2b1-fcbd.3). The curator remembered that a worker had raised the point and asked for a recheck (93a00a58-4a66.3,5). It confirmed this in part: two skeptics had raised it (`7eb28fe689`, `coordinator/postmortem-2026-10-28/evidence/row-816-recheck.md`).
- **2026-10-28:** the date of the team's count was corrected once more, from 8 May to 10 March 2009 (7d7865b5-7924.1,2, `27d56aee5c`).
- **2026-10-29:** the curator confirmed P-158 knowing that the specification says less, and asked why it was put again (c3379414-17c8.4,5, fcbe7ae9-1853.1,2, `b78d9a8a48`). The specification's sentence was dated to March 2008, before the check (3d98efec-16e9.1).
- **2026-10-30:** the repair landed with batch 22c: the count, the 12 lines, the tests and the revised specification (`cc47b637d8`, 08ca6575-0395.1).

The cut: fits. The review before the next phase (24 to 26 October) and the check of the project's basic decisions that followed it are told here only as far as they touch row 816. `episode.py --list` shows no episode for either by its first line, so they may be missing too.

**cut.** The account is cut from 1,471 to 1,084 words and is sound by `episode.py`; nothing is committed.
I mended the reader's points 1, 2, 3 and 5 and most of 6. The main one is that the curator was told of the change before it was built, in words that hid it. I left out point 4, the landing on 30 October, because it lies beyond the days; it belongs in `later.yaml`.
I would have liked to keep the way through the code generator, which closed only 8 of the 9 failing calls. I also gave up the review after batch 21b, which judged by reading that no library call would die, and the curator's own question whether the checker had been bent "always".
