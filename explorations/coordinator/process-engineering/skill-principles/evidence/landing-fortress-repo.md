# Landing the new fortress-repo skill

For whoever puts `new/fortress-repo/` of `explorations/coordinator/process-engineering/skill-principles/` in the place of `.claude/skills/fortress-repo/`. By the writer, 25 December 2026. Line numbers are those of `main` at `13dc2343aa` (01:50 UTC).

## The ground

- **The old text is that of commit `8ba00e9c91`.** What changed in it on `main` since then has to be carried over by hand: `git diff 8ba00e9c91..origin/main -- .claude/skills/fortress-repo`. At 02:20 UTC this printed nothing.
- **`round-1.md` of the test was there** for the mender after the ten readers, and for me: it lay there from 01:25 UTC, and `rests-on-fortress-repo.md` says what was taken from it. The first whole text was committed at 01:40. What later rounds teach is not in the text.
- The new text is at commit `8120e2937c` of `wip/principles`. `sources.md` and `revival-changes.md` stay. `sources.md` gets its new lines from `rests-on-fortress-repo.md`, in the folder of this file.
- The description at the head of `SKILL.md` is the old one, word for word.
- Batches, record landings and the ledger's workflows read this skill, and some scripts take the footer of a commit out of `committing.md` by its form. So land it between two runs. The footer's two lines and the push command are as they were.
- By the skill of the coordinator, no change of this skill waits for the curator's yes. Its page comes after the landing.

## Lines of live files that cite something that is gone

No heading that a live file cites is gone. These lines name a step, a home or a sentence that moved:

| Line | Says | Should say |
|---|---|---|
| `explorations/coordinator/PLAN.md:85` | `references/compiler.md`, "The checker's time", step 3 | without "step 3": the section has no numbers now |
| `explorations/coordinator/PLAN.md:277` | `references/specification.md:21-23` | `references/specification.md`, "Changing the text: the revision form" |
| `explorations/coordinator/PLAN.md:370` | "How a defect is recorded", home 3, twice | the third way of that section |
| `explorations/coordinator/FACTS.md:351`, F-126 | the rule for a functional method's name: `references/library.md` | `SKILL.md`, "Fortress as a language", and `references/tests-writing.md`, "A test program". By `record.py` |
| `explorations/coordinator/climb-batch-workflow.js:999` | "in place of the skill's wait_for" | strike it: the skill gives `wait.sh` itself |
| `explorations/coordinator/tools/orientation/regression/key.md:144` | one thread and four, and the length of a parallel range: `tests-writing.md`, "Names, comments, citations" | `tests-writing.md`, "What runs in parallel" |
| the same, line 204 | the paragraph on R-342 speaks of the library's operators only | it speaks of a program's own two operators as well |
| the same, line 346 | "So `takesBox64(mk())` compiles", under "Inference:" | the same list, in its second bullet, without the "So" |
| `.claude/skills/cloud-container/references/machine.md:27` | the parser's folders in `/tmp`, and their sweep in `build-and-caches.md` | the folders lie in each tree's `tmp/`, and the sweep is for a tree's own |
| `.claude/skills/cloud-container/references/stops.md:66` | an interrupt kills the run's agents | see `landing-coordinator.md` |
| `explorations/protocol.md:22` | "one change at a time" stands in `SKILL.md` | it doesn't: it went, see below |
| `explorations/coordinator/tools/suite-compiled/README.md:49` | `gate.md`, "The ladder regression" | nothing: the heading was gone before |

"What the two paths share" of `compiler.md` is "What each path has of its own" now. Only finished batch records and reports cite the old heading, and they stay.

## Pointers to this skill in the coordinator skill

- New text: they were looked up, and all hold (`committing.md`, `records.md`, `session.md`). Nothing has to change there or in `delegating.md`.
- Today's text, should this skill land first: `references/delegating.md:100` rests on "its session part" for an interrupt that kills the agents. The part doesn't say so any more.
- Both skills define a batch: this one "climb batch", the coordinator's "batch" and "rung". They agree.

## Gone on purpose, and perhaps missed

1. To change one thing at a time, and to carry out the decisions: a strong model does it.
2. `git add -A` as a ban, and what must not be added to the push command: only what to type stands there. Such sentences led workers to add something.
3. The order to copy a change of the grammar into the template parser by hand. It was false (F-424).
4. The sentence that an interrupt kills the agents in the background. The 25 cases of `delegating.md` speak against it.
5. "No row of an open defect names such a test" as the sign of a lost refusal. Tests that wait for a repair often have none, so the test itself tells.
6. That each defect also gets a ledger row. "How a defect is recorded" says which one does.
7. The ban on suites told apart for a batch, a landing and a probe, and the ban on timing walk with its cases: one principle each.
8. The numbered steps of the checker's time and of exploring.
9. The three lists of what to do after an edit: one table in `build-and-caches.md`.
10. The timeout of 300 s for the model's quick checks. They run detached.
11. The gate's order to delete each `/tmp/fortress*rats`. It deletes those of its own tree.
12. The demos after each change outside a batch: whoever lands a tree without a gate runs them.
13. What the compiled code tracks in an `atomic` block, out of `SKILL.md`: `compiler.md`, "The runtime". The order in which a numeral takes its type: `revival-changes.md`, "Numbers".
14. The order to push after each commit, as a line of its own: `SKILL.md`, "What stays only with you is lost".
15. The feature table and the phase map in `compiler.md`: `records.md`, "The places of a feature".

## Not decided, for the coordinator

- **P-59 and `revival-changes.md`.** Its third paragraph calls each difference of the two paths a defect. The curator accepts one, walk's choice of a coercion. `SKILL.md` says so now, that part doesn't. It is the orientation workflow's.
- **The template parser.** The line of the October audit that the curator approved is wrong (3 above). He should hear it.
- **A size of 2^31 or more, used as a value.** The text gives the ledger's answer, `IntegerOverflow` (R-387). `tests/NatBigSizeWalk.fss` asserts the `ZZ64`.
- **P-87 names two loaders** that a worker may mend by itself. C5 has a third, `MicroGptData.fss`.
- **"It changes only one area,"** the first of the four conditions for a choice of the worker's own, reads narrower than its reason. The condition stayed and got the reason beside it.
- **Added, though the old text didn't have it,** all marked "Added" in the file of the sources: the curator sees both designs before ours takes the place of the team's (P-210), what a native is for (P-190), P-193 and P-206, the place of a report under a silent brief and the branch and the commit in the message, and the heap of a compiled run.
- **The size.** 243,509 characters before, 267,414 now. `SKILL.md`, which every worker loads, went from 28,237 to 31,979.
