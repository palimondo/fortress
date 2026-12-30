<!-- What the planner of a climb batch hands over and what a rung's worker really receives, from three whole first prompts (rung K3 of climb batch 42d, V of 45, F of 46): nearer to an implementation plan than to a terse brief, with the sentences that set the worker's skill aside, who wrote each part, and what the Fable review changes. Found on 30 December 2026 by a clone of the coordinator, for the curator's question whether the batch's prompts override the skill. -->

# What does a rung's worker really get?

My task: what the planner's output looks like, and what a rung's worker really receives. I read three whole first prompts: rung K3 of 42d, rung V of 45 and rung F of 46.

**Answer: it's nearer to a `/plan`-mode implementation plan than to a terse brief. It names the methods with line numbers, the repair, the tests, the files and what not to touch. The Fable review doesn't change that form; it checks the details and adds some.**

**What the planner hands over**
- A batch record, `CLIMB-BATCH-<N>.md`: 89K characters for batch 45, 72K for 46, 901K for 42 with all its runs.
- Each rung has a section of fixed parts: Wrong today, Right after, What settles it, What is known, The tests, Must not touch, Files, Rows. For a finished patch, "Checks left" and "Where to look" take the place of the known parts.
- A script copies the section into the prompt word for word. `climb-batch-workflow.md` says: "`section`, the rung's section of the batch's record word for word".

**What the worker gets** (characters)
- **42d K3: 54K in one message.**
  - Script: 16K on the order of work in 11 steps, 4K on what to write.
  - Planner: 7K of batch rules, 9K on the eleven rungs, 11K for its own section.
- **45 V: 18.5K, plus three role files of 13K.** The planner wrote 10.6K on the batch and its rungs, a 1.8K briefing list and a 3.8K section. The role files are the coordinator's rewrite of 23 December.
- **46 F: 16K, plus role files of 11K.** Batch 7.4K, briefing 2.7K, section 3.4K.
- On top, the briefing's command printed 90K, 51K and 71K of facts, rows, specification and code.

**How far it prescribes**
- **K3:** seven numbered steps, some down to the line: "at nine sites of CodeGen.java (:632, :732, :755 …)". Each step is one commit, and it says which check to run and why no other.
- **V:** the cause and the repair of each of five faults, "read and not tried": "A local variable of that name that holds the void value mends it". Also the test cases, the methods to edit and the rows to close.
- **F:** the patch is finished: "Nobody designs one again."
- **Left to the worker:** the exact code, whether a guess in "What is known" holds, new defects, and in V one open cause ("find out why before you change it").

**Sentences that set the skill aside or narrow it**
- 42d: "Where the brief and the skill differ, the brief holds." 45 and 46, `every-role.md`: "Where they differ from the `fortress-repo` skill, they hold."
- 45 and 46, `rung.md`: "It is the whole of what is asked."
- 42d: "report a step that turns out not to be small instead of widening it" and "ask nothing beyond it but what the fortress-repo skill asks".
- 45: "If a step turns out … to be larger than the section says, stop that step".
- 45: "no rung edits them beyond what its section says", on parts that the probe session was changing. V: "R-1704, not here."
- 46, `rung-patch.md`: "Only the checks under 'Checks left'" and "Run nothing that the probe ran".

**The rule to mend the open rows of the files you edit**
- 42d asked only for a list: "Each open row that cites a file you edited, and why it stays (P-180; fork X3)."
- 45 says nothing of it. The skill then only said to list the rows citing a file and read those that the edit can change. So nothing was overridden there: neither text held the duty.
- 46 says nothing either, though the skill had the duty since 25 December: "your change also mends the open ones that need no decision, or your report says why one stays (P-180)". That's the one clear case of the prompt winning over the skill by silence.
- The workers did read the skill. All 30 opened `records.md` (8 of 42d, 13 of 45, 9 of 46), and 25 searched the rows of their files (8, 11, 6). So they saw the rows, and "the whole of what is asked" decided.

**What the Fable review does:** batch 45's changed 14 lines and batch 46's about 120, while 42d's two changed 37 and 23.
- It holds each place and claim against the code, corrects them, and passes open design choices to the coordinator.
- Batch 45's kept all sections and headings, and the record grew by 2K. 46's grew by 4K. In neither did it ask for a shorter section, or for less prescription.
