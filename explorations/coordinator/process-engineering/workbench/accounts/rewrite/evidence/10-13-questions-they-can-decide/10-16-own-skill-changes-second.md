# The skill changes after climb batch 16 (16 to 17 October 2026)

## What these days were

**What brought it up.** Climb batch 16 landed at 18:32 UTC on 16 October. Folding a landed batch into `fortress-repo` was the standing practice, and the curator had approved it. So at 18:59 the coordinator gave the skill writer one task with three groups of edits:

1. The batch's language changes, and the sentences that the batch had made false (`6c1473029`). Into the same group the coordinator put a proposal of its own. The review had found that timed runs of the checker overlapped, so a timed run was to take a lock, and a comparison was to be three alternations of base and change, judged by their medians. The task called this "the coordinator's proposal, for the curator's review". It was in force in the skill at once all the same, and the plan's review list carried it with the default "as written".
2. A probe beside a batch runs under `nice`, one JVM at a time, with 6 GB free (`f78a45dde`).
3. The curator's words on asks, from 13:10 that day, 12:19 and 12:27, and 06:23 on the 15th, put into the coordinator's `road.md` (`5880b9dac`).

At 19:19 the coordinator had the asking rules moved up into its `SKILL.md`, and on its own judgement narrowed when peer languages count (`519208971`). A cold read then flagged 33 places. The coordinator settled 13 itself, and the writer fixed all of them by 19:31 (`b6d29965e`). One fix made the timing heavier still: each run had to wait for the end of the one before.

**How the curator met it.** The curator was away and learned of all this from running messages (640306fd, 99d6c10b, e4270b2f, c51692e6), none of which showed the new words or said why. Reading them in the evening, the curator dropped the order-only rule at 19:47, which went into the skill at once (`cd51fea6b`). The rest became held points:

- 19:54 (61bce8ab): "NO. This was good enough", to the lock and the three runs. A worst case still showed a speed-up of 4 to 5 times.
- 19:59 (bba1d5c7): it "feels consequential", what is it in detail?
- 20:01 (76d8620b): "new era of recursive self improvement?" Language changes were pre-approved, and this was not "on protocol".
- 20:05 (c0206606): "You're now redesigning how the batch runs? Without running this by me first?"

**The morning.** From 20:09 UTC the session had been running on Haiku, which nobody noticed until 19 October. At 10:24 (f01107e3) it offered to go back to "one lock and the three alternations, the wording you accepted". That was the very thing refused at 19:54. The curator had to say it three times: don't over-engineer (39762a49), not three runs (d31310e8), and "It is basically a smoke test", to be written vaguely on purpose (9ae06bfb). The rule became one run of each tree, to catch a slowdown of several times (`9a6a922e5`, `ae18fc010`).

Then came the coordinator's own skill. The coordinator listed the changes and recommended reverting the asking rules (e44fbf2f). The curator read the diff of `519208971` instead and approved it: a good edit and a good initiative, "You just scared me", and next time a fuller briefing on what changes and why (94518a83). The curator then saw that this agreement was recorded nowhere that would last (a7726e6f). The first draft made every skill change wait for a yes. The curator found that too strict (01a3b7c4): the initiative should stay, and the fear is of "self-modifications that will degrade the skill performance without me noticing".

**What came of it.** Two kinds of change, accepted at 10:57 (53bc26fa) and written into the coordinator's `SKILL.md` (`89c828c25`):

- A change to how the two work together (how the curator is spoken to, asks, held list, review list) is proposed in words and waits for approval.
- Any other skill change is made by the coordinator, who tells the curator when it lands: what changed, why, what it fixes, which risk to watch.

The settled point left the held list. On 19 October the coordinator reported a round of skill changes in this form (c01cf618), and brought two rules of the first kind for a yes, though only after the writer had them (e2a95462). The bullets were reworded on 5 November, and the distinction still stands in `skill-rewrite.md`. The smoke test still stands in `compiler.md` and in P-148.

**What I would tell a successor.** The trouble was not the initiative. It was a proposal put in force inside a routine update, told without its words or its reason. And when the curator has said no, take the thing out; don't offer a milder form of it.

## The account held against these days

The account is `tmp/rewrite/account/10-16-own-skill-changes.yaml`. It is right in nearly everything I checked, and it goes further than my page above. The points that should change something come first.

**1. It leaves out the rule that allowed the third group of edits.** The coordinator's `SKILL.md` already said: "Have the skill writer put each rule that the curator states about your work into its skill. Keep it on the held list until then." So putting the curator's own words on asks into the skill was ordered. Only three things were the coordinator's own: the move to `SKILL.md` with its wording, the change to the three principles, and the lock. In the morning the coordinator itself pointed to this rule (98cdc200). The account reports only that it "said that the skill had no rule for changes of its own", and then quotes another rule against it. A reader who was not there takes the whole third group for unpermitted, and could conclude that the curator's own rules wait for a yes before they go in. One sentence in `rule_on_file` would mend this.

**2. "The moved rules and the new place of other languages stayed as written" is not exact.** The curator read the diff of `519208971` at 10:45. By then the cold read's fixes (`b6d29965e`, 19:31 the evening before) had already changed the same passages:

- The profile is read once after each boot, no longer before every explanation or ask.
- Other languages count where neither the team's text nor its library speaks, no longer wherever the team left no word.
- An item of the review list can also be a decision of the coordinator's own.

So the curator approved a text that was no longer the one in force, and nobody said so. The account should say that the approval was for the earlier commit. The case is a useful one, because a yes to a diff covers only that diff.

**3. It does not say what the curator could have seen of the change to the principles.** "No message named it" is true. But that change is the first hunk of the diff the curator read and called "fine with me". Without this, the reader believes it was never seen at all.

**4. The gaps in `open` read as if they were still open.** The account says that the new rule does not name who decides what, and that `skill-rewrite.md` got no word of it. Both were true on 17 October. Today `skill-rewrite.md` has a section "What waits for his yes" that begins with "who decides what", and the two bullets were replaced on 5 November (`f898915bc`). On 19 October the coordinator also told the curator of a round of skill changes in the agreed form (c01cf618). Somebody who reads the account months later may set out to close gaps that are closed. One sentence at the end, with the place where the rule stands now, would prevent that.

**5. Almost none of the curator's words are left.** The only words quoted from the talk are the coordinator's: "proposed a fix" and "the wording you accepted". "New era of recursive self improvement?", "You just scared me", "It is basically a smoke test" and "self-modifications that will degrade the skill performance without me noticing" are all paraphrased. Somebody who was there knows these days by those lines. The last one is also the reason for the rule, and its own words say it better than the paraphrase does.

**6. Smaller points.**

- The order-only rule is missing. The curator dropped it at 19:47, and it was out of the skill three minutes later. It is the one change of that evening that went by the curator's word, so it would show the difference.
- "In a line or two" is not true of the message of 19:30 (c51692e6). That one explained two flags and two rulings, and it is where the curator met the order of the runs.
- The narrower place of other languages is traced to 15 October only. The writer's source line also names the decision of 16 October on conditional extension (P-151).

**What the account has better than my page.**

- It sees that the new rule, by its letter, still lets a change to how a batch is timed go in first and be told afterwards, which is what the curator had objected to. I missed this, and it is the most useful sentence in the account.
- It found the sentence in `skill-rewrite.md`, "Ask the curator only where a rule would change its meaning or a new rule would enter", and that the coordinator had printed that part about a minute before it wrote the task. I checked both. The sentence stands in a step on settling the writer's minor decisions, so "known and not followed" is a fair reading, though a slightly strict one.
- It notices that the mark "proposal" stood only in `sources.md`, while the rule was in force in the workers' text.
- It notices that the update after batch 17 was announced but its landing was not told that day. I found no such message either.
- It says that the change to the principles altered what the coordinator may decide alone.

Nothing in it is foreign to these days' matter. The timing rule belongs here, since it is what the curator objected to most.

## Three things at the end

**Would somebody who was there find the days again?** Yes. The order of events, the turns and the reasons are right, and the Haiku switch is in its place. They would miss their own words (point 5).

**What would somebody with the like work do differently?** They would not put a proposal of their own in force inside a routine update. They would show the curator the new words and the reason, and not only report that something had changed. They would ask first about rules for working together, and they would take "no" as settled, without offering the refused thing again. They would also see that timing and batch rules are a doubtful case, and would probably ask. They could go wrong in two places: holding back the curator's own rules (point 1), and mending gaps that are closed (point 4).

**Grade: 4.** It needs a few sentences and no new build.

**What in its build brought the faults about.** The field `rule_on_file` looks for the rule that was broken, so the rule that permitted part of the work fell out. The account ends with its days, so `open` has no place to say what was closed later. And `outcome` was told from the morning's talk, where the move was simply "kept", and not from the commits, which show that the text had changed in between.
