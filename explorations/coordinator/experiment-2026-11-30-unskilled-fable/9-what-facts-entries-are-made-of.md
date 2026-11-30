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
