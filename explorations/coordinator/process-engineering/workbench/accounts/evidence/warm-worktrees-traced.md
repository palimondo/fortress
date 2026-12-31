<!-- What was tried between 18 August and 2 October 2026 to give a second checkout of the repository a finished build or filled caches, traced through the calls of all sessions and workers and through git, on 31 December 2026: each attempt with its IDs, what it did, what came of it and who read of it; where was searched; and where the episode 10-02-shared-base-build differs. -->

# A second checkout with a finished build, traced through August and September

The question, from the curator's doubt on the episode `10-02-shared-base-build`: was this already tried in September, with difficulty? The parts 1 to 4 were written from the calls, the talk and git. The earlier study (`cache-sharing.md`, 3 October) was read first, as a list of leads, and its claims were looked up again where this file repeats them. The episode was opened last (part 5).

**The answer.** Yes. The caches were copied into seven other checkouts between 28 August and 8 September. The copies did not serve, and nobody noticed. The compiled build was copied into every batch worktree from 17 to 30 September, and it saved less than was believed. On 17 September a review explained why copied caches do not serve, and the coordinator turned that into "at all". What was new on 2 October is the renaming.

**build**
: The compiled Java and Scala classes, `ProjectFortress/build`, 40 MB. `ant compileAll` makes it.

**caches**
: What Fortress keeps of its own library, `default_repository/caches`: parsed trees for the interpreter (walk), analysed trees and jars for the compiler. In those months a file's name held a hash of the full path of its source, and it counted only if it was not older than that source.

Times are UTC. IDs are those of the transcripts. "Old session" is `bdff267d`, whose raw transcript lies on `origin/transcripts` only.

## 1. The attempts in order

| | When | What was given to the second checkout | Came to an end? |
|---|---|---|---|
| A | 27 Aug | the main folder itself, for workers that only write probes | yes, it became the practice |
| B | 28 Aug to 8 Sep | build and caches, plainly copied, seven times | build served, caches did not, unnoticed |
| C | 17 Sep, 15:44 | a probe of the caches | killed after 56 seconds, never started again |
| D | 17 Sep, 16:12 | build by link, then by copy; empty caches, timed | yes: link refused, copy kept, warm caches declared impossible |
| E | 17 to 30 Sep | build copied, caches left cold, in every batch | yes, dropped on 30 Sep |
| F | 22 to 30 Sep | second homes for the old code, inside a worker's tree | yes, each made anew by its worker |
| G | 19 to 28 Sep | a built tree run with a private copy of its own caches | yes, it worked, and was not taken up |
| H | 2 Oct | build and caches copied, renamed and dated | yes, `seed-worktree.sh`, used by batch 9 the same evening |

### A. The main folder itself, 27 August

- **Wish:** the curator, 17:52, `457b5a13-c941`: "Please tell me that all these workers are not rebuilding the Fortress form source [...] each time".
- **Answer:** the coordinator (Fable), `f360eae1-8f6c`: they were. Workers that only write probes can use the main folder and its warm caches. Workers that change sources "can start warm by copying `ProjectFortress/build` and `default_repository/caches`". Nothing was measured for that second half.
- **Done:** a message to the running worker (`09ebb291-5c3f`). It came too late, since that worker had built already (`3e8ec3cf-9eac`).
- **After it:** later probe workers were pointed at the main folder (`0fad6461-191a`, 8 September). It works for one tree and one version of the code.

### B. Build and caches plainly copied, 28 August to 8 September

By the coordinator's briefs ("BUILD SHORTCUT (do NOT run ant)", `2e50a56e-79f6`), on the curator's question of 27 August. The command was `cp -r` of `build` and of the whole `default_repository`.

| When | Who | The copy | First run | Later runs |
|---|---|---|---|---|
| 28 Aug 00:33 | `a20efd0b08c992c65`, Opus | `03839046-06af` | 16 s (`6f2ff0b3-154f`) | 5 to 6 s |
| 30 Aug 06:06 | `a57c5c713053ca19b`, Opus | `91d7dfcd-8655` | 21 s (`8b622a2f-807a`) | 5 to 6 s |
| 30 Aug 07:15 | `a70fb43e2a8469d40`, Opus | `4e414c10-c9bb` | 18 s (`0d7eb5f2-f00b`) | 5 s |
| 30 Aug 08:44 | `a03b77f222b9f971f`, Opus | `a09df5aa-ab81` | 19 s (`54d4aaa7-ede7`) | 5 s |
| 8 Sep 15:58 | `a5ec78abb36fffef0`, the first blinded run, stopped by the curator (`6bf16762-75ae`) | `7060c44c-3f78` | 19 s (`01d9938d-434e`) | none |
| 8 Sep 16:40 | the coordinator, trying the setup script for the blinded container | `f36c248c-c4e1` | 17 s | none |
| 8 Sep 16:56 | `a6ad2bea3bd03e8b7`, Fable | `d3cdec76-76af` | 16.4 s (`99a77bc4-f807`) | 3 s |

- **What worked:** the build. Nobody had to run `ant`, which took 45 to 90 seconds.
- **What did not:** the caches. Two controls show it. `a57c5c71` emptied its caches later, and a run then took 17 to 18 s (`07d3e521-d5bf`, `e95c5720-5297`), the same as its first run on the copied ones. In the blinded container the setup script's warming run took 13 s with no caches (`da97d724-1822`) and 3 s with caches made in place (`2deb2be5-1a46`), against 17 s on the copied ones.
- **Why:** the names of the files held the hash of the old path. This is inferred from the times and from the code of those days. No call listed the caches of these worktrees after the first run.
- **Who noticed:** nobody. The last worker even wrote "First run 16.4 s (library cache build)" into its report (`26cd3146-8d69`), and gave it back so (`792cda97-0c0b`). The caches had been copied in to spare just that.
- **Where it stands written:** the recipe stood in the briefs. In git it stands only in the first text of the blinded run's brief (`da4c0ba5ce`; on `main` still, `explorations/experiment/WORKER_BRIEF_FABLE.md:44-45`; the branch `blinded-fable` dropped it four minutes later, `0f4b99fcc9`). No file recorded that it did not work. The study of 3 October found the recipe and left open whether the first runs were slow.

The interpreter alone ran in these worktrees. So the cost was some 13 seconds a worktree, too little to be seen. The compiler's library takes 145.

### C. The probe of the caches, 17 September

- **Wish:** the curator, 15:27, `e0b259e8-71fb`: "we have work trees and we have devised a technique for uh, reusing the cached library [...] We, we used that during the modernization, if, if I'm not mistaken." And 15:41, `6218c6dc-d005`: "Send the worker on the cash probe".
- **Ordered:** 15:44, `7be7c9a9-a37d`, Opus worker `ab83ff9256f83e8ac`. The brief asks what makes a cache entry stale, and not how a worktree gets a warm cache.
- **What became of it:** it read code until 15:45:49 (`896a422a-4748`) and was cut off six seconds later. The coordinator said it was running (`48e16ab3-3f0b`, `7f12a1a7-6740`) and at 17:16 that it was dead (`8ebeb2a6-bf22`). It was not started again. Its report, `cache-invalidation.md`, was never written.

### D. The review of the batch plan, 17 September

- **By whom:** Opus worker `a3b4681453d460409`, for the coordinator, who had guessed: "the fix is probably seeding a worktree by copying a built tree" (`98a6d8c9-aabb`). The curator to that: "Duh!" (`850e7deb-f2d7`).
- **Done:** a shared clone at another path (`bab2a351-8f26`). The build given by a link (`63c545f6-1864`): Fortress then took the main tree for its home and read its library. The build given by a copy (`0866a3ad-0b53`): 1 second, and it stood alone. With empty caches, the compiler's library took 145 s.
- **Not done:** no cache was copied into the clone, and none was renamed.
- **Written:** `batched-climb-review.md`, finding 2 (`e93b20efb2`): cold "whatever is copied into it". The coordinator to the curator: "A worktree cannot be given a warm cache — at all." (`48e16ab3-3f0b`). Then in the plan (`3cbcfffb6f`), in INDEX, and in the batch script (`4aae6fdf5e`, `cb242a2d8c`): "cannot be warmed from the main tree".
- **Who read it:** every rung worker, through the script's prefix. 54 agents had some part of the review in hand (`workbench.py --touched`, all months).

The review measured the very thing that had gone wrong in B. Nobody joined the two, as the study of 3 October also found.

### E. The build copied, the caches cold, 17 to 30 September

- **By whom:** the coordinator, with `git worktree add` and `cp -a ProjectFortress/build`, before each launch. In batch 3 and in 7b the rung workers did it themselves.
- **The first time:** 17 September 19:19, `c2200d61-9279`, two worktrees. That run was lost with its container.
- **At the curator's wish:** 18 September 22:54, `1d5da440-465f`: "Prepare the scene (maybe warm up the fortress cache, etc.)". The coordinator built the main tree and copied the build (`a2c9760d-f377`), and reported "the warm build copied in" (`8b0553af-c585`). The caches of both worktrees were empty, which it did not say.
- **Each batch after it:** `8b1f0b84-fc41`, `b4895e08-b987`, `c1377e12-447c`, `cd6c29d8-0321`, `376b8ee5-83e0`, `904b7044-8c37`, `286bb594-6d01`, `12783bdd-12e1`, `c51bc560-f871`, `4fffd95b-e4c3`, `2fead39f-784c`, `3009d64c-415b`, `788d9548-8814`, `6c49cfbf-3c70`, `f068dd01-bff3`. Workers with a probe did the same, as in `ef5e99be-9691`, `66157ff0-bdad`, `a0bf34f9-3ce3`.
- **What it saved:** the wait for whoever ran without building. But rung workers often ran `ant compileAll` first, and then javac compiled everything again. In five worktrees with a fresh copy, the first `ant compileAll` compiled 1,800 to 1,807 Java files (`0347744a-d111`, `b90123fe-e7d1`, `34ea67f2-dd7f`, `35cd7ba4-22d2`, `b0eebd45-c3f1`), as many as a build from nothing (1,807, `b4cb210f-d425`). The checkout had dated the sources newer than the copied classes. The note beside the recipe, "javac incremental" (`remote-container.md`), was wrong for the first build. This was found on 3 October (`5b0a82d97e`), and there for the generated files only.
- **The library:** built cold in each worktree, for example 143 s in `/home/user/fortress-r2` (`c8fe5259-d2a2`).
- **Its end:** 30 September. The curator asked, 11:38, `ebe7a100-7df7`: "for each worker that you prepared also a copy of the fortress cache for each of them or am I mixing unrelated things". The coordinator (Opus): "the idea was tried", a worktree "can't reuse the main tree's cache" (`8896587f-891f`). The copy of the build went too: "cannot take either from the main tree" (`f409c80ceb`). So batch 8, on 2 October, built all from nothing.

### F. Second homes for the old code, 22 to 30 September

A worker or a skeptic wanted the old library beside the new one. It made a folder in its worktree's `tmp/`: the old sources, and links to its own build, or a copy of it. Nobody ordered this.

- **The folders:** `prehome` (`a3ff79c3-4d84`, 22 September), `basehome` (`7765f9f1-df24`, 26 September), `basetree`, a real worktree (`ad2c2d5b-ab0d`, `7987ecea-9451`, 27 September), `basefull` (`3a41825b-c92e`), `mhome` (`b036019c-535b`), `skbase` (`77288213-6217`), a `basehome` with a build of the old code (`8735f489-267b`), and `varhome` (`335bfddb-6dc4`, 30 September). Homes with a build of their own were made by `snapshot.sh` (`fbb1bc41-ede5`, `04ea6513-373b`, `a2d84d82-9353`) and in `badc9249-7197`.
- **What worked:** walk and the measuring scripts ran on the old library with no `ant`.
- **What went wrong:** the link of D. Without `FORTRESS_AUTOHOME`, Fortress read the library of the new tree. On 27 September a whole base pass was run that way, and was seen by its failures, deleted and run again (`93cfa25d-0093`, `68084d51-901e`). The same was found anew on 26 September (`61210975-5301`) and on 29 September twice (`191bbd75-29d8`; `8439eefd-7c4b`).
- **The caches:** empty at the start each time, so the library was built or parsed anew (`07907836-8291`).
- **Written:** in the reports of the rungs `rung-shift-count` and `rung-tabulate`, and in no shared place. `snapshot.sh`, `homes.sh` and `prehome.sh` were deleted on 29 and 30 September with the batches' scratch (`9269f7bd28`, `ab067d9b6f`, `84aef6a4f7`).

One worker kept the old build and the old caches of its own tree as `tmp/build-base` and `tmp/caches-base` (`1e80e29b-956b`, 28 September) and ran the old code from them, warm (`78e76c6a-dc51`). The path was the same, so the names fitted.

### G. A built tree, run with a private copy of its caches, 19 to 28 September

- **The main tree:** `ad0984a5-d989` and `23145438-0b38` (19 September), `ad14b9df-5c69` (23 September).
- **A rung's finished worktree:** 28 September. The coordinator sent an Opus and then a Fable worker to `/home/user/fortress-intprose` "with `FORTRESS_HOME` set to it and a private cache directory", because a batch was changing the main tree (`e946cf6b-85dd`, `8b8d9474-f34a`). Both copied its caches (`dfee05c5-da21`, `94a9ac1d-8ec6`). In the second, the copy, a walk, a compile and a run took 16 seconds together.
- **What it is:** the way in which old code is run today, by `old-fortress.sh`. No path changes, so nothing has to be renamed.
- **What became of it:** nothing. It stood in two launch prompts and two scripts. The two engineers of the blinded test found it again on 3 October, and it was then built (`5b0a82d97e`).

The gate used the same from batch 2 on, inside one tree: it copied the main tree's caches for its ladder stage. The brief says that the copy "is valid here and only here".

### H. Copied, renamed and dated, 2 October

- **Wish:** the curator, 19:27, `fbc4de1e-9197`: "can't we devise some mechanical script that copies the cache and adjusts whatever has the path built in". And 19:50, `0e7a05a9-48b6`.
- **Done:** Opus worker `ab49c85b3478b4dec`, 20:33 to 21:05, launch `8670eaee-3c84`. The first base build took 194 s (`2d6422b3-53fc`), the first copy 2 seconds (`a1fea2cf-a7d4`).
- **What failed on the way:** in the first trial the date, cut to the second, fell 0.85 s before the last source. That would have made the whole cache stale (`744dc8e2-4ffb`).
- **Result:** the library's compile on the copy took 0.7 to 2.8 s for each part and wrote nothing anew (`192b3cfe-8c5c`).
- **Written:** `seed-worktree.sh` and `build-cache-exploration.md` (`fc81949e82`), the batch script (`c5d3bd401a`), POSITIONS (`7266ed23c4`). Read at once by the script's worker, the planner and the reviewer of batch 9.
- **First use:** `/home/user/fortress-base9`, batch 9, launched 21:38 (`ba68ad4a-0167`). Four worktrees and four copies for the old code by 23:29, 2 to 3 s each (`2e368e1b-79c8`, `78867134-875b`, `6bc896fa-07d5`, `ecc65e6d-fcf7` and `90c2eb49-afe7`, `28aae283-c069`, `37f4caa9-8466`, `60a5e329-c946`).

What followed on 3 October (the blinded test, the dates of the sources, `old-fortress.sh`) lies outside the span.

## 2. Near it, and not it

- 21 August: a scout wrote that a warmed cache for each part of the test suite is cheap to copy (`fafc85b1-ebac`). Built was another thing: one wipe less (`4b1e500ca9`), then an empty private cache for each part. All in one tree.
- 22 and 23 August: `/home/user/fortress-spike` and `/home/user/fortress-clean` were second checkouts, and were built from nothing. No copy was found.
- 14 September: a worktree at an old commit, for its sources only (`90d6af82-82b7`).
- 2 October 10:44: `batch8-base`, a worktree at batch 8's base, built from nothing for one measurement (`2d85c756-c2d6`). No rung was given a copy of it.

## 3. What the curator may remember

- He is right about the attempt and about the difficulty. He was told of the second on 17 and on 30 September. That the copies of B had failed, he was never told, since nobody knew.
- "The technique that we used during the modernization" fits A and B of 27 and 28 August best. In the modernization itself only the test suite's caches were worked on. This is inferred.
- "We just lost the map": no message about a lost map was found. One file fits the words, `default_repository/caches/global.map`. It was tracked, and each wipe of the caches and each `ant compileAll` deleted it. The coordinator told him so on 18 September (`8b0553af-c585`), and it was mended by hand until 4 October (`6e29077076`). This is a guess.

## 4. Where was searched

- **Calls and texts:** every tool call, its result and every message from 18 August to 3 October. 698 transcripts of the branch `transcripts-blinded` and the 178 of `origin/transcripts`, which the first one lacks. `origin/transcripts-probes` was only sampled: it begins on 8 October.
- **By the call:** `cp`, `rsync`, `ln`, `tar`, `mv`, `git clone`, `git archive` and `git worktree add` together with `build`, `caches` or `default_repository`; `FORTRESS_AUTOHOME`; `seed-worktree`; every launch prompt with `cp`, `warm`, `seed`, `cache`, `already built` or `145 s`.
- **By the word, in the talk:** cache, cash, warm, worktree, rebuild, clean build, built tree, seed, copy. In the marks: worktree, warm cache, cached library, base build. The phases gave next to nothing for these words.
- **In git, all branches:** messages with worktree, warm, seed, prebuilt; changes with `cp` and `build`; the sentences "cannot be warmed", "cannot take either", "whatever is copied into it", "BUILD SHORTCUT"; deleted files named snapshot, seed, home or setup.

Not found:

- the workers of the eight-rung climb of 17 September (`wf_73833dfb-d25`) and of the first batch run (`wf_42d1573f-f85`): their transcripts are on no branch. The first one worked in a single tree, by the earlier study;
- any attempt before 2 October to rename a cache file, or to rewrite a path inside one;
- any message that says the copied caches of B did not serve;
- a copy hidden in a script that another script wrote would have escaped this search.

## 5. The episode `10-02-shared-base-build`, held against this

What it says of 17 September, of 30 September and of the engineering agrees with the calls.

What differs:

1. **"Rebuilt by each worker for two weeks"** is true of the library's caches. The build was copied into the worktrees all that time (E), until 30 September. The episode does not mention it.
2. **"Nobody had copied a cache and renamed its files"** is true of both together. But caches had been copied, seven times, and it had not served (B). A reader takes from the sentence that it was never tried.
3. **"It was tried"**, the coordinator's word of 30 September, is told as an answer from the record alone. It was truer than the coordinator knew.
4. **`not_taken`, the link:** it was refused on 17 September and then used all the same from 22 September on, for the old code, with a wrong base pass on 27 September (F).
5. **The private copy of the caches** for old code is told as a find of the two engineers. Workers had done it since 19 September, on 28 September with another worktree (G).
6. **"Who had called it impossible"** names `a050c1062f45dc28a`, the worker that found out who it was. The reviewer who wrote it is `a3b4681453d460409`. The line can be read the wrong way.

What it lacks:

1. The recipe of 27 August and its seven uses. It is the start of the matter, and its lesson is another one: nobody timed the first run, although a worker wrote the time down.
2. That the copied build did not spare javac its work, because of the dates. The dates are half of the solution, and they had already spoiled the first half in September.
3. The end of 30 September: a wrong sentence did not only stay, it grew, and took away the copy that worked.
4. The curator's order of 18 September to warm the cache, and the report that said "warm" and left the empty caches out.
5. That the trap of the link was found five times, because its way out, `FORTRESS_AUTOHOME`, stood in one review, the plan and single reports, and in no brief that was found. The batch script forbade the link only from 30 September on (`f409c80ceb`).
