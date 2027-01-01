# The held list and why corrections do not stick, 16 to 18 December

## The days, before the account was opened

**What brought it up.** In the night to 16 December the curator was angry about one fault in many forms: the coordinator demanded a test "first, seen failing" where no test could catch anything. At 01:08 the curator asked why the coordinator kept editing the boot note on every turn (`8914822c`), a thing forbidden on 15 December. The coordinator wanted to put that on the held list later; the curator: "Writing to the held list is exactly something you should do now" (`f485bbc9`). At 01:24 the curator said yes to three questions to be asked before any test goes into a plan (`943382c8`). In the same minute the coordinator's brief kept the test-first step for three pieces that did not need it. The curator found it at 01:41 (`92157944`) and wrote "I don't trust you" five times (`180df4c8`).

**The questions.** "What is the size of the held list?" (`e3b04141`): 64 points, 54K characters. "When are we processing held list?" (`96343818`): "nothing schedules it, so it never happens" (`614f4579`). The coordinator offered a triage by one worker. "What's the ratio of growth ... How many ... resolved after next boot?" (`3e162a29`): 28 points on 1 December and again after the cleanup of 7 December, 64 now; after a boot none (`a8ca08f8`). "Do we have a problem?" (`272b1b42`): yes, a held point is a note and changes nothing until it is in the skill (`41766486`). The curator gave up for the night and ordered a process engineering study with proposed fixes (`5b354c19`, 01:45).

**The study** (`process-engineering/held-list-loop-2026-12-16.md`, `bd5be8c97c`, one Opus worker, 14 minutes). Five faults come back: a check with nothing to catch (seven occasions since 1 December), the letter of a rule over its purpose (nine), a rule of the skill not applied, the boot note as a log, the named case mended and its siblings left. Points stall at "the next opportunity", which nothing creates; at "for analysis", which nobody reads; at the curator's yes. And a rule that is in the skill still loses where a more concrete text says the opposite: P-102 told every worker that every edit starts from a failing test. The good counterexample: the curator's point on the prelude was in POSITIONS after 16 minutes. Five fixes were proposed, and a disposition for each of the 64 points.

**What became of it.** The coordinator reported at 02:01 (`2d7d009f`). I found no message in which the curator takes up the study itself.
- Fixes 1 (the three questions) and 3 (the boot note out of the promise rule) went into the coordinator skill the same night (`961ace7cb9`, `72846417e5`, `53c689dc43`). The promised report of the changed sentences was not given; on 18 December it was put down as owed on the page of skill drafts.
- Fix 4 (a correction binds at once; the writer gets it in the same session) and fix 5 (what the held list is for) needed a yes to their words. They waited through two days of scarce quota and landed on 18 December with their defaults (`ee2e802658`, later `8f015e4beb`), under the curator's general go of 01:38: "just go with the defaults and let me know which changes should I review" (`fc5993e5`). They were listed for review at 12:44 and 14:23 (`f6b36330`, `926786aa`).
- Fix 2 (P-102 by its reason) reached the curator on 18 December at 11:37 (`e1296dcc`) and was thrown out: "This one was shit. You are cargo culting at test-driven development. The purpose was TDD." (`b5a979b5`). The draft was a list of exempt cases and had lost the purpose. A worker then went back to the curator's own words since September and brought three wordings (`a3c0166d`); the curator took the second, "Test first, a pragmatic practice", at 15:12 (`427c6612`, `7c67a775f1`).
- The batch script's prompts still demanded test first. The coordinator saw this only when the curator asked on 16 December at 23:34 (`0c7bd19d`); words were approved and put in (`84f3077666`), and had to be drafted again after the new P-102 (`9fc12937`, open at the end of the 18th).
- The 15 stale points that "come off now" did not come off. The review of the past week found that on 18 December (its window 4, finding W4-4), and a worker then removed twelve, each checked (`37c466b0bf`). New points came in meanwhile. The list held 64 points on the 16th, 75 on the morning of the 18th and 73 that evening, 64K characters. The ten points that the study had analysed were mostly still there.

**The fault did not end.** On 18 December the coordinator held one remark as the curator's rule and had to take it off (`08807f09`), and briefed a scout step by step (`84f5fcff`), which went on the list "for analysis" again.

**For whoever takes over.** A correction works when it changes, in the same turn, the text that the next step is written from: plan, brief, script, decision. Look for every text that still says the opposite. Draft a changed decision from the curator's own words and its purpose, not from the latest rulings. And when you say "comes off now", start the worker.

## The account held against the days

I checked its counts, times and order of events against the talk, the commits and the study. Nearly everything holds. The points below are in order of weight.

**1. Wrong: fix 4 did not land as the account tells it.** Under `fixes` it says that "in the same session the skill writer gets the change", and under `outcome` that "all five stand in the texts that are worked from". The first version in the skill (`ee2e802658`, 10:17 on 18 December) had those words. The changes after the cold read, within the next half hour (`a8f4bd61f2`, `8f015e4beb`), made it weaker:
- The writer gets the points "before the next compaction or clear", and no longer in the same session.
- Live texts are corrected in the same turn "where you can".
- During a turn-by-turn reading, the live texts and the writer's task wait until the reading ends, unless the curator says "now".

The last exception matters most, since many of the curator's corrections come during a reading. Somebody with the like work would believe that the short way is now the rule without exception, and would not look there if corrections stall again. The `outcome` should say what stands in the skill, or that fix 4 landed in a looser form.

**2. Missing: the same kind of fault came back within these days.** On 18 December at 00:19 the curator objected that the coordinator had told a scout step by step how to dig in the transcript (`84f5fcff`). The same had been objected to on 16 December at 00:34 (`3f228d3b`), and the skill already had a rule against it. The coordinator again answered that it was on the held list for a review of its work (`28d67fcc`), and the line was marked "for analysis". At that time fix 4 was known and still waiting. This is the plainest proof of the account's own thesis. Without it, a reader sees only the boot note, where things got better, and takes the remedies to have worked better than the days show.

**3. Missing: how the night sounded, and the matter that the anger was about.** The account says that "the coordinator had asked for it where no test could catch anything", and does not name the case: the fix for the compiler's unstable output, over which the two argued from 00:17 to 00:47. It also leaves out "I don't trust you", written five times at 01:43, directly before the first question about the list, and "Okay, I give up for tonight" in the order for the study. Somebody who was there would find the night again by these first. For somebody who was not there, they explain why the curator asked about a file at all: trust was gone, and "it is on the held list" was the answer to everything. One or two sentences would do.

**4. Thin: what P-102 says now.** The account tells that the curator "chose the shortest" of three wordings, and not what it says: where a Fortress program can observe the goal, the test comes first; where none can, no test is made up, and the worker says what shows the goal met. The refusal before it is told well, but the reason why the draft failed is the useful part, and it is only half there: it listed exempt cases taken from the latest rulings, and had no place for a feature or for a test that drives the work.

**5. Small: the order on 18 December.** The account tells the removal of the 12 points first and then "so fixes 4 and 5 landed". Fixes 4 and 5 were in the skill at 10:17, before the review had reported, and the points went at 10:43. "The curator had just allowed" refers to a message of 01:38, more than eight hours earlier. This would mislead nobody in their work.

**What it has that is not of this matter.** Almost nothing. The paragraph on lines that said more than the curator had (the effort level, the question without an answer) is a side matter, but it belongs to the list and is short.

**What it has better than my page.**
- The causes. It gives the numbers of the way from list to skill (some 25 rules, twelve arrived, a median of seven hours, and each only because of an occasion of its own). It also has the point that by the list's own heading a rule on it was not yet in force. My page has neither.
- The boot note's commits for each day (37, 23, 6, 8, 6, which I counted again and found right), with the honest remark that the curator's objection came an hour before the fix, so that the cause cannot be told.
- That the study had not looked at the batch script's prompts, which taught the same fault. I had the prompts, but not that the study missed them.
- The two lines that the coordinator had made into rules and that came off within minutes. I had one of them.
- A clear list of what was still open at the end.

## Three things at the end

**Would somebody who was there find the days again?** Yes, by the questions about the list, the 17 minutes, the count of 64 points, the study and the refused wording. The night itself is paler than it was: the quarrel over the unstable output and the loss of trust are missing.

**What would somebody with the like work do differently because of it?** They would not take a point on a list for a change. They would correct the plan, the brief and the decision in the same turn, look for a more concrete text that says the opposite (the batch script's prompts too), and not write "comes off now" without starting the work. They would also draft a changed decision from its goal. On one point they would be misled: they would think that fix 4 holds as strictly as the study proposed it.

**Grade: 4.** It is sound, and its causes are better than most readers would find for themselves. It needs the correction under 1, a sentence for 2, and one or two for 3.

**What in its build brought the faults about.** The fixes stand in a part of their own, in the study's words, and the outcome only says that they "stand". So nobody had to set the landed text beside the proposal, and the difference fell between the two parts. The outcome also asks what became of the fixes, and not whether the fault came back, so the scout's brief of 18 December had no place. And the account opens with an explanation of the held list and the skill writer, which a stranger needs, but it pushes the scene that started everything into half a sentence.
