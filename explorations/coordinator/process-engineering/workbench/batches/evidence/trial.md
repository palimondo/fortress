<!-- How the readers of the lens "batches" were tried and chosen, 31 December 2026: four batches of different times and kinds, two readers, each entry held against the diff by a third session; what was wrong and what the instruction says since; a sample of the whole run, before and after a second reader had mended it; what each step cost. -->

# The readers of the lens, tried

## The trial

Climb batches 7 (September, the library), 24 (October, natives), 40 (December, microGPT's walls) and 45 (December, thirteen rungs of clean-up): 30 changes, 26 rungs and four commits beside them. Each reader got a change whole: the plan's section, the worker's report, what the record says, and the diff up to 60,000 characters.

A session that didn't know the reader (Opus, high, `checker.md`) held each entry against the diff, up to 150,000 characters of it. It is strict: a clause that says more than the change does makes an entry "partly" right.

| Reader | Instruction | Entries | Right | Partly | Wrong | Not clear by themselves | Dollars |
|---|---|---|---|---|---|---|---|
| Sonnet, medium | first | 117 | 101 (86 %) | 16 | 0 | 23 | 3.70 |
| Opus, low | first | 131 | 119 (91 %) | 12 | 0 | 15 | 6.90 |
| Sonnet, medium | mended | 112 | 101 (90 %) | 11 | 0 | 13 | 3.51 |
| Opus, low | mended | 127 | 118 (93 %) | 9 | 0 | 10 | 6.52 |

**What was wrong,** and what the instruction asks since:
- The reach. "The comparisons" moved, and `=/=` had not. Now: say how far it reaches, and name the limit.
- Words of the insiders: opened size, kept result, cover, join, C4. Now a list of such words, and what to say in their place.
- A file that was only adapted stood as the one that decides. Now it is ruled out by name.
- "New" for a renamed function, "inside" for what the checker no longer refuses in the library. Now there are the effects "gone" and "accepted".
- A tie named the batch where the copied words named the rung. A script reads it from the words now.

Two readers differ by three in a hundred, which a second run could turn round. So the cheaper one reads the changes.

**The lines above the changes** were tried on the whole. The parts of Fortress by month: Sonnet at medium wrote what is true and hard to picture ("Refusing pairs that exclude only together was largely taken back"), Opus at low examples and plain sentences. For the themes of the batches the same. These are few questions, so Opus at low writes both.

## The whole run, and a sample of it

Sonnet at medium read all: 439 changes, the 365 rungs that landed and 74 commits beside them. A commit that changes tests alone stands with its subject. A checker then held 40 of them, drawn at random without the four batches of the trial, against their diffs. It found fewer entries right than in the trial: 108 of 130 (83 %), 22 partly, none wrong. Mostly one clause was too wide: how it was before, or "all" where it was three of four.

So a second reader was added (Opus, high, `mender.md`), which holds each entry against the diff and writes anew what isn't so. It mended 994 of 1,560 entries, 562 of them in the line for the list, and added 57. That is more than the 17 % with a fault: it also rewrote what a stranger couldn't follow.

| Sample of 40 changes | Entries | Right | Partly | Wrong | Not clear by themselves |
|---|---|---|---|---|---|
| after the first reader | 130 | 108 (83 %) | 22 | 0 | 18 |
| after the second, 40 others | 156 | 148 (95 %) | 8 | 0 | 0 |

**How far this holds.** The checker and the second reader are the same model at the same effort, so what neither sees isn't counted. For 40 changes the checker also named 35 things that no entry says. The most are small, such as a return type written more exactly. Six of the eight entries were then corrected by hand after its words; the other two belong to 44/C, which was read anew.

**What the last sample found in the script.** For 44/C the reader had been given the report of another rung, because the commit also corrects a line in that rung's folder. The folder is now taken from the record's table, or from what the commit adds. Six rungs and 24 commits were read and mended anew.

## What it cost

At the prices of the interface, 31 December 2026, 08:35 to 09:50 UTC:

| Step | Sessions | Dollars |
|---|---|---|
| The changes, first reader | 571 | 53.79 |
| The changes, second reader | 449 | 115.65 |
| The batches and the parts, the final ones | 130 | 14.34 |
| What was read anew after the fault in the script | 100 | 11.65 |
| The two trials, with their checks | 277 | 47.30 |
| The two samples | 80 | 20.76 |
| Readers tried for the batches and the parts | 182 | 15.80 |
| **All** | **1,789** | **279.29** |

32.5 million tokens read, 4.2 million written, some seven points of the week by `workbench.py --week`. Without the trials, the samples and what was read twice, a run over all of it is about 180 dollars.
