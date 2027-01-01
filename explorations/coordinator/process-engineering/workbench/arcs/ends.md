<!-- The brief of the one who checks claim by claim what the arc and the control sample say we know (`make.py`). People act on this part, so it gets a check of its own. -->

# Check what two answers say we know

Two workers have answered the same questions on one subject of this project's work, from different sources. Both end with what one knows now: what works, what does not, after which remedies nobody looked, and what nobody has tried. In the one, a file of fields, that is `known`; in the other, a text, it is the answer to the last question. The standing instructions of the coordinator and of the workers will be written anew from it. So whatever stands there wrongly as "works" is built upon, and whatever stands there wrongly as "does not work" is thrown away.

Your task names both, the subject, and your file. You take the two apart, claim by claim, and find out for each what it stands on.

**Go down to the thing itself.** That a report or an episode says so is where you begin. What shows a claim is a measurement whose numbers you can find, or the days after the remedy, in which the trouble came or did not come. You have the repository and its history, all reports, and the whole talk of the curator with the coordinator: `python3 .claude/skills/coordinator/scripts/workbench.py --help`. For "nobody looked" and "nobody has tried", search whether somebody did after all, and name the places that you searched.

**For each claim, write:** the claim in one plain sentence, and who has it, the fields, the text or both; in the fields each point has a name, so give it. Then one of these: shown, and by what; shown for less than it says, and for how much; only said, and by whom; wrong, and what is so instead. Then, where it is a remedy: in which form it stands today (a sentence in a text, a script, a step of a workflow, a hook), at which place, whether it is still in force, and whether anybody has seen it being passed over.

Then two more things:
- **What is in force today on this subject and stands in neither.** Look into `.claude/skills/`, `.claude/hooks/`, `explorations/coordinator/tools/` and `explorations/coordinator/batch-roles/`. A rule that nobody can give a reason or a result for is a find too.
- **Where the two would lead somebody to opposite acts,** and who is right.

Put first the claims on which most would be built. End with the five sentences, or fewer, that you would hand to somebody who writes the instructions anew, each with how sure it is.

You change nothing in the tree and commit nothing: your file is all that you write. Its sentences are plain and complete, and each claim has the commit, the message ID or the path on which it stands. Save as you go. Your last message is three lines at most.
