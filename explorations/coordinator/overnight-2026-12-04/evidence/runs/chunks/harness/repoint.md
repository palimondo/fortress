<!-- The re-sort of FACTS, chunk "harness", 2026-12-04: each line outside FACTS, POSITIONS and the gap ledger that cites an entry that the chunk removes (F-112, F-162), with what it should cite now; a search by number misses these lines, since they cite the entries by title. -->

# Repoints for the chunk "harness"

## Lines to change

- `.claude/skills/fortress-repo/references/sources.md:161`: "Spec citations by section: FACTS "The test corpora cite the specification by file and section, never by line"; renamed section rule: the manual "Shared prefix" (stated in `specification.md` only)." F-112 is removed. Cite the one-time strip of `.tex` line numbers, commit `dc0eee2fe`, in place of the FACTS title.
- `.claude/skills/fortress-repo/references/sources.md:238`: "apis/*.tex circular: FACTS "The test corpora cite the specification by file and section ..." (the generated-file note)." It names F-112's title for a rule that F-162 held, and F-162 is removed too. Replace the FACTS citation with the tree sources that `sources.md:401` keeps: `Specification/library/default-libraries.tex:27,39` and `Specification/fortress/build.xml:42`.
- `.claude/skills/fortress-repo/references/sources.md:241`: "- Citing: FACTS "The test corpora cite ..."; the manual "Shared prefix"." F-112 is removed. Cite the one-time strip of `.tex` line numbers, commit `dc0eee2fe`, in place of the FACTS title, as for `:161`.
- `.claude/skills/fortress-repo/references/sources.md:483`: "... the test corpora cite by section, never by line (FACTS). The skill's rule is for tests." F-112 is removed. Replace "(FACTS)" with "(commit `dc0eee2fe`)".
- `.claude/skills/fortress-repo/references/sources.md:401`: "FACTS "Citing `Specification/library/apis/*.tex` as an independent standard is circular."; `Specification/library/default-libraries.tex:27,39`; `Specification/fortress/build.xml:42`". F-162 is removed. Cut the FACTS citation; the two tree sources stay.

No other live line cites F-104 for its moved claim (the three streams), or F-112 or F-162 by number or by title.

## FACTS and POSITIONS, for the applier

None. The map's removals of F-166 and F-234 are not made: P-25, F-163 and F-271 still point to F-166, and P-150 and review-queue item 249 to F-234, and both entries stay.
