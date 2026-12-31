<!-- The diagonal matrix of microGPT traced through the whole talk, on 31 December 2026: what came out of the talk of 24 to 26 September by its messages, where the episode 09-24-diagonal-third-way differs from them, every time when the diagonal was up with its episodes, phases and batches, and how good one word is as a handle. -->

# The diagonal, traced through the talk

The curator asked on 31 December (`55d45099-fd2e`) whether the three rules for briefs really came from the trouble with the diagonal, and whether a word such as "diagonal" pulls out everything on a matter. Part 2 was read in the messages first. The episode was opened after that.

**The matter.** microGPT multiplies each row of a matrix by a number of its own, once, in the backward pass. It writes this as a product with a diagonal matrix, `diag(vm / nv) (...)`. `Diag` is the object behind it, in the model's vocabulary, `FlatArrays.fss` and `FlatArrays2.fss`.

## 1. The talk of 24 to 26 September

### In order

Times are UTC.

| When | Who | What | ID |
|---|---|---|---|
| 24th, 16:31 | curator | wants to go on with the re-approval of decisions taken without them, "from 39" | `127f58b8-ad4f` |
| 16:32 | coordinator | row 39 is the commit of 19 September. Six operators and the fast product of the diagonal were dropped. "Recommendation: approve as landed." | `1157d593-f13e` |
| 16:41 | curator | "I still don't understand the 39". Asks to be taught from matrix multiplication on | `09643e55-74d8` |
| 16:44 | coordinator | teaches it, and now says "row 39 is two things": the six drops were forced, the diagonal was "a measured decision of the earlier run reversed without a go". Advises the old operator | `40222faf-cd95` |
| 17:53 to 18:02 | both | code before and after, and what `ivmap` does | `0603abd0-351a`, `4d428216-8381`, `528a306e-c037`, `aecbe985-3a0c` |
| 18:06 | curator | "is diagonal a subtype of matrix? Shouldn't it be?" | `cf1f05a1-adb4` |
| 18:07 | coordinator | "It would, if we could have both [...] The interpreter refuses it." | `d4c3815c-4a83` |
| 18:13 | curator | "why cannot we define diagonal as a matrix that is, has its optimized iterators [...]?" Is the promise of the type system "all a lie"? | `228236e2-ddf9` |
| 18:14 | coordinator | "It is not a lie". A subtype can override the method `mul`, which the library's product calls. "Neither run tried this." | `2da0360a-6fa8` |
| 18:25 | both | is there a read-only matrix? No, only read-only arrays. The probe waits for the new week, since 98 to 99 % of the old one was used | `a048d17a-8885`, `e2a8793d-dcb1` |
| 18:30 | curator | "Okay, agreed. That is the plan. And now a uh, critique. Like, why the fuck did I have to invent this solution? Why wasn't it obvious to you or the workers?" | `6c2d6300-c228` |
| 18:31 | coordinator | all "reasoned inside a frame the record set in the first run and nobody re-opened". It had skipped "what the library already does in the same family" | `677a39ec-29ba` |
| 18:37 | both | "record that". A new line stands in the protocol's watch-list (**rule A** below) | `b69bf9c0-7181`, `cd29c0dc-bce7` |
| 25th, 21:31 | coordinator | a worker tries the override | `3122bf4b-22bf` |
| 21:46 | curator | "How do we prevent the myopic view? [...] I was asking you about why did I have to come up with the solution for Diag using Mal. And you basically told me we prompted wrong. So let's discuss that part. How to prevent that failure mode. I want to have full creativity of solutions." ("Mal" is `mul`, dictated.) | `56c84274-2880` |
| 21:46 | coordinator | proposes three rules, in slogans | `e6a1f7b5-6396` |
| 21:57 | both | "smart aleck essayist register that I hate". The three again, plainly | `4dbcb129-c3ad`, `5ce69c9d-b17c` |
| 22:02 | curator | "Yes, write the three into the protocol" | `5eccd10c-9325` |
| 22:02 | coordinator | written, `38829a636` (**rules B**) | `1413e8ce-f5ef` |
| 22:19 to 22:31 | both | Opus 5.5 finds the first wording full of slogans. The coordinator advises to rewrite the rules. "Leave protocol as is." | `0db9e7b5-32d1`, `2584127e-2f8f`, `c741bb1e-d10b` |
| 22:29 | coordinator | the override runs, 40 of 40 checks in both programs, `405a31b0e` | `f1227d90-6d0e` |
| 22:37 | both | did it restore the speed? Yes: 14 ms, the old operator 13, the plain matrix 203 to 215 | `378e049d-a2d9`, `191441f3-8afe` |
| 22:39 | both | all timings are twice those of 15 September, so workers are to record the CPU too (**rule C**) | `5d926416-f25e`, `e247c134-164d` |
| 26th, 08:23 | coordinator | on the library's two `fill` methods: a rename is "the first idea one worker had, the same trap as the diagonal. Protocol § 6 requires a clean worker to list every way" | `1afa2d04-11dc` |
| 15:43 | curator | on `BIG MAXN`: "what part of the procedure you didn't follow that you gave me a wrong recommendation?" | `3c51901d-d4cb` |
| 15:44 | coordinator | "Step five of the method [...] It's the same failure as the diagonal on 09-24" | `70b2a7b2-119e` |
| 15:48 | curator | "I don't trust your judgement at all on this. I want to hear what fresh Fable has to say" | `2e733651-7fdd` |

### The rules of those days, and what each was made from

**The diagonal was the cause of two rules, or four sentences.**

- **Rule A,** 24 September, `0b4568a3d`: before a choice is put to the curator, look how the library itself does the same thing. If a rule refuses one way, say what the library does instead. The entry names only this case: "(2026-09-24, the diagonal: two shapes measured in the first run [...])".
- **Rules B,** 25 September, `38829a636`, "against the diagonal's failure mode":
  1. A brief gives the problem and not the solution expected. Its bad example, "Drop what the library serves", is the task of the worker who had made the diagonal slow.
  2. Before a choice of design reaches the curator, a worker who has not read our notes lists every way. The trouble is the diagonal's. The remedy was borrowed: "We did this in August with the blinded workers and it worked" (`5ce69c9d-b17c`).
  3. If a rule blocks a way, say how the library gets around it. "In this case the interpreter blocks two generic operators, and the library gets around it by overriding methods" (same message). It repeats half of rule A.

  Who made them: the curator asked how to prevent it, naming the diagonal, the coordinator worded all three, and the curator said yes. No other case is named in the question, the proposal, the yes or the protocol's text. The coordinator admitted that one of its reasons "is one episode" (`2584127e-2f8f`).

**The trouble itself was older, and nobody said so.** On 17 September rungs had already been found to decide locally, without the larger picture. The remedy then was to put the specification's chapters and the map into every brief (`499da686-b5ed`), and the curator recalled the workers as "myopic" on the 19th (`f6432d59-ab0c`). The talk of 24 and 25 September doesn't mention it. So the diagonal is the cause by the words of both, and one more case of a known weakness by the record.

**The diagonal was only the occasion of rule C.** Its timings happened to show the doubling.

**It had nothing to do with the other rules of these days:**

| Rule | Made from | ID, commit |
|---|---|---|
| A judge rules first on Opus, the second time on a higher tier. From the 26th that tier is Fable by name | saving Fable, then the session's change to Opus | `abf33c81-2a33`, `4c939dca-c60d`; `343ad91df0`, `e068a3eaa2` |
| CLAUDE.md, FACTS and the handover hold the present state and no counts | gardening before the quota reset | `46a8c4a7-40a7`, `1db2b704-4794`; `8c1472ebf3`, `2f105225a8` |
| INDEX is read whole at each boot, as the README had said | the coordinator had skipped it | `bc8fa1ec-f822`, `434d9474-c017` |
| Each version of a batch's plan is committed, and the coordinator reads the diff | sparing Fable | `5a5e201c-4244` |
| Check-ins every 45 minutes, armed together | the prompt cache, and an earlier way that was forgotten | `d0e4e9d1-c01c`, `65e5ba0c-d8d8`; `4d55747d5a` |
| Workers commit their own files | lost containers and reminders | `f8677d2d-b2a7`, `8b21b13a-f0e7`; `45570dc0a4` |
| The gate's line without counts | a stale line | `190aaef1-204f`; `bf291a22d2` |
| Output that varies anyway from run to run stops no rung | rung D of batch 5 | `38095ca0-94d0`, `01b145ac-3d43` |
| A message during a turn does no harm, a press of stop does | an old rule found wrong | `8720213f-4bf8`, `1fd3a11f-2ac2` |
| The batch script holds the push while a stop stands | a push of the coordinator's that went out too early | `4ac777ba-c609`, `d027f4b7-dae2`; `93914bb4fe` |

The list comes from the commits of the protocol, the coordinator's README, POSITIONS and the workflow's text, and from the points marked as standing. A rule that was only said, and that no reader marked, can be missing.

### Where the messages and the episode differ

The episode is right that the three rules came from the diagonal. What it tells of the code and the numbers agrees with the messages. It differs here:

1. **It doesn't show the link that it claims.** `done` sets the three rules after the worker's trial and never says why there were rules. The curator's two questions are missing, "why the fuck did I have to invent this solution?" and "How do we prevent the myopic view?" So is that the coordinator proposed the rules and the curator said yes.
2. **Rule A is missing from the text.** It stands only under `commits`, as "the first rule".
3. **Its first use of the rules is one that no message ties to the diagonal.** The night to 26 September began with the curator's "Nine steps in S1" (`101ad648-7980`), and the coordinator put "first the clean list" before them (`20907372-e80c`). That is a use of rule 2, but for questions on the form of the specification. The episode gives them more room than the rules' cause.
4. **It leaves out what does belong to the matter on the 26th.** At 08:23 the rule was applied by name, "the same trap as the diagonal". At 15:44 the same mistake came back, two days after rule A. So `worked` tells only the good half. Neither message is in any episode.
5. **It gives the coordinator more of the find.** "Then the coordinator saw a third way." In the messages the curator asked twice for a diagonal that is a matrix with a fast product of its own, and the coordinator then named the mechanism. Both afterwards called it the curator's solution.
6. **It knows more than the talk did, and says so.** That the brief of 19 September had ordered the slow form is not in the messages of these days. The brief confirms it (`a49e1ecbcab1606ad`, step 5). The curator had also been told of the change three times that day, in half a sentence each and never with its price: "make `Diag` a `Matrix` view [...] same speed" (`006b0bd0-2597`), "makes one object a proper matrix" (`3c859c7c-d60e`), "drops [...] its diagonal product" (`d2229d78-59be`). The episode doesn't have this.

So it reads disconnected for two reasons: the step from the trouble to the rules is not told, and the trial that follows is of another matter.

## 2. The times when the diagonal was up

"Points" are what readers had marked. "Text only" are messages that hold the word and that no mark on the word reaches. "Map" is what `map.py` calls an episode, a chain of messages. "Episode" is a file in `episodes/`.

**1. 14 and 15 September: the diagonal is made, and its first form is chosen by measurement.**
- Set off by the curator's dislike of Run C's long code. Run C had a helper to "scale rows" (`e92bfa80-fec0`), round two made `diag` of it (`d4c458c0-2da1`), and C4 took it over (`98af0a2b-037d`). Then the curator suspected "Scala in Fortress". A review measured the diagonal as a plain matrix at 13 to 54 times the time (`6f9a7808-7a46`), and the operator stayed (`34d492a7-4099`).
- Points: 3 messages. Text only: 5 (`d4c458c0-2da1`, `98af0a2b-037d`, `7a2a3476-1c9b`, `1654daae-5988`, and the curator's `45342d5f-c946.1`).
- Phases 8 and 12, map `1c75d639-78b9.1`. **Episode: none.** `09-24-diagonal-third-way` has two sentences on it.

**2. 19 and 20 September: a repair makes it slow.**
- C4 failed from an empty cache, since operators of its own clashed with the library's. The library got the operators, and C4 dropped its own and the diagonal's product with them (`006b0bd0-2597`, `d2229d78-59be`, `9f7b988c-2fdb`, `063368e0-78ec`). That day the curator had ruled that the interpreter's speed decides nothing (`6620d095-7f3f`).
- Points: 4. Text only: none.
- Phases 13 and 19, map `282b1272-05a6.3`. **Episodes: two in part.** `09-19-decisions-without-a-yes` cites these messages for the change of the library and doesn't name the diagonal. `09-24-diagonal-third-way` tells the diagonal's side.

**3. 24 and 25 September: the re-approval, the override, the rules.** Part 1 above. On 26 and 29 September it was only named as an example (`1afa2d04-11dc`, `70b2a7b2-119e`, `6e6f9375-777b`).
- Points: 31 messages, four of which don't hold the word. Text only: 1, and `1afa2d04-11dc` of the 26th.
- Phases 20 and 22, and four of the map's chains: `127f58b8-ad4f.1`, `6c2d6300-c228.1`, `1988df4b-bfb1.1`, `56c84274-2880.1`. **Episodes:** `09-24-diagonal-third-way`, which joins the choice for `Diag` with the rules for briefs and their trial on the specification. `09-21-reapproval-one-by-one` has the diagonal as one of its cases. `09-23-time-from-feel` cites one message for something else.

**4. 16 October: the curator learns what a ring is, and asks about their diagonal.**
- Set off by the question whether algebra can be stated in types. "In our micro GPT example, we have implemented, I believe, what was it, a diagonal matrix or something like that" (`8f876d13-396c`). Diagonals as a ring, square matrices and an identity matrix were parked with the algebra work (`87f5b6db-c642`, `3f304199-0fd0`, `7b1358a3-b589`).
- Points: 4. Text only: none.
- Phases 50 and 51, map `c6e23b6e-3fb4.4`. **Episode: none.**

**5. 20 to 29 October: the sentences on it in the record.**
- On the 20th it is one argument on element types (`5991ebcf-a021`). On the 21st the curator kept the sentence that a read-only matrix is wanted (`ecaa21a8-b17a`, without the word). It became a gap to file (`8ad5e56f-5505`). On the 29th they had another sentence, that they had to find the override themselves, struck from the entry on extending the library: "It is not actionable" (`9657e246-bbdf`, `4a3c6dbc-6a78`).
- Points: 6. Text only: none. The messages of the 21st come only by "P-88" and "ReadableArray2".
- Phases 51, 54, 56, 57, 60 and 61, map `e7c84fe7-3117.1` and `9657e246-bbdf.1`. **Episodes: four, each on another matter:** `10-20-provenance-audit`, `10-20-review-queue`, `10-22-drafts-shown-unsorted`, `10-28-findings-by-home`. None names the diagonal.

**6. 30 November to 12 December: the compiled program.** This may be the time that the curator remembers, but no message of theirs then has the word.
- `diag` is one of the 32 helpers that didn't run compiled (`6960f1c7-ab36`). C5 built the diagonal as a full matrix, against the decision (`cfcd47a7-17c1`), so its next version was told that "The diagonal keeps its own product" (`0d3899e0-9c64`). It is one of the test programs that didn't move (`b1b813ff-68b4`), and an argument against a product written in Java, since "the vocabulary's diagonal, gets nothing" (`bf011934-d80f`).
- Points: 3. Text only: 3 (`6960f1c7-ab36`, `7e18487c-7e32`, `b1b813ff-68b4`).
- Phases 73, 78, 87 and 88. **Episodes: none on the diagonal.** `11-30-coordinator-without-skills`, `12-08-report-file-refusal`, `12-08-stale-rows-and-walls` and `12-12-keyed-fast-path` cite these messages for other things.
- The 24 September talk also speaks of the compiled program, that it "would do the same zero multiplications" (`40222faf-cd95`).

**7. 28 December: one line of upkeep.** P-88's reason now points to F-157, since the ledger row it cited was closed (`aa51b9fb-69a1`). Point: 1. Phase 108. Episode `12-28-what-a-gap-is` cites the message for the ledger.

**8. 31 December: the talk about the episode.** Five messages from `376e6f32-8c7d` to `a9b05a8f-5b85`. No reader has marked them yet.

**The batches.** No batch changed `Diag`. The two commits, `8590d7a9e` and `405a31b0e`, are changes of our own programs, and `batches.py` says of both "no rung landed with" it. The library's half of 19 September is there as `09-19/-`. `batches.py --list diagonal` finds one rung, `13b/bound`, and that is another diagonal (below). `--file FlatArrays.fss` gives four rungs, none on `Diag`.

## 3. How good the word is as a handle

Searched on 31 December with word boundaries, `diag`, `diagonal(s)` and `off-diagonal`, over 17,845 messages and 62,655 points, then by other names: "scale rows", "row 39", `mul`, P-88, `ReadableArray2`, "third way", the two commits.

- **66 messages hold the word. The marks reach 55, and 51 are in both.** Together that is 70.
- **What the annotations found alone: 4 messages,** all of 24 and 25 September, by their topic or their gloss. One is the curator's "why the fuck did I have to invent this solution?" (`6c2d6300-c228`). The others are `19f314dd-6424`, `0f50e99a-1181` and `191441f3-8afe`. The topic "diagonal matrix, its product and the mul override" has 61 points, all of these two days, so it is a door to time 3 and to no other.
- **What only the text found: 15 messages.** Five are of today and not marked yet. Of the other ten, seven are lists in which `diag` is one name of many. Their gloss tells the list's point and not its members. Without them the word's first appearances on 14 September would be missing, and its state in the compiled program.
- **What both missed.** In the two stretches of time 3, 25 of 52 messages don't hold the word, and the marks bring back four. "Yes, write the three into the protocol" is among the lost, and so are the second reply on the rules (`2584127e-2f8f`) and "record that". So the word finds the trouble, and the rules only by reading on. Outside of these days, "scale rows" (`e92bfa80-fec0`), the explanation of views (`f08862f3-e2f3`) and P-88 (`ecaa21a8-b17a`, `b207b289-a84e`) came by other names.
- **What it brings that is foreign.** One message: on 30 August "off-diagonals" is a fault of the library, which fills a matrix with the whole number 0 (`fb69ab9e-3a78`), repaired in `13b/bound`. Three more use the diagonal only as an example. As bare letters, `diag` is poor: 131 messages, half of them "diagnosis" and "diagram", and `marks.py --about diag` prints 186 lines where `'\b[Dd]iag(onal\w*)?\b'` prints 118.
- **What it doesn't tell** is where one matter ends. All eight times are about the same object, and they are at least four matters: how to declare it, how we look for solutions, what the record says of it, and what the algebra could be.

So the word is a good handle for the times, and a poor one for what followed from them. It works because it is rare and names a thing. What worked was three steps: the word in the points and in the text, the days with many finds read whole, and then the other names that turn up there, such as row 39 and P-88.

**Of the eight times, one has an episode of its own (3),** and that one holds two matters and a trial of a third. Time 2 is told in two episodes in part. Times 1, 4 and 6 have none, and the microGPT work before 15 September has none by design (`../README.md`). Times 5 and 7 lie in episodes on the record. `episode.py --list` finds the word in one first line, and a search of the files in two.
