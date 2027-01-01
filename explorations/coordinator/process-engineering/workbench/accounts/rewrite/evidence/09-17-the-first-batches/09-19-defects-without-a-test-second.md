# Which tests of the climbs stay in the gate, and the process decisions before batch 2 (19 September 2026)

## The days, told before the account was opened

**What brought it up.** Climb batch 1 was still running. At 10:14 the curator asked, as a question "dangling in my head", how many of the tests that workers and skeptics write end as permanent fixtures that gate later work: "are we growing the safety net as we progress through these ladders?" (`90f0ae33`). The coordinator gave it to a read-only worker (`1a23b6c7`).

**What the count said** (`99ef8474`, 10:26; `explorations/coordinator/test-discipline.md`, landed in `16448f2d64`). Sixteen gated test programs had been added, and 130 probe programs that no suite runs. The skeptics had found 22 defects: 2 were gated, 3 repaired but not gated, 17 left as prose in the ledger. Test-first had held in 15 of 16 cases. The sixteenth test, for lost updates, passes on the unrepaired tree at one thread, which is how the gate runs. Three nets were missing: no comparison of interpreter and compiled path, no protection for the ladder's passing files, and seventeen `.test` files with a check key (`run_out_WIcontains`) that the harness never implemented.

**The four proposals.** After the batch landed (`3b6e5bbd`) the curator could not use the compressed list of open decisions and asked to be led through them in turns, with context, ordered by what helps the next run (`7880d618`, 12:37). The coordinator put the process first (`653cbf40`): (1) a repaired skeptic finding becomes an assertion in the gated test; (2) each rung scheduled as its own chain, plus eight small script fixes; (3) the gate stays at one thread, with a four-thread stage that only reports; (4) rewrite the seventeen lines, and add a stage that re-runs the ladder's passing files.

**The attack.** The curator said yes to most of it, doubted that gate logs should be committed, did not know what "inert check lines" were, and did not feel confident. They asked for an adversarial review by a fresh Fable agent (`73c26132`, 12:50). It got the decisions and the sources, not the coordinator's arguments (`4321ed12`). It came back at 13:10 (`f7b88309`; `process-decisions-review-1.md`, `ff7d7a319f`) and changed all four:
- Rule 1 as worded reached at most 5 of the 22. Scope became any defect measured by anyone and repaired in the rung. A deferred defect that the specification settles gets a test named `XXX…`, which the harness expects to fail and which turns the suite red once it passes. Only a defect on which the specification is silent stays a probe.
- The chains were dropped: replayed on batch 1's times they save 0.3 minutes of 128.7. The time is in the serial tail, so the gate runs beside the review (about 15 minutes), and the longest rung starts first. No full logs; a small summary made by a fixed command and compared with the last landed one, so that a shrinking suite is seen.
- "The gate runs at one thread" was not a property of the gate. It came from the calling shell. The pin goes into `fastTrack` in `build.xml`. The four-thread `atomic` runs do gate, because a lost update is never a false alarm.
- The harness learns the key, instead of seventeen edited files. The ladder stage needs a measured baseline (85 had been added up, not measured), compares output as well as phase, and lets a rung declare expected moves.
- Six gaps nobody had raised, among them: skeptics test at one thread only, a dropped rung's findings are lost, cited files may be untracked, microGPT is compiled by no stage.
- An objection on order: such tests turn undecided semantics into fixtures, so `Maybe` and `floor`/`ceiling` had to be settled first.

**How it was agreed.** The curator met the result with "a wall of text that I cannot absorb" and asked for a good default (`d18ec6b7`, 14:51). The shorter answer was still in "smart alloc register" (`3d54f9d4`). A plain version followed, for each decision what we do and what it changes (`893e4b94`). The reply was: "I am not reading this, but go" (`34534a08`). The coordinator made clear that "go" starts background work and no batch (`f4e997ca`). So these are defaults taken on trust, and `POSITIONS.md` says so (`24a7da4505`), with the form in which decisions are to be put to the curator from then on.

**What came of it.**
- The full ladder run confirmed 85 of 410 (`5e110840`, `cb55877df6`). The `Maybe` probe found that the landed form is the only one that compiles; the defect that had been lost in batch 1 became row 339, and another crash row 340 (`df0c8275`, `5f724814`).
- At 16:39 the curator objected that microGPT does not compile yet and is too long-running to be a test (`6a6b2d5b`). The stage only compiles its eighteen pieces and never runs them (`9b9d400c`).
- A worker built all of it in `a0fcf0a966`, gate green at 1,409 and 382 tests (`c2ccafb7`, 17:08). The suite was also green with the pin lifted, at two threads. That commit says what was not measured: the saving from gate beside review.
- Batch 2 was then recommended partly as the first trial of this machinery. In it, on 20 September, the summary comparison turned the gate red by a fault of its own: the interpreter shards were compared one by one instead of by their sum (`a3dcd1a5b8`, `c766f6cc5a`).
- Not taken up: the permanent test comparing interpreter and compiled path, the first of the three missing nets. It was in none of the four proposals and I found no decision against it.

## The account held against the days

Account read: `tmp/rewrite/account/09-19-defects-without-a-test.yaml`. I checked its numbers, its quotation from the reviewer's brief and its seven outcomes against the messages, the two reports, the commits and the record of the script. I found one misleading passage and no wrong number.

**What it has wrong or lacks, the weightiest first.**

1. **`Maybe` is left as if nobody had looked at it again.** The account says that the two choices of meaning, "which were to be decided with care, went through as a default in a list that was not read", and stops there. For `Maybe` the coordinator had announced a probe in the same answer (`1b79de02`), and it came back at 15:13, nineteen minutes after the "go" (`df0c8275`, commit `e0504b3c39`): the checker cannot fill in a missing type argument for a generic object, so the landed form is the only one that compiles. The account even cites this commit, but only for row 339. A reader who was not there would take `Maybe` for an open question and might investigate it a second time.
2. **For `floor` and `ceiling` the sentence is right, and its consequence is missing.** Two days later the coordinator named this very closing as its fault: the rung had reserved the question for the curator, and it was closed "in a list you said you had not read" (`ecd4ee26`, 21 September). The question was then reopened and decided anew. This lies after the account's days, but half a sentence under `open` would show what a "go" on an unread list is worth, and would keep a reader from taking the float result as settled.
3. **The first use of the machinery is missing.** The account ends with "No batch had used any of it yet". Batch 2 was recommended to the curator for just that reason, as a cheap trial of the new stages before the large array rungs (`ac9acbde`, 18:25, within the account's day). On 20 September the comparison of test counts (outcome 4) turned the gate red falsely: the interpreter's four shards are one suite split by index, and two new tests shifted the split (`a3dcd1a5b8`, `c766f6cc5a`). Somebody who builds on that comparison needs to know that the shards are compared by their sum since then.
4. **The list of outcomes omits two small parts of the gate.** Point 3 names the 85 programs and not the 18 parts of microGPT, which are compiled there and may not fall back; only the course tells of them. Point 2 says that a failure at four threads is red, and not that a timeout is run again once. A reader who goes to the list alone misses both.

**What it has that is not of these days' matter.** Nothing that disturbs. The curator's leaning towards more threads comes from a message at 06:54 the same morning (`f6432d59`), and it belongs here: it explains why the thread count was among the proposals at all.

**What it has better than my page.**
- The `method` and `test` parts. They say how the net was measured and what the reviewer was asked, including the two questions that brought the six gaps and the objection to the sequence. These can be used again as they stand, and my page has neither.
- It says which of the new checks were tried for turning red, and that the record names no such trial for the run at four threads. I had missed this. It is the kind of hole that the whole episode is about.
- It explains a climb, a rung, the skeptic, the gate and the ladder in passing, so a newcomer can follow.
- It tells why the harness's own author distrusts the `XXX` form, and that the first such test is therefore shown to turn red.
- It and my page agree that the comparison of the two paths, the first missing net, was never proposed; it adds the worker's sketch for it.

## The three closing points

**Would somebody who was there find the days again?** Yes. The question, the count, the four proposals, the attack, the three attempts to put the result to the curator, the unread "go" and the later objection about microGPT are all there, in order and in proportion. They would miss only the answer on `Maybe`.

**What would somebody with the like work before them do differently?** They would give every measured defect one of the three homes, and use an `XXX` test for a deferred one. They would count a safety net by the table in `method`, and ask of each test whether it passes with the change taken back. They would have a plan for the process attacked by a fresh agent with those questions, above all what is missing and what must be decided first. They would put the result to the curator as what is done and what it changes, with a default. They would not learn from it that questions of meaning should be kept out of such a list, since the account shows the slip and not what it cost, nor that the comparison of counts once raised a false alarm.

**Grade: 4.** It is accurate, complete in the main line and usable. One sentence on the `Maybe` probe, half a sentence on `floor`, and one on batch 2 would make it a 5.

**What in the way it is built brought the faults about.** The course follows the exchange with the curator and closes `Maybe` and `floor` at the "go", while the results of the work that the "go" started are spread over `course` and `outcome` by subject. The probe's result belonged to neither the gate nor the script, so it fell between them, and only its by-product, row 339, was kept. The other two gaps come from the limit to a single day: the machinery was built that evening and tried the next morning, so the account ends just before its first test.
