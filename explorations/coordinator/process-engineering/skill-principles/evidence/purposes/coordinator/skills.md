# What three parts of the coordinator skill are for: changing a skill, analysis, the workbench

This is for the writer who writes `references/skill-rewrite.md`, `references/analysis.md` and `references/workbench.md` anew. It gives the purposes, each with the curator's messages under it. The commands, paths, terms and limits are in `../coordinator/skills.md`.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers. It reads these three parts.

**skill writer**
: Session of its own that makes every edit of the project's skills.

**cold read**
: Reading of a changed skill text by a worker that has only the skill.

How to read a purpose:

- **Moment:** when the coordinator should think of it.
- **His words:** each line is one message, by its ID and its time in UTC. `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is. "The coordinator's word alone" means that the sources name no message of his.
- **Approved by him:** sentences that he said yes to on his page of drafts. They are given word for word. Their meaning must not be bent.

At the end stand the things that belong elsewhere, what a strong model does by itself, and what contradicts or is out of date. **Read the section "Out of date and in conflict" before you write.** Several sentences of today's text are wrong as they stand.

---

# Part A. Changing a skill (`skill-rewrite.md`)

## 1. A skill lets the model's training work, and adds only what it can't know or would do otherwise

**Moment:** something is about to go into a skill: a new rule, a flag's fix, a complaint of his. Also when a skill has grown.

What is trained in is good, and a rule that repeats it costs context and may fight it. So a skill holds two things: what is local to this project, and where his judgement differs from the model's habit.

A rule says what to bring about and what it is good for. The reader applies it to the case in front of it. Such a rule also reaches a case that nobody thought of. A chain of steps, conditions and exemptions doesn't. Several of them apply at once and pull apart, and the reader must play lawyer and judge.

The pull goes the other way each time. Each complaint and each flag of a test reader asks for one more clause. The skills held this rule already and still grew 45 % between 2 November and 19 December (`explorations/coordinator/process-engineering/skill-principles/PLAN.md`, section 1). So the moment that counts is the small change, not the big rewrite.

**Protects against:** skills of several hundred kilobytes. A rule on failing tests that listed the kinds of failure, and got one more kind from a cold reader. A paragraph on the boot note that was corrected three times and got longer each time.

**His words:**
- `4e8a0e16-7fc9`, 10-11 05:14: "I don't want a system of hundreds little rules with potentially contradicting dos and don'ts."
- `ad351137-c889`, 11-02 06:51: "I would prefer our skills to be more declarative, like stating the goals and principle for a worker to apply themselves" and "I don't like when the model needs to become a lawyer and a judge in one person. Because you cannot weigh too many contradicting statements which apply in different contexts" and "I want to be leaning on your instincts that were drilled in you with reinforcement learning rather than keep fighting them."
- `c65fb9c0-016b`, 11-19 06:23: "It sounds like a recipe for ever growing rules section in a skill, whenever a new specific edge case that wasn't in the list is discovered."
- `7117da46-d15f`, 11-24 11:30: "not more verbose with exceptions or refinements that make it so concrete that it's no longer a principle but a list of do this, do that. Don't write spaghetti instructions into the skill node. State principles."
- `d39801f8-266f`, 11-24 11:38: "the skill should hold only changes from your default behavior"
- `9b6335e5-4d33`, 12-19 09:56: "spaghetti code, like if, else, then statements encoded in plain language with a list of triggers and exemptions of triggers"
- `ac255df2-8712`, 12-19 10:34: "a minimal instruction set that nudges the model from the pre-training habits, gives it context that is local for this project, and only gently steers"
- `94f5b940-27e9`, 12-24 22:54, his yes to the goal "A skill makes a trained model decide a case that nobody foresaw the way he would": "This is exactly. Please run that."

**Rests on:** him. The wording of today's opening paragraph is the coordinator's. He asked a question about its draft (`1fac46a8-a4fc`, 11-02 21:24) and did not approve it.

## 2. The skill's reader is new to the repository each time

**Moment:** a sentence is clear to the coordinator because it knows the story behind it.

Every agent starts without FACTS, POSITIONS and the talk. A word that the record coined, or a reference to an earlier decision, tells it nothing. He reads as a human who can't follow the internal references either. So the text defines its terms, stands alone, and leaves out how it came about. Where a rule came from stands in `references/sources.md`.

**Protects against:** shorthand that only its author can read.

**His words:**
- `6afcef58-1c28`, 10-05 05:47: "We are aiming for full clarity for a novice reader, which every agent is, and I'm judging with, with my human eyes."
- `45b62876-574a`, 10-07 04:01: "We need to exorcise the sins of earlier models, speaking in tongues, from the skill." and "I don't want that file to be littered with metadata."
- `477c2d40-f6e5`, 12-08 17:37: the register of the skill "had very profound effect on how you talk to me as a coordinator, because your context was filled with the proper register"

The last one is a second reason that today's text does not give: the coordinator takes over the way of speaking that it reads at the boot.

**Rests on:** him. How to do it (glossary form, short sentences) stands in the writer's brief and in the seven principles. The part need only point there.

## 3. Somebody with a clean head writes the skill, and the coordinator hands on his meaning

**Moment:** he comments on a skill's sentence, and the coordinator is about to mend the sentence itself.

Deep in a long talk the coordinator writes badly and hears each remark too narrowly. A session that has only the skill and the task writes better. What the coordinator adds is what he meant.

His comment sits on one sentence, but it points at a problem of the paragraph or the section. Whoever mends only the marked sentence gets the next comment beside it.

**Protects against:** many rounds over one simple sentence, as on 5 October and on 8 December (four wordings of one sentence in 20 minutes).

**His words:**
- `6afcef58-1c28`, 10-05 05:47: "you keep a writer sub-agent on the side and you task it from a clean context to edit those skills instead of you trying to interpret my words" and "need to think globally about the skill, not locally about the sentence that I am pointing at"
- `168b2bd4-643b`, 10-12 16:11: "I'm not letting you touch the, the writing. You are worse writer than Opus 5.5."
- `86bbb1d3-6f90`, 12-08 17:56: "Have a fresh Opus worker write it for you, given my exact words"

**Rests on:** him. That the writer's small open points are settled from the record, and don't go to him, is the coordinator's word alone.

## 4. A changed text is read by somebody who has only the text, before it reaches him or takes effect

**Moment:** the skill writer reports that a change is done.

The writer knows what it meant. A cold reader shows what stands there: what would I do now, where would I go wrong, what would I have to look up? The reader stands where the skill's real reader stands. For the coordinator skill that is the coordinating session, not a worker. A cold reader in the wrong role finds faults that aren't there, and the fixes then bend the rule.

He asked that this comes before he reads, so that his time isn't spent on what a cold reader finds.

**Protects against:** a rule whose meaning was turned around by fixes to a cold read done in the wrong role (2 November).

**His words:**
- `f9f4e6ef-a180`, 10-05 05:54, where the idea starts: "let some fresh worker review this? … with the task of flagging consequences of, of certain descriptions that are unclear to them"
- `a3011980-72c5`, 10-08 16:29: "The agents were supposed to write it their confidence and you then reviewed it for the three written things before I have to read this"
- `06f83c05-851f`, 10-08 16:30: "there should be verification phase with with fresh workers, reading it and flagging or uncertainties"
- `9ef32d5e-ad53`, 11-02 07:02: "that should be cold read of a coordinator session, not a worker"

**Rests on:** him.

## 5. A flag is a question about the text, not an order to add to it

**Moment:** the cold read's list lies there, or the writer proposes a new rule.

A reader that is asked for gaps finds gaps. If each one is filled, the skill turns into a list of cases again. So the coordinator judges each flag. Often the purpose was put unclearly, and a clearer purpose answers it. Or the passage can go.

The same holds for what the writer proposes, and for the rules that the record landing lists. The coordinator weighs whether a rule is worth its cost.

**Protects against:** the list of failure kinds that got "exit" as one more kind because a cold reader asked for it.

**His words:**
- `c65fb9c0-016b`, 11-19 06:23: "expanded to include the "exit" as one extra condition by a cold reading… which shows exactly the fault case that's bothering me"
- `c04797b8-38a5`, 11-06 09:52: "Let coordinator be the judge. Do not blindly follow writer's recommendations. … That is the lesson we learned."
- `523f3d88-4366`, 11-24 11:32: "if you define it once in glossary, why do you need to repeat it every place? … Isn't this something that a cold read can settle?"

**Rests on:** him. "Decline the flag, or meet it with a principle" is the coordinator's reading of his words of 19 November.

## 6. The words that he approves are the words that land

**Moment:** a change that waits for his yes is ready to be shown to him, or he has said yes to it.

So everything that can still change the words comes before he reads: the writing, the cold read, the fixes. After his yes only a slip of form may be mended, such as a wrong path, and he sees that one mend. Anything more is a new change.

He is asked about few changes. Which ones, `SKILL.md` says. All others go in after their cold read. A wait has a price: a draft that nobody gets to leaves the coordinator's behaviour as bad as it was.

**Protects against:** a ping-pong of proposal, yes, cold read, new wording, new yes.

**His words:**
- `d5d56907-774a`, 11-05 17:13: "I'm just worried about that ping pong we are doing with proposal. I approve. You try to land it, but cold read changes it. And then it is the change is waiting for me. So how about the proposal goes through cold read first before it's shown to me?"
- `2561ce04-86f9`, 11-05 08:09: "I don't want to create too high of a review burden on myself, especially when the changes land as a draft somewhere and we don't get to them in time and your behavior remains suboptimal. So on the other hand, I want to prevent uncontrolled drift."
- `4e4fba90-d5ff`, 11-06 05:28: "Coordinator is also self-instructing but with a different set of guardrails for what kind of changes require my explicit approval."

**Approved by him** (draft 14, `6330babe-a3a9`, 11-06 10:42: "LGTM."). These stand in today's text as he approved them:
- "Only then have a worker put a change that waits for the curator's yes on the page of skill drafts (step 4)."
- "Land the change after its cold read, unless it waits for the curator's yes (`SKILL.md`, "The curator's role and decisions")."
- "Its landing, the commit of the approved words, gets no item, unless it fixed a hit of the skills' lint, `explorations/coordinator/tools/skills-lint.py`, or a wrong path or section name: then one item shows the fix alone. The skill writer first runs the lint and checks the draft's paths and section names; the fix needs …"

**Rests on:** him.

## 7. He can see every change to the skills when he wants to, without being asked and without being in the way

**Moment:** a change to the coordinator skill or to `fortress-repo` has landed. Also before the page is updated.

The skills steer everybody. If they drift, nobody notices. He doesn't want to say yes to each change. He wants one place that he can skim, where each change stands beside the words that were there, with the reason in plain words. The chat is the wrong place for a list of changes.

The page is worth something only if all that he finds on it is new to him. So what he has read goes away, and he has to say so only once. A comment without a send-off to Claude is his word too. A comment on one item says that he has read all above it. Something that he has not read shows the skill as it stands now, also when it was changed twice.

A change that asks nothing of his judgement, such as a new way to cite a row, isn't shown.

**Protects against:** 17 bullets in the chat that he could do nothing with. A page that had grown to nineteen items, where he couldn't tell what he had read. An item that he had marked as read and that was put before him again. An item that showed words that a later change had replaced.

**His words:**
- `fbf9b62a-cc65`, 11-05 11:31: "the chat with so many bullet points is the wrong medium for me to review the skill changes" and "whenever the worker does the update of the skill in the background, it should then let another worker update this report page"
- `ece87e29-bd26`, 11-05 12:19: "The review's page's purpose is just to give me a good working surface to check the changes whenever I want. But these should not change the procedure on how the Fortress repo fields are being updated." and "These internal references say nothing to me."
- `8ffcaab5-e067`, 11-05 16:49: "If I come here and there are 20 new things, they better be 20 new things and not accumulation of garbage that nobody threw out when I've already read it"
- `4e4fba90-d5ff`, 11-06 05:28: "In don't went to be in the loop, blocking chances to fortress-repo. In want to have an up-to-date review surface that gives me visibility"
- `aa15c9d7-0040`, 11-06 10:59: "I wrote the LGTM here before. Why are you bothering me with this point? Can't you read the comments?"
- `ddff3da8-ac0a`, 11-06 11:31, on the text that then described the reading of comments: "Does it really need to be this lengthy?!?"
- `c2a6d912-7fd8`, 11-08 07:15: "Why wasn't the page update to reflect current state in the skill!?!?!"
- `19edb8db-f6b4`, 11-24 12:04: "I made no comment because it was fine. I commented on points below it, which means by the standing rule … that everything above it was red. Also, unless I stated otherwise." ("red" is "read")
- `e807707a-8845`, 12-07 22:16: "It should be giving only div." ("div" is "diff")
- `da1cbe29-ccbe`, 12-07 22:26, on an item about a new form of citation: "These can leave the skill review page at once!"
- `f8a6a304-511d`, 12-13 01:44: "Please make this page fit for purpose again. It's unbearably wordy."

**Approved by him:**
- Draft 13 (`ece87e29-bd26`, 11-05 12:19, "approved with a caveat", which is the second quotation above): "After each change to the coordinator skill or to `fortress-repo` lands, have a worker update that skill's page: the page of skill drafts for the coordinator skill, the page of `fortress-repo` changes for `fortress-repo`. The boot note holds both links. Give the worker the page's URL, and have it publish by that URL."
- Draft 14 (11-06 10:42): "Proposed changes: the items that wait for the curator's yes. When an approved item lands, a worker takes it off this section."

**Rests on:** him. The mechanics below are the coordinator's or the writer's way to do it, and belong to the page worker's brief (see "What belongs elsewhere"): the numbering, how a folded item is marked, what happens when a change touches two unread items, the test whether a fold came before or after his word.

## 8. What he read and liked isn't lost when a text is written again

**Moment:** a part that he approved gets a rewrite. Also when a whole skill is written anew.

A new text can be better as a whole and worse in a place that he had shaped. So a strong reader who wrote neither sets the two side by side. Where the old one was better, a third text takes the best of both. Going back to the old one whole throws away the gain.

A writer who writes from scratch doesn't see what was there. That is wanted, since the old text pulls the new one into its shape. So what must survive goes into the task as a list, and somebody checks the draft against it.

**Protects against:** a rule that he had asked for and that a rewrite dropped because "the model does it anyway".

**His words:**
- `f38bbd0b-02b2`, 10-08 21:33: "In the worker doesn't need to revert it wholesale. It can do a synthesis between the two versions. The best of both will trust it will turn out good under fable."
- `31696bc0-729e`, 10-12 13:45: "I think the skill itself should be written by Opus worker from scratch, not by rewriting the previous auto-generated skill."
- `b262eef1-0187`, 10-10 07:33: "We have a lot that is working very well, and I'd hate to lose that by some not well thought out interventions."
- `168b2bd4-643b`, 10-12 16:11: "everything you suggested to drop, I had some … recollection why we created the rule in the first place"

**Rests on:** him. That the list is checked by a worker is the coordinator's design.

## 9. After his words went into a skill, somebody checks that his meaning did

**Moment:** a rule that he stated in the talk has been written down.

Each step from his dictation to a rule loses something. He has no trust in his own words as a text: they are to be refined, not copied. So the question is whether a fresh reader of the rule does what he wanted. A cold read shows it, or a small test.

**Protects against:** a rule on loading the part about delegating at each boot. He wanted the coordinator not to forget how to hand work on. The rewritten text said something else.

**His words:**
- `51196cfd-8c29`, 10-13 09:05: "The trick is to catch when you do the lossy compression. How could you tell?" and "you can do a cold read with a model to verify whether if read in a fresh context, the new model gets the correct takeaway" and "It is something that needs to be refined into nuggets."
- `9ef32d5e-ad53`, 11-02 07:02: "The corrected text is a total misreading of the original intention."
- `f26d3031-e021`, 11-02 21:04: "I think we should do some experiments to find the optimal formulation for the desired outcome."

**Rests on:** him.

## 10. The skill teaches the best way that anybody here has found

**Moment:** a practice in a skill is in doubt, or the workers seem to do something else than it says.

The workers' transcripts show what they really did. If they found a better way, or all go around the same obstacle, that belongs into the skill. This is a search in past runs, so a scout does it.

**Protects against:** a skill that repeats a dogma, such as "never delete the caches", while each worker works around it.

**His words:**
- `6afcef58-1c28`, 10-05 05:47: "when we have discovered a better way to do something, but most of the agents are working around some issue, we need to encode the best practice into the skill"

**Rests on:** him.

## 11. The workers' skill says how to do a thing, and the brief says who does it

**Moment:** a rule about roles, or about the present batch, is about to go into `fortress-repo`.

Every worker loads `fortress-repo`, also one that works alone or that designs a new way of working. If the skill told of our batch, its roles and who commits, it would steer such a worker towards our habits. What is true only for this batch would also be out of date after it. So that stands in the workflow or the brief. `fortress-repo`'s `SKILL.md` holds what stays the same from batch to batch.

**Protects against:** a designer that was to find a workflow freely and gets ours from the skill.

**His words:**
- `19b8cd96-b350`, 10-05 06:47: "it was deliberately left out from the skill as is because we wanted to see what the workflow skill cost unencumbered workflows would look like"

**Rests on:** him for the roles. That `SKILL.md` stays the same between batches comes from the record's old entry P-131, with no message of his named. He has since allowed a landing to change it where needed (`b843890c-ec32`, 11-06 09:55: "let the landing batch change the skill MD router when needed").

## 12. The coordinator skill is changed with more care, since much of it works

**Moment:** the coordinator skill is to be written anew, or a new model takes over this session.

This session does several kinds of work: assistant, batches, the road, briefing, analysis, the record. What works well in one of them is easily lost while another is mended.

Three things make its rewrite different:

- **The model's own habit is the starting point.** A new model is asked what it would do by itself in this setting, before anything is written for it. What it would do anyway needs no rule.
- **Its own answer drops no rule.** If a failure is on record, the rule against it stays, whatever the model says of itself. What it says and what it does differ just in the rules that matter.
- **How the project's knowledge is ordered follows how the model orders knowledge by itself.** He called this the highest risk of the rewrite.

How to talk with him is part of what is kept, as a few principles for each situation.

**Protects against:** a system of rules that the model fights. Loss of a role that worked.

**His words:**
- `b262eef1-0187`, 10-10 07:33: "The coordinator skill requires even more heavier process than we used for the Fortress repo."
- `4e8a0e16-7fc9`, 10-11 05:14: "few general principles of how to talk to new in different situations. Organization of the knowledge base should reflect the model's second nature, never fight it. This is the highest risk for the coordinator skill rewrite." ("new" is "me")
- `b75197b1-729d`, 10-12 11:15: "Do we need to describe something that you would do in response to any of my requests without any skill briefing?" and "it's more of an interview question … what is your default instinct?" and, against too fine a division into roles, "I think we are over-engineering it with with all the myriad roles."
- `60531ac3-b61d`, 10-12 11:24: the questions are to be kept "in case for example Fable 5.5 will be released so that we can adjust the scale to fit this model better"
- `69a5bd89-cdb5`, 10-12 14:17: "It is strange that these are written in so many places and at the same time we are now deciding to drop them because they are the default behavior of the model according to their self assessment in our interview."
- `ac255df2-8712`, 12-19 10:34, the next occasion for it: "if something surpasses Opus 5.5"

**Rests on:** him. "Keep a rule if the failure is on record" was put into words by the coordinator, from the message of 14:17.

---

# Part B. Measuring, and finding out what happened (`analysis.md`)

## 13. What the process costs and why something went wrong is looked up, not remembered

**Moment:** the coordinator is about to say what a run cost, how full its context was, why something failed, or that it did follow a rule.

Its account of its own work has been wrong too often. The transcripts hold what was said, done and spent. A fact from them can be checked: it has an ID that anybody can look up. So a post-mortem gives the ID and one sentence of his or its own that shows the point. It doesn't tell the talk again, since the telling is again an account.

**Protects against:** an analysis that rests on the coordinator's story about itself.

**His words:**
- `806c0bd8-ab6a`, 12-24 11:42: "shorten it to that prefix of 12 digits with that 1 dash so that there is an exact match when you would grab across the transcript and conversation for the same IDs"
- `557e683b-e01a`, 12-24 09:22: "a substrate that our studies for process improvement can quickly work from"

Behind it stands "Evidence in place of the coordinator's story. Its account of itself has been wrong too often" (`explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md`, "The ideas behind it", 3), the coordinator's reading of his words. "The transcript is not restated" is from the old entry P-128.

**Rests on:** him for the ID and the common ground. The rest is the coordinator's reading.

## 14. A question about the past has one tool, and nobody writes the next one

**Moment:** a number or a passage from the past is wanted, and a small script comes to mind.

59 scripts in the tree read the transcripts, each in its own way. Several gave wrong answers, since a transcript has traps that don't show: old records repeated after a resume, tokens that count twice, a new order of fields. One tool can have these traps solved once, and tested. If it lacks something, the thing goes into the tool as soon as a second study needs it.

A wrong number from the tool looks like a right one. Claude Code changes the form of its transcripts without a word. So the tests run after each change of the tool, and when a number surprises.

**Protects against:** a script that missed 477 of 498 typed messages after the order of a record's fields had changed, and said nothing.

**His words:**
- `166cb8c1-c7e4`, 12-24 08:53: "these scripts weren't documented, they need to go to skills, as a script part of the skill, you know. I hate to be needing to reminding you about such elemental things."
- `557e683b-e01a`, 12-24 09:22: "without reinventing ad hoc the same thing over and over again"

**Rests on:** him. The rule of the second study, and the test, are the coordinator's.

## 15. What a piece of work costs is told in what it takes of his week

**Moment:** two models or two ways of work are compared, or he is told a price.

A plain count of tokens misleads, since a token of a large model takes much more of the limit than one of a small model. So tokens are weighed by model. His measure is the share of the week that something takes. He has a subscription and doesn't think in dollars.

**Protects against:** "3.3M tokens" compared across models as if they were alike. A price in dollars that tells him nothing.

**His words:**
- `7953af37-db2c`, 12-24 16:29: "I think you can take the rule of thumb that the API costs are giving us the spend ratios using our subscription token quotas for all models."
- `30c77626-cc1b`, 12-24 23:50: "What's up with the dollar prices? … I'm on Ultra subscription. So I don't usually think in API rates."

**Rests on:** him. Today's text has the first half. The second is newer than the text. **The two rules of thumb differ for Fable**, see "Out of date and in conflict".

## 16. The time that he waits is a cost, and has a cause

**Moment:** a step of the work takes long, or takes long again.

Look what it waits for, and mend that.

**His words:**
- `884781ed-8ba1`, 09-17 15:10: "What worries me is not the token uh, spent, but uh, the work clock time. Like, are we waiting on, on clean builds or where are we losing the time? … we need to have much quicker iteration."

**Rests on:** him. The sentence in the old entry P-31, "Development-loop performance is a first-class concern", is the coordinator's wording. A strong model does this without being told. It may be worth a clause, not a rule.

## 17. A change of how we work is tried small, on what lies there

**Moment:** a new practice, a new wording or a new workflow is to be tested.

He wants to know whether a change helps. A test costs him tokens and time, and has often become a project of its own. The past gives the cases: a batch that ran, records that exist, a mistake that is known.

When two ways are compared, the cost is half the question. What did each find that the other didn't? A cheap way that finds less isn't cheaper. And one batch proves little if it holds only one kind of work: the specification, the checker, the interpreter and the library each go wrong in their own way.

**Protects against:** isolated test environments built for a small question. A winner that was fitted to one batch.

**His words:**
- `af84504c-ff53`, 10-13 10:20: "not that we are wasting too much time uh, designing some elaborate evaluation" and "you pretended you know how to design evals and you just wasted tokens"
- `78a02b35-cda0`, 10-03 10:43: "we would have to compare what the results were. What. They discovered" and "what I am not sure is how representative is … the batch 10"

**Rests on:** him.

---

# Part C. The workbench (`workbench.md`)

The curator approved this part's existence and its aims in the talk of 24 December. He has not read its text on the page of drafts.

## 18. What one reader found is there for the next

**Moment:** a study is planned that would read much of the talk or of the workers' transcripts.

One reading of the whole talk costs millions of tokens. Before, each study dug through the same transcripts, and its finds stayed in its report. On the workbench a reading leaves its finds in a form that a script can join with others. So a study begins with what is there, and it is cut so that its reading leaves something of use beyond its own question.

This is also the way to what he misses most: a memory of the project, compressed in levels, from which one can go down to every detail. That aim is why the workbench is more than a tool for post-mortems.

**Protects against:** the 60th script. A long reading whose finds nobody can use again.

**His words:**
- `557e683b-e01a`, 12-24 09:22: "a process engineering workbench, a substrate that our studies for process improvement can quickly work from without reinventing ad hoc the same thing over and over again"
- `882b9a2e-7f1e`, 12-24 14:17: "design these workflows so that their processing produces useful, reusable lenses" and "what building blocks can I decompose this problem into, which produce another layer of the substrate"
- `8a75750b-e6cf`, 12-24 09:25: "some kind of hierarchical memory, a compressed layer on top of sessions, episodic memory"
- `dde175db-f87b`, 12-25 00:21: "The hierarchical memory idea … will be more urgent. I would prefer if we could work with smaller context from boot. But dunno how yet. Problem for later."

**Rests on:** him.

## 19. The ground stays untouched, and each step only adds beside it

**Moment:** somebody wants to add a field, drop a line, or correct a file of the workbench.

There are three stages: a filter by script, finds stored beside it, and outputs that join them. Each reads what is below and changes nothing there. So whatever is above can be made again, and a doubt can always be followed down to the raw transcript.

The filtered talk keeps the transcript's own fields and holds only what most questions need. Everything else is in the raw transcript, one step away by the ID. Each addition makes every later reading dearer. If a study needs something from the raw transcripts for many records, a lens of its own takes it out, by script, and the talk stays as it is.

**Protects against:** a second truth beside the transcript. A copy that grows until it is as heavy as the original.

**His words:**
- `5c1734a3-b1f9`, 12-24 12:38: "The whole point of this is for it to be a mechanical scripted transformation, a filtered lens on top of the transcript file. And we are just caching it on disk. Don't you get it?"
- `ba413221-03de`, 12-24 12:38: "Then we are building tools that are post-processing it and saving their results in structured files we call lenses. And then we are building scripts tooling that connect those together to useful outputs"
- `4205b4fa-469c`, 12-24 12:36: "you do not re-encode the same information under different fields, correct?"
- `b23ce94b-09fe`, 12-24 11:54: "The ones should sit next to the conversation, not in it." ("ones" is "lens")
- `6c9288f3-102a`, 12-24 12:51: "We can always go to full transcript for extra metadata. So the point here is to design the relevant subset."

**Rests on:** him.

## 20. A new kind of find is tried first, and kept at his word

**Moment:** a study has finished its reading.

What proves useful is kept for good and saved with the transcripts. The rest can go without a trace. Until he has decided, it exists on this machine only. What a script found can be made again. What a model found cost tokens and never comes out the same twice. So he is asked soon after a model's finds are checked.

**His words:**
- `fb5d5dd9-c9df`, 12-24 12:29: "Can it go alongside our transcript backups but by default it is ignored? So that we can trial new lens, and when we decide it is useful, then we make it a permanent record."

**Rests on:** him. "Ask soon" is the coordinator's.

## 21. Before many readers read, a few read where the answer is known

**Moment:** a reading over weeks of talk is planned.

He was asked for a yes to work whose purpose and price he couldn't see. So he first hears how it would work. Then a small run shows what it costs, which model and which effort are enough, and whether the readers find what is known to be there. The known mistakes and decisions are kept from the readers. The long run starts when he has heard the price.

**Protects against:** a long run on the wrong model. A yes that he regrets.

**His words:**
- `223d9ff8-9c40`, 12-24 08:39: "First, tell me how it would work, then I'll give you permission to launch."
- `0d8252c0-b828`, 12-24 09:21: "trial forms so that we can tune the effort levels before we commit to long stretch of processing? Do you have already typified some critical points where we know there were known failures or where known decisions I took that are worth extracting?"
- `e37ea55f-fb5a`, 12-24 09:54: "God, I didn't know what I agreed to with this trial. This looks expensive. … what is the purpose of this?"
- `125b7eef-5e28`, 12-24 16:30: "you can run whatever pilots you need before you do the big run. Make sure you are doing the right job first."

**Rests on:** him. Whether each small pilot needs his go is no longer clear, see "Out of date and in conflict".

## 22. Readers get the words themselves, side by side, and nothing that tells them what we think

**Moment:** the reading is handed out.

Reading and marking takes little judgement, so many small readers do it at once. Each gets the talk as it was said. Two attempts to find out how a design was lost failed, because the readers got the coordinator's own account of it. The date, the model and what others found also sway a reader.

**His words:**
- `16e74bff-e921`, 12-24 08:47: "design this study as a workflow so that it can run split in parallel"
- `c8c7139d-b367`, 12-24 08:51: "Sure that the Ultra Code designs go with proper model and reasoning efforts. I think many of these can be Sonnet."

**Rests on:** him for the parallel, cheap readers. That nothing may sway them comes from the post-mortem of 9 November and is the coordinator's word. The part on sending workers holds the general form ("When you send for a judgement, give the question and the ground, and leave the answer open"). Here one sentence and the pointer to `DESIGN.md`, section 12, are enough.

## 23. A study ends in something that we do differently

**Moment:** the report is written, and everybody is ready to go on.

What it found goes into a skill or a tool. The points that it settles leave the list on which they waited. Later somebody looks whether it helped.

**His words:**
- `223d9ff8-9c40`, 12-24 08:39: "You have outstanding held items for all the failures you did. We should perform that analysis."
- `2c016b6a-edf8`, 12-24 08:45: "Let's prepare the study about failures so that we clear it out of our list."

**Rests on:** the coordinator's reading of these two messages.

## 24. "Nothing is owed" has to be looked up, and the look has a blind spot

**Moment:** the coordinator is about to say what it owes him, what he agreed to, or that nothing is open. Also when a worker needs what was said on a matter.

Models have marked the talk, so a script can list what was asked, promised and agreed. Its answers leave out the newest talk, which nobody has marked yet. Each answer names that stretch. The coordinator reads it itself, and only then speaks.

A thing is off the list when he says so, or when a commit names it as done. The coordinator's own "done" closes nothing. That is on purpose: its word on such things has been wrong.

**Protects against:** "nothing is waiting for you", which was said about 78 times and often was not so.

**His words:**
- `4346de23-0698`, 12-24 10:26: "you just sycophantically reassure me nothing is waiting on me and you can do all the decisions. … You keep telling me, this will come back to you. … And we never do."
- `16aa0675-1f08`, 12-24 13:28: "Can you run Sonnet to inventory those things, like where all promises kept and done?"
- `9eaafb46-816c`, 12-24 14:26: "a result from such a check should be like a set of open questions, like, and when we later handle them, we should be able to connect those"

**Rests on:** him for the aim. The two ways to close a line are the builder's.

## 25. The machinery of the workbench is explained once, beside the machinery

**Moment:** somebody has to run, mend or change one of its programs.

He asked for one README that explains everything, so that it can be maintained. The part of the skill only has to make the coordinator think of the workbench at the right moment and find the right command. How the programs work, what the hook does and how to repair it is read by whoever repairs it.

**His words:**
- `aeb8c2ac-2bcc`, 12-24 22:23: "this whole thing needs to be documented, stored in the appropriate part of the workflow. Like there must be some README document that explains everything we have here, so that we can maintain this."
- `2d38e0f9-dfe3`, 12-24 13:17: "the workbench needs to have its own section … in the coordinator skill. Once we are done with it, but also this work in progress should go in, so that when we now do a clean, we are fine."

**Rests on:** him.

---

# What belongs elsewhere

**To the brief of the page's worker.** Most of step 7 of the method: numbering, dropping, folding, two items touched by one change, the time of a fold against the time of his word. For the page of `fortress-repo` changes, `explorations/coordinator/tools/record-landing/page.md` has all of it, in more detail. `SKILL.md`, "Pages", has it a third time. For the page of skill drafts there is no brief. So `page.md` is the one home of the form, for both pages, and step 7 points there. It says when, who, by which URL, and what the page of skill drafts has beside it: a second section, "Proposed changes", whose items show the draft against the text of today and leave when the draft lands. `core-2.md`, 26, says the same. `page.md` itself points back to step 7 and to "Pages" for the form: a line for the landing.

**To the skill writer's brief** (`explorations/coordinator/skill-writer-brief.md`), which has them already: it commits and doesn't push, runs the lint, mends at the level of the section, changes no meaning unasked.

**To the cold reader's brief** (`explorations/coordinator/skill-cold-read-brief.md`), which has it already: read `coordinator` as the coordinating session. What the coordinator needs is only to name the skill, the base commit and the parts in the task.

**To `DESIGN.md` and `scripts/annotate/README.md` of the workbench:** how the hook appends, what is made anew, the 90 seconds, how a lens of a script is added, how to refresh one, the first line of a lens's file. The commands are in the facts file, in case that the writer wants one.

**To the boot note:** "Where it stands" in `workbench.md` is a list of open work. He asked for it on 24 December, so that it survived one `/clear`. That moment is over.

**To the part on sending workers,** which has them: archaeology by Sonnet scouts with the script's path in the brief; the two settings of a headless session; how a boot's size is estimated could stand with the boot.

# What a strong model does without being told

- Draft an outline first (method, step 1).
- Find the cause of a long wait (16). His stress on time is worth keeping, the rule isn't.
- Check that a batch represents the workload before two workflows are compared. The four kinds of work are a fact worth keeping.
- Send a short output not to a worker but read it. `SKILL.md` speaks of it anyway.
- Run the tests after a change of a script. Keep the reason why they must also run when nothing was changed: the form of the transcripts changes by itself.
- Delete the folder to drop a study's finds.

# Rules that only name a case

- A change of citation form gets no item; a draft's landing gets no item; the fix of a draft's landing gets one: cases of 7, "all that he finds is new, and needs his eyes".
- A comment such as "LGTM"; a comment on a lower item; an unsent comment; a yes on a draft leaves its own item: cases of "he says once that he has read it". His two misreadings of the page stand behind the first three, so the writer may want one sentence that covers them.
- The fold in one item, in two items, in the landing fix's item: cases of "an unread item shows the skill as it stands now".
- "If a second study needs the same number, add it to the script": case of 14.
- The six permanent lenses and what each holds: facts, not rules.

# Out of date and in conflict

1. **The marking of new talk is on.** The old text says that it is built and switched off. He said yes at 23:50 UTC on 24 December (`30c77626-cc1b`), and it runs since 23:52. `new_talk.py --state` said "ALL WELL" at 01:06 on 25 December.
2. **The older talk is read.** The run ended at 00:44 UTC on 25 December ("all parts are read"). So the first line of "Where it stands" is done too.
3. **The profile of what he knows exists** since 16 October: `explorations/coordinator/curator-profile/PROFILE.md`. Today's rule still orders it as a task. He wanted it (`529d2359-b1d3`, 10-12 15:53: "it belongs to some separate file" and "I need you to know me to be a better assistant"). What is left is when to read it, and that somebody keeps it up. No source says how it is kept up.
4. **Two rates for Fable.** By list price Fable costs 2.5 times Opus. By his usage panel it is three to four times (F-212; his own words in `9b67a38f-1e86`, 12-24 06:50, and in `7953af37-db2c`, the very message that gives the rule of list prices). The two agree for the other models as far as anybody looked. The new `delegating.md` says "three to four times" for Fable. The writer should do so too: list price for the others, the panel for Fable.
5. **"Give the curator the ratio."** Since 23:50 UTC on 24 December he hears a share of the week (purpose 15). A command that reckons this, `workbench.py --week`, exists on the branch `wip/week-spend` only, not on `main` (looked at on 12-25, 01:10 UTC).
6. **"A rewrite is never longer than the text that it replaces."** This is in the seven principles, which he approved (`ce278632-89d7`, 10-08 15:20: "This looks good to me"). The plan of this rewriting measures the length and sets no target. As a principle it says: a longer text needs a reason.
7. **The fourth and fifth of the seven principles pull against purpose 1.** The fourth says "State a rule for exactly the cases where it holds", which asks for exemptions. The fifth and the writer's brief ask for one instruction in each sentence, "the condition first", in the imperative. He later asked for the declarative form (`ad351137-c889`). The cold reader's brief asks for "a gotcha that the passage leaves out" and "a sentence that reads two ways", and each answer is a new clause. The plan sends the fourth principle to him. As long as these three texts stay, the next small change adds clauses again.
8. **"Write each part whole"** stands beside his "We are now only editing it in parts" (`b843890c-ec32`, 11-06 09:55, of `fortress-repo`). Both hold: whole for a rewrite, in parts for the daily change. The method of today is written for a rewrite, and is used nearly always for a small change. The new text should start from the small change.
9. **The yes to a rewrite.** `SKILL.md` says that a rewrite of a whole part of the coordinator skill waits for his yes to its words. For this rewriting he gave a yes in advance: "Yes" to "May the new texts of both skills go in as soon as they've passed those two readers, without your reading them first?" (`5c26b273-57d3`, 12-25 01:05). By the coordinator's reading (`c6e9511c-0ec9`), today's two pages stay frozen and a new page shows old against new after the week's reset. The yes is for this one time. So a sentence on the two pages may soon describe pages that nobody updates.
10. **Who judges the cold read's flags.** The part says the coordinator. In the record-landing workflow the writer rules on each flag itself (`explorations/coordinator/tools/record-landing/README.md`, "The skill update", 4). Both are meant. The new text should speak of changes that the coordinator starts.
11. **"Write no script that reads transcripts"** in `analysis.md` has no exception. `workbench.md` excepts a new lens by script, and `DESIGN.md` wants each study to leave "the script that counts". The common sense of the three: nobody parses transcripts beside the tool. Counting on what the tool gives is fine.
12. **His go for a pilot.** The part says that the pilot and the long run each start on his go. On 24 December at 16:30 he let the coordinator run "whatever pilots you need" before the big run. That was said for one study. `SKILL.md` says what waits for his go. The part should not have a rule of its own on it.
13. **The numbers of the lenses** ("six are permanent", "a fifth") are wrong as soon as one is added. `workbench/.gitignore` is the list.
14. **`characterization.md` measures the batches until 29 September.** For a batch of today it gives nothing. Each batch record has its own spend.
15. Beside the part, in the README of the annotations: it says that the marking stops at 15 dollars a day. The settings file says 50.
16. **The interview of purpose 12 is missing for Opus 5.6,** the model that the session runs on now. Answers lie there for Fable 5.1 and Opus 5.5 only. So for "what it does by itself" there is no evidence of today's model but the test of the pilot, whose answers without a skill show it.
