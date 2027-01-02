<!-- How an arc is built and stored today, and what went wrong with the three that exist: the ground for the talk that the curator asked for on 2 January 2027, 07:08 UTC (53d2302b-fca0, "But we first must perfect how arc[s] get built and stored."). Gathered by a clone of the coordinator that day, from ../README.md, the briefs, git and the readers' pages. The causes at the end are the coordinator's view, and he has not confirmed them. Nothing of the lens is changed. -->

# How the three arcs were made, and what went wrong

His words on it:
- 2 January, 07:06 UTC (`d4f7b8db-5822`), on the reports about FACTS: "overall it feels myopic. Focusing [on] the facts without considering how boot and other parts of the record interact with facts makes this less useful as I thought."
- 07:08 UTC (`53d2302b-fca0`): "I think that we should build arcs for the rest of the record too. But we first must perfect how arc[s] get built and stored."
- What he had asked for, 1 January, 00:39 UTC (`83f5b8f4-6e93`): "Our whole information flow (ledger, positions, boot, plan, held and review lists, reports, workflows and their prompts… did I forget something?) should be mapped again with full history, motivations, analysis of process leaks and issues." And at 01:08 (`75e7710a-6bc7`), for each piece: "how and why these pieces came about, what is their purpose and how well they work and how to improve them."

## What there is

| Arc | Steps | Points | Episodes named | Made | Tokens written |
|---|---|---|---|---|---|
| `facts` | 14 | 15 | 23 | 1 January, 01:57 to 02:40 | 2.7M, with the control sample and a final report |
| `worker-ground`, what reaches a worker of a batch | 11 | 15 | 24 | 02:57 to 03:41 | 1.6M |
| `rewritten-texts`, orders and rules when their texts are written anew | 12 | 12 | 28 | 03:41 to 04:14 | 1.4M |

Together they name 60 of 221 episodes. No other arc exists. Of the texts that he listed, FACTS has one, and the workflows' prompts have half of one (`worker-ground`). The held list and the review queue are in none of the three, not even by name. POSITIONS, the ledger, the boot note, PLAN and INDEX are mentioned in passing. The second subject was on the critical path that he had taken up. The third was the coordinator's choice of the night, and he had named the texts of the record as the next ones.

## How one is built

1. **Somebody cuts the subject:** `subject.yaml`, with a title, words to search for, one file or several, an end date, and a text on what belongs to it. The coordinator wrote all three.
2. **One writer,** an Opus session, works from the episodes down to the talk and to git. It sees no report and no other arc, and writes `arc.yaml` within some 2,500 words.
3. **A reader** goes through the raw trail (git and his messages) first, then holds the arc against it. **A checker** takes the arc's last part claim by claim.
4. **The same writer mends** the arc and cuts it to its length.
5. **The reader looks once more, and the writer mends and cuts again.** Nobody reads it after that.

## How one is stored

One file of fields for each arc. `began` tells how the subject came about. Each of the `steps` has: `trouble`, `before` (what was known by then), `start` (whether the step began from that), `done`, `form` (a rule in a text, a script, a step that runs by itself, a habit, a home of its own, one-time work), `came`, `held`, `after`. Each point of `known` has a state (works, does not work, nobody looked, nobody has tried), what shows it, and where the remedy stands today. Each part names its episodes, messages or commits. `silent` says what the sources leave open. `arc.py` prints one arc, or asks all of them for steps of one form, for points of one state, or for what rests on one episode or one file.

There is no field for what else changed at the same time in another part of the record, and none that leads from one arc to another. Two arcs meet only where they name the same episode: `facts` and `worker-ground` share 4, `worker-ground` and `rewritten-texts` 11.

## What went wrong, with the places

1. **The cut left out the essential.** The first `facts/subject.yaml` (`a892e6d740`): the other texts "belong to it only where the way of a fact leads through them". So the writer told the short starts as steps in the life of FACTS, and nobody told what the whole record cost the coordinator at each start. He had named just this as missing on 31 December: "like when we started to load them by openings" (`fa828525-8142`). No reader could find the gap: all of them got the same text. He found it on 2 January (thread `db934507-2a1e`).
2. **The length took things out that mattered.** The FACTS writer on its own faults: "The loss came while shortening, when I kept steps and dropped refusals" (`facts/evidence/what-the-workbench-lacked.md`). The second writer: the reading list that had left the batch's record, "Cut for length, as if it were a detail"; that workers don't open INDEX, "Cut for length". The third had the facts that fell off the lists on 8 October "in a draft, and cut it for length".
3. **Faults of content got past all the checks.** The first round caught claims that would have misled somebody: four, five and three. The mended arc on FACTS still had three, found when a report was written from the sources (`a3885c3f61`): that the limit of 2 October was dropped whole, that he had refused every limit of length, and that he was never told what the record landing does. Two numbers were wrong as well, found on 2 January. For the two other arcs nobody has gone back to the sources, so how many faults they hold is not known. The second look at `worker-ground` found a point that would have had a useful sentence deleted.
4. **A missing count became a doubt.** `write.md` lets a thing count as "works" only by a later measurement. So all three arcs doubted what he had seen himself. He refused it at 08:15 UTC on 1 January, and it is out of `facts`. `write.md` still says it, and so do `control.md` and `ends.md`.
5. **Printed, an arc is no story.** `arc.py` and the page print the fields one after another without their names, so `before` stands like a part of the action. He called the page "incoherent hodge podge thrown together without any unifying thought" (07:52 UTC, 1 January).
6. **It stands still.** All three end on 31 December, 16:00. `arc.py` says what is newer, and no command takes it in. One remedy in `worker-ground` no longer stands where the arc says.

## Why, in the coordinator's view

- **The unit is wrong for this question.** An arc follows one thing through time. He asks how several things work together: each change of one text moved the load to another. Seven more arcs of this kind would give seven narrow reports.
- **Nobody held the cut of a subject against his words.** All the checks came after it and took it as given.
- **Data and story were made in one go, in one length.** The fields are to be complete, so that they can be asked. A story leaves things out. One limit for both took things out of the data.
- **Writing the story from the sources was the best check that we had.** It found three faults that the reader and the checker had missed.
