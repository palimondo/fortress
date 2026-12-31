<!-- The pilot of the annotation scheme (SCHEME.md; it and the programs named here lie in the folder above), planned 2026-12-24 and mended the same evening after two critics and a small try of all its steps: which marks hold up when two different readers set them, which reader and which piece size gives most for its price, and whether scripts then answer the three queries that decide. How to start it, the text for all readers, the key, the readers with their list price, what each value has to reach, the proof, the order with its stops, at most 17 dollars at list price. The curator's own rules in it: compare by list price, cheaper readers against one larger, nothing closed wrongly. The pilot has run on the evening of 24 December: PILOT.md holds what came out, the first section here what of the plan was changed while it ran, and why. -->

# The pilot

## What was changed while it ran

The rest of this file is the plan as it stood before.

- **`accept` is counted for each speaker apart.** The bar for it is high because a yes closes things. Only the curator's does. The coordinator's says that it is at work, and closes nothing.
- **A point of its own is counted beside a point found.** "Found" was: at least half of its words lie in some point. So a message whose three questions stand in one point lost nothing on paper, and two of them could no longer wait each for its own answer.
- **The key was brought to the mended text.** Else it would have counted a promise as wrong because the first text had called it an accept. What the two mended readings said otherwise than the key was put to the middle reader once more, by the new rules. A point cut in two takes over what answers the whole.
- **Wrong closings were read, not only counted.** The key shows a thing as open whenever a single tie of the key is missing. I read all 173 closings of seven readings beside the words, without knowing which reading had made them.
- **`disputes` over the claims had been given the wrong rules** in step 1 (what gets a line, in place of what a claim rests on). The numbers of step 1 for the claims against "settled" are worth nothing for that reason, those between two readers stand.
- **Step 2 read all three stretches,** not two, since `decide`, `offer` and `accept` have too few uses otherwise. **Step 3 read two,** the same for every reading, so that each number has the same text under it and the proof could still be paid.
- **The small reading was made twice** (9), for thirteen cents more.
- **Readings share eight sessions.** Each had its own eight. After half a minute I stopped a start with 24 sessions; what these cost no log tells, and it is reckoned with 0.45 dollars.
- **A session writes nothing into the cache any more.** To write there costs twice the price of the input, and nobody reads it again. This takes 14 to 15 of 100 off a reading, and a third off the closings.
- **In the proof** the small reader set how a point is meant, `again` ran only over the stretch of query 4, and nobody but me held the answers of query 1 and 3 against the list: the closings had cost three times what I had reckoned, and with them the cap was passed.

## How it is started

In this folder. The names of the models go into the run's folder and into no file here:

    python3 marker.py pilot.json --with small=NAME middle=NAME large=NAME
    python3 pilot.py pilot.json --step 1        readings 1 and 2, the key, the later goes; then its report. Read the stops below
    python3 pilot.py pilot.json --step 2        only after a mending of instruction.py, see below
    python3 pilot.py pilot.json --step 3        the other readings, and what each finds for its price
    python3 pilot.py pilot.json --step 4 N      the proof, with the reader of reading N

Each command goes on where it was stopped, and refuses what would go over the cap. `--report` gives the numbers again, `--agree 1 2 --cases VALUE` the cases where two readers differ on a value. Run them in the background, with a log. Step 1 takes some ten minutes.

All steps have run once from end to end, on a few exchanges of 23 December and nine passages, for less than 3 dollars. The pilot uses neither that stretch nor those passages. The rules for `offer` and `decide` were sharpened after it.

## What it decides

1. **Which values stay.** Two different readers mark the same text without seeing each other. A value on which they differ is mended once, then folded into its neighbour or struck.
2. **Which reader.** The curator, 24 December: "whether it's better to run 2 cheaper workers with specific questions, or do one larger model do the annotation" (103e2b24-299f). The measure is list price, not tokens (7953af37-db2c).
3. **Whether the annotations are worth it.** Scripts have to answer queries 1, 3 and 4 from the marks alone, on days whose right answers we know.

The readers are called here by the size of their model: **small, middle, large,** from the cheapest to the dearest. For one million tokens the runs of today were charged with 0.2, 4 and 8 dollars for new input and 0.5, 10 and 20 dollars for output. So a token of the small one costs a twentieth of the middle one's.

## The text: one and the same for all

| Stretch | What sort of day | Length, with the script's lines | Curator's / coordinator's texts | Known already |
|---|---|---|---|---|
| 0bd4e965-5f75..2862f9be-6d4c, 23 December, 03:18 to 04:12 | a night with a batch: orders, waste found, a launch held | 38,200 characters | 21 / 20 | 45 points of the inventory of 23 December |
| c452eb28-c406..b523fbc6-0428, 24 December, 11:20 to 11:57 | design: a text sent back twice, short demands, a meaning lost and found | 30,800 | 16 / 24 | 12 points of that day's check, 94 of mine |
| 62f9fa54-60e8..936b5efb-d6ee, 20 September, 14:48 to 15:42 | the end of a wall of text, dictated, with another model as the coordinator | 24,700 | 8 / 14 | 64 of mine |

Together 94,000 characters, 41 exchanges. An exchange is a message of the curator's with the coordinator's texts up to the next one.

**A fourth, small sample for the rare values.** A script picks four short passages out of the whole talk for each of `restates`, `replaces`, `autoNegative`, `alloPositive`, `alloNegative`, `feedbackElicitation`, `definition` and `memory`, by words that they tend to hold ("as I said", "not what I meant", "from memory"), each from another day. Five more are answers by a bare number, with the listed ways that they choose from. Not every passage will hold the value that it was picked for, and that is part of the test. Only readings 1 and 2 mark them. `conditional` and `deferred` no longer need a sample: the later go found them often enough in the small try.

## The key

A key that one reader makes favours that reader. So it is pooled:

1. All points of readings 1 and 2, and mine, go into one list. Where two readers gave different acts, it shows both.
2. A judge, the large reader at medium, holds the list against the text, strikes what is none, adds what is missing, and says for each what it goes back to.
3. Where the judge differs from a reading, the middle reader decides by the rules alone. It doesn't learn who said what. In the small try that was so for 11 acts, 14 places and one point of 62. The judge is of the same size as reading 2, so without this step the key would lean to it.
4. **The extras and the claims** are set over the key's points by the middle and the small reader. Where they differ, the large one decides.

## The readings

The first go is one question (SCHEME.md, section 8). The price is what the small try suggests. The last column is for the whole conversation: 14.5 million characters.

| # | Reader | Piece | Question | Here | The whole, about |
|---|---|---|---|---|---|
| 1 | middle, medium | whole stretch | the first go | $1.35 with the sample | $135 |
| 2 | large, low | whole stretch | the same | $1.90 with the sample | $180 |
| 3 | middle, medium | whole stretch | the first go with all extras in it | $1.10 | $165 |
| 5 | middle, low | one exchange | the first go, with the list of what waits | $1.55 | $240 |
| 7 | small, medium | one exchange | the first go without `to` and episodes | $0.20 | $25 |
| 8 | middle, medium, checks 7 | whole stretch | right, wrong, missing? And what it goes back to | $1.00 | $150, and 7 |
| 4 | middle, medium, a second time; joined with 1 | whole stretch | the first go | $0.90 | $270 for both |
| 6 | middle, medium | about 8,000 characters | the first go | $1.40 | $215 |

- **After reading 1, 2, 5 or 8 comes a later go for the extras.** By the middle reader it adds about half of reading 1's price, by the small one a twentieth. Reading 3 has them in its own price. So three routes stand against each other: one question for everything, two with one reader, two with a cheap one for the second. That is the curator's question about specific questions for cheaper workers.
- **The whole costs more than the trial's 70 to 80 dollars.** The scheme takes more points: each listed way, each thing put off. In the small try 1,000 characters took 1,050 tokens with the middle reader, in the trial 740. That was a dense stretch, and the pilot's own numbers will say more.
- **Joined** means: a point stands if either has it. `executionPositive` stands if both have it. Where they lead to different places, both are kept.
- **Readings 5 and 7 are also the test for marking as we talk,** since an exchange is what there is to mark after a turn. They get the last six texts as ground. The small one isn't asked what a point goes back to: on 24 December it closed open points wrongly.
- **Reading 7 writes much:** 5,000 tokens for an exchange, not the 2,000 first planned. In tokens it is the largest reading, in price the smallest.
- **Left out unless money remains:** 6, then 4, then 5. The script keeps what the proof takes free. Reading 4 repeats what the trial had shown for one model twice: 97 of 100 points in both.
- **Left out for the cap:** the large reader on single exchanges, the middle one at high effort there, the large one as checker of 7, the small one twice.

## What is counted

`pilot.py --report` prints it.

**For each reading, by its price:**
- points found, of the curator's and of the coordinator's, out of the key; points that are none
- acts and places that are right, out of those found
- **wrong closings:** things that wait and that the reading shows as answered, done or closed, while the key has them open. Counted for each 100 that can wait
- how many of the curator's words lie in no point, and how many lines the script refused (`state.json` in the folder of each reading)

**For each value, two readers:** of the points that both have, twice the number on which both set the value, divided by all times that either set it. 1 means always together. This fits rare values better than the usual kappa, which stands beside it for the acts.

**For the queries:** the curator has set no level for any. After step 1 a worker reads what `marks.py` gives for 1, 2, 4, 6, 8, 9, 10, 15 and 18 from readings 1 and 2 against what it gives from the key: found, missed, wrong.

## What a value has to reach

| Values | The two readers agree | Right, by the key | Why |
|---|---|---|---|
| `answer`, `executionPositive`, `accept`: they close things | 0.85 | 0.95 | "Nothing may be closed wrongly" (query 1) |
| `to`: the same text | 0.80 | 0.90 | the trial had 0.74 to 0.85 between these two readers |
| the other acts | 0.80 | 0.85 | the trial's kinds had 0.76 for the curator and 0.79 for the coordinator, exactly alike; question, request and promise about 0.90 |
| the extras of sections 4 and 5, the further places, the names | 0.70 | 0.80 | people reached kappas of 0.35 to 0.75 for certainty and 0.64 to 0.93 for conditions |
| what a claim rests on | 0.80 | 0.85 | short passages, one choice |
| topics: two readers' words for a point in one narrow topic | 0.90 | | the trial had 0.91 |
| closings | | no wrong one among those that a judge looks at | it closes things by itself |

- **At least ten uses** by the two readers, or the value isn't decided. Then it stays out of the wide reading. An extra can be added later over the marks. A further place such as `retracts` can't, since it needs the talk.
- **A value under the bar is mended once:** its sentence, its neighbour or its test is rewritten in instruction.py from the cases where the two differed. `--step 2` then reads the last two stretches again and holds them against each other and the key. I expect it for `standing` and `decide`.
- **Under it a second time, it goes:** `offer` into `suggest`, `retract` into `inform`, `decide` into `inform`, `alloNegative` into `autoNegative`; an extra is struck, and the queries that need it are named as unanswered.
- **A confusion inside one family** of the standard (`question`, `request` and `suggest` all wait for something; `promise` and `accept` both bind the coordinator; `offer` and `suggest` both put a way forward) is counted apart, since the queries take both.

**Why two different readers, and not one twice?** One model twice repeats its own mistake and so agrees also on a bad value. For the wide reading nobody marks twice, unless 4 wins by price.

## The proof

The reader that won marks six stretches that belong to the three queries, with a later go for the extras, the topics and the closings. Then scripts alone make the answers.

- **Query 1, owed.** 19 December, 07:39 to 10:48. A judged list of 19 real problems exists (`explorations/reviews/self-check-readers-2026-12-19.md`); a cheap reader found 17 of them that day by reading everything. And 24 December, 06:36 to 11:02, with that morning's check of 81 points, 22 of which had no right place. The curator confirmed this test (468829d7-df35). Many of these gaps lie between the talk and the record. The script gives the open points, and an agent looks each one up. So it is counted how many of the gaps stand on the script's list, and how long that list is.
- **Query 3, a worker's context.** The same morning. The script puts together what the curator asked of the workbench until 11:20. An agent holds it against `REQUIREMENTS.md` of commit f7f005eb63, which the curator sent back at 11:26. It should name what the third version then brought in: the layers, the four cases of what was in hand, the topic map, the memory, the open work, the spiral (82ed8c1f-bb5c).
- **Query 4, what my yes covered.** 24 December, 14:05 to 15:36. Has the yes of 14:35 its two offers, and does the third show as not covered (7bc86223-4c9a)? Does the yes of 15:22 cover its offers also where they were repeated, so that none of them shows as not covered (68bdedcf-9fee)? Do the marks lead from what was agreed at 14:23 to the workflow that the curator found drifted at 15:34 (1e37b442-9959)?
- **Topics.** Do "Repair repeats what can change" of 23 December (fa9a99ed-f776, for which 16:56 to 17:00 is read too) and "run only what changed after such repair" of 24 December (5603c546-d1d8) meet in one topic? `--step 4` says so itself.
- **Closings.** Does what was put off at 14:41 (062e0e01-c3ce) show as brought back at 15:25 (f7a12a5b-25fa)? The two stand in different parts. An agent looks at up to 40 of the others, and none may be wrong.

**The annotations have passed** if the list for query 1 holds at least 17 of the 19 and closes none of them wrongly, if query 3 names at least five of the six, and if query 4 shows all its cases. If not, the wide reading doesn't start, and the report says which mark was missing.

The proof stands before the wide reading because the three queries decide its worth. If they can't be answered from the marks, the reading would leave one more study's private notes.

## The order, the stops, the cost

| Step | What | Dollars |
|---|---|---|
| 0 | The readers' text, its check, the pieces, the key, the counting, what is owed: done | |
| 1 | Readings 1 and 2, the sample, the key, the extras and claims over it | 6.70 |
| 2 | Mending, once; only if a value fell under its bar | up to 2.20 |
| 3 | Readings 3, 5, 7 and 8; 4 if it still fits | 3.90 and 0.90 |
| 4 | The proof | 4.90 |
| | **Planned, with reading 4 and without a mending** | **16.40** |
| | **Never more than** | **17** |

**The cap is counted in dollars now.** It was 2.5 million tokens. In raw tokens the pilot takes some 2.4 million without a mending. A quarter of them are the small reader's and cost next to nothing. 17 dollars are what 2.5 million tokens of the middle reader come to. The curator's own rule is price.

**Stops:**
- After step 1, if fewer than 85 of 100 points of the smaller reading stand in the other one, or fewer than 85 of 100 of the curator's points in both, or if September falls more than ten points behind the other two days. Then the scheme isn't ready, and the coordinator reads the cases before anything else runs. In the small tries it was 91 to 100, and 89 to 100 for the curator's few points. The large reader takes fewer points from the coordinator's texts than the middle one, some 80 for 100.
- After step 2, if one of the three closing values is still under its bar. Queries 1 and 4 hang on them.
- Each reading has about twice its planned tokens as a hard limit. A script counts, not the reader.

**Who chooses the reader.** The report shows for each reading what it finds, what it closes wrongly and what the whole would cost. My proposal: the cheapest that loses no more than 5 of 100 of the curator's points and makes no more than 2 wrong closings in 100. The curator set neither number.

## What stands between the pilot and the wide reading

- **The curator hasn't seen the queries.** They were told that they would, before anyone writes the vocabulary (35122643-a195, 1b383514-4b4c). Then they left for the evening and gave their go for pilots (125b7eef-5e28). So the scheme rests on an unconfirmed list. If they change a query, the table in section 1 of SCHEME.md shows which marks hang on it.
- **They were promised the list of values too,** before anyone reads the whole conversation with it (da91ddf2-4c53). That is SCHEME.md, "In short", and the names in sections 3 to 5.
- **The review** that they ordered for every large, dear run (125b7eef-5e28).
- **The price of the whole,** from the pilot and not from the table above.

## What it can't show

- What all readers overlook. The key is made by models too, and no person has marked anything. Thirty points of the key, ten of each stretch, should be read beside the talk by somebody who made none of it.
- August, comments on pages, and the longest parts.
- The topics of the whole talk, and `to` over the border of a part beyond the few cases of the proof.
- The kinds of questions and of episodes. They wait until query 7 is studied, and need only the marks.
- Whether the answers are of use to the curator. Only they can say that.

My marking by hand lies in `/tmp/claude-0/s/942566632896/scratchpad/scheme-by-hand/marks.txt`, a line for each point. It is one of the sources of the key and not the key.
