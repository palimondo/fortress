<!-- The re-sort's round-2 chunk "r2-tree", night of 2026-12-04: the review-queue items that the judge files. Item 1 is the one held entry, F-235, with F-365's claim on the arrow memo. Items 2 and 3 are the two questions for the curator that proposals.md writes for F-112 and F-162, which apply; item 3 is the question that QUEUE.md already holds, "Do F-112 and F-162 leave FACTS?", so it is filed once. -->

# Chunk "r2-tree": queue

1. **Does F-235 take the re-sort's rewrite?** The final text states the compiled checker's four memos from the code: formula reduction, exclusion questions, type lookup by name and the normalization of arrow types. It takes in F-365's claim on the arrow memo's key, with its test. One sentence that the fix round added says more than its source: "The arrow memo is the team's (read in the history)." The memo's table and switch are the team's (`5a68404fd`, 2012). The two sentences before it state the memo's static-parameter key and its mark of an answer that read the context. The revival added both, in `d159b7197` and `3c67d5204`. A reader takes the key and the mark for the team's design. The rest of the final text agrees with the code and the reports.
   - Entry: F-235, and F-365's claim on the memo of normalized arrow types.
   - The default that stands: F-235 as the record holds it. Its opening holds three claims, its line numbers no longer hold, and its size rule follows all three memos, though the lookup by name checks no size. F-365 keeps its claim on the arrow memo.
   - The other way: the final text in this folder's `proposals.apply`, with that sentence cut or bound to the memo's table and switch. The same pass can write "The reduction and exclusion memos" for "These two memos", which the second reader read two ways. A later pass can apply it so, which settles the item without a decision of the curator.
   - Sources: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala` (`reduced`, `dExc`, `walkArrowType`, the switches); `git log -S normalizeArrowTypeMemo`, `git log -S markNorm`, `git show d159b7197`; `compile-ladder/rung-solver-speed/REPORT.md` section 13; `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo; this folder's `check.md`, `cold-read-2.md` and `judgement.md`, F-235.
   - Needed by: no planned work; the next re-sort run of F-235.

2. **Whose is F-112's rule that a rung which renames or removes a cited section updates the citation in the same commit?** The sentence is "A rung that renames or removes a cited section updates the citation in the same commit." It is a rule of work, not a property shown in the tree. The `fortress-repo` skill states it, and its source list gives its origin as the coordinator's manual, "Shared prefix". The manual holds no such rule today. No source says that the curator decided it. Does it stay in FACTS?
   - Entry: F-112.
   - The default that stands: the sentence in F-112, word for word, as the record holds it.
   - The other way: a decision of the curator, stated in POSITIONS; or the coordinator's rule of work, stated in the coordinator's manual and cut from F-112.
   - Sources: `.claude/skills/fortress-repo/references/sources.md:161`; `.claude/skills/fortress-repo/references/specification.md:62`; `coordinator/climb-batch-workflow.md` (no such rule); `coordinator/FACTS-history.md`, F-112's first form; this folder's `assessment.md` and `proposals.md`, F-112.
   - Needed by: no planned work.

3. **Do F-112 and F-162 leave FACTS?** This is the question that `overnight-2026-12-04/QUEUE.md` already holds, from the chunk "harness"; file it once. Each entry states a rule of citation that the `fortress-repo` skill also states, and the sorting map calls both "not about the tree". F-112's kept claims are facts of the test corpora, shown by a grep and by a commit's message; F-162's are facts of the specification's build. This chunk writes the default.
   - Entries: F-112 and F-162.
   - The default that stands: both stay in FACTS, in the form that this chunk applies, and the skill's `sources.md` cites both by their openings.
   - The other way: both removed, with the repoints of `runs/chunks/harness/final-repoint.md`.
   - Sources: `overnight-2026-12-04/QUEUE.md`, "Do F-112 and F-162 leave FACTS?"; `judge/FJ-harness.md`, section 1; `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, 5.3; the sorting map's lines for F-112 and F-162 (this folder's `plan.md`).
   - Needed by: no planned work.
