# The days themselves: finding what is already on file, 20 and 21 September 2026

(Written before the account was opened. All times are UTC.)

**What brought it up.** On 20 September the curator was reading through a long backlog while the coordinator held. An adversarial review of the design for compiled arrays had just been started on the curator's word (2700c6ab). In the folder `explorations/reviews/` the curator noticed `nat-checking-plan.md`, a plan for teaching the type checker about sizes, and hoped that the reviewer had it (d03fa6ff, 14:19). It did not. The coordinator had briefed from the design document and the code, and now sent the plan and its sibling after the running worker (f037003a). The curator called this a failure mode: we make studies and then cannot find our own knowledge, "we do not know what we already know", and it needs an answer at the level of a skill or of the coordinator (867914f5).

**What was planned.** The coordinator said that `coordinator/INDEX.md`, one line per note, is kept by hand, and that the two plans had never been entered. It put a fix in two parts on its list: a script that checks the index, and a sentence in every brief for a plan or a review that sends the worker to the index and to `reviews/` first (52938544). The curator then suspected that `explorations/` holds several parallel patterns for the same job, and asked for an inventory as preparation for one cleanup by `git mv` (0a8e286f).

**What came of that.** A worker delivered it in eleven minutes (commit 29a8278774). `explorations-inventory.md` finds eight jobs done in two or three places, proposes nine rules and ten moves, and counts 139 citations that would break. `check-index.sh` found 42 of 118 notes without a line. The coordinator mentioned the landing in one closing sentence of a message about something else (7d1517c4). It gave no number and did not fill the 42 gaps. In its proposed order of work, the index check and the cleanup came fifth of seven (36c9422f). In the evening both went into the held list, for after the compaction (050ae4f4c0, points 7 and 8).

**The second failure, the same night.** The session booted again at 23:25. It read the held list, but the calls of that boot show no reading of INDEX.md, although the README has it in the boot order. At 00:39 it told the curator that nobody had yet looked inside the checker to see how big the work on sizes is, and proposed four workers, one of them for that question (20aae468). The curator asked whether it knew of the documents with `nat-` in their names (fed1cf37). It then read the plan: 677 lines, with the answer in it, about 24 functions in 5 Scala files, 200 to 300 lines. It admitted that it had booted from summaries and never opened the design documents (47ef656f). It would still have been right to say that nobody had built the change.

At 01:14 the curator asked why the map is not used to read context on demand, whether it is out of date again, and whether its refresher was put off. The answer to our problems, the curator said, is consolidating and organizing the knowledge, not running around; more workers are fine if they don't repeat what is on record; and trust is lost when "nobody priced" is said of something already priced (e69aa7fe).

**The answer.** The coordinator separated the two: the map of the source was sound, the index was the broken piece, with 48 notes missing by now. It said that it had not searched the index, and that searching would not have helped (9d813fe8). A worker wrote the 48 lines in under five minutes and mended two dead paths (2c837b175b, 8fd686b2). On the evening of the 21st the coordinator ran the check as it recorded new reports, and twice reported nothing missing (3a40535d, 02514bbc).

**What the coordinator's explanation leaves out.** The missing line was not the whole cause. Point 7 of the held list, which it had read whole 74 minutes before the false sentence, names `reviews/nat-checking-plan.md` as that day's failure. So it had the path in hand and did not open it. A listing of file names would also have found the plan, and that is how the curator found it.

**What stayed open.** The check was to become a gate before any brief goes out. In the tree of the 21st no protocol, README or workflow script names it; it ran because the coordinator remembered it. I found no place where the sentence for briefs was written down either, apart from the held list. The cleanup waited for the curator to read the inventory. The larger consolidation was promised as a session of its own after the post-mortem. Three days later, on the 24th, the coordinator again skipped the index at boot, and offered a cleanup without citing the inventory (434d9474).

**What I would tell a successor.** Before you say that something is not known, or send a worker to find it out, search the index and also the file names, and open what your own list names. Write the index line in the commit that brings the note. When a check finds gaps, fill them at once: 42 lines were known to be missing at 14:34 and were written eleven hours later, after the second failure.

# The account held against the days

I checked the account's claims at their sources: the briefs of the workers of both days, the calls of the boot, INDEX as it stood at each commit, and the messages it cites. I found nothing false that would mislead a reader. My own page is the weaker one in several places.

**What it lacks, weightiest first.**

1. **The boot that came before the false sentence did not read INDEX.** The README has INDEX in the boot order, and the coordinator had said before the compaction that the boot would read it (17d5f2ab). The calls of 23:25 show the protocol, FACTS, POSITIONS, the held list, the handover and parts of PLAN.md and the judgement, but not INDEX. INDEX was first opened in that session at 01:16, after the curator's question. The account only repeats the coordinator's own words, that it "had not searched there". For the one who was not there this hides a second, separate fault: a step of the boot was left out and nobody noticed. The same step was left out again on 24 September (fc505129, 434d9474). One sentence in `cause` would do.
2. **What it cost with the curator.** The curator said that the coordinator loses trust when it states with confidence that nobody has priced something which was priced (e69aa7fe), and shortly before had told it to stop launching and explain (fed1cf37). The account keeps the refused go and the wish for order, and drops the trust. Somebody who was there remembers that night by it, and for a successor it says how heavy a false "nobody has" weighs.
3. **The cheapest remedy is not said.** The curator found the plan twice by its file name: once by looking into the folder, once by remembering `nat-`. The coordinator then found it with one listing of the files (call b4bd79e8). The account says that against the second fault "helps only to open the named document". A search of the file names before the words "nobody has" would have helped too, and it works even where INDEX has a gap.

**What it has wrong.** Only that "only", see point 3.

**What is not of these days' matter.** Nothing that should go. The birth of INDEX on 15 September is needed, and it is right (cc1dd66a49).

**What it has better than my page.**

- The reviewer had opened the plan at 14:01, before the curator asked at 14:19, because the design under review cites it four times. My page tells it as if the plan had reached the reviewer only through the coordinator. The account is right.
- The six notes that landed without a line between the two counts, and why: their briefs had not asked for one. I checked the briefs, and it holds. This is the most useful finding for somebody who writes briefs.
- The cause is told more fully. I had only the held list. The account also has the message of 18:27 that gave the curator the plan's path, the lines of PLAN.md read at the boot, and the worker's report passed on 46 minutes before the false sentence.
- I wrote that I found no place where the sentence to search INDEX was written down. It stood in four briefs of these days, as the account says, and in no rule.
- The limit of the script: the trace of the checker's errors lies in `perf-probes/`, had no line, and the count was still zero. My page takes the zero at its word.

**Would somebody who was there find the days again?** Yes. The plan in the folder, the inventory, the refused go, the documents with `nat-` in their names and the 48 lines are all there, in order and with their reasons. The sharpness of the night is missing.

**What would somebody with the like work do differently because of it?** They would open a document that their own notes name before they say that something has not been done, or ask for a worker to do it. They would ask in each brief for the line in INDEX. They would not take a count of zero for proof that every report can be found. They would not learn that the boot had skipped INDEX, and so would not check their own boot for it.

**Grade: 4.** It is true, it goes deeper than the talk did, and it can be used. Points 1 and 2 are worth a sentence each.

**What in its build brought the shortfall about.** The account follows the messages and the workers closely, and takes the coordinator's word for what the coordinator itself did. Where it tested that word against the calls, for the plan, it found the real cause. It did not test the words "had not searched there" in the same way. The curator's reproach fell out because `course` keeps from that message only what led to an action.
