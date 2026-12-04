<!-- The concepts that the entries of round 2's chunk "r2-tree" use and that no entry should define, with where each should be defined for every worker, and the skill sentences that the chunk finds false, 2026-12-04. -->

# Concepts: chunk "r2-tree"

- **memo** (of the compiled checker): a table that keeps an answer of the checker so that the same question is not computed again; each has a switch, default on. Used by F-235. Define it in the `fortress-repo` area part on the compiled checker.
- **context read**: a read of the type environment's assumptions by a checker computation, counted by `TraitTable.contextReads`; a memo marks an answer that made one. Used by F-235. Define it in the same area part.
- **opened size**: a size parameter that the checker opens during a computation, counted by `openedSizeCount`; the reduction and exclusion memos keep no answer that opened one. Used by F-235. Define it in the same area part.
- **default that the curator has not decided**: a choice that is built while the curator's answer is pending, and that can be undone. Used by F-373, F-374 and F-235. Define it in the `fortress-repo` core (also listed by the chunk "r2-owed").
- **extends-`Object` switch**: the compile setting `setExtendsObjectPreDesugaring`, which gives an empty `extends` clause the bound `Object`; the compile command turns it off. Used by R-308. Define it in the area part on the compiled checker.

- **rung**: one worker's task in a batch, which lands with the batch's other rungs (P-79: "A batch is a set of tasks, each called a rung, that agents build at once and land together"). Used by F-112, F-23, F-235. Define it in the short orientation, or in the `fortress-repo` core beside "brief".
- **climb batch, its planner, a fork**: a batch of rungs, the worker who drafts its record, and a default choice that the planner takes where the record leaves an implementation open. Used by F-374. Define it in the short orientation, beside "default that the curator has not decided".
- **arm** (a forked part of a parallel group: a loop's iteration range, a tuple element, an argument, a `do ... also` block) and a group's join (`CodeGen.joinForkedArms`). Used by F-373. Define it in the `fortress-repo` core, "Parallelism and mutable state".
- **unambiguous name**: the name that the parser derives from a declaration's span (`_unambiguousName`), which tells overloads apart. Used by F-23. Define it in the `fortress-repo` core, "The phases".
- **formula reduction** (the simplification of a conjunction or disjunction of the inference's constraints, `Formula.reduce`) and **cycle history** (the set of comparisons in progress that the subtype and exclusion checks carry to stop a cycle). Used by F-235. Define them in `references/compiler.md`, with "memo", "context read" and "opened size". To "context read", add that a hit on a marked answer counts as a read too, and that only an unmarked exclusion answer is shared through the trait table.

## For the skill writer

- `.claude/skills/fortress-repo/references/sources.md:238`: gives F-112's title, "The test corpora cite the specification by file and section ...", as the source of the rule on the generated api listings. That rule is F-162's.
- `.claude/skills/fortress-repo/references/library.md:62`: "So a comment-only edit changes the syntax tree" says more than F-23 and the rung's D1: such an edit can change it, where a comment follows a declaration that ends in an expression or a type, and only diagnostics and the names derived from a location change (R-359).
- `.claude/skills/fortress-repo/references/tests-running.md:62` asks for '52 run, 52 reached their end' and does not say that one `Generator2Demo` stop with `IntegerOverflow` is no regression and is run again (F-283, R-986). Incomplete, not false.
