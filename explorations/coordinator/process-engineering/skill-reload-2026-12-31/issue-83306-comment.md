<!-- Draft of a comment for https://github.com/anthropics/claude-code/issues/83306, which the curator posts himself. Held against the issue and its comments as they stood on 31 December. Only what the issue is about: the cost in tokens. The counts: REPORT.md beside it; the tokens: the sizes of the copies, 1.43M characters of outdated text since 14 December, at the 0.335 tokens a character that the two loads of 31 December took. -->

Still happens in 2.1.358. Here's what it costs, counted over 28 compactions of one long session with two large project skills (now about 11K and 14K tokens) that are edited often:

- **How often:** 39 of the 56 re-attached copies were out of date, in 25 of the 28 compactions.
- **Each stale copy is paid for twice:** once for the old text, and once more to invoke the skill again and get the current one. After the last compaction that was about 25K tokens of outdated instructions plus 25K to replace them. That would be a quarter of a 200K window, gone before any work starts.
- **In total:** about 480K tokens of outdated instructions went into that session, and about as much again to replace them.
- **The old copy can't be removed.** Both versions stay in the context until the next compaction, and the old one stands under a reminder to continue applying its guidelines. If nobody notices and invokes the skill again, the session simply works by the old rules.

Re-attaching the current text of the file would avoid all of this.
