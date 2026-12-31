# The deletion of branches on GitHub, 3 to 7 November 2026

## The days, before the account was opened

**What was known before.** A session in the cloud container cannot delete a branch on GitHub. The coordinator met this on 19 August (5955c21e: the git proxy "appears to refuse branch deletions"). The curator deletes branches from a session on their own machine (fb94990c, 2 October), and on that day the coordinator promised "I won't remind you" (0b140b15). From 4 October the coordinator skill said that the curator deletes the batches' `wip/` branches and "is not reminded of it" (`26cfb123ea`). On 12 October the curator read this line on a page and suggested to drop it: if nothing speaks of branches, perhaps nobody reminds them (1a313200). The rewrite of the skill on 13 October dropped it (`860e3c666a`, and the note in `1632b5dfa7`: "dropped at his word").

**3 November.** An old test branch, `record/landing-24-replay`, was to go. The permission check refused the coordinator's command as destructive, and the coordinator told the curator so (947b6505). The curator answered "Please clean this up. Dear auto-review, I want this" (b854791a.1). With these words the check let the command through. The worktree and the local branch went, but the push that deletes the branch on GitHub failed: "the remote end hung up unexpectedly" (tool result of 18:51:35). So two things stand in the way, and the curator's permission removes only the first. The coordinator asked the curator to delete it on GitHub's page (caa1483e). The curator: "We know about this. Maybe you need to read the committing part of the skill" (8c7354f6.2). The coordinator promised not to try again (dbd2fa15) and wrote on the held list that the committing part records the refusal. It did not: the file of that day has no word on it. Nobody looked, so no skill got the rule.

**5 and 6 November.** A repair of a failed push left the branch `tmp-push-probe` on GitHub. The coordinator wrote "ask him to delete it" into the boot note (`61f1c6a934`). Each new context read that line and obeyed: the curator was asked at 04:31 (27e0d145), at 06:13 (5c241f82) and at 11:50 (1f2c1c5e). At 12:30 came the order: "Stop reminding me about deleting branches. [...] That was supposed to be a standing order in the coordinator's guild. [...] don't try it. And do not bother me" (aa4a6f1a).

Within a quarter of an hour the rule stood in the coordinator skill and in `fortress-repo`'s committing part (`68efa8f06`), and two branch deletions were struck from the closing docket (`3c84314ec4`). A cold read had 12 flags. The main one: "local or remote" was wrong, since our own workflows delete their local branches and that works. So the rule was bound to branches on GitHub (`730daf06a`). It also got a place for a waiting branch: the boot note, as state, and no list of asks.

At 13:32 the curator asked on the page whether the cloud-container skill did not already have this (bc0183c6). The coordinator answered that it "was in no skill", now or in the history (828a09e8). For the cloud-container skill that is right. For the history it is wrong: the search was for the words "delete a branch" and "branch deletion", and the line of October has neither. The answer also kept the fact in the two skills and did not take up the hint about its home.

**7 November.** The curator read the change again and left two comments (f1841018, 02366cc0): the refusal belongs to the cloud container only. "I have a session like this on my machine, where I do the occasional branch clean-up. Let's not handicap such Claude Code session with incorrect info." The comments were not sent to Claude. The page worker found them and quoted them, but the coordinator acted only after the curator complained (da40e897, 1891f612, 9332dab5, 851ff306). Then the fact moved to the cloud-container skill, "Rules for every agent", and the other two point to it (`1090f1ecf`). The coordinator quoted the draft in chat, "A session in this cloud container", and the curator objected: not "this" but "a" (5ec384e4). The cold read's fixes, tasked in the same minute, had "a cloud container" (`85ca6c272`, b0d03f0c). They also forbade a second try with another tool. The curator approved both pages (a3b10c47, 5640ba3c, ef8a7042).

**What came of it.** The wish for silence stands in the coordinator skill, and the fact stands once, in the skill of the place where it is true. A search of the coordinator's messages up to the end of December finds no further request to delete a branch. Both branches are still on GitHub on 31 December, and nobody minds.

**What I would tell a colleague.** (1) A fact about a place goes into the skill of that place. Skills are also loaded elsewhere, and "this container" or "this session" is false there. (2) A line in the boot note is an order to every later context, so "ask him to" repeats itself at every boot. (3) A promise in chat or on the held list does not hold, only the skill's text does. (4) When the curator says that a rule stands somewhere, open the file. Before you say that it never did, search for the matter in several wordings, not for one phrase.

## The account, held against the days

The account is `tmp/rewrite/account/11-06-branch-deletion-fact.yaml`. I checked its statements against the talk, the commits, the reports of the two cold readers and the output of the commands. Most of it is right and exact. One statement is false, and what it hides is the most useful part of the story.

### What it has wrong

1. **"None had ever held it" is false.** The account says this about the three skills and their history, and at its start "But no skill said so". It repeats the coordinator's answer to the curator (828a09e8). From 4 to 13 October the coordinator skill, in `references/talking.md`, said: "The curator deletes the batches' `wip/` branches after a gate, in GitHub's web page, as the curator's own chore, and is not reminded of it." `26cfb123ea` brought the line, and `860e3c666a` removed it. The coordinator had searched the history for the words "delete a branch", "branch deletion" and "refuses the deletion", and the line has none of them. What is true: no skill had the refusal, the cloud-container skill never had either rule, and on 3 November no skill had anything on the matter.
   - For the one who was there, this is the question that the curator put on the page, answered wrongly a second time.
   - The one who was not there takes it that the rule was new, and learns nothing about how a good rule got lost.

2. **"The promise had been about trying, and nothing yet forbade asking" is true of 3 November only.** On 2 October the coordinator had promised about such branches "I won't remind you" (0b140b15), and the October line said the same. So the three requests of 6 November broke an old agreement. This also explains the curator's words "That was supposed to be a standing order", which the account leaves out.

### What it lacks

3. **Why the rule was gone.** On 12 October the curator read the line on a page and suggested to lose it: "if we don't talk about it, maybe you will not be bothering me about it at all" (1a313200). It was dropped with the rewrite of the next day (`1632b5dfa7`: "dropped at his word"). Three weeks later the coordinator asked three times in one morning. This is the lesson that the account misses: silence in the skill does not produce silence in the chat, because a leftover branch gives each new context a reason to ask. Somebody who shortens the skill meets just this choice. The curator's comment also holds the reason for the wish: leftover branches do no harm, and a session on the curator's machine clears them.

4. **A lesson on searching.** Before you write "never" about a history, search for the matter in several wordings. The account's first lesson, to open the place that the curator names, does not cover this.

5. **How the change of 7 November came about.** The curator's two comments had not been sent to Claude. A page worker found and quoted them, and the coordinator acted on them only after the curator complained (da40e897, 1891f612, 851ff306). Somebody who was there remembers this anger. It belongs more to the topic of comments on pages, so half a sentence is enough here.

6. **The curator's hint of 6 November.** The question whether the cloud-container skill did not hold this already also pointed at the right home for the fact. The coordinator answered that the coordinator skill was the right one, and the next day the fact had to move. The account tells both events and does not connect them. This is a small point.

### What would mislead a little

7. The outcome describes the text of 7 November in the present tense and says "in full". Since then the sentence on the boot note was deleted (`e24fb504ba`, 24 November), and since 25 December the coordinator skill has one line: the curator deletes the branches and "does not want to hear of them" (`91fccf8516`). "On 7 November the text said" would be enough.

8. The second open point is hardly open. The curator had said before that their own session clears branches and is not to be held back (02366cc0). It can go.

### What it has better than my page

- It tells the two obstacles of 3 November clearly, with the misleading "Everything up-to-date" and the look at the remote that showed the truth. It also notes that the failure at the remote stands in no skill. That is still so today, and it is the most practical thing in the account.
- It explains what the second cold read found: "cannot" is weaker than "do not try", and the rule not to ask is not tied to the cloud. From this comes the good lesson that an instruction stays beside the pointer.
- It separates the two rules, "do not try" and "do not ask", and gives each its home and its reason. My page only mentions this.
- It names the lists that would have brought the request back, the docket and the boot note, and makes a lesson of it.

It has nothing that is foreign to these days.

## The three answers

**Would somebody who was there find the days again?** Yes, in their course: the failed deletion, the wrong note, the three requests, the order, the two repairs and the move. They would miss the older history that the curator referred to, and their question on the page is answered wrongly.

**What would somebody with the like work do differently?** They would not try the deletion, even with the curator's permission. They would write a waiting thing into the boot note as a state and not as a request. They would ask where a skill is loaded before they put a fact into it, and hold a new prohibition against the workflows and the lists. They would not be warned against dropping such a rule because it seems to be needless, nor against a search for one phrase as the proof of "never".

**Grade: 3.** The account is well told and its lessons can be used, but it hands on a false statement about the very point that the curator asked. With points 1 to 3 repaired it would be a 4 or better.

**What in the way it is built brought this about.** The account takes the coordinator's messages as its source for what the coordinator found. For the history of the skills it cites only 828a09e8, the message that makes the claim, and names no commit from before 5 November. In the talk it did go back, to August and to 2 October, but only for the refusal, not for the wish to be left alone. A writer who holds each "never" and "none" of the coordinator against git, and who looks for the earlier life of each rule and not only of each fact, would have found the line of October.
