<!-- Whether the practice still stands that a worker's briefing gives facts by reference, how it came about in the curator's words, and what the numbers on facts in a briefing mean. It stands, without a break since 27 September 2026. What fell on 8 October is how many facts the list names. By a clone of the coordinator, 2026-12-25. Scripts: scripts/briefings-kinds.py, its output briefings-kinds.txt. -->

# Facts by reference in the briefings

Times are UTC.

## The practice stands

A briefing in a batch is a list of keys (`P-204`, `F-473`, `ledger:1420`, `doc:PATH#HEADING`), and `facts-extract.sh` prints them for the worker. It has been so in every launched script since `7feff615de` (2026-09-27 07:22). No launch since then copies the text of an entry.

How it came about, in the curator's words:

- 09-27 05:59 (`37cf5626-61e6`): "needs to give each worker a recipe/script that extracts the relevant subset". The tool was built that morning. At 07:38 he approved the plan (`68c9b12f-01d3`), in which "the planner writes" the briefing, with "map rows, FACTS entries, ledger rows, POSITIONS entries and earlier rulings".
- 10-21 22:24 (`470a5278-5041`), on single workers, not a batch: "you were giving them full quotations of the position ... Why are you copying that part by hand? That sounds stupid." At 22:33 (`399a370a-aa4b`): "this is like a standing rule in batches ... quoting facts and positions by reference, and the workers are fetching them themselves".
- 11-01 22:45 (`9686bda3-dd3a`): "the better practice is to know them just by reference". Since 11-02 the coordinator skill asks for the entries by number; today: `delegating.md`, "Point to what is written".
- 11-24 17:01 (`1cc12dc2-2b83`): "so that we save tokens on copy-pasting stuff. We are transferring the knowledge by pointers".
- 11-30 19:54 (`566e1f6e-2cfd`): "The facts must be in coordinator's context when it is making decision, planning the next batch, and it is communicating the facts to the workers in their briefs ... It communicates by pointers. That's a compression."

On 11-02 he asked for a test whether workers fetch what is given by number alone (`5dea76f6-7426`). The answer today: 213 facts given in briefings since 4 December, all 213 printed whole by the worker (`07-what-a-fact-is-for.md`).

## What the numbers mean

They count how many of the references in a briefing are facts. They say nothing on whether facts are given by reference. Averages over all rungs of a period:

| Launches | Rungs | Facts | All references | Decisions | Gaps |
|---|---|---|---|---|---|
| 09-27 to 10-03, climb batches 6b to 10 | 40 | 8.5 | 52 | 11.7 | 6.1 |
| 10-08 to 10-13, 11 to 13 | 19 | 1.5 | 26 | 5.6 | 6.0 |
| 10-14 to 11-09, 14 to 29 | 101 | 2.1 | 20 | 2.8 | 3.1 |
| 11-09 to 11-20, 29b to 34b | 40 | 0.5 | 16 | 2.6 | 3.9 |
| 11-23 to 12-10, 35 to 39d | 51 | 2.3 | 15 | 2.1 | 5.1 |
| 12-10 to 12-25, 40 to 46 | 100 | 0.9 | 12 | 1.8 | 3.1 |

So the one break is that of 2026-10-08, from 8.5 to 1.5. Climb batches 39 and 40 were no return of the practice: a planner names some facts or few, as it sees fit, since the manual did not ask for them. The whole briefing shrank with it, from 52 references to 12. FACTS meanwhile grew from 175 entries (10-02) to 523.

## Where the practice departs from what he described

By his words of 11-30 the coordinator picks the facts, since it has them in its context. Since 09-27 an Opus planner writes the list. The plan that he approved that day said so. The planner has not had the openings (`07-what-a-fact-is-for.md`).
