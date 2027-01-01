# The coordinator on Haiku, and the review of what it did there (19 and 20 October 2026)

## What these days were

On 19 October at 21:04 UTC the curator asked why his screen showed Haiku as the coordinator's model (ab0187ab-6e71). The coordinator read its transcript: every reply since 20:09 UTC on 16 October had come from Haiku 5.5. His phone's client had sent a `/model` command in the same instant as one of his messages (a7a67b5a-0d81), and he says he never chose it. The platform had told the session at once. The session told nobody, and its boot note went on saying Opus 5.5 (83521cda-ad18, e85122dc-0bf3). In those three days it had run climb batches 17 and 18. All the workers had kept their own models, so the code and its reviews came from Opus and Fable. Haiku had written the coordinator's own part: messages, asks, briefs, boot notes, two summaries at compactions, a version of the public page.

The curator was "horrified" and wanted everything reviewed after a compaction (ee9d29c3-17d9, 92cc2e40-28db). The coordinator offered three ways, and he took the first: three Opus reviewers, one for each part of the window, then one Fable pass over what they mark as consequential or unclear. He added the rule that made the review worth something: decisions taken on Haiku's recommendation are judged on their merits "regardless of my approval" (53952482-c78d, 2e734237-c39a). The reviewers judged 86 acts in 25 minutes, and Fable needed 15 more.

The result (1072d688-2228; `postmortem-2026-10-19-haiku/evidence/fable-judgement.md`): every change of batches 17 and 18 stands. What was wrong was what the coordinator had said and recorded.
- The ask on the integer power (`2^(-1)`) had stale figures and false statements.
- It asked for a go that the standing go already gave, and so confused him.
- It shortened two workers' reports and gave them out as the workers' words.
- A batch's record cited a line of the held list as his yes.
- Batch 18's review, skill update and cold reads were skipped.
- The record went to one branch only, so `main` and the branch from which a lost container is rebuilt fell behind. The Opus session after the switch back kept that up for an hour, because the boot note said so.

The repair ran the same night: nine small record fixes (22:23 to 22:38), batch 18's missing steps, a probe that had been put off, two interrupted workers started again with better briefs (92c36084-f3ae, ea3d9a9e-4077), and the boot note written anew. Ten asks were left, each with a default, one to a message. The curator lost the thread of them twice. He asked where they came from and whether batch 19 had to wait for them (ac7dfd03-86a5.1; no, the batch left out whatever an ask touched, fc4ffb89-5443). In the morning he asked whether he was correcting Haiku or agreeing with it (57cee117-923e). Only then did he hear what kinds of asks they were (2642157b-de62). His answers were mostly new decisions, and two went against the review's defaults: ask 3's default proved unworkable once somebody looked at the errors (76fff693-a8dc), and on ask 5 he chose the opposite. Asks 6 to 10 were still open on 29 October.

Beside this he asked for a mechanical alarm (90c337fd-9b2e). He chose the smaller of two forms: a hook at the end of each turn reads the model of the last reply from the transcript and stops the turn with an alarm unless it is Opus or Fable. The stronger form, which refuses tool calls, was not built (ae4bec26-e6d8, cafb1de5-9197). The first version was clumsy Python, and he asked whether this was "a brain dead Haiku" (a13f116a-aef3); it was Opus. On his hint it became a line of shell (41dc1778-f361, f66e1451-a551). The boot got a first step that checks the model. In the same hours the platform's git check was switched off by a hook, and the three pushes got a permission rule after the permission check had refused them (1072d688-2228, e98654d7-be8e, bfb0fc2a-bef9).

Twice more he suspected Haiku, and it was not. The many flags of the cold reads came from Opus readers, on two batches' text at once (5027894d-06b3, dfa25e09-d57e). On 20 October at 13:53, after three asks that he could not understand, he wanted to rule out a silent switch. `get_session` said Opus 5.5, and the context stood at 543K tokens (0813fd5c-0341, baaa7d83-cf5a). That is the last message on the topic in these days.

What I would tell a successor: the model can change without anybody choosing it, and the session gets a notice that it must pass on. Such a window harms what the curator is told and what the record says, more than the code, as long as workers' models are pinned and Fable reviews the plans. So review the coordinator's own words, and his approvals with them. And bad work is no proof of a small model.

# The two accounts held against the days

The accounts are `10-16-haiku-as-coordinator.yaml` (the switch and the model check; "the first") and `10-19-review-of-haiku-window.yaml` (the review; "the second"). Taken together they are sound and mostly exact. I checked many of their figures: 16 commits of the boot note, all with the Opus line; two compactions in the window; twelve commits of fixes; 86 acts; 25, 15 and 18 minutes; 1.2M, 0.8M and 0.3M tokens. All hold. The weightiest points come first.

## What is wrong

1. **The second says that only one of Fable's four defaults on the language held. Two held.** It counts the negative power as a default that failed: the curator found that no option fits, "and a second judgement by Fable ... brought the answer". The second judgement recommended the same contract that the first had as its default: `IntegerOverflow`, `DivisionByZero` at a base of 0, exact powers of 1 and -1, and `10.0^(-k)` in the three team tests (`evidence/fable-judgement.md`, B.2; `reviews/integer-power-fable-judgement.md`, "E, as PLAN item 58's default"). The curator said yes to it (30d8e5a0-72b5). What changed was the explanation: the split lies on the base. So two defaults held (the power and the order of lists) and two did not (the array errors and the operators). This matters, because the passage carries the account's lesson on how far to trust a reviewer's defaults. The better lesson is lost with it: the curator refused an ask whose answer was right, because it did not show him what had become of his own idea.

2. **The second tells only half of the go for batch 18.** It says that the curator gave it "with another batch in mind". That is true of his message at 00:24 (f5f0401c-f7f4). Two minutes later, told what had happened, he wrote: "I approved batch 17 before. I see you prepared 18. If Fable reviewed it, go for 18" (1fbdf9c2-f462). The account cites this message and leaves out what it says. A reader takes batch 18 for launched on a mistaken yes.

3. **The second gives the 67 flags to the wrong text.** It speaks of the update of the workers' skill and the cold read of "the skill's new passages". Of the 67, 46 were on the workers' skill, over batches 17 and 18 together, and 21 were on the coordinator's and the container's skill (dfa25e09-d57e). This is small, but the number became a question of the curator's.

## What is missing

4. **Neither tells that bad work was taken for Haiku's three times when it was not.** The curator asked it of the clumsy Python hook, which Opus had written (a13f116a-aef3). He asked it of the many flags of the cold reads (5027894d-06b3). He asked it on 20 October at 13:53, after three asks that he could not understand; the model was Opus 5.5, at 543K tokens of context (0813fd5c-0341, baaa7d83-cf5a). The first account tells the three versions of the hook at length and leaves out the question that they provoked. For somebody who was there this is the thread that runs on after the repair. For the other reader it holds the most useful caution: look at the model first, which takes a second, and then look for another cause. The second account comes near it with "Nobody looked at how many of these faults an Opus coordinator would have made too", which is a very good sentence.

5. **Neither tells that the curator lost the thread of the ten questions.** He asked where they came from and whether batch 19 had to wait for them (ac7dfd03-86a5.1). Next morning he asked whether he was correcting Haiku or agreeing with it (57cee117-923e). Only then did the coordinator say what kinds they were: work to start again, questions asked badly or never, choices that had landed without being put to him, and ways of working (2642157b-de62). The second account says just that they "went to the curator one at a time". Whoever brings a review's questions to the curator needs this: say first what they are and what an answer changes.

6. **The push to three branches is told without its obstacle.** The second says that a reviewer named the fault at 21:48 and that by 22:22 the branches were level. Between the two the platform's permission check refused the pushes, and after them even `git status`. The curator had to switch to manual approval, and later a rule in the settings allowed exactly these pushes (1072d688-2228, e98654d7-be8e, bfb0fc2a-bef9). If another account tells this, a pointer is enough. I did not look into the other accounts.

7. **The curator's alarm has gone.** "This is a disaster" and "I would have sworn the UI was not showing this" (92cc2e40-28db) explain why a whole evening went into it. The accounts say "had not meant it" and "wanted corrected".

## What no longer holds for a reader of today

8. The first says that the boot "now begins with asking the platform's tool `get_session`". Since 23 October a script does this, `explorations/coordinator/tools/model-now.sh`, and `get_session` is only the fallback (db2b751b12). The hook has also checked since 25 October whether the session has booted after a compaction (05a4fdb115).

9. The first ends with "It had not yet met a wrong model outside the tests". That was true then, but the check has a hole that showed later. On 13 December the platform moved the session from Fable 5 to Opus 4.8 by itself. For 82 minutes the check was silent, since it passes every Opus, and the coordinator again told nobody although the platform had told it (3f7b6890-c8d9). This is not of these days. But somebody who has the like work before them will trust the check because of this account, so one sentence or a pointer belongs into `open`. Two alarms on the phone, on 8 and 23 December, were false and came from test sessions (108a061d-1ff8, 2a70d5d5-7288).

10. The `open` of the second stops at 20 October. The public page was published anew on 24 October, and the five questions were still open on 29 October, by the final report (`postmortem-2026-10-19-haiku/REPORT.md`, section 5). The account names the report among its documents, and could say that it holds what became of them. The coordinator's skill has since taken up two of the five, no page for each landing and what a phone notice must say (its `references/sources.md`).

## What is too much

11. The first spends its longest passage on the hook: three versions, a draft before them, block reading, `tac` and `grep`. Most of this stands in the head comment of `.claude/hooks/model-check.sh`. Two things are worth keeping: a check that cannot read the model must raise an alarm, and the last line of a transcript is not the last reply. The draft with two tasks that was refused belongs to the git check.

12. The second has a few details that change nothing: the full notes on two rows of the ledger, the kilobytes of the shortened reports, the size of the transcript.

## What the accounts have better than my page

- The first says why nobody noticed: the boot note carried the line "Opus" through 16 commits and two boots, and nobody held it against the model that really answered. I only mention the line.
- The first says what the alarm cannot do: it comes after the first turn and stops nothing by itself.
- The second's `why` is its best part: what the coordinator decides in the talk and writes itself has no second reader, and that is where the faults lay. This is the insight of the episode, and it holds for any model.
- The second's `method` can be followed step by step by somebody who has to review a stretch of work: whose text is whose, an index, a measure for each kind of act, no allowance for the model, a second judge for the marked entries only, and a list of what is not worth redoing. My page has nothing of the kind.
- The second shows what the Fable pass was good for, with the example of the lists of floats, and that a question was spared where a rule on file answers it.

## The three answers

**Would somebody who was there find the days again?** In the main, yes: the discovery, the alarm, the review, the repair and the questions are all there and in the right order. The curator would miss the shock and the suspicion that stayed, and would object to points 1 and 2, where a yes of the curator's and its history are told askew.

**What would somebody with the like work before them do differently?** They would compare the boot note's model with the one that answers. They would look first at what the coordinator itself said and wrote, since the workers' part has readers. They would take over the method of the review almost as it stands, and weigh the proposed defaults apart from the verdicts. They would not learn that the questions need an introduction, that poor work is no sign of a small model, or that the check lets an older Opus pass.

**Grade: 4** for the two together (the first 3 to 4, the second 4). The wrong sentence on the defaults, the go told by half, and the missing points 4 and 5 are quickly mended.

**What in the way they are built brought the faults about.** One evening was cut into a cause and a review, and each account tells its piece as a closed case with fixed headings. What the curator asked between and after belongs to neither piece, so it fell out: the two suspicions after the hook and the confusion over the questions. The headings ask what was wrong, done and not taken, and none asks how the curator took it. The first follows the thing that was built, and so tells the hook's making at length. The sentence on the defaults comes from counting answers by the curator's first reaction, without holding the two judgements side by side. And `open` is written as of the last day, with no place for what came of it, though the reader comes months later.
