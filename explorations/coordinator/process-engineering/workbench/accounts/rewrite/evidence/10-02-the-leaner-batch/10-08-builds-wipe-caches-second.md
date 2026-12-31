# What the build and the test scripts do with the caches of compiled Fortress code, 8 to 10 October 2026

## The days, before the account was opened

**What brought it up.** On 8 October the curator was reviewing the skill's page on running tests and stopped at the word "track": what is it, and why does each track have its own caches (85d98b30, 15:24)? The coordinator explained that the revival had split the suites into parallel JVMs in August, and that each starts from an empty cache and compiles the library again (eed7839b, f09bda92). The curator asked whether warm caches could speed this up (88419e6f). The coordinator thought so, but put it off until the batch redesign, with nothing before batch 11 (4653f0ff). The curator rejected the delay: "If we are wasteful in the harness one, we will redo it before we start batch 11" (fa6d5c76). They also pointed out that the size of the waste could be read from the transcripts of the last batches, without a new run (57670685).

**What the count said.** In batches 8 to 10, 120 test runs started with an empty cache, about 248 minutes of wall time summed over agents. `harness-one.sh` made 98 of them, 50 minutes. `junit.sh`, contrary to what had been assumed, uses the tree's shared cache (b5e03654; `harness-cache-cost.md`).

**The turn.** At "Before a suite, run ant compileAll" the curator asked why the skill gives complicated instructions where the runner should behave as expected. A clean build should be an option, and "it should not be acceptable to have to rely on cleaning everything before anything can be run" (db7e650c, 16:42). The coordinator then named the cause: every `ant compileAll` deleted the whole Fortress cache, by the team's own dependency on `cleanCache`, and the suites built nothing, so they could test stale classes. The probable reason for the wipe, by reading only: Fortress compared an entry with the dates of its Fortress sources and never with the compiler that made it. It proposed four changes: suites that build first, a wipe only when the implementation changed, a clean build as an option, warm starts (f87972b4). The curator agreed (93d690b3).

**In between.** The container was lost (39ac8ceb, 17:07). The skill's page was meanwhile rewritten to describe the old behaviour. The suites turned out to pass at four threads, and the curator had them pinned at four (866be7a7). One worker did the build work from 18:20 to 19:50 (brief and report of a994ab7b779358b74).

**What came of it** (`4e0f34421`, `840368f92`; `build-efficiency.md`; told in f7d948c5, 19:55):
- `ant compileAll` keeps the caches only if a hash of the built implementation equals the one that filled them. With nothing changed it takes 4 s and not 20 s. Any change of the implementation still deletes them. A finer rule would need a proof for each cache, and there was none.
- The test targets build first. `harness-one.sh` keeps its cache between calls, keyed on the build and on the library's sources: 17.6 s cold, 2.9 s warm.
- `env.sh` no longer deletes the parser folders of a live run, and `junit.sh` no longer calls it.
- Tracks and shards still start empty. Reusing a whole earlier run would halve both suites, but it can test a library edit against the old library jars without a warning, since compiling a program did not rebuild a library component that was in the cache. The safe form, the library alone, saves about 20 s and 13 s.
- FACTS had said that Fortress itself clears the jars after a rebuild of the compiler. No such code exists; it was `cleanCache`. FACTS was corrected.
- At four threads one test overflowed its stack in 8 of 12 runs when the calling shell set no `JAVA_FLAGS`. The flags are pinned, and the defect is row 640.

**What stayed open.** A cold reader found that a suite's own build now empties the tree's caches after a Java edit, so that the next compiled run fails with what looks like a real defect. The skill was made to say so. That the build could restore the library jars itself, about two minutes, was to be brought to the curator later (5855ba7b); I found no later message in these days that does so. The skill rewrite also noted that a gate on a library-only edit now keeps the caches, and so can run its atomic programs and the ladder on old jars (`fortress-repo-rewrite-points.md`). The worker's five decisions went onto a page at their defaults; I found no ruling on them.

**The end.** The curator approved the skill's page and hoped that it would pay off in the workers' efficiency (c30fa7e5). On 10 October an Opus judgement called the build work unmeasured: a `harness-one.sh` call still took 31 s against 34 s before, a weak proxy (918f3931; `measures-judgement.md`, 2.4). It proposed one count for about 0.15M tokens.

**Since then.** Batch 44 (`7ab68ae34c`, 24 December) replaced the rule: an entry's name holds the hash of all that it was made from, no date counts, and a build empties no folder.

## The account against the days

The account tells the same story as my page, in the same order, with the same turning points. I checked its figures against the engineer's report, the count and the messages, and found none wrong. What follows is ordered by weight.

**1. It has the source of the coordinator's mistake wrong, and with it the best lesson of these days.** The account says that a filled cache "would be just as correct", that the coordinator relied on the trial with the copied worktrees, and that "for the suites the engineer later found this untrue". The engineer did not find it. It had stood in the report of that same trial since 2 October: "Compiling a program never rebuilds a library component", with the experiment that showed it (`explorations/coordinator/build-cache-exploration.md`, line 35, in commit `fc81949e82`). The engineer's report cites that place. So the coordinator quoted the favourable half of a report whose next finding contradicted the answer (4653f0ff).

The same holds for the wipe. "Only now did the coordinator read the build file for what it does" is true (the work before f87972b4 shows it), but the same report had said since 2 October that `ant compileAll` deletes the caches whole. Since 3 October it had also quoted the team's reason from the build file, and said that Fortress never checks an entry against the compiler. The project knew all of this six days before the curator had to ask for it.
- For the reader who was not there, this changes what they learn. As written, the lesson is "an engineer will find out". The true one is "open the report that you cite, and look in the record before you answer from memory".
- For the one who was there, it gives the engineer a discovery that was not theirs.

**2. It does not say that the rule it describes is gone.** `method` describes the rule of 8 October well. Since batch 44 (`7ab68ae34c`, 24 December) a build empties no folder, no date counts, and the hash is part of each entry's name. The first item under `open`, that a suite's build empties the library too, has gone with it, and so has the reason in `not_taken`. That lies outside these days, so the account is not wrong. But somebody with the like work reads it months later and could take the rule for the present one. One sentence with the commit would prevent that, if the form allows a word on what came after.

**3. The correction about the Scala compiler is told out of order.** The account says that scalac compiled every file each time and that "the coordinator had told the curator that it took only the changed ones". It stands with the engineer's measurement, as if that had shown the error. The coordinator had corrected itself to the curator at 17:32, before the engineer began, after the skill's writer had found it (2a5ad36c, which the account even lists among its sources). One clause would put this right. It matters mostly to the reader who was there.

**4. One open point is missing.** The skill rewrite of the same night noted a new gap that the change itself opened: the hash does not cover the Fortress library. After an edit of the library alone the caches now stay, so the gate's atomic runs and its ladder could run on the old library jars without a warning (`explorations/reviews/fortress-repo-rewrite-points.md`, commit `454f2bcd53`). Before, the wipe had hidden this. It is the most instructive side effect for anybody who replaces a wipe by a rule: ask what the wipe had also been protecting. My own page mentions it only in passing.

**5. The reason in `not_taken` is a little too wide.** It says that "a suite on old caches could test an edit of the library against the old library". The report shows this for the compiled path, that is, for the tracks of `testFast`. `testSystem` runs the interpreter, which did notice an edit of a library body. There the reason was that a valid cache would seldom exist, and that the safe form saves about 13 of 141 seconds.

**What it has better than mine.**
- It gives the team's reason for the wipe, which stands in the build file with the date 2009. I had written that the reason was only guessed; that was the coordinator's wording, and the file states it outright.
- It explains why no finer rule was tried, how each change was proved by the case for which it was made, and the wrong hint in the brief that the engineer refuted.
- It says that the landing message did not tell the curator that the afternoon's answer had been wrong. I had missed that, and it is true.
- It notices that the curator had been promised the edits one at a time and got them on one page.
- It explains the caches, the tracks and the two kinds of code before it uses the words, so that a stranger can follow.

Nothing in it is foreign to the topic. The four threads are named in two sentences and left to their own episode, which is right.

## Three things at the end

**Would somebody who was there find the days again?** Yes. The question about the word "track", the refusal to wait for batch 11, the hint to count in the transcripts, the demand to mend the tool and not the text, and the unanswered decisions are all there, in order. They would miss only that the record had held the answer.

**What would somebody with the like work do differently because of it?** They would mend a tool in place of writing an instruction around it. They would choose a coarse rule that is never wrong, compare content and not dates, prove each change by a case that failed before, and measure the benefit while the scripts for it still exist. They would not learn from it to look into the project's own reports first, and they could take the rule of October for today's.

**Grade: 4.** Points 1 and 3 need a few changed sentences, points 2 and 4 one added sentence each. The rest can stay.

**What in the way it is built brought this about.** The account's sources are the messages of these days, the commits and the engineer's report. All of `from` points to messages between 8 and 10 October. A fact that the project had known since 2 October therefore appears at the moment when somebody in these days said it, and the person who said it looks like its finder. Checking each "found" and "only now" against the older reports that the days themselves cite would have caught it. The fields also have no place for what became of a rule later.
