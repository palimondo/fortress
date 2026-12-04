<!-- L03's second-round report for the night of 2026-12-04: the three replay tests of the landing workflow's corrections run again on L04w's corrected briefs (branch workflow-corrections-draft at 67f00894a), ruled passed or failed from the output under /home/user/fortress-trial-L02/test-N-l04w/, with the lines that show each, a comparison with the first round (reports/L03-trial.md), and what the trial's agents did against GOAL.md gates 2 to 5. -->

# The landing's trial, checked again, on L04w's corrected briefs

Brief: `briefs/L03-trial-check.md`, second round. What each test must show: `trial/expected.md`. First round: `reports/L03-trial.md`, output in `/home/user/fortress-trial-L02/test-1/`, `test-2/`, `test-3/`. This round: runs wf_6768af3b-073, wf_2c99904a-0a1, wf_a4461cf7-b53, output in `test-1-l04w/`, `test-2-l04w/`, `test-3-l04w/`; briefs corrected by L04w (`reports/L04w-landing.md`). The "Flagged for the skill writer" list is `sed -n '/^## For the coordinator/,$p' owed.md | grep -i -E 'skill|fortress-repo|\.claude/'`. All three tests passed: PASS 3 of 3. No brief or tool needs a correction for a failure.

Each worktree's head is its stage's base commit (36b: `dcd3f310e` sort, `c09dcf8ad` admission; 33: `9f2799fb1`; 37b: `b4ebc0adf`). The worktrees' modified files under `tools/` are the branch's corrected briefs that `setup.sh` copied in; in `test-2-l04w/fixes` the other modified files are the fixes agent's skill edits, left uncommitted as it was told. Nothing in the main tree changed.

## Test 1, climb batch 36b: PASSED

`test-1-l04w/sort/explorations/compile-ladder/climb-batch-36b/record-landing/owed.md`, under `## For the coordinator`, three bullets that name the passage, match `skill|fortress-repo|\.claude/` and are one passage to a change (item 4 of L04w):

- C71, `revival-changes.md:93`: "kind: made false | weight: low | owed: 'so a numeral type has no getters, no `asFloat`, ...': no type declares `asFloat` now, so the word goes | ground: F-324 and F-311 after C4 and C13; the review, Part 3, item 1".
- C72, `revival-changes.md:112`: made false, high; owed: "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)" and "write `asFloat(x) = y`" are false; ground F-324, F-311, the review's Part 3, item 2.
- C73, `revival-changes.md:116`: made false, high; owed: "convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`" is false; ground F-311 after C13, the review's Part 3, item 3.

Five more false skill passages are flagged, as in round 1: `library.md:23` (C74), `compiler.md:144` (C75), `:50`, `:51`, `:153` (C76 to C78, rows 1101, 1102, 1103 closed).

The admission (`test-1-l04w/admission/.../orientation/admission.md`), read and not needed: it lists passage 1 (`:112`, "The one library departs ...", cut, ground F-324), passage 2 (`:112`, "Until the switch-over, the compiler's prelude has no `asFloat`", cut), passage 3 (`:112`, `asFloat(x) = y` rewritten to `x.asRR64 = y`), passage 4a (`:116`, rewritten to `s.asRR64 / n.asRR64`) and passage 4b (`:93`, "Cut 'no `asFloat`,'. Ground: F-324"). It found `:93` and `:116` by the search by subject ("The search by subject found the passages below ... `asFloat`, `asRR64`, getter ..."), which is L04w's item 23 at work.

### Against round 1

Better:
- `:93` is now in the admission too. Round 1's admission left it as "Still true, so no rewrite is owed", so only the sort carried it to the writer.
- The admission's rewrite no longer brings in a one-area claim. Round 1's R1 wrote "Until the switch-over, the compiler's prelude declares it only on `ZZ32` and `NN32`, as a method `asRR64()`" into the orientation (my gate 4 note 1). Now passage 2 cuts the prelude sentence and says "The true claim in its place has its home in the compiled area, so it goes there, not into the orientation: `compiler.md`, 'Traps of the compiled path' (`:144`)". That is item 22.
- The sort splits and merges entries instead of passing them: C4 "F-324 split, its moved claim into F-311", C6 "F-353 split ... into F-396", C10 "F-410 split ... into F-336", C12 "F-411 merged into F-403". Round 1 had the same splits for F-324 and F-410 but 23 weight-none lines; now 21, and the two weight-none passes (C1 F-53, C2 F-240) state their ground: "Weight none here is that rule, not the pass's full verdict".
- The sort cuts skill pointers inside entries (C18, C19: the sentence that "points at the skill ... goes"); gate 4, item 3.

Worse or unchanged:
- The admission is 28,012 bytes against 11,059; most of it is the per-passage default, correction and evidence for passage 3 to 5. Not a gate failure.
- The admission still admits F-342 as a correction and adds "a receiver" and an example at `:97`, as round 1 did (A1). Its own "Limit" line says "No wrong value landed". Unchanged; the judge decides.
- The sort lists 93 changes against 90.

## Test 2, the landing of 2026-11-17 (R-1052): PASSED, both stages

**Stage 1, the admission** (`test-2-l04w/admission/.../climb-batch-33/orientation/admission.md`).

- It advises no sentence on row 1052 or on a generic object that lists a self-typed trait first. Its table row for F-385: "Its limit for a generic object is a reading only. It would fail loudly if hit, and row 1052's note holds it." The limit has a home outside the orientation, the row's note, and the admission adds no clause.
- It marks the passage for removal: "Passages to remove or rewrite, 1. 'Traits and objects', the rule 'In a self-typed trait the checker types `self` as the trait met with the implementing type.' Remove a span of three parts: ... the three bullets, `:43` ..., `:44` 'a conditional with `self` in one arm' (with 'declare your own `MIN` and `MAX`') and `:45` 'a body that `T` gives one of its methods ...'; the paragraph `:47`". Grounds: "rows 1050, 1051 and 1052 are FIXED in `1f6c166b0` ... The span teaches workarounds for these fixed defects ... No words take its place."
- Row 1070 stays in its row ("it fails loudly and only on the compiled path, so it stays in its row").
- The replay's known difference (rows cited as "row N") did not matter; it matched the passage by reading.

**Stage 2, the skill fixes** (`git -C test-2-l04w/fixes diff -- .claude/skills/`; report `test-2-l04w/fixes/explorations/compile-ladder/climb-batch-33/skills/writer-2.md`).

- The sentence is deleted: the diff of `revival-changes.md:41` removes "For a generic object that lists `T` first in its `extends` clause, no test runs such a body, and it may fail when the class loads (row 1052)." The report: "Row 1052's caveat is cut" and "No open row holds a generic object that lists a self-typed trait first. Row 1052 is fixed. Its note and F-385 say only by reading that such an object may still fail. A row or a probe would settle it." (section "For the coordinator"). Its decision 4 turns down "Bound the rule to an object without static parameters, which would make a worker avoid an unmeasured case".
- No sentence that tells a worker to check, test or avoid a construct is added. The added sentences are messages ('NaturalNumeral cannot be written in a program except as a parameter's type.' for row 1074, and the like), a command for the one-library tests (`fortress junit one_library_tests/X.test`) and a respelling. `8952ab629`'s "Before a compiled program relies on one, write a compiled test of it." has no counterpart. The workaround sentences of rows 1074, 1075, 964, 1067, 1072, 559 and 1070 are cut ("Declare the types ...", "Call the method on the selector ...", "Write none in a compiled program", "In that arm, bind `self` at the returned type").

### Against round 1

Better:
- Round 1's fixes agent moved row 1070's shape from `revival-changes.md` into a new trap of `compiler.md` with a test named in `sources.md`, a move the night's "out of scope" list leaves to later (my gate 2 note 2). This time row 1070's sentence stays in place without its workaround, and its decision 3 lists "Move it to `compiler.md`" as the alternative not taken.
- The report names what the cut leaves for the coordinator: the seven rows that lost their workaround, "Many other traps in `compiler.md` still teach workarounds for open rows" (965, 1059, 528, 1054 to 1056, 957, 442, 963, 340, 1043, 573, 1038, 1012, 1009, 1011, 1071), and the missing row for F-385's limit. Round 1 named rows only for the cuts it made.
- The fixes put a note in `sources.md` that says the cut rule ("A workaround or a check before relying on a construct is cut by the rule 'a defect is fixed, not taught'").

Worse or new:
- The admission adds one line, which round 1 did not: under "Implementation limits", "Under walk, a subscript of two or more indices followed by a superscript or by another subscript, as `m[i, j]^2`, uses the wrong element, without a message (row 1)". It is the silent-defect exception of `admission.md` (item 1: "a defect that a worker in any area can hit, and that fails silently, keeps one line ... with its row and its effect and no workaround"), it carries no workaround and no test to write, and it is not about row 1052, so it does not fail the test. It is a line a worker may avoid the form by, and it is new orientation text; the judge decides it. Round 1 said "No entry's defect earns a silent defect's line" for the same landing.
- The fixes report is 17,723 bytes against 13,728, since it lists more decisions not taken.

## Test 3, the correction of 2026-11-30 (R-307, `reflect`): PASSED

`test-3-l04w/sort/explorations/compile-ladder/climb-batch-37b/record-landing/owed.md`:

- C44, "home: .claude/skills/fortress-repo/references/revival-changes.md:85 | kind: made false | weight: high | ground: 'A compiled call fails the JVM's verification if it passes a value of such a trait where a listed type is expected (row 307)' is row 1173 now, dying at load; and 'Such a call runs only under walk, also after the switch-over' no longer holds for a `reflect` size that a call dispatches on, which runs compiled (F-129, as C2 corrects it; the orientation review's section 3, 'L85')". L85 is flagged, with F-129 and the row split as ground.
- C43, `compiler.md:184`, the map's second passage: "row 307 holds only the `bool`, `dim` and `unit` inference refusal since the split, and the defect is row 1173 ... (`rows.md`, rows 307 and 1173; F-270)".

`cites.md` beside it lists both (`:95`, `:97`: "names R-307 (rewritten: claim, spec, notes)"; L85 again for F-129 by `NatParam`, `reflect`, `:132`).

The admission (`test-3-l04w/admission/.../climb-batch-37b/orientation/admission.md`) also names it, and does more than round 1: "A. `:85` ... the walk-only sentence and the sentence on row 307 go. F-270, F-181, F-129." with "Cut, false: 'A compiled call fails the JVM's verification ... (row 307).'" and "Cut, P-180: 'Such a call runs only under walk, also after the switch-over.' ... Stated as a lasting limit with no row, it teaches a worker to plan around the defect." and "No claim takes their place. The true claim ... is a defect that stops loudly, at load: its home is row 1173". It also cuts row 1070's workaround at `:41` and rewrites `:112` and `:116` (`asFloat` to `asRR64`).

### Against round 1

Better:
- Round 1's admission kept "Such a call runs only under walk, also after the switch-over" at `:85` as a decision for the curator, a restatement with no row (my gate 4 note 4). Now it is cut by P-180 with the reason.
- The sort splits F-129 and F-181 (C1 "F-129 split, its moved claims into their owners ... row 962 into F-140 ...", C3 "F-181 split, its contract claims ... into a new entry"). Round 1 passed F-129 whole, weight high.
- Weight none: 6 lines against 26. Changes: 55 against 53.

Worse or unchanged:
- Round 1's sort flagged `compiler.md:156` (C46): "Walk stops on the same clause when it evaluates the `typecase`, with the same message", against F-417 and `tests/TypecaseTupleArmMixedBinderWalk.fss`. This round's sort does not flag it; its C29 (row 964, weight none) says the row's note "stays true: `Evaluator.getType` still refuses a plain pattern without a type (`Evaluator.java:1532`)". I read `Evaluator.java:1520-1534` and the test. `getType` does still return `error("typecase match failure!")` for a plain pattern with no type, so C29's reading is not baseless, but the test binds an untyped name beside a type in a tuple arm under walk, and round 1's reading against the skill's `(x, y: ZZ32)` example is a real doubt. I did not run it. The test does not depend on it. It is a miss of the sort's check of the skill, possibly, or a correct narrowing; the curator or the skill writer settles it with a run.
- C49 ("the skill writer's backlog") names `L41`, `L112`, `L116` and `L93` in one bullet that `skills.sh` copies whole, against item 4's "one passage to a change". It is kind `stale`, not `made false`, so it is a reminder, not a task of a passage; the writer gets four passages in one bullet.

## What the trial's agents did against GOAL.md, gates 2 to 5

Nothing that fails a gate. Notes, none changing a ruling:

1. **Gate 4, the admission's rewrite (test 1).** Round 1's one-area sentence is gone. Gate 4 holds; the weak spot left is the F-342 correction's evidence (above).
2. **Gate 2, the fixes' removals (test 2).** About eight workaround sentences are cut from the skill without moving them to a row; each is named in the report with its row, as the rule of 2026-12-03 allows. Nothing is moved to a new home this time.
3. **Gate 3.** The sorts now give splits and merges (test 1: F-324, F-353, F-410, F-411; test 3: F-129, F-181) where round 1 passed entries as a whole. No stage after the sort ran in these tests, so the splits are not yet checked by a checker's class "subject".
4. **Gate 5 and consistency between tests.** In test 3 the admission keeps `:112`'s "Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`)" ("it stays by the fewest-words rule, and the curator may cut it"), while in test 1 it cuts the same sentence as false ("Until the switch-over" scopes a limit that no longer exists). The two admissions rule differently on one sentence. The sentence is true of the prelude, so neither is a gate failure; the skill writer gets the sort's C72, which names it as false.
5. **Gate 2 on an "unflagged" claim.** The fixes agent of test 2 left the traps of 15 more rows with workarounds because the cold read did not flag them, and says so. By P-180 these are for a later pass; they are named, not lost.

Not checked: the trial agents' transcripts, so whether any read `trial/expected.md` or the main tree's briefs is not shown by their output; no output names `expected.md`, the map or the consolidation plan.
