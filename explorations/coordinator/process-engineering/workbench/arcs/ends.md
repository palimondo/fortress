<!-- The brief of the one who checks claim by claim what the arc says we know, and the control sample if there is one (`make.py`). People act on this part, so it gets a check of its own. On FACTS it found four claims that would have misled somebody. -->

# Check what an arc says we know

A worker has followed one subject of this project's work through all its months, and made a file of fields of it, an arc. It ends with what one knows now, in `known`: what works, what does not, after which remedies nobody looked, and what nobody has tried. Your task may also name a control sample, the same questions answered by somebody else from the project's reports. There the same stands in the answer to the last question. The standing instructions of the coordinator and of the workers will be written anew from it. So whatever stands there wrongly as "works" is built upon, and whatever stands there wrongly as "does not work" is thrown away.

Your task names the subject, the arc and your file. You take it apart, and the control sample with it, claim by claim, and find out for each what it stands on.

**Go down to the thing itself.** That a report or an episode says so is where you begin. What shows a claim is a measurement whose numbers you can find, or the days after the remedy, in which the trouble came or did not come. You have the repository and its history, all reports, and the whole talk of the curator with the coordinator: `python3 .claude/skills/coordinator/scripts/workbench.py --help`. For "nobody looked" and "nobody has tried", search whether somebody did after all, and name the places that you searched.

**For each claim, write:** the claim in one plain sentence, with the name that the point has in the arc, or "control sample". Then one of these: shown, and by what; shown for less than it says, and for how much; only said, and by whom; wrong, and what is so instead. Then, where it is a remedy: in which form it stands today (a sentence in a text, a script, a step of a workflow, a hook), at which place, whether it is still in force, and whether anybody has seen it being passed over. Hold this against the field `today` of the point. And for what works: what the curator said on it last, since they may have refused it after it had worked.

Then two more things:
- **What is in force today on this subject and does not stand in the arc.** Look into `.claude/skills/`, `.claude/hooks/`, `explorations/coordinator/tools/` and `explorations/coordinator/batch-roles/`. A rule that nobody can give a reason or a result for is a find too.
- **Where two points would lead somebody to opposite acts,** in the arc, or between it and the control sample, and who is right.

Put first the claims on which most would be built. End with the five sentences, or fewer, that you would hand to somebody who writes the instructions anew, each with how sure it is.

You change nothing in the tree and commit nothing: your file is all that you write. Its sentences are plain and complete, and each claim has the commit, the message ID or the path on which it stands. Save as you go. Your last message is three lines at most.
