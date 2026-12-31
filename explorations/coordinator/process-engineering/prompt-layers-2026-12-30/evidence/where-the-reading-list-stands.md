<!-- Where the reading list of a rung stands (the briefing: the keys of facts, decisions, ledger rows and sections that a command prints for its worker, each with its reason), for every batch run from 27 September to climb batch 46: for climb batch 6.5 and every one since 7b in a file of its own that is still in the tree, compile-ladder/plan-N/manifest/listsN.py; in the batch's record in 7R, 7C, 6.5, N and 27 to 42; only in the batch script, and so only in git, for 6b and the first run of 7. When and why it entered and left the record, what the curator said, and how to find an old one. By a clone of the coordinator, 30 December 2026; the count is reading-list-places.py, its output reading-list-places.txt. -->

# Where does a rung's reading list stand?

The coordinator told the curator on 30 December: "It stands in the batch script, where each launch fills it in and the next one overwrites it. So you'd only find an old one in git." That is wrong. The script holds only a copy. Climb batch 6.5 and every one since 7b have a file of their own for the list, and all of them are in the tree today.

## By batch

The count took the keys from the first messages of all rung workers and looked for them in today's files.

- **6b and the first run of 7 (27 September):** only in the batch script, `explorations/coordinator/climb-batch-workflow.js`. The next launch overwrote it. In git: commits `7feff615de` and `ff1649cea7`.
- **7R, 7C and N (28 September):** in the batch's record, `CLIMB-BATCH-7R.md` and so on.
- **6.5 (28 and 29 September):** in the record and in `plan-6.5/manifest/lists65.py`, the first list file.
- **7b to 26 (29 September to 5 November):** in the list file alone. The record says where, or names some keys in passing.
- **27 to 42d (6 November to 22 December):** in both. The record's section 1 has a bullet "briefing" for each rung, with each key and its reason. The list file was made from it, and a check program compared the two.
- **43 to 46 (since 23 December):** in the list file alone again.

Wherever a list file exists, it holds all the keys that the workers got (100 % in each run). The record agrees with it in 27 to 42d. In 28 and 29 the count finds 80 and 82 %, since these records shorten long paths.

## When it left the record, and why

- **In on 6 November,** with climb batch 27 (`3240bf5a4e`), by its Opus planner. The coordinator's brief said that a rung's section is the worker's brief, "its mission briefing from the territory map" among its parts. It didn't ask for the list of keys.
- **Out on 23 December,** with climb batch 43, by its Opus planner. The first version of the record, `64b86bac61` at 03:07, already has no bullet "briefing", where that of climb batch 42 has six. It names `lists43.py` as the file for them, and that file came with `b81a4e33d7` at 03:19. (Corrected on 31 December: this text had named `b81a4e33d7` for the record too. `workbench.py --touched explorations/coordinator/CLIMB-BATCH-43.md` lists both commits with their maker, `a1a922aaa333f8942`, and `git show 64b86bac61` the record without the bullet.) The coordinator's brief, `1895a7a9-cc4e` at 02:53, asked for a record "much shorter where the manual allows". The message at 03:08 that made the batch small came after the list had left. The new list file says: "a rung's section holds the design, and a key is here only where the worker must read more than the section says." The records of 44 to 46 have kept that form; that their planners copied it is inferred.
- The manual, `climb-batch-workflow.md`, asks for the list and for the program that checks it. It never said that the list has to stand in the record.

## What the curator said

- **27 September, `4cf7ddcb-0b70`:** the workers get "just a relevant extract from those maps indices", a "mission briefing from the map. And that's what should go into the batch manifest". The manifest is the part of the batch script that a launch fills in, so this was built as asked. He agreed to the plan at 07:38 (`68c9b12f-01d3`).
- **29 September, `0999afdc-f9e6`:** "The batch should be citing the relevant facts in the briefing". **25 December, `f927f320-f96b`:** facts by reference.
- No message was found, by a word search over his messages since 27 September, in which he asks where the list is kept. Nor was one found in which the coordinator told him that it left the record on 23 December.

## How to find an old one

- `explorations/compile-ladder/plan-<N>/manifest/lists<N>.py`, for example `plan-46/manifest/lists46.py`. Each rung has a call with its keys, a reason for each, and `CHECK` where the skeptic and the judge read it too. A run b, c or d stands in the file of its batch.
- For a reader, the record is easier in climb batches 27 to 42: `CLIMB-BATCH-42.md`, section 1.
- What the keys printed at that time: `facts-extract.sh KEY` in a checkout of the launch commit. Today it prints today's text.
