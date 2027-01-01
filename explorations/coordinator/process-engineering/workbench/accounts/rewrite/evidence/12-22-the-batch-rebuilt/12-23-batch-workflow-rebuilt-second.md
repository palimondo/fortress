# The batch workflow rebuilt, 23 to 24 December: held against its days

## What these days were (written before the account was opened)

**What brought it up.** The end of a climb batch had grown to 168 minutes. In the night to 23 December the curator asked whether its independent parts could run beside each other, the record beside the tests (8ab0b1c3-9b55, f6a647ee-d846). The coordinator had speed-ups half built when the curator stopped it: first dig out why each part is as it is, so that nothing breaks out of ignorance (f1dcfd43-a1c0, c787ed5c-5b78). A study came of it. Batch 43 ran once more on the old workflow that morning and gave the talk its cases: a reviewer put two, then three waits into one message and lost its cache twice, about 685K tokens each; the gate was red on one missing test, and its judge, who had proved that nothing was wrong, still ordered a repair, which cost about an hour. At 13:15 the curator held the next launch until the process was better (feb8cc62-6c4e).

**The talk, 16:40 to 18:10, one decision at a time.**
- The gate's last step compiles its 500 programs in one Java (fbee70bd-2f80). The coordinator's safeguards, clearing memory and compiling a failure again, went: a leak between compiles is a bug to repair (a07ed4a6-bab7).
- Finished patches go into a run, and are rehearsed together on one tree first, because these interact; no rule for every batch (037815e4-fb1a, de49d567-948d, 892e6ddd-6449). The skeptic's attack stays in the run (fb5b4c77-42bb), against the coordinator's advice. A count of 91 rungs had shown that whole finished patches cut a worker's time to a third, and that ordered repeats of suites ate the rest (e75a6dcd-3ab8).
- After a repair only what it can change runs again. The judge may clear a red line by common sense. No planned losses are declared (fa9a99ed-f776, 8cad7ffe-593d, 95bddde2-18ce).
- Every role's instructions move into files (95bddde2-18ce).
- Incremental builds are right by design; no emptied folder stands in for that (6c56cab5-65fe). One build from nothing runs beside the suites and is compared byte for byte (79db7e22-4046, 2d453a97-8c21).
- Waiting becomes a script, `wait.sh`, that refuses a second wait and puts up with the tails that workers add (7a39d352-8130, 184fa910-d313).
- Dropped: the load log, and a second status file; one `running` field is enough (b8a3c443-e839, 3f9bf89f-7476).

Several times the curator had to ask again because an explanation used words that they could not follow.

**Building and trials.** One worker (ac7a3651bcab55185) built it on a branch, first moving the texts word for word, then each change in a commit of its own, tried with fake agents. The small real trials at 18:14 found what the simulator had missed: the script put a new number into its first message at each resume, so every finished agent would have worked again (74518302-4f69). Three agents who only read their instructions found more, such as two agents sharing one wait mark (48094df5-d134). A second reader found about 20 rules lost in the shortening. The coordinator had them put back; the curator asked why they had been cut, since the aim was to optimize (a798d2ff-eeb8). Nobody had decided it. Each was then weighed by which concrete fault it stops, and about half went out again (5318309c-c2c3). A page of rules left the curator not knowing what to look at (969a5bc1-4ed4); four sentences in the chat got the yes in a minute (d0b2b2bd-1a13). It landed at 19:14 (`4d3242c945`).

**The first run, batch 44 run 1,** 21:30 to 03:00 (8e463bed-fff7, 2db0ebc9-a767). The rehearsal had found one fault where two patches meet. Three rungs landed, sound; the record took 14 minutes beside the gate; the last step took 10 minutes for about 48; no cache was refilled. The judge cleared the one red line, a demo at its time limit, but took 42 minutes over it. The run took 5 h 30 where 3 were planned. An hour went to that limit, which batch 43's text already called too short, and which bit because the demos now ran at the lowest share. The skeptics took longer than the workers and found faults in finished patches (review: `reviews/batch-44-review.md`). One lane of four stood empty: a rung had left the plan and no filler was sought (c007e1be-01d0, 07dfa712-5a95).

**What came after.** Run 2 stopped on 24 December, since the workflow allowed one repair and the judge had been asked about one of two red lines. The curator had it repair round after round until green (c1975aba-12b1, ab69670a-8ff0; `2117e98153`). It then showed that "only what the repair can change" had been built for test files alone; any other repair still ran the whole gate, 72 minutes. The curator asked for it again, and the judge now names the steps that run again (5603c546-d1d8, 8f9fb423-d47b; `c6e01eada0`).

**What I would tell a successor.** Ask why a part is there before moving it. Try a resume with the real tool. When texts are cut, compare sentence by sentence, and let a sentence stay only for a fault that it stops. A step moved to a lower share needs its limits looked at in the same change. Hold what was built against each decision's words, or the curator must ask twice.

## The account held against the days

**In short.** The account is right in nearly everything I checked: the order of the talk, who wanted what, the building, the trials, the commits, the workers and the numbers. What it lacks lies mostly in the first two runs, where the decisions of the talk were put to the test. Two of those results would change what somebody does next time.

### What it lacks, the weightiest first

1. **What the skeptics found in finished patches.** The account tells that the coordinator wanted the skeptic's attack out of the run and that the curator refused. It does not say who was right. The review of the first run answers it: the patches were built, tested, rehearsed on one tree and read by a Fable reviewer, and the rungs still found thirteen faults in them or left by them, some of which gave wrong results silently (`reviews/batch-44-review.md`, section 1). In the second run the skeptics mended 19 (`reviews/batch-44b-review.md`, section 6). The count of 91 rungs had already shown seven faults in three of twelve finished patches (e75a6dcd-3ab8). Without this a planner who is short of time will make the coordinator's proposal again.

2. **The price of cutting the repeats.** The account tells that whole patches were slowed by repeats that the briefs ordered. It does not say what was built from that: a role file for finished patches, `rung-patch.md` (`f2b202c4ad`), which says "Run nothing that the probe ran". The review of the second run names this as one of three places where both red lines slipped through. The probe had only read, and not run, that its patch was safe for a type variable with a `where` clause. The worker was told to run little, and nobody chose a program that holds the construct. About two minutes of tests would have shown both faults; the repairs, judges and two more gates took 3 h 29 min (section 2 there). The account gives the two red programs no cause. The lesson for the next cut is missing: drop a repeated run only if the first one was really made, and run the gated programs that hold the changed construct.

3. **Why the first run took five and a half hours.** The account sets "five and a half hours where three were planned" directly after the 61 minutes of the demo, so a reader takes the demo for the whole reason. The review's own estimate without the red line, and with the demos run four at a time, is still about 4 h 20 min. The skeptics took longer than the workers (56, 105 and 97 minutes against 52, 24 and 82), and one skeptic worked alone for 50 minutes. "A finished patch" was no measure of time. The second run took 12 hours where 7 were planned, which the account does not say.

4. **What the rehearsal showed about the patches.** The account explains that it was ordered because the curator did not believe that the pieces leave each other alone. Of its result it tells only the old Java in one of the tools. It did find one defect where two patches meet, the caches and the one Java, and it was repaired before the launch (8e463bed-fff7; `coordinator/evidence/climb-batch-44-rehearsal.md`, "Where the pieces meet"). So the curator's doubt was justified, and that is the reason to order a rehearsal again.

5. **The judge stopped by the letter once more.** The account says that the judge of the second run "had to stop". The review counts it as a stop "by the letter of a role's file, with the repair in hand". This happened a day after the judge's text had been rewritten for common sense. It shows that the limit in the script and the sentence in the role file have to change too, and not only the tone.

6. **Whose word the last change was.** The account ends the course with the judge naming the steps that run again, as if it followed by itself. The coordinator had proposed it and the curator ordered it: "make the judge use common sense and run only what changed after such repair in a gate" (5603c546-d1d8). Neither that message nor the coordinator's answer (8f9fb423-d47b) is among the sources.

Smaller: the log of load and memory was dropped because the curator doubted that it pays for itself (f2228c72-4b6c, b8a3c443-e839), and a second status file was refused for one `running` field (3f9bf89f-7476). One clause would keep both from being proposed again. The rebuild also emptied the line that describes a run on the phone, and both runs started with a fixed sentence, which the curator noticed as a practice that "has slipped again" (8155a505-3bfb, 8b475cf7-5178).

### What it has wrong or bent

Nothing weighty. Two places are bent a little.

- "The curator placed that build in the gate." The curator wrote it as a question, to confirm what the coordinator had said (79db7e22-4046). The coordinator had said something else, found the curator's version better and took it (7219ffe8-1381). The result is right, but it was not a correction.
- "A page with the changed rules did not reach the curator, who did not know what to look at." The page was there and its link had been sent twice. What failed was that nothing told the curator what to look at. "Did not reach" can be read as a page that was never delivered.

### What it has better than my page

- **The rule on what runs again.** My page says that the rule of 23 December "had been built for test files alone" and that the curator had to ask twice. That follows the coordinator's words of 24 December (8f9fb423-d47b), and they are not exact. On 23 December the curator said that after a compiler change "the whole thing runs" (fa9a99ed-f776), and the coordinator agreed (8cad7ffe-593d). The account has it right: the rule was a changed test or everything, and it was changed a day later. The last sentence of my page falls with it.
- **The pattern of the talk.** "Safeguards around a fault were refused, and the fault itself was to be repaired" joins the one Java and the emptied folder under one thought. I had them as two separate points.
- **How the texts were cut:** first moved word for word and compared over 1,011 messages, then cut, with a list of 790 sentences, and why that list still did not catch the loss.
- **Why the played-through runs missed the fault of the resume,** and that a cut agent goes on in its old conversation.
- **What `wait.sh` does not catch,** with the four agents of the second run that lost their context.
- **The conditions for writing the record beside the gate,** in a part of their own.

### What is not of these days' matter

Nothing. The second run belongs here, since it shows what the first left untested.

## The three things

**Would somebody who was there find the days again?** Yes. The judge who ordered a test to satisfy a counter, the crutch of the clean build, the waits, the lost sentences and the page that said nothing to the curator are all there, in their order and with the right side for each. They would miss that the skeptic and the rehearsal proved their worth.

**What would somebody with the like work do differently because of it?** They would move instructions word for word before cutting them, compare by conditions and not by a list of places, try a stop and a resume with the real tool, look at the limits of every step that moves to a lower share, and have every red line ruled on. They would put four rules into a chat message and not on a page. They would not learn from it to keep the skeptic on a finished patch because it finds faults there, nor to run the programs that hold the changed construct when they drop repeated tests.

**Grade: 4.** It is sound, and four or five sentences would mend it.

**What in its build brought the gaps about.** The account follows each decision of the talk to the point where it was taken and built, and then tells the two runs as a story of their red lines. What the runs said about the decisions themselves stands in the two reviews and not in the chat. Both reviews are listed under `docs`, but their findings on the skeptics, the finished patches and the times did not come back to the decisions that they test. A last look at each decision, asking what the first run showed of it, would have found points 1 to 4.
