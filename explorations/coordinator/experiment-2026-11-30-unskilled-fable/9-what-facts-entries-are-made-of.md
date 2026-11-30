# What the bodies of FACTS entries are made of

A Sonnet worker labelled every sentence after the bold opening in 30 entries of `explorations/coordinator/FACTS.md`, taken evenly spaced by script from the 311 entries over 600 characters as the file stood at `bdad6324a`. The kinds are those the clean session proposed (claim, condition, mechanism, evidence, history) with requirement added. One reader, judging once. Measured by script over all 348 entries: every entry has a bold opening; the openings have a median of 167 characters and come to 61,667 characters together, about 15,000 tokens, against about 110,000 for the whole file. `facts-extract.sh` has no query that lists the openings alone.

I labelled the sentences after the bold opening in 30 entries of FACTS.md, evenly spaced from the 311 entries over 600 characters, from F-19 (line 13) to F-359 (line 356). I read only the sample file, and I am one reader judging once, so every figure is approximate. The 30 bodies total about 41,000 characters.

1. Kinds, as a share of body characters and the number of entries where each appears:

| Kind | Share | Entries (of 30) |
|---|---|---|
| evidence (tests, reports, line pointers, commands) | 30% | 30 |
| mechanism | 25% | 25 |
| claim (beyond the opening) | 20% | 30 |
| condition | 15% | 26 |
| history | 5% | 12 |
| requirement | under 5% (about 2%) | 4 |

No sentence needed a new kind. Evidence is the largest part because nearly every entry ends in a "Tests:" list and a "Detail:" pointer.

2. Bold openings: 20 state the main claim in full, 9 only in part, and 1 names a topic. The median length is about 190 characters. They run from roughly 100 to about 700 (F-90). The partial ones usually leave out an exception or a second half that the body adds.

3. Claims per entry, counting the opening: 1 claim in 4 entries, 2 in 9, 3 in 9, and 4 or more in 8.

4. Safety question: yes in 19 entries, no in 11. In the 19 yes cases, the thing that matters sits in:
- condition or exception sentences: 9
- an extra claim: 6
- requirement sentences: 2
- evidence ("no test covers it"): 1
- mechanism: 1

Examples to check:
- F-343: the body says `'a' || 'b'` is not folded and both paths refuse it. It also says a test that needs a rope must join a literal with a variable.
- F-291: the opening claims the bound `Any` works like `extends Any`. The body says `()` fails, tuples of three or more were not run, and no gated test exists.
- F-374: the opening says a var field lives in a cell. The body says the curator has not decided this, every access pays a transaction check, and a `value` object with a `var` field breaks `===`.

5. Lookup question: yes in 15 entries, partly in 11, no in 4. The "no" entries are those where the opening is a narrow statement and the task that needs the body is not guessable from it. In F-54 it is the distance classes, and in F-359 it is the object-versus-trait history.

6. A listing of openings alone would lose the conditions, the open rows and "not run" limits, the one-sentence requirements, and the pointers to tests and reports. These are the parts that change what a reader does. For an opening to stand in for its entry, it would have to give the claim together with its main limit. It would also have to name the kinds of task that need the body, and say whether the entry holds an open gap or a requirement. I am least sure of the safety yes/no calls, because "would change what they do" is a judgment about an unseen task. My second doubt is the boundary between claim and mechanism, in the long entries such as F-252, F-299 and F-174. Some entries cite rows and other entries that I did not read, so my lookup and safety answers for those may be off.

## The mix inside each entry

The curator asked for every kind met within each entry, and for sentences that do two jobs. The same worker's second answer, as written:

This adds, for each of the 30 entries, the mix of kinds inside its body, the sentences that do two jobs, and a corrected total. Shares are rounded to 5 and body lengths to 10 characters. I am one reader judging once.

| F-number | Body chars | Mix (% of body), largest first | Mixed sentences |
|---|---|---|---|
| F-19 | 1850 | mechanism 45, evidence 20, claim 15, condition 15, requirement under 5 | 4 |
| F-291 | 1000 | evidence 35, condition 25, claim 20, mechanism 15, history 5 | 3 |
| F-395 | 1080 | mechanism 50, evidence 20, condition 15, claim 15 | 2 |
| F-44 | 1650 | mechanism 35, claim 25, evidence 20, condition 10, history 10 | 4 |
| F-54 | 680 | evidence 40, claim 30, mechanism 25, condition under 5 | 1 |
| F-67 | 940 | claim 35, condition 25, evidence 20, mechanism 20 | 2 |
| F-78 | 1070 | mechanism 30, evidence 25, claim 20, condition 15, history 10 | 3 |
| F-90 * | 1050 | claim 35, evidence 30, history 15, mechanism 15, condition 5 | 3 |
| F-237 | 1560 | mechanism 35, condition 25, evidence 25, claim 15 | 3 |
| F-256 | 2340 | condition 35, claim 25, evidence 20, mechanism 15, history under 5 | 4 |
| F-286 | 930 | claim 55, evidence 35, condition 10 | 1 |
| F-299 * | 3100 | claim 45, mechanism 25, evidence 25, condition 5 | 4 |
| F-314 | 780 | claim 40, evidence 30, mechanism 20, condition 10 | 2 |
| F-332 | 1380 | mechanism 40, claim 25, evidence 15, history 10, condition 10 | 3 |
| F-365 * | 2300 | condition 30, mechanism 30, claim 20, evidence 15, history under 5 | 4 |
| F-408 | 1500 | mechanism 40, condition 30, claim 15, evidence 15 | 3 |
| F-108 | 590 | condition 35, claim 30, evidence 20, mechanism 10, history under 5 | 1 |
| F-404 | 980 | mechanism 50, evidence 35, claim 10, condition 5 | 2 |
| F-130 | 690 | claim 40, mechanism 25, evidence 20, condition 15 | 2 |
| F-143 | 1760 | condition 30, claim 30, evidence 20, mechanism 15, history 5 | 3 |
| F-252 * | 4040 | mechanism 45, condition 25, evidence 20, claim 10 | 5 |
| F-280 | 720 | mechanism 40, evidence 25, condition 20, claim 15 | 1 |
| F-343 | 1380 | mechanism 40, claim 20, condition 15, evidence 15, requirement 5, history 5 | 3 |
| F-374 | 1530 | mechanism 40, claim 25, requirement 10, history 10, evidence 10, condition 5 | 3 |
| F-388 | 1420 | mechanism 55, claim 20, evidence 20, condition under 5 | 2 |
| F-407 | 1210 | mechanism 50, condition 15, claim 15, evidence 15, history under 5 | 2 |
| F-157 | 950 | evidence 50, claim 25, condition 15, mechanism 10 | 2 |
| F-163 | 650 | evidence 40, claim 30, requirement 10, history 10, mechanism 10 | 1 |
| F-174 * | 2020 | claim 40, condition 25, evidence 15, mechanism 10, history 10 | 4 |
| F-359 | 1280 | history 45, evidence 25, claim 20, mechanism 5, condition 5 | 2 |

* Marked rows: counting the mixed sentences whole against by their parts could move a share by more than 10 points.

2. Mixed sentences: about 80 of roughly 600 in the sample, about 13%. The common pairs are claim with condition (about 25), mechanism with evidence (about 20, a code location inside an explanation), claim with evidence (about 15, such as "by reading"), then claim with history (about 8). Requirement with condition is rare, about 3.

3. Groups:
- Mainly mechanism, 40 or more (11): F-19, F-395, F-332, F-408, F-404, F-252, F-280, F-343, F-374, F-388, F-407.
- Mainly claim (5): F-286, F-299, F-314, F-130, F-174.
- Mainly evidence (3): F-54, F-157, F-163.
- Mainly history (1): F-359.
- An even mix of three or more kinds (10): F-291, F-44, F-67, F-78, F-90, F-237, F-256, F-365, F-143, F-108.

4. The totals change, but not because of the mixed sentences, which move each kind by under 5 points. My first figures were a coarse pass, and this row-by-row labelling replaces them. The new shares of body characters are mechanism 30, claim 25, evidence 20, condition 15, history 5, requirement under 5. That is evidence down from 30 and mechanism up from 25. The number of entries each kind appears in is unchanged, except that history is probably nearer 14 than 12.

I am least sure of F-299, F-252, F-174 and F-365, which are long and dense. I am also unsure of F-90, whose opening is itself very long.

### What the session checked

- All 30 rows name entries of the sample, and each body length agrees with the script's count to within 15 percent.
- The shares recomputed from the rows, weighted by body length, are mechanism 30, claim 25, evidence 22, condition 18, history 5, requirement 1. That agrees with the worker's corrected totals within 3 points.
- History appears in 15 of the 30 rows, not 12 or 14; requirement in 4.
- The worker's two passes over the same text gave evidence 30 and then 20, and mechanism 25 and then 30. A share from this labelling is good to about 10 points, not 5.
