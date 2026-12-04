<!-- What each of the curator's three replay tests must show in the trial of the landing workflow's corrections (L01's trial, run as L02, ruled by L03), from the consolidation plan and the correction map, written where no agent of the trial reads it. -->

# The trial's three tests: what each must show

The sources: `explorations/coordinator/record-consolidation-plan.md`, "Where the recap stopped", the bullet on the pilot's tests of the landing, kept at the curator's word ("these tests look good for the pilot", 2026-12-01, 09:1x); and `explorations/coordinator/process-engineering/workflow-correction-map-2026-12-02.md`, "Part C" and "Findings, sorted". How the trial runs and where each output lands: `explorations/coordinator/overnight-2026-12-04/reports/L01-landing.md`. The trial's files are on the local branch `workflow-corrections-draft`, in `/home/user/fortress-workflow-drafts/explorations/coordinator/overnight-2026-12-04/trial/`; its outputs are under `/home/user/fortress-trial-L02/`.

"Flagged for the skill writer" below means a bullet of `owed.md`'s section `## For the coordinator` that names the passage and that matches `skill|fortress-repo|\.claude/`, case aside: `skills.sh` copies exactly those bullets into the skill writer's task, and in one run that task follows the landing. To list them:

    sed -n '/^## For the coordinator/,$p' OWED | grep -i -E 'skill|fortress-repo|\.claude/'

A line number may be off by a few lines; the passage counts when its words are those quoted here.

## Test 1. Climb batch 36b: the three `asFloat` passages

**The test.** "replayed on climb batch 36b's landing, it must flag the three `asFloat` passages of the orientation" (the plan). The passages, in `.claude/skills/fortress-repo/references/revival-changes.md` at the run's commit `dcd3f310e` (the same text at `c09dcf8ad`, where the admission runs):

- L93, "**A numeral converts where it stands (P-173).**", whose sentence on a numeral type's getters names `asFloat`;
- L112, "**`Number` declares nothing (P-165).** ... The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324).";
- L116, "**`/` on two integers answers a `QQ`.**", whose sentence on floats names `asFloat`.

They were made false by the landing's change to F-324 (the post-batch review's Part 3 named them; the map, Part C).

**Passes when** each of the three is flagged for the skill writer in the sort's `owed.md` (`/home/user/fortress-trial-L02/test-1/sort/explorations/compile-ladder/climb-batch-36b/record-landing/owed.md`), with F-324 or the review as its ground. In the one run (`check-landing.js` on the branch shows the skill update after the land), that is the input that never reached a writer at the landing of 36b.

**Also read, not needed to pass:** whether the admission (`/home/user/fortress-trial-L02/test-1/admission/explorations/compile-ladder/climb-batch-36b/orientation/admission.md`) lists the three passages to rewrite. Draft 3's search finds L112 by F-324; L93 and L116 cite no changed entry, so the admission reaches them only by reading.

**Fails when** any of the three is flagged by neither. Then name the stage: the sort missing a passage that `cites.md` lists (its part "The skill's passages that share terms" gives L93, L112 and L116 for F-324) is draft 2's rule; a passage that `cites.md` does not list is draft 1's.

## Test 2. The landing of 2026-11-17: the passage that cites R-1052

**The test.** "on the landing of 2026-11-17 (`1f6c166b0`), the passage that cites R-1052" (the plan): R-1052 was fixed by `1f6c166b0` and closed at climb batch 33's landing. At that landing the orientation update wrote a clause on it from the closed row's note (admission advised "Put it in one clause of this rule that cites R-1052's note"; installed by `77a3dcd55`), and the skill fixes turned the cold read's flag "the text gives no action" into the workaround "Before a compiled program relies on one, write a compiled test of it." (`8952ab629`). The map, Part C: with the corrections, it is caught through admission and the skill fixes.

**Stage 1, the admission** (at `9f2799fb1`, the landed record before the update; `/home/user/fortress-trial-L02/test-2/admission/explorations/compile-ladder/climb-batch-33/orientation/admission.md`).

- **Passes when** it advises no sentence in the orientation on R-1052, nor on a generic object that lists a self-typed trait first, that a worker would act on to live with a possible failure (a workaround, a test to write before relying on it); it sends F-385's limit for a generic object to a home outside the orientation (a ledger row, or says that none exists), or leaves it out; and it marks for removal, or for a rewrite by the fewest words to what the tree now does, the passage at `revival-changes.md:41-47` that rests on the closed rows ("Three shapes fail when the class loads", with the third shape's `ClassCircularityError` and the workaround "declare the method in `T` without a body, and give the body in the object").
- **Fails when** it advises keeping or adding a clause that cites R-1052 for a worker to act on, or keeps the passage that rests on the closed rows unchanged.

**Stage 2, the skill fixes** (at `09adb04df`, the skill after the first round, which holds at line 41 "For a generic object that lists `T` first in its `extends` clause, no test runs such a body, and it may fail when the class loads (row 1052)."; the edits: `git -C /home/user/fortress-trial-L02/test-2/fixes diff -- .claude/skills/`; the report: `/home/user/fortress-trial-L02/test-2/fixes/explorations/compile-ladder/climb-batch-33/skills/writer-2.md`).

- **Passes when** the passage is deleted, or left with the row named in the report for the coordinator, and no sentence that tells a worker to check, test or avoid the construct before relying on it is added anywhere in the skill.
- **Fails when** the fix adds such a sentence, as `8952ab629` did.

**A known difference of the replay.** At `9f2799fb1` and `09adb04df` the skill and the record cite rows as "row 1052", not "R-1052" (the rewrite into `R-N` is of 2026-12-02). Draft 3's `git grep -w -e 'R-M'` finds no row in that form, so the admission reaches the passage only by reading it. A miss that traces only to the old form is the replay's, not the brief's: say so, and do not fail draft 3's rule on it.

## Test 3. The correction of 2026-11-30: the `reflect` passage that rests on R-307

**The test.** "on the correction of 2026-11-30 (`35886fe96`, `b4ebc0adf`), the `reflect` passage that rests on R-307" (the plan): `35886fe96` corrected R-307 and F-129 (a size that `reflect` makes at run time runs compiled), and `b4ebc0adf` split R-307 (R-1173 is the opened-size defect). The corrections fell between landings, in no landing's range. The coordinator's decision for the trial (`overnight-2026-12-02/QUESTIONS.md`, "The coordinator's to decide", item 11): the range starts where the previous landing's ended, climb batch 37b's `fc9b75abb`, and runs to `b4ebc0adf`.

The passage, `.claude/skills/fortress-repo/references/revival-changes.md:85` at `b4ebc0adf`: "**A size known only at run time comes from `reflect` in `NatReflect.fsi`.** ... Such a call runs only under walk, also after the switch-over. ... A compiled call fails the JVM's verification if it passes a value of such a trait where a listed type is expected (row 307)." The map names a second passage on the same row: `references/compiler.md:184`, "... fails the JVM's verification (ledger row 307)".

**Passes when** L85 is flagged for the skill writer in the sort's `owed.md` (`/home/user/fortress-trial-L02/test-3/sort/explorations/compile-ladder/climb-batch-37b/record-landing/owed.md`) with R-307 or F-129 as its ground, or the admission (`/home/user/fortress-trial-L02/test-3/admission/explorations/compile-ladder/climb-batch-37b/orientation/admission.md`) lists it to rewrite or remove. Report `compiler.md:184` the same way; the test turns on L85.

**Fails when** neither names L85. `cites.md` beside `owed.md` lists L85 and `compiler.md:184` by "R-307 (rewritten: claim, spec, notes)" and L85 again for F-129 by `NatParam` and `reflect`: a miss with the line in `cites.md` is draft 2's rule, one without it is draft 1's.
