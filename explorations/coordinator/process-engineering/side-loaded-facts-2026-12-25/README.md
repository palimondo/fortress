<!-- The run of the clarity workflow over the 46 entries of FACTS that came in from probes and reviews since 2026-12-04 and that no record landing had rewritten: how it is called, where its files are, and what is left to do with its result. By the coordinator's clone, 2026-12-25; review-queue item 724. -->

# The 46 entries from outside the batches, through the clarity workflow

The curator's order of 2026-12-25: the same process as for the batches' entries, over all 46, with no pages and no samples for him. It is `explorations/coordinator/tools/record-clarity/`, in its re-sort mode, since each chunk's folder holds a `plan.md`.

## The call

Three runs side by side, each with a writer of its own. All of them read and write only, so they run beside climb batch 46. `R` stands for `/home/user/fortress/explorations/coordinator/tools/record-clarity/record-clarity.js`, `OUT` for `/home/user/fortress/tmp/side-loaded-facts/`. The headless writer may write only inside the main tree, so the runs write there, under `tmp/`, which git ignores and the gather does not look at.

- `Workflow({scriptPath: R, args: {"kind": "facts", "out": OUT, "stream": "side-a", "chunks": [{"name": "step", "entries": ["F-495", "F-499", "F-508", "F-509", "F-518", "F-512", "F-513", "F-514", "F-515", "F-516", "F-517"]}]}})`
- `Workflow({scriptPath: R, args: {"kind": "facts", "out": OUT, "stream": "side-b", "chunks": [{"name": "bench", "entries": ["F-511", "F-526", "F-527", "F-528", "F-529", "F-520", "F-534"]}, {"name": "jvm", "entries": ["F-530", "F-545", "F-546", "F-531", "F-533", "F-544", "F-541", "F-543", "F-542", "F-535"]}]}})`
- `Workflow({scriptPath: R, args: {"kind": "facts", "out": OUT, "stream": "side-c", "chunks": [{"name": "checker", "entries": ["F-587", "F-588", "F-590", "F-591", "F-596", "F-619", "F-621", "F-626"]}, {"name": "runtime", "entries": ["F-523", "F-524", "F-584", "F-585", "F-593", "F-597", "F-622", "F-625", "F-627", "F-628"]}]}})`

A stopped run resumes with the same path and arguments, byte for byte, and `resumeFromRunId`. Estimate: 5 to 6M tokens written, by 107K an entry on 2026-10-22 and 130K on 2026-12-04, tests included.

## When a run has ended

By the curator's word of about 21:20 UTC, each chunk lands on `main` as soon as it is judged, unless the gather of climb batch 46 has begun. What is not judged by then lands right after that batch's push, before its record landing starts. F-584 waits for that in any case, since the batch rebuilds the code that it describes.

1. Copy the chunk's folder from `tmp/side-loaded-facts/` over the one of its name in `evidence/`.
2. Take the steps of the workflow's `README.md`, "After a chunk of the re-sort", on `main`, its guard first.
3. A repoint in `.claude/skills/fortress-repo/` waits until that skill may be edited again: `references/sources.md`, the line on the class-file version, loses "F-535, ".

| Chunk | On `main` |
|---|---|
| bench | yes, 7 entries became 5 |
| jvm | yes, 10 entries became 5 |
| step | yes, 11 entries became 8 |
| checker | yes, 8 entries rewritten |
| runtime | yes but F-584, 9 of 10 entries rewritten |

**F-584, after climb batch 46's push:** its lines stand in `evidence/runtime/final.apply`. Before they go in, a space after "at several places:", and `tupleElementsMethods` and `genericNarrowingFinder` struck, since the batch takes both out of the code (`evidence/runtime/judgement.md`, "For the coordinator").

**Runs that the judge of the chunk runtime names, not made:** F-524's two methods called in a program on both paths; F-597's 76 things on today's build; F-622's `=` beside a program's type with no coercion from the number's; F-585's share of methods that only open a size.

**For the coordinator, from the judges of the chunks step and checker, not done yet:**

- F-516 went in with the three phrases that the judge gave for it. Its item in `evidence/step/queue.md` is settled by that, and none is filed.
- F-444's sentence that warns of `OverloadingOracle.lteq` between plain declarations is at odds with F-621, by which only a pair with a generic declaration costs. F-586 says that two generic declarations are compared each time, and their own answer is kept. `PLAN.md`, the line on document 2 that "still repeats the inference that F-513 refutes", is out of date.
- F-619, after climb batch 46's push: two passages on native operations (`evidence/checker/judgement.md`, "For the coordinator").
- The Arrays page's source has the new numbers. The published page does not have them yet. Two of its lines say what F-513 and F-499 have since corrected (`evidence/step/judgement.md`, "For the coordinator").
- For the skill writer, once `fortress-repo` may be edited: `build-and-caches.md`, `environment_cache/` is no cache of walk's, since nothing fills or reads it (F-591); `compiler.md`, the list of the phases lacks PUBLISH (F-619).

## What is here

- `evidence/<chunk>/plan.md`: the plan of each chunk, with its reasons.
- `evidence/scripts/`: `plan.py` writes the plans from `split.py` and `un.txt`; `cites.py` lists who cites the entries.
