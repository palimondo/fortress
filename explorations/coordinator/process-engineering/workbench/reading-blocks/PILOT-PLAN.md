<!-- The pilot of the annotation scheme (SCHEME.md), planned 2026-12-24: which marks hold up when two different readers set them, which reader and which piece size gives most for its price, and whether scripts then answer the three queries that decide. The text for all readers, the key of about 200 known points, the readers with tokens and list price, what each value has to reach, the proof, the order with its stops, at most 2.5M tokens in all. Nothing of it has run. The curator's own rules in it: compare by list price, cheaper readers against one larger, nothing closed wrongly. -->

# The pilot

## What it decides

1. **Which values stay.** Two different readers mark the same text without seeing each other. A value on which they differ is mended once, then folded into its neighbour or struck.
2. **Which reader.** The curator, 24 December: "whether it's better to run 2 cheaper workers with specific questions, or do one larger model do the annotation" (103e2b24-299f). The measure is list price, not tokens (7953af37-db2c).
3. **Whether the index is worth it.** Scripts have to answer queries 1, 3 and 4 from the marks alone, on days whose right answers we know.

The readers are called here by the size of their model: **small, middle, large,** from the cheapest to the dearest. The settings file names them. For one million tokens the runs of today were charged with 0.2, 4 and 8 dollars for new input and 0.5, 10 and 20 dollars for output. So a token of the small one costs a twentieth of the middle one's.

## The text: one and the same for all

| Stretch | What sort of day | Length | Curator's / coordinator's texts | Known already |
|---|---|---|---|---|
| 0bd4e965-5f75..2862f9be-6d4c, 23 December, 03:18 to 04:12 | a night with a batch: orders, waste found, a launch held | 26,500 characters | 21 / 37 | 45 points of the inventory of 23 December |
| c452eb28-c406..b523fbc6-0428, 24 December, 11:20 to 11:57 | design: a text sent back twice, short demands, a meaning lost and found | 26,700 | 16 / 25 | 12 points of that day's check, 94 of mine |
| 62f9fa54-60e8..936b5efb-d6ee, 20 September, 14:48 to 15:42 | the end of a wall of text, dictated, with another model as the coordinator | 23,000 | 8 / 22 | 64 of mine |

Together 76,000 characters, 41 exchanges. An exchange is a message of the curator's with the coordinator's texts up to the next one.

**A fourth, small sample for the rare values.** `conditional`, `deferred`, `restates`, `replaces`, `alloPositive`, `alloNegative`, `definition` and `memory` occurred four times at most in my 159 points. That's too few to judge them. A script picks 80 short passages out of the whole talk, ten for each value, by words that they tend to hold ("unless", "later", "as I said", "instead of", "that's it", "not what I meant", "from memory"). Each comes with the words that it answers. Only readings 1 and 2 mark them. Not every passage will hold the value that it was picked for, and that is part of the test.

## The key: about 200 known points

A key that one reader makes favours that reader. So it is pooled:

1. All candidates go into one list without their origin: the points known by hand, mine, and all that readings 1 and 2 find.
2. A judge, the large reader at medium, sees the text and the list. For each: is it a point, what is its act, what are its extras, what does it go back to?
3. Where the judge differs from the two readings, or they from each other, a second judge from the middle size decides, with the scheme's text in hand. I expect that for a quarter of them. The first judge is of the same size as reading 2, so without this step the key would lean to that reading.
4. What a later reading finds beyond the list is judged in the same way and added. All readings are then scored anew.

For each stretch the key also holds what the queries should give at its end: what is open, taken on, said to be done or closed; which offers a yes covered; where a meaning was lost.

## The readings

One question means the groups A and B of SCHEME.md, section 8, in one prompt. The tokens are new input and output, estimated from the numbers in TRIAL.md: 7,500 for the prompt of a session (4,000 to 7,000 for the smaller pieces, with the texts before them), and 750 for each 1,000 characters, read and answered. The small reader thinks before it answers, some 2,000 tokens each time. The last two columns are for the whole conversation, reading 1 being 1.

| # | Reader | Piece | Question | Tokens here | Price of the whole | About, in dollars |
|---|---|---|---|---|---|---|
| 1 | middle, medium | whole stretch | one | 80,000 | 1 | 90 |
| 2 | large, low | whole stretch | one | 80,000 | 2 | 180 |
| 3 | middle, medium | whole stretch | two: A, then B | 122,000 | 1.4 | 122 |
| 4 | middle, medium, a second time; joined with 1 | whole stretch | one | 80,000 | 2 | 180 |
| 5 | middle, low | one exchange | one, with the list of open points | 270,000 | 1.7 | 155 |
| 6 | middle, medium | about 8,000 characters | one | 127,000 | 1.1 | 103 |
| 7 | small, medium | one exchange | one, without `to` | 302,000 | 0.1 | 11 |
| 8 | 7, checked by middle at medium, which also sets `to` | whole stretch | right, wrong, missing? | 81,000 | 0.8 | 69 |
| 9 | small, medium, a second time; joined with 7 | one exchange | as 7 | 302,000 | 0.2 | 22 |

- **Joined** means: a point stands if either has it. An extra stands if both have it. Where they lead to different places, both are kept, and the place counts as unsure.
- **Readings 5 and 7 are also the test for marking as we talk,** since an exchange is what there is to mark after a turn. They get the last six texts as ground. The small one isn't asked what a point goes back to: on 24 December it closed open points wrongly.
- **Reading 9 runs only if 7 finds at least 85 of 100 points.** It is also the first to go if the tokens run short, then 6.
- **Left out for the cap,** though the coordinator's list has them: the large reader on single exchanges (97 of 98 found today, at a price of 3.8); the middle one at high effort there (230,000 to 270,000 tokens; on large pieces high effort brought nothing); the large one as checker of 7 (twice the price of 8). They come next if 5 or 8 wins by little.

## What is counted

**For each reading, by its price:**
- points found, of the curator's and of the coordinator's, out of the key; points that are none
- of the curator's words, how many lie in a point
- acts, extras and places that are right, out of those found
- **wrong closings:** an `answer`, an `executionPositive` or a curator's `accept` that leads to something still open. It is counted for each 100 things that can wait
- for each query with something to find in these stretches (1, 2, 4, 6, 8, 9, 10, 15, 18): found, missed, wrong, out of the key's own list. The curator has set no level for any query, so they get these numbers and choose

**For each value, two readers:** of the points that both have, twice the number on which both set the value, divided by all times that either set it. 1 means always together. This fits rare values better than the usual kappa, which also gets reported, to compare with the standard's own annotators.

## What a value has to reach

| Values | The two readers agree | Right, by the key | Why |
|---|---|---|---|
| `answer`, `executionPositive`, `accept`: they close things | 0.85 | 0.95 | "Nothing may be closed wrongly" (query 1) |
| `to`: the same text | 0.80 | 0.90; 0.95 under the three above | the trial had 0.74 to 0.85 between these two readers |
| the other acts | 0.80 | 0.85 | the trial's kinds had 0.76 for the curator and 0.79 for the coordinator, exactly alike; question, request and promise about 0.90 |
| the extras of sections 4 and 5, the links | 0.70 | 0.80 | people reached kappas of 0.35 to 0.75 for certainty and 0.64 to 0.93 for conditions |
| `definition` | 0.70 | 0.80 | |
| what a claim rests on, kind of a question, kind of an episode | 0.80 | 0.85 | short passages, one choice; the trial's sorts of questions had 0.93 |

- **At least ten cases** in the four samples, or the value isn't decided. Then it stays out of the wide reading. It can be added later over the marks, since each point leads to its words.
- **A value under the bar is mended once:** its sentence, its neighbour or its test is rewritten from the cases where the two differed, and readings 1 and 2 run again.
- **Under it a second time, it goes:** `offer` into `suggest`, `retract` into `inform`, `decide` into `inform`, `alloNegative` into `autoNegative`; an extra is struck, and the queries that need it are named as unanswered.
- **A confusion inside one family** of the standard (`question`, `request` and `suggest` all wait for something; `promise` and `accept` both bind the coordinator) counts half, since the queries take both.

**Why two different readers, and not one twice?** One model twice repeats its own mistake and so agrees also on a bad value. Reading 4 shows how much it agrees with itself, for comparison. For the wide reading nobody marks twice, unless 4 or 9 wins by price.

## The proof

The reader that won marks three stretches that belong to the three queries. No marks of this scheme exist for them. Then scripts alone make the answers.

- **Query 1, owed.** 19 December, 07:38 to 10:48 (51,000 characters). A judged list of 19 real problems exists (`explorations/reviews/self-check-readers-2026-12-19.md`); a cheap reader found 17 of them that day by reading everything. And 24 December, 06:35 to 11:20 (128,000 characters), with that morning's check of 81 points, 22 of which had no right place. The curator confirmed this test (468829d7-df35). Many of these gaps lie between the talk and the record. The script gives the open points, and an agent looks each one up. So it is counted how many of the gaps stand on the script's list, and how long that list is.
- **Query 3, a worker's context.** The same morning. The script puts together what the curator asked of the workbench until 11:20. An agent holds it against `REQUIREMENTS.md` of commit f7f005eb63, which the curator sent back at 11:26. It should name what the third version then brought in: the layers, the four cases of what was in hand, the topic map, the memory, the open work, the spiral (82ed8c1f-bb5c).
- **Query 4, what my yes covered.** 24 December, 14:05 to 15:35 (55,000 characters). Has the yes of 14:35 its two offers, and does the third show as not covered (7bc86223-4c9a)? Do the marks lead from what was agreed at 14:23 to the workflow that the curator found drifted at 15:34 (1e37b442-9959)?

**The index has passed** if the list for query 1 holds at least 17 of the 19 and closes none of them wrongly, if query 3 names at least five of the six, and if query 4 shows both cases. If not, the wide reading doesn't start, and the report says which mark was missing.

The proof stands before the wide reading because the three queries decide its worth. If they can't be answered from the marks, the reading would leave one more study's private notes.

## The order, the stops, the cost

| Step | What | Tokens |
|---|---|---|
| 0 | A worker writes the prompt and its check, the pieces by exchange, the scoring by value, and `--owed` by the new marks; tried on the invented conversation of `test_reading.py` | 250,000 |
| 1 | Readings 1 and 2, the small sample, the key | 390,000 |
| 2 | Mending, once, with readings 1 and 2 again; only if a value fell under its bar | 190,000 |
| 3 | Readings 3 to 8, side by side; the judge on new finds | 1,060,000 |
| 4 | What needs only the marks, by the small and the middle reader each: claims, questions, episodes, on the key's points | 100,000 |
| 5 | The proof | 210,000 |
| | **Planned** | **2,200,000** |
| | Reading 9, if 7 is good enough | 300,000 |
| | **Never more than** | **2,500,000** |

At list price that is some 15 dollars.

**Stops:**
- After step 1, if the two readers have fewer than 85 of 100 points in common, or if September falls more than ten points behind the other two days. Then the scheme isn't ready, and the coordinator reads the cases before anything else runs.
- After step 2, if one of the three closing values is still under its bar. Queries 1 and 4 hang on them.
- Each reading has twice its planned tokens as a hard limit. A script counts, not the reader.

**Who chooses the reader.** The report shows for each reading what it finds, what it closes wrongly and what the whole would cost. My proposal: the cheapest that loses no more than 5 of 100 of the curator's points and makes no more than 2 wrong closings in 100. The curator set neither number.

## What stands between the pilot and the wide reading

- **The curator hasn't seen the queries.** They were told that they would, before anyone writes the vocabulary (35122643-a195, 1b383514-4b4c). Then they left for the evening and gave their go for pilots (125b7eef-5e28). So the scheme rests on an unconfirmed list. If they change a query, the table in section 1 of SCHEME.md shows which marks hang on it.
- **They were promised the list of values too,** before anyone reads the whole conversation with it (da91ddf2-4c53). That is SCHEME.md, "In short", and the names in sections 3 to 5.
- **The review** that they ordered for every large, dear run (125b7eef-5e28).
- **The price of the whole,** from the pilot and not from the table above.

## What it can't show

- What all readers overlook. The key is made by models too, and no person has marked anything. Thirty points of the key, ten of each stretch, should be read beside the talk by somebody who made none of it.
- August, comments on pages, and the longest parts.
- `to` over the border of a part, and the topics of the whole talk.
- Whether the answers are of use to the curator. Only they can say that.

My marking by hand lies in `/tmp/claude-0/s/942566632896/scratchpad/scheme-by-hand/marks.txt`, a line for each point. It is one of the sources of the key and not the key.
