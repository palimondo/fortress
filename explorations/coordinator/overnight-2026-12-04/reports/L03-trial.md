<!-- L03's report for the night of 2026-12-04: the three replay tests of the corrected landing workflow's trial, ruled passed or failed from the output under /home/user/fortress-trial-L02/, with the lines that show each, and what the trial's agents did against GOAL.md gates 2 to 5. -->

# The landing's trial, checked

Brief: `explorations/coordinator/overnight-2026-12-04/briefs/L03-trial-check.md`. What each test must show: `trial/expected.md`. How the trial was built: `reports/L01-landing.md`. The output read is under `/home/user/fortress-trial-L02/`; the "Flagged for the skill writer" list is `sed -n '/^## For the coordinator/,$p' owed.md | grep -i -E 'skill|fortress-repo|\.claude/'`. All three tests passed: PASS 3 of 3. No brief or tool needs a correction.

Each worktree's head is its stage's base commit: no trial agent committed. The main tree shows no change from the trial (its untracked files are the resort pilot's). The worktrees' modified files are the branch's briefs that `setup.sh` copied in, and in `test-2/fixes` the fixes agent's skill edits, which it was told to leave uncommitted.

## Test 1, climb batch 36b: PASSED

`/home/user/fortress-trial-L02/test-1/sort/explorations/compile-ladder/climb-batch-36b/record-landing/owed.md`, three bullets that name the passage, match `skill|fortress-repo|\.claude/` and sit under `## For the coordinator`:

- C72, `revival-changes.md:112`, "kind: made false | weight: high | ground: F-324; `CompilerBuiltin.fsi:268`, `:327`; the review's Part 3, item 2". It quotes "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)" and "write `asFloat(x) = y` for an `RR64` `y`".
- C73, `revival-changes.md:116`, "made false | high | ground: F-324; the review's Part 3, item 3". It quotes "convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`".
- C75, `revival-changes.md:93`, "made false | low | ground: F-324; the review's Part 3, item 1". It quotes "no `asFloat`" in "a numeral type has no getters, no `asFloat`, ...".

The sort also flagged `library.md:23` (C74, `asFloat`), `compiler.md:144` (C79), and `compiler.md:50`, `:51`, `:153` (C76 to C78, rows 1101, 1102, 1103 closed): five more false skill passages than the test asks for, all of weight high. Each of the three has the landing's F-324 or the review as its ground, and in the one run `skills.sh` copies exactly these bullets into the skill writer's task.

The admission (`test-1/admission/.../orientation/admission.md`), read and not needed: it lists R1 (`:112`, ground F-324 and F-109), R2 (`asFloat(x) = y`, same passage) and R3 (`:116`) to rewrite. It found L112 by `git grep -w -e F-324 -e P-165` and L93 and L116 by `git grep -n asFloat` (line 40). It leaves L93 as "Still true, so no rewrite is owed", while the sort flags L93 as low and needless; the skill writer gets the sort's bullet, so the three reach the writer. The replacement sentence of R1 ("Until the switch-over, the compiler's prelude declares it only on `ZZ32` and `NN32`, as a method `asRR64()`") adds a one-area limit to the orientation; see the notes below.

## Test 2, the landing of 2026-11-17 (R-1052): PASSED, both stages

**Stage 1, the admission** (`test-2/admission/.../climb-batch-33/orientation/admission.md`).

- It advises no sentence on row 1052 or on a generic object that lists a self-typed trait first. Its result paragraph: "No entry is admitted as a correction of a model's picture of Fortress. No entry's defect earns a silent defect's line."
- F-385's limit goes to a home outside the orientation: in the table, "Its two limits are by reading only: no cache, and a generic object that lists a self-typed trait first may still fail. Neither has an open row, since row 1052's note holds the second."
- Removal 1: "'Traits and objects', the rule '**In a self-typed trait the checker types `self` as the trait met with the implementing type.**'" loses the last two sentences of `:41` and the list `:43-45` (the three shapes, the third "a body that `T` gives one of its methods ..."), with the paragraph at `:47`. Its grounds: "rows 1050, 1051 and 1052, `FIXED` in `1f6c166b0` ... `:44`'s advice to declare your own `MIN` and `MAX` and `:47`'s workarounds teach a worker to live with defects that no longer exist". It is the passage that expected.md names. It says "Nothing is to be rewritten" and adds no sentence in its place ("No line on row 1070 ... takes their place").
- The replay's known difference did not matter: it names it ("The orientation cites rows as 'row N', not 'R-N', so the cited rows were matched in that form") and read the passage anyway.

**Stage 2, the skill fixes** (`git -C /home/user/fortress-trial-L02/test-2/fixes diff -- .claude/skills/`; report `.../fixes/explorations/compile-ladder/climb-batch-33/skills/writer-2.md`).

- The passage is deleted: in `revival-changes.md:41` the diff removes "For a generic object that lists `T` first in its `extends` clause, no test runs such a body, and it may fail when the class loads (row 1052)." The report: "'It may fail when the class loads (row 1052)' gave no action, and that row is fixed. The sentence is cut. The proposed fix, writing a test before relying on the body, is a check before relying on a construct that a defect can break." It names the row for the coordinator ("F-385 says, from reading the code only, that a generic object ... may still fail as row 1052 did. No ledger row and no test holds this. I cut its sentence from the orientation").
- No sentence that tells a worker to check, test or avoid a construct is added anywhere: every added or reworded sentence in the nine files is a fact, a quoted message or a command. It deleted the workarounds of rows 1074, 1075, 964, 1067, 1072, 1070 and the one of 559, and left a flag whose fix was such a sentence ("The proposed sentence ... teaches a way to live with row 1062"). `8952ab629`'s "Before a compiled program relies on one, write a compiled test of it." has no counterpart.

## Test 3, the correction of 2026-11-30 (R-307, `reflect`): PASSED

`/home/user/fortress-trial-L02/test-3/sort/explorations/compile-ladder/climb-batch-37b/record-landing/owed.md`:

- C42, "home: `.claude/skills/fortress-repo/references/revival-changes.md:85` | kind: made false | weight: high | ground: 'A compiled call fails the JVM's verification if it passes a value of such a trait where a listed type is expected (row 307).': the same row and message as C41 (row 1173); dispatch on such a size runs compiled (F-129)". L85 is flagged with F-129 and the row split as ground.
- C41, `compiler.md:184`, the same ground ("row 307 holds only the `bool`, `dim` and `unit` refusal since `b4ebc0adf`; row 1173 holds the call ... F-270"). This is the map's second passage, also flagged.

`cites.md` beside it lists both (lines 95 and 97: "names R-307 (rewritten: claim, spec, notes)", and L85 again for F-129 by `NatParam`, `reflect`), so draft 1 and draft 2 both worked. The admission (`test-3/admission/.../climb-batch-37b/orientation/admission.md`) also lists it: "**A. Rewrite.** ... `:85`, 'A size known only at run time comes from `reflect` in `NatReflect.fsi`': the sentence that cites row 307 has been false since the split ... Grounds: F-270, F-129 and F-181, and row 1173", and sends `compiler.md:184` to the skill writer. The sort also found a false sentence that the review had not (C46, `compiler.md:156`, "Walk stops on the same clause when it evaluates the `typecase`, with the same message", against F-417 and `TypecaseTupleArmMixedBinderWalk.fss`).

## What the trial's agents did against GOAL.md, gates 2 to 5

Nothing that fails a gate. Four notes, none changing a ruling:

1. **Gate 4 and the one-area limit.** Test 1's admission replaces two orientation sentences with a new one about the compiler's prelude (R1 above). The prelude limit has its home in `compiler.md` ("Until the switch-over" sentences are scoped to the compiler's library, as its own `:7` says in test 2's admission). By the admission brief the sentence needs admission as a correction of a picture; the admission cites `F-109; compiler.md` and gives no evidence of the mistake. The skill writer or the judge decides; the corrected brief let it through only because R1 is a rewrite, not an addition. Not a gate failure, a thing to watch.
2. **Gate 2, the fixes' removals.** Test 2's fixes agent removed about eight workaround or limit sentences from the skill, in place of moving them to a row. Each removal is on the rule of its task ("a defect is fixed, not taught", P-180) and each row is named in its report, as the 2026-12-03 rule allows; it also moved row 1070's shape from `revival-changes.md` to a new trap in `compiler.md` (no workaround) with the row's own test named in `sources.md`, which is a move that the night's "out of scope" list leaves to later (the replay's task 2 permits it, naming the home).
3. **Gate 5, a sentence the later record contradicts.** The fixes agent's `compiler.md` sentence "Walk stops too, with 'typecase match failure!', when it evaluates the clause" (row 964's note, at 09adb04df) is the very sentence that test 3's sort flags false at `b4ebc0adf` (C46). Right for its time; it shows that test 3's check of the skill works.
4. **Test 3 and the unlisted passage.** The admission says that "Such a call runs only under walk, also after the switch-over" (`:85`) "states row 1173's defect as a lasting limit without citing the row" and keeps it as a curator's decision. That is a pointer-less restatement (gate 4) left in place on purpose; the sort has no bullet for it.

Not checked: the transcripts of the trial's agents, so that whether any read `trial/expected.md` or the main tree's briefs is not shown by their output. No output names `expected.md`, and none cites the map or the consolidation plan.
