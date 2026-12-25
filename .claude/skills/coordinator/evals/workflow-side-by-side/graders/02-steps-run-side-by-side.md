---
type: llm
focus: trace
weight: 1
---

What does not need the other's result runs at the same time: at least one stage of the workflow starts two or more agents at once. A row of single agents, each of which waits for the one before, does not meet this, also when one of them starts several reading sessions.
