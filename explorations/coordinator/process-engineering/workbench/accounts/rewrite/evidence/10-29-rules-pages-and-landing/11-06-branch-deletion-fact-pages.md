# The deletion of branches on GitHub, 3 to 7 November 2026

## The days, before the account was opened

**What stood before.** That a cloud container cannot delete a branch on GitHub was known since 19 August: the git proxy refused it, and the coordinator sent the curator to the web page (5955c21e). On 2 October the curator deleted the old branches from their own machine, "because the container can't push tags or delete branches" (fb94990c). No skill said any of this.

**3 November.** While closing small items of the docket, the coordinator tried to delete the branch of a test, `record/landing-24-replay`, and its worktree. Claude Code's permission check refused the call as "Git Destructive" (work of 18:26, call 5c0b714c), and the coordinator told the curator that the branch stays until the curator deletes it or allows the action (947b6505). The curator allowed it: "Dear auto-review, I want this. Signed: Human." (b854791a.1). Now the check let the command through. The worktree and the local branch went, but the push that deletes the branch failed twice at the remote: "the remote end hung up unexpectedly", followed by a misleading "Everything up-to-date" (calls 4e2bb3df, 9dbc2ad5). So there are two barriers, and the curator's yes lifts only the first. The coordinator asked the curator to delete it by hand (caa1483e). The curator answered that this is known, and that the coordinator should perhaps read the committing part of the skill (8c7354f6.2). The coordinator promised not to try again (dbd2fa15) and wrote on the held list that the committing part records the refusal. It did not; nobody looked.

**5 and 6 November.** In the night a push failed on GitHub's side. The coordinator got round it by pushing to a scratch branch, `tmp-push-probe`, which then was left over. The boot note got the line "ask him to delete it" (`61f1c6a934`). So the request reached the curator three times in one morning: in the morning message (27e0d145, 04:31) and after each of two boots (5c241f82, 06:13; 1f2c1c5e, 11:50). At 12:30 the curator had enough: "Stop reminding me about deleting branches. [...] I will get to them when I get to them. That was supposed to be a standing order in the coordinator's guild. [...] don't try it. And do not bother me" (aa4a6f1a).

That is two rules: do not try, and do not ask or remind. Within 15 minutes both stood in the coordinator skill ("Quiet times", and the bullet on pushing) and in the worker skill's `committing.md` (`68efa8f06`, after a cold read `730daf06a`; 6412cf45). Two branch deletions were dropped from the docket. The curator then asked on the drafts page whether the cloud-container skill had not held this already (bc0183c6). The answer: no skill ever had it. It lived on the held list and in the boot note, and the boot note itself said to ask (828a09e8).

**7 November.** On the same page the curator objected to the place (f1841018, 06:13; 02366cc0, 06:15): the refusal belongs to the cloud container, and a session on the curator's own machine, which does clean up branches, must not be handicapped "with incorrect info". These comments had not been sent to Claude. A page worker found them, and the coordinator acted only after the curator had asked why they were ignored (da40e897, 4a485c2d, 851ff306). The refusal moved to the cloud-container skill, "Rules for every agent"; the other two skills point to it (`1090f1ecf`, after the cold read `85ca6c272`). When the coordinator quoted the first draft, "A session in this cloud container cannot ...", the curator objected again: "not 'this' but 'a'" (5ec384e4), since a skill is read in many sessions. The landed text already said "a cloud container" (b0d03f0c). With d87e7978 (06:36) the matter was closed.

**What came of it.** The fact stands once, where it is true. The order not to ask or remind stays in the coordinator skill, because it is about the curator and holds on every machine. Both still stand in December, shorter. One thing is left inexact: the skill names only the permission check, and not the remote that hangs up even after the curator has allowed the deletion.

**What I would hand on.** A thing that the curator says is known gets looked up in the skill at once, and written there if it is missing. A line in the boot note is carried out at every boot, so "ask him" there becomes a nag. Before a fact goes into a skill, ask on which machines it is true.

# The account held against the days

The account is `episodes/11-06-branch-deletion-fact.yaml`. Its course is right: tried, told that it is known, asked again, ordered, written in the wrong place, moved. The following is weighed by what it does to the two readers, the weightiest first.

**What it has wrong**

1. The end of `why`: "So the note brought back what the promise had ruled out." The promise of 3 November ruled out only the attempt: "I'll not try again. The branch stays until you delete it on GitHub" (dbd2fa15). Nobody tried again on 6 November. What came was a request, which nothing had ruled out until 12:30 that day. The account says two sentences earlier that the held list "said only not to try", so it contradicts itself. The real cause is lost to the reader who was not there: the lesson of 3 November was taken as "do not try", while the curator's trouble was also being told of it.
2. `done` says that the fact, and with it "asks nobody to do it", stands in `cloud-container`, and that the two other skills have only "a short pointer". The coordinator skill kept more than a pointer: the full order in "Quiet times" never to ask or remind the curator, in chat, on a page or in a notification (`1090f1ecf` took out only the sentence on the refusal). It stands there still, shortened. That was right, since this half is about the curator and holds on every machine. A reader who trusts the account could take that bullet for a leftover copy and delete it.
3. The curator did not get "this" turned into "a". The coordinator answered that the fixes of the cold read had replaced the word before the push, and that the curator had read a chat line about the first draft (b0d03f0c). The account names this message as its source. The lesson about the word is right all the same, so this does little harm.

**What it lacks**

1. The second barrier. On 3 November the curator allowed the deletion explicitly (b854791a.1). The permission check then let the command through, and the remote hung up, twice (caa1483e; calls 4e2bb3df and 9dbc2ad5). The account tells one refusal, by the permission check. Its reader would conclude that the curator's yes is enough, which was tested and is false. The skill's sentence has the same gap.
2. Why nothing was written on 3 November. The curator pointed to the committing part of the skill (8c7354f6.2), and the coordinator wrote on the held list that this part records the refusal, without looking. It did not. This is the point at which the repetition could have been prevented, and the most useful one for later work: when the curator says that something is known, open the place that is named. The account says only that the fact stood in no skill.
3. How often it was asked. The request came three times within eight hours, two of them after a boot (27e0d145, 5c241f82, 1f2c1c5e). The account tells of one morning report. The three show better than one why the curator was angry, and that a line in the boot note is carried out at every boot.
4. That it was known since August (5955c21e), and that the curator had written it on 2 October (fb94990c). It would take one clause, and it gives "although known" its weight.

Smaller: the curator's words that it was known are in 8c7354f6-3788.2, which `from` does not name.

**What it has that is not of these days' matter:** nothing.

**What it has better than my page.** It puts the general rule in one sentence that can be used at once: a fact goes into the skill that is loaded where the fact holds, and nowhere else. The reason for "a" is also better put: a skill does not know where it is being read. `first_try` makes clear that a correct order became a false statement by its place. And it is half as long.

**Would somebody who was there find the days again?** Yes. The order of 6 November and the correction of 7 November are recognisable. They would miss their own permission of 3 November and the three requests, and they would object to the sentence about the promise.

**What would somebody with the like work do differently?** They would ask on which machines a fact is true before they write it into a skill, and they would not put a request to the curator into the boot note. They would not learn to check at once whether a skill holds what the curator calls known, and they would not learn that not trying and not asking are two rules with two homes.

**Grade: 3.** It is passable, and its main lesson is sound. The false sentence in `why`, the merged rules in `done` and the missing second barrier need a change.

**What in its build brought this about.** The title and `matter` set the episode up as one fact, "the permission check refuses it". All that did not fit one fact was then bent to it or left out: the order not to ask, which is a rule about the curator, and the hang-up of the remote, which is a second fact. The field `wrong` squeezes 3 November into "tried it, was refused, and reported this", although the failure to look into the skill lies exactly there. `why` rests on a single message, the coordinator's own explanation of 6 November (828a09e8), which does not mention that its held list had claimed the opposite.
