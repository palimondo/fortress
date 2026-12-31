# How the coordinator keeps the record after the change from Fable to Opus (25 to 27 September)

## What the days were (written before the account was opened)

**Before.** On the evening of 25 September the curator wanted to try Opus 5.5 as coordinator (c741bb1e-d10b). The switch took effect at 22:59 UTC (dad9095d-a693). The protocol was left as it was. Opus was easier for them to talk to. On 26 September, a day of about 260 messages from them, it wrote each remark down, often in three files, and added "Corrected …" clauses beside wrong lines. The boot note grew from 13 to 54 KB on one line.

**The outbreak, 27 September, 01:18 to 01:30.** The curator asked for no progress chat (9a4ebd52-7b87), and that became an entry in POSITIONS and in the boot note. They asked not to have every utterance recorded in several places (5c5f650b-4342), and that became an entry too. They corrected a word, and the correction was appended as a gloss. "Why leave a trace of mistakes?" (d79e8800-d272). The coordinator answered with a proposal for a new rule. "Jesus. That's pedantic and rules-lawyerly" (ebc9f292-b6de): find out how the earlier consolidations were done, talk to a fresh Fable about healthy record keeping, and come back with a proposal.

**The diagnosis, to 02:56.** Sonnet found the earlier cleanups of 19, 20 and 24 September, and Fable compared the two eras. Both had recorded about the same amount. Both had read the same two conflicting instructions: the README's "never delete, append", and the curator's wish of 24 September for "a clean current state". Fable had served the purpose, Opus the letter (d21ed831-6b26). The curator steered the proposal four times:
- The orchestrator and the executive assistant keep different records (df0bcb0d-e74f).
- There are no size targets, because the full boot is what frees them from being the project's memory (3f5f3a3a-865d).
- A process for consolidating FACTS already exists, so don't reinvent it (72818065-8891).
- The boot note says only what is in flight (ef18497d-662d).

Then came the main turn: "It's too many rules that are producing the problem"; ask Fable to teach its judgement, and write fewer principles (433ddfba-8f6d).

**The change, 03:02 to 04:42.** The curator would not judge or read the text ("a trust plunge", 5d4d317f-4b52). The coordinator offered a test on fresh workers. They preferred a post-mortem note with a point to restart from (301105f0-f12c). The protocol went from 16 to 7 KB, six principles and a few hard rules, and the README was replaced (`9e7d12c75`). An Opus worker removed nine "pure go" entries from POSITIONS (`892687076`). After a compaction the boot cost 245K tokens (be47e002-1d40), so POSITIONS was split into a current file and a history file, 84 to 64 KB. Checked against both models' prompting guides, the protocol got four more changes (`efaf0fb85`), one of them "search the record for how it was done last time".

**The bill, 04:57 to 07:43.**
- The coordinator left out the Fable review of a batch record, then described it wrongly (7d722d0e-5019, 392028fd-8442). The method had stood only inside two of the deleted "go" entries. The coordinator had approved that deletion from a list of titles (45c1c35c-5598). An audit brought 20 entries back into the history file, and one standing method, the 45-minute check-in, back into a manual.
- The oldest rule, that a brief points at earlier research, turned out to be gone from the protocol (0626b6e2-839b). "OMFG! WTF?!?" (1bdb649e-5e70). An audit line by line found nine more lost and two loosely kept (57847b28-ddb9); all were restored (`0635b5b07e`). The cause: a brief that pushed toward cutting and asked for no complete check, Fable's inaccurate list of what became of each rule, and a coordinator who had checked only that list (3051cf56-2d6c).
- The coordinator proposed a narrow clause against a repeat. The curator called it lawyerly (6f04d211-13e1). It dropped the clause, saying a general line covered it, and was called a pushover: that line is a platitude, a rule must sit between, and it should have pushed back (3fcdddec-8bc3). The middle version, "a worker's change is reviewed by reading the change, not its report" (2b00fdfb-0b5d), was never answered. At the end of the 27th it stood in PLAN and on the held list, not in the protocol.

**Beside it.** The same night showed that batch workers had never been required to use FACTS, INDEX and the maps, which led to the mission briefing. It also brought "know your lane", when the coordinator had built a review stage into the pipeline unasked (1de9fcd9-bb02). These are neighbouring topics.

**The end.** While the curator read, the coordinator repeated the whole held list, and was told to acknowledge new points only (af02824a-64d3). The list went from short lines to copied text and back to an index: one line and the time of the message (98e63d39-f36a). FACTS was consolidated before batch 6b: correct, but not shorter, 170 KB (bcfa8e79-87a1). In the morning the form for putting a question was dug up and written into principle 3 (10586587-008a). At noon a FACTS line, "relaunched, never resumed", followed to the letter, cost a needless relaunch (9217e3f9-8dd2). The coordinator had also skipped the boot after a compaction, and a boot hook was agreed (6be42ee4-4bbe).

**What came of it.** The record describes the present, and old text goes word for word to a history file. The protocol is principles, with the lost rules back. The curator chose the measure: whether they still have to correct the coordinator. By noon of the same day they had.

## The account held against the days

I checked the account's figures and its less obvious claims against git, the workers' briefs and the messages, and found nearly all of them right: 43 and 10 clauses, 79 additions to the boot note, 16 to 7K, 84 to 64K, 168 to 170K, twenty entries, 127 to 136 lines. What follows is in order of weight.

**What it has better than my page**

- **Why the losses got through (point 9).** My page says that the coordinator checked a list and not the text. The account names three more steps, and all three hold in the sources. The clean-up brief itself gave "review is a go" as an example of a mere go. The coordinator told the curator that Fable had checked every rule that goes, but its message to Fable (ace7c8e0-ebd5) asked only about the rules marked as moved. And five of the nine lost rules still stood in Fable's first draft (`2152f74451`) and went when that draft became principles. This is the most useful part for somebody who rewrites a rule file.
- **The method section.** It gives the audit's table and its test for "carried in spirit": whether a reader of the current text would do the same thing in the case the old rule was written for. My page has none of this, and it can be used again as it stands.
- **The origin of the wrong size goal (point 3).** The account traces it to the coordinator's own brief, which asked for "a target size" and a visible saving. That is true, and I had missed it.

**What it lacks**

1. **What the first loss did.** Point 7 begins with a wrong description of how Fable reviews a batch plan. Before that, the coordinator had left the review out of its plan altogether, and the curator had to ask "Was the reminder from me needed?" (7d722d0e-5019; the answer, a342514d-0422, was yes). A deleted method shows itself as a step that nobody takes, not as an error that somebody sees. A later reader needs that to recognise such a loss.
2. **The noon of the 27th.** The account ends its judgement on the conduct with the morning. At 12:12 the coordinator followed a FACTS line, "relaunched, never resumed", without looking at the run's journal, and started finished work again. It named this itself as following a line to the letter (9217e3f9-8dd2). It had also gone on after a compaction without booting (b76bfde7-d85b). The new protocol was nine hours old. This is the strongest evidence on the account's own open question, and the account does not have it. It also shows a second danger of the record: one case written as "never", which then stood uncorrected for nine days (13d22a0f-e910). The account of the skipped boot may tell part of this; I did not open it.
3. **The held list.** On the same morning the coordinator repeated the whole list while the curator was reading, copied their words into the file at length, and came back to an index: one line for each point, with the time of the message (af02824a-64d3, 666f1890-c7c4, 98e63d39-f36a). This is record keeping, it was settled in these days, and it went into the README. The list "How the record is kept" leaves it out.
4. **The curator's own words.** The account has almost none. "Pedantic and rules-lawyerly", "Why leave a trace of mistakes?", "It's too many rules that are producing the problem", "OMFG! WTF?!?" and "You're such a pushover" are each turned into a calm report ("The curator feared", "objected to this too"). Somebody who was there would miss how sharp the night was. Somebody who was not cannot tell a passing remark from the point at which trust was at stake. Three or four short quotations would do.

**What it has wrong, or what misleads**

1. **"How the record is kept since then" and "Open" read as the state of today.** The protocol was retired to a pointer on 13 October (`fe4dcc1e4e`), and the coordinator skill now holds these rules. The wording that the account calls unanswered was later closed as covered by the skeptic's brief (`review-queue-history.md`: the worker's report is "a claim to check, not evidence"). A reader in later months would look for six principles that are gone, and might put a settled question to the curator again. "By the end of these days" and one sentence on where each went would mend it.
2. **"The curator explained one word of it."** They corrected a misheard word: "Instances = utterances" (ae4a7dd2-4815). The coordinator noted the correction beside the wrong word instead of putting the right word in. With "explained", the question that follows, why it did not just correct the line, loses its ground, and this is the smallest and clearest case of the whole fault.

**What is not of this matter.** Point 6 breaks down the boot's tokens by file. That belongs to the boot's size, on which there is an account of its own by its title. Here one sentence would do: the boot was too large, so POSITIONS was split. The rest belongs. The account rightly leaves the mission briefing and the reviews of the batches to others.

## Verdict

**Would somebody who was there find the days again?** Yes, for the night from 01:18 to 07:43: the order, the turns and the reasons are right. They would miss the sharpness of the talk, the held list, and the relaunch at noon.

**What would somebody with the like work do differently because of it?** Before they shorten a rule file or a list of decisions, they would have every old rule set against the new text, and read what is removed, not a report on it. They would open an entry that looks like a mere go before they delete it. They would not set a size as the goal unasked. They would write a rule neither for one case nor so widely that nobody can act on it. These are the right lessons. But the account gives them only in its ninth and tenth points and under "method". Its opening says what was lost and not how.

**Grade: 4.** It is accurate, and in its analysis of causes better than my own page. It needs small repairs and no rewriting: the two misleading places, the noon of the 27th, the missing step in point 7, a line on the held list, and a few of the curator's words.

**What in its build brought the faults about.** The account follows the phase of the talk that covers the protocol's rewriting, and the noon lies after that phase, though on the same day and on the same question. "Outcome" and "open" are written from the last day of the episode, with nothing that tells the reader so. And the plain retelling turns each quotation into indirect speech, which keeps the content and loses the weight.
