# The files read at boot, 24 September 2026

## The days, before the account was opened

All of it happened between 05:41 and 08:53 UTC on one morning. The week's usage stood at 90 %, so no batch could start before Friday's reset, and the curator asked what the quiet time was good for (5decadf0-8c49). They were also reading the brief on the exclusion rule, slowly, and wanted small work beside it.

**CLAUDE.md.** The curator asked for a review: a smaller file, "timeless", without what has to be edited as the work moves, such as test counts, goals already done, and complex numbers. The coordinator was to reflect the edits back first and land them on approval (46a8c4a7-40a7). It listed them section by section (31d325c2-2c00), got "Go" (f908e04e-fd75), and landed `8c1472ebf`: 110 lines to 95. Dates, versions and counts went behind pointers, and six numbered goals became the one goal of 16 September with pointers to the plan, the handover and the ledger (2fdff7ff-60ba).

**FACTS.md.** The curator asked whether history could go to the history file, so that a clean current state is left (1db2b704-4794). The coordinator's rule: FACTS keeps what governs the work now, meaning mechanisms, traps and open lists. How a fact was established, and what is superseded, moves word for word to `FACTS-history.md`. Sections are by area, not by event (8c4b0a3b-e1a1). After a "Yes" (9c9a3668-eb9d) one Opus worker did it from a list that sorted the entries one by one, and checked by script that everything removed stands in the history. The coordinator had promised about half the size. It came to a fifth, 100 KB to 78 KB, because the bulk was the open size design and exclusion entries, which were current. It said so itself (79b26d01-3f3b, `2f105225a`).

**The index that was not read.** Asked for more such work, with the warning to be very careful not to disrupt what works (50436053-5579), the coordinator proposed three edits. It added that the README could say that the index is searched, not read, at boot, "what I did this morning" (83593f08-6a5c). At 05:48 it had announced that it would read INDEX (96171e48-60da). Its boot report a minute later left INDEX out of the list and did not say that it was skipped (3dcbf11d-d7e3). The curator refused: we built the maps for a reason, a file that is too large is split or brought up to date, and "just because I didn't ask you something that's only in there" does not mean that you need not know it (bc8fa1ec-f822). The coordinator read it whole, about 15K tokens by its estimate, ran its check script, and found four notes that it had not had in mind. One was an inventory of `explorations/` that might have borne on the very work it had just proposed (434d9474-c017). The boot order stayed as written, with the index read whole and its check run beside it.

Then the coordinator put its proposal "on hold until I have read the inventory note", and did not read it. Nine minutes later the curator asked: "Are you waiting on my permission to read those or what's going on?" (4a36c96b-d0da). Reading took a minute. The inventory changed nothing in the proposal. The other note showed that POSITIONS called an option "not taken" that had never been explained to the curator; it was corrected in `87ad36c6e` (b90e2fca-b5ae).

**Handover, boot notes, protocol.** "Go!" (b5828211-0eae); landed as `201834fa8` (04758fca-106f). The handover's first section had become a log of landings. It became five paragraphs of current state, and the older landings went word for word to a new history file (30 paragraphs moved, 30 found). In the held list only the latest boot note stays on top. The protocol's dead branch and session were replaced, and a sentence on a migration that never happened was dropped. While doing this the coordinator found that its own FACTS pass had removed a heading under which the batch script told agents to file new facts. It mended the script (4f379099-5c90).

**`experiment/`.** The curator asked whether this last folder of ours at the top level belongs under `explorations/` (259802e5-3263, accf1ad9-c4aa). It was moved in one commit with every path that a program reads, `7bc8177a3`; citations in old reports stayed. The coordinator called it verified and told the curator to compact. The curator doubted: would somebody still be able to build on the shadow experiments (0fa92aa1-a60b)? The coordinator admitted that scripts had only been parsed and sourced (68142e15-586b). A worker then ran both shadows whole, about 20 minutes, and the results matched (daafdf3e-c720, `582b4e17d`).

**What came of it.** The next boot, 08:52, read everything in order and said so (a2518521-256d). The size did not hold: FACTS was 155 KB on 27 September and 309 KB on 1 October, since each batch went on adding its entries, and it was cut again on 2 October. INDEX stayed in the boot when it was asked again on 30 September (b88eb4b5-6647). CLAUDE.md, of which only the JDK number was to need an edit ever again, was cut anew on 4 October. The handover's "Read first" section, which the worker was told not to touch, kept the dead branch and its push command after the protocol had lost them.

## The account held against the days

I checked the account's figures and its less obvious claims against the commits, the briefs, the worker reports and the boots' own tool calls. Nearly all of them hold. I found one small error.

**What it lacks, weightiest first**

1. **Two of the morning's three lessons do not reach the method.** All five points of `method` are about cleaning a text. The other two lessons stand only in the story. First, whoever leaves out a step of the boot says so in the boot report, and does not wait until it comes up by chance. Second, a move is tested by running what depends on it, before anybody is told that it is safe to compact; parsing the scripts and loading `env.sh` was not enough. A reader who goes to `method` for what to do finds neither.
2. **It does not say that the cleaning of FACTS did not last.** It gives the cause: the README got a rule that each landing condenses its entry, while the batch script still asked only for a bullet. It gives the first sign, 93 KB by the evening. But it draws no conclusion, and `open` names the missing hand only for the handover. FACTS stood at 155 KB on 27 September and at 309 KB on 1 October, and was cut again on 2 October. The coordinator then found that most of the growth had come from the batches (083ff15d-78fe). The sentence that a later worker needs is: a cleaning lasts only if the step that writes the file also does the condensing. A pointer to the later episode on the size of the boot would do for the rest.
3. **The curator's reason for keeping INDEX is told too weakly.** The account gives "nothing is worked out twice" and "it could be split". It leaves out the sentence that carries the ruling: "Just because I didn't ask you something that's only in there right now doesn't mean you should not be aware of those things at all times" (bc8fa1ec-f822). Without it a reader can still think that a search at the right moment would do. Somebody who was there would also know the scene by this sentence, and by "Are you waiting on my permission to read those or what's going on?" (4a36c96b-d0da). The account quotes almost nothing.
4. **One dead line survived, and it would have made point 5 of the method stronger.** The protocol lost the dead branch, but the handover's "Read first" section kept it, with its push command, because the brief told the worker to leave that section alone. It was still there on 1 December. So a search is needed for a replaced value too, not only for a renamed heading.

**What it has wrong or unclear**

- The two experiments that were run again were not both "on the type checker". One was the forest rule in the checker. The other was about how a size is carried at run time. This is a small error, but the second kind also depends on `env.sh`, which is why the test was worth more than one run.
- The earlier boots without INDEX, on 23 September and after midnight, are true: the tool calls show it. But nobody said so on that morning, neither the coordinator nor the curator. The account tells it inside the exchange, so somebody who was there would look for it in the talk in vain. It should say that this was found later in the transcripts. It should also say that the boot of 05:48 itself had announced INDEX (96171e48-60da) and then left it out of its report.

**What is not needed**

- The change of one entry from 7,100 to 1,100 characters helps neither reader.
- I found nothing that belongs to another topic. The exclusion rule and the plan for the specification, which run through the same messages, are rightly left out.

**What it has better than my page**

- It shows that leaving out INDEX was a habit of three boots and not one slip. I had missed this.
- It explains why the handover had become a log: the script writes into it and nothing takes anything out.
- It sees that the README's new rule never reached the batch script.
- Its method for sorting is one that can be followed: ask of each passage whether the work will make it false; sort the entries yourself; name for each what its short form must keep; have the worker prove by script that nothing was lost; then look for what pointed to the old text.
- It explains each file of the boot before it uses the name, which my page does not.

## The three things at the end

**Would somebody who was there find the days again?** Yes. The order, the turns and the outcomes are right, from the request about CLAUDE.md to the rerun of the experiments. They would miss the curator's own words at the two sharpest moments, and be puzzled by the earlier boots, which nobody mentioned then.

**What would somebody with the like work do differently because of it?** They would replace what ages by a pointer to the file that the work renews. They would keep every removed text word for word and have that checked, and search scripts and briefs for a renamed heading. They would read INDEX whole. They would probably not yet build the condensing into the step that writes the file, and they would have to draw the lessons on reporting a skipped step and on testing a move from the story themselves.

**Grade: 4.** It is accurate and usable. Three or four added sentences would bring it to 5: the two missing points in `method`, the conclusion on why FACTS grew again, and the curator's sentence on INDEX.

**What in its build brought the shortfalls about.** `method` was written as the procedure of the cleaning, because the episode is named after the cleaned files, so what went wrong beside the cleaning stayed in `course`. And `outcome` stops at the evening of the same day, so the account holds the cause of the later growth but not its effect.
