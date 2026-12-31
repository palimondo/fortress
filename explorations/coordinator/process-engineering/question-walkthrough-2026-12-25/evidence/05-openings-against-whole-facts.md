<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: How did the openings and the facts read whole grow, apart from the full file, and who reads which? The report as a copy of the coordinating session gave it, without the pointers to local files, then its working notes. -->

## The report

Task: how the openings of the facts and the facts read whole grew since 5 December, apart from the full file, and who reads which. Read-only, no commits. 5 December is when the coordinator's start took its present form.

**The facts that decisions rest on grew most.** The start loads about 55K tokens more than on 5 December:

| Loaded at my start | 5 Dec | 25 Dec | In tokens now | Growth in tokens |
|---|---|---|---|---|
| Facts read whole | 49 facts, 76K characters | 70 facts, 149K characters | about 54K | +27K |
| Openings of all other facts | 282, 42K characters | 463, 75K characters | about 27K | +12K |
| The decisions (POSITIONS) | 107, 121K characters | 136, 167K characters | about 58K | +16K |

The full file went from 434K to 958K characters. Only about a fifth of that growth reaches the start (106K of 524K characters). The rest sits in bodies that nobody loads unless they look one up.

**Why the facts read whole grew by 73K characters:**
- **New facts under decisions: +48K, two thirds.** 17 facts born since then are cited by a decision. They are big, 2.8K characters on average, against 1.8K for all facts.
- **The same 47 facts got longer: +18K,** a quarter more text.
- **Older facts newly cited: +11K** (6 facts). Two are no longer cited: −5K.
- 30 decisions came in since 5 December, and 16 of the 23 newly cited facts are cited by one of them.
- The twelve largest of the 70 hold a third of the text. The largest, F-444, on which declaration a compiled call runs, has 6.3K characters.

**Why the openings grew:** only by number. 188 facts were added, and a typical opening is still about 150 characters long.

**Who reads what**
- **The coordinator** is the only one who loads facts by routine: the 70 whole, the rest by opening. Of the 70 facts read whole at any start since 14 December, 42 were never named again afterwards. That doesn't prove that they're useless.
- **Workers** fetch single facts. Since 8 December, 232 of 249 batch workers and skeptics fetched some, typically 4 or 5. Facts are about 2 % of what such a worker reads.
- In 890 cases of a worker meeting one of the early-December facts, 40 % saw the whole body, 40 % part of it and 19 % the opening alone.

**How sure this is**
- The sizes are counted from git with today's loading rule. The tokens are converted by the ratio measured at today's start, so they are good to a few K.
- The numbers on the workers come from today's earlier reports. I didn't count them again.


## Working notes

- Method: at each date the rule of `positions-facts.sh --boot` (in this form since 5 December) applied to FACTS.md and POSITIONS.md of that day. Characters. 0.365 tokens a character for facts, 0.35 for POSITIONS, measured at the start of 25 December (parts 2 to 9: 198.5K characters, 74K tokens; POSITIONS: 167K, 58K tokens).
- Readers: this folder's sources are facts-used/REPORT.md, consolidation/readers.md sections 2 and 5, record-landing-2026-12-25/REPORT.md section 3.
