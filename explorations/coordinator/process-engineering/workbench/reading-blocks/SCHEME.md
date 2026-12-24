<!-- The annotation scheme for marking the conversation between the curator and the coordinator, made backwards from the nineteen queries of index-requirements.md, 2026-12-24. For whoever writes the reader's prompt, its check and the queries: which marks answer each query and which of them a script sets; the layers, their fields and their values, each with the standard's definition, two real examples by ID and its nearest neighbour; which layers go in one question; what a script derives; how the marks of TRIAL.md carry over, with a rule for each known trouble spot; what is ours, what is left out and why. PILOT-PLAN.md beside it says how the scheme is tried. No reader has used it yet: the examples and counts come from 159 points that its author marked by hand. The curator has not seen it. -->

# The marks and their values

## In short

- **A mark is a dialogue act** as ISO 24617-2 defines it: a stretch of words, what the speaker does with it, and what it goes back to. The old scheme had nine kinds and six ties. Here one value says both, since in the standard "accept" and "answer" are functions that point back.
- **Each point has one act, out of eleven.** Everything else is an extra that most points don't have. In the standard, one stretch of words may have a function in each of several dimensions. That is the curator's "multiple tags" (1f009bb9-f887).
- **Five layers need the talk read:** the act, what it goes back to, whether a message got across, how the act is meant, and where a name was explained. The episodes come in the same pass.
- **Four more need only the marks:** what a claim rests on, the kind of a question, the kind of an episode, the topics. They cost a fraction and can be repeated.
- **Of 48 values, 41 are the standards' own.** Seven are ours. "What is ours" gives the reason for each.

**The sources, read for this file.** The definitions below are theirs, shortened.
- ISO 24617-2, the draft of 2019 (https://dit.uvt.nl/DIS%2024617-2_2019-09-11-HB.pdf): the definitions in annex F, the finer feedback in annex E.4.4, the relations between acts in table E2. The chapter of Bunt and others, 2017, on how well annotators agree (https://people.ict.usc.edu/~traum/Papers/iso-2017.pdf).
- Graesser and Person 1994, table 1: the categories of questions (https://talkbank.org/class/access/0docs/graesser1994.pdf).
- IBIS: Kunz and Rittel 1970 (https://escholarship.org/uc/item/5cj786v8) for the types of issues, Conklin and Begeman 1988 for the links.
- QOC: the page of the group that made it (https://europe.naverlabs.com/history/past-research/design-space-analysis/). The paper of 1991 itself I couldn't get.
- How speakers say what they know a thing from: World Atlas of Language Structures, chapter 77 (https://wals.info/chapter/77).

Copies lie in `/tmp/claude-0/s/942566632896/scratchpad/vocab/`.

## 1. Each query, and what answers it

"By script" is what no model has to be asked for: who speaks, the time, the ID, the passage itself, marked quotes, calls, files in hand, how full the context was, workers, commits. *Topic* is made from the subjects of all points after the reading (section 6).

| Query | Marks that a reader sets | By script | What comes back |
|---|---|---|---|
| 1 What do you still owe me? | the curator's `question`, `request`, `suggest`, `accept` of an offer, all that is `standing`; the coordinator's `promise` and `accept`; what leads to them: `answer`, `executionPositive`, `reject`; `deferred`; `restates` | the state of each (section 7); commits and workers after it; whether a skill or hook holds a promise; `closings` | a line for each thing owed, oldest first, with its words, what was done since, and what closed it |
| 2 What did you put off, or decide without me? | the coordinator's `decide`; `deferred`; a later point that leads to it | which never came back; the review queue and held list with their history | the postponed ones and the defaults, those that never came back on top |
| 3 What did I ask for on this work, and what of it is missing? | the curator's `request`, `suggest`, `accept`, `reject`, `decide`, `standing`, with the reasons inside their words; `replaces`; topic | the cutting and joining to a given length; the scouts' reports | the curator's words on the matter in order, a replaced one marked. Whether a text carries them is an agent's question, with this in hand |
| 4 What did my yes cover, and where did it fall apart? | the curator's `accept` and the offers it leads to; `conditional`, `uncertain`; later `reject`, `negative`, `alloNegative` on the same work | the offers of the last texts that no yes leads to; the brief, the run, the commit; how full the context was | the yes beside the whole offers; what was not covered; then brief, work and the next word |
| 5 Where did we talk about this? | topic, act, what it goes back to; `replaces`; `uncertain` on a thought said aloud | first and latest; a search for words beside it | every passage with the one that it answers |
| 6 Where did you go wrong? | the curator's `reject` and `negative`; `autoNegative`, `alloNegative`; the coordinator's `retract`; `restates`; an earlier `standing` on the topic | what was in hand; how full it was; the rule and its date | each case whole, ready to be sorted by cause |
| 7 What do I do again and again? | episodes with the kind of their issue; acts in order; the kind of each question; what each goes back to | laying the episodes side by side | episodes as lists of moves; all questions alone |
| 8 Where do we stand on this? | episodes, topic, `decide`, `accept`, `replaces`, `deferred` | the states of query 1; the runs, commits and workers | a line for each episode, then settled, open, waiting |
| 9 I'm in the wall of text | what each act goes back to; `autoNegative`; `restates` | the quotes and how far back they reach; the coordinator's points that nothing of the curator's leads to | the start of the thread, the way from there, what has no reaction |
| 10 Did you get what I meant? | the five values for "did it get across"; `restates` | the curator's points that nothing in the next texts leads to | where the meaning was lost, said again, found |
| 11 What older talk belongs to this? | topic; what it goes back to | shared names; what the context holds | candidates. A cheap model drops what changes nothing |
| 12 How often, and rarer since the rule? | any act or extra, by topic | weeks, turns, the rule's date | a count with every case behind it |
| 13 What am I quoting, and what became of it? | what an act goes back to, for references in their own words; `replaces` | marked and spoken quotes; the state | the passage, and whether it is settled |
| 14 Did I decide this already? | the curator's `accept`, `reject`, `decide`, `standing` on the topic; the coordinator's `offer` and `decide` | an offer without a yes; the entry of the record | decided, offered and never answered, put off, or taken by the coordinator |
| 15 Did you tell me something else before? | the coordinator's `inform` and `answer` on the topic; what they rest on; `retract`, `replaces`, `uncertain` | the files in hand at that moment | the statements in order of time, each with its ground |
| 16 Don't we have this already? | `executionPositive`; claims that rest on somebody's word (`quotative`); the curator's act on them | the workers with briefs and reports | the attempts on one topic, what came out, what the curator said to it |
| 17 How did we arrive at this? | the chain of what each goes back to; `replaces`; episodes | commits and runs by time | the chain backwards, a link for each step |
| 18 Did you ever explain this name? | `definition` | every place where the name stands, and who used it first | the place where it was explained, or "only used" |
| 19 How did we do this last time? | `standing` on the topic; `accept`; later `retract` and `negative` | how runs and commits were named; what the skill says | the agreed way, a later change, the last time it went right |

What no mark answers, on purpose: whether a text carries a requirement (3), what was lost between a brief and the work (4), whether a practice should have been followed (12). An agent thinks about these, with the passages that a script cut for it.

## 2. The lines

**points**, one for each separate thing. Two things that could get different answers are two points.

    {"id": "c2622ea3-8415.1", "at": [0, 24], "act": "accept", "to": ["cd095b97-1d78.3"], "to_at": [852, 944],
     "says": "The curator wants the hook switched on at once.", "subject": "copy hook"}
    {"id": "b23ce94b-09fe.1", "at": [0, 56], "act": "request", "more": ["standing", "negative"], "to": ["82ed8c1f-bb5c.3"], "to_at": [294, 381], …}

- `at`: the words, from the first to the last, with reasons, doubts and examples.
- `act`: one of the eleven values of section 3.
- `more`: the extras of sections 4 and 5. Empty for about half of the points.
- `to`: the point or the work that set it off: the standard's functional and feedback dependence. "-" if nothing did. `seek` instead, with words to search for, if it lies before the text that the reader got.
- `link`: `["restates", ID]` or `["replaces", ID]`, only where it applies. So a question asked again because the answer missed can lead to that answer and to the first question.
- `says`: one plain sentence, at most 20 words. It mends the dictation, and the later steps read it instead of the talk. No query gives it back in place of the words.
- `subject`: two to five free words. Queries 3, 5, 8, 11 and 14 to 19 stand on the topics made from it.

**definitions**: `{"id": …, "at": …, "name": "distance to the goal"}`, one for each name that is explained.

**episodes**: where it begins, `subject`, `wanted`, `came`. The field `done` is struck: the points with `executionPositive` say it.

Who speaks and when is in the record. Whether a point is open is worked out each time anew.

## 3. The act: eleven values, one for each point

From the standard's general-purpose functions, in the dimension Task. **The reader goes down this list and takes the first that fits:**

1. Takes back or admits something of their own: `retract`
2. Says yes to what the other put forward: `accept`. Says no, or only that it's wrong: `reject`
3. Gives what a question asked: `answer`
4. Wants something: to know, `question`; to have it done or be so, `request`; to have it considered, `suggest`
5. Binds themselves: if the other agrees, `offer`; anyway, `promise`
6. Settles what nobody put to them: `decide`
7. None of these: `inform`

**An order stays a `request`,** also when it replies to a question or finds fault. "JSONL" (0dbff12e-a9d5) replied to "What's still missing or wrong?". It is a request, since it is owed from then on.

**question** (ISO Question): the speaker wants the information, assumes that the other has it, and presses for it.
- "What is the gather doing that it takes 50 minutes to merge patches from 7 workers?" (bc3f35a3-9d0d). The coordinator: "Which of the six is wrong, or what's behind your words that I still don't see?" (07a97c77-18e6)
- Neighbour `suggest`: a question wants to know how it is. "Can't we do it so?" puts a way forward. A rhetorical question is none.

**request** (ISO Request, with Instruct): the speaker wants the other to do something, in the manner or as often as stated.
- "Read the conversation from the past session and then fix it." (8450ee64-a40c). The coordinator: "Before you compact, tell me" (83b1307f-8986)
- Neighbour `suggest`: after a request the thing is owed. After a suggestion an answer is owed.

**suggest** (ISO Suggest; a position in IBIS, an option in QOC): the speaker wants the other to consider a way.
- "Can't we speed up tail end of climb batch workflow by parallelizing independent parts?" (8ab0b1c3-9b55). The coordinator: "What I'd take: the 2K limit." (b088c242-61a5)
- Neighbour `offer`: an offer waits for a yes, and then the speaker acts.

**offer** (ISO Offer): the speaker will do it on condition that the other agrees.
- "Shall I shorten the IDs from 16 to 12 digits in the workbench?" (40af3ebc-973f), "May I start the two pilots now, for about 5M tokens?" (d4ca84af-0fc5)
- Neighbour `question`: here a yes sets work going. An ask for two things is two offers.

**promise** (ISO Promise): the speaker binds themselves to do it, without waiting for a yes.
- "I'll commit the repository's version when run 2 lands." (00df1f9c-d0b2), "When you are back I give you the timeline in plain English" (ab4bfd4f-e80e)
- Neighbour `accept`: if the other had asked for just this, "I'll do it" accepts. Query 1 treats both alike.

**accept** (ISO Accept Offer, Accept Suggest, Accept Request, Agreement): the speaker says yes to it, will do it, or has begun.
- "Of course, switch it on." (c2622ea3-8415). The coordinator: "I'm rewriting it now." (b16d334b-2cfe)
- Neighbour `answer`: a yes to somebody who wanted to know is an answer. Work that is finished is `inform` with `executionPositive`.

**reject** (ISO Decline Offer, Decline Suggest, Decline Request, Disagreement): the speaker says no to it, or holds what the other said or did to be wrong.
- "Welcome to the performance cargo cult. Hell, no!" (c67e9844-c87d). The coordinator: "That is not a small prototype." (a97589dc-3c8d)
- Neighbour `request`: if the words say how it shall be instead, that counts, with `negative`.

**answer** (ISO Answer, with Confirm and Disconfirm): the speaker gives the information that the other asked for.
- "Merging the patches took only about three minutes, and there were ten of them, not seven." (78b09f65-1ce5), "Nothing is dangling." (36c9422f-e9d4)
- Neighbour `promise`: "I'll look" answers nothing. Only a question can be answered. A finished work closes a request by `executionPositive`.

**inform** (ISO Inform): the speaker makes information available, and none of the others fits.
- "So now I have reached the moment of your last compaction" (9d342a9f-2286). The coordinator: "220 of them share their time with another one" (bc72c45f-4a45)
- Neighbour `decide`: an inform tells how it is, also when it tells of finished work.

**retract** (ISO Retraction, widened by us): the speaker takes back something of their own, said or done, or admits it as a mistake.
- "I should have waited for a clear yes" (dc7657a4-c4f8), "You asked about that this morning, and I left it out." (0812b0b7-ae5d)
- Neighbour `accept`: "You're right" alone accepts. As soon as the speaker's own fault is named, it's a retraction, also inside an answer. A script counts it as an answer too.

**decide** (ours): the speaker settles something, or takes it as settled, and nobody had put it to them.
- "I've told the builder to drop them unless it finds a real need." (f58b80b9-c1c2). The curator: "I decided that uh, maintaining compiler library and interpreter library is wrong." (b093c6c6-0377)
- Neighbour `accept`: a yes or a choice among things offered isn't `decide`. The test: could one point to the words that asked for it?

**The standard's full name comes from a script,** by what the point leads to. `accept` that leads to an offer is acceptOffer, to a suggestion acceptSuggest, to a request acceptRequest, to anything else agreement. In the same way `reject` becomes declineOffer, declineSuggest, declineRequest or disagreement. So the reader has two words for these eight. The standard's notes name just these two, Accept and Reject, as the terms of an older scheme for the same functions.

**What the reader takes from the coordinator's long texts:** offers, suggestions, promises, what it settled, finished work, admissions, the answer to each question, and a passage that the curator later answers or doubts. New for query 15: a number, a cause or a finding on which an offer, a suggestion or a decision of the same text rests. Its other explanations have no point.

## 4. Did it get across?

The standard's dimensions Auto-Feedback (the speaker's own understanding) and Allo-Feedback (the other's). At most one for each point, beside its act, and only where the words say it. By annex A.1.4, understanding that merely follows from a fitting answer isn't marked.

**autoNegative**: the speaker says that they couldn't process what was said: not understood, lost, too much at once.
- "I don't know what this means." (40623277-b896), "I'm not sure I understand what you're proposing." (648a1f75-adf4)
- Neighbour: a plain `question`, whose asker has understood the text and wants to know more.

**autoPositive**: the speaker shows how they understood it, by saying it back in other words, also as a question.
- "What you're after is the family of files around each transcript" (3d1984a3-2fb2). The curator: "is this correct understanding of the problem?" (3d439130-1603)
- Neighbour: `accept`, a yes that says nothing back.

**alloPositive**: the speaker says that the other understood rightly.
- "I'm confirming this is the correct understanding." (468829d7-df35). The coordinator: "Your understanding is right, with one nuance." (ab4bfd4f-e80e)
- Neighbour: `accept` alone is a yes to the plan. This is a yes to the reading of it. Both can hold.

**alloNegative**: the speaker says that the other did not understand, or misread.
- "I still see you do not understand what I'm aiming for with the workbench as a substrate." (b23ce94b-09fe), "That's not what I meant. There is a script that counts your token spent." (2498890d-dadc)
- Neighbour: `reject` alone, where the meaning had arrived and the thing is wrong.

**feedbackElicitation**: the speaker wants to know whether the other understood.
- "Do you understand the task?" (34a56dea-7037). The coordinator: "Is this the structure you mean" (3d1984a3-2fb2)
- Neighbour: "Did I understand it correctly?" is about the speaker's own understanding, so `autoPositive`.

Of the coordinator's four words, "understood", "not understood" and "misread" are here. "Too much at once" is not a value of its own: no query asks for it apart from "not understood".

**executionPositive** (a finer level of the same dimension, annex E.4.4): the speaker has carried out what was asked, accepted or promised, and it is finished. It has a layer of its own, because query 1 closes things with it.
- "The gentler hook is on now." (b88d0dc8-768f), "The four explainers are committed" (150f8897-71b4)
- Neighbour `accept`: "running", "started" and "sent a worker" accept. The test: is anything of it still to come?

## 5. How the act is meant

Extras to any act. The first two are the standard's qualifiers with its default: without a mark the act is certain and unconditional. The third is its sentiment qualifier.

**conditional**: the speaker will do it, wants it or agrees only if something holds.
- "unless there is a really big conflict with something in our project" (09cf4026-ccfe). The coordinator: "If it stays green, you are right that it is a silent failure" (1fb54ae4-fab3)
- Neighbour: a time. "When run 2 lands" is no condition.

**uncertain**: the speaker says that they aren't sure that it is right, or that they want it.
- "I guess, yes, and probably more." (103e2b24-299f). The coordinator: "By my estimate, it would have saved about 35K of the 112K" (da489415-dcf0)
- Neighbour: politeness. "I think" and "like" alone are no doubt.

**negative**: the words also say that something was done or said wrongly, needlessly or too slowly.
- "Why are you doing this work yourself instead of delegating to worker?" (51f34bad-9fd1), "why did you have to call it 3 times?" (1127997e-367a)
- Neighbour: `reject`, whose words do nothing else. Anger alone is no fault. The standard means any displeasure with the content; we take only a fault that is named.

**standing** (ours): it is to hold beyond this one time: a rule, a requirement, a measure to judge by.
- "The ones should sit next to the conversation, not in it." (b23ce94b-09fe), "But not compromise integrity." (8687bc2f-0712)
- Neighbour: a `request` that is over once it's done. The test: would a later change still have to obey it?

**deferred** (ours): the matter is put off: not now, later, it will come back.
- "we should discuss first, but later, hold for now" (7ecbfcdb-e87a). The coordinator: "That comes back to you as a plan after the trace lands" (447d92ba-0258)
- Neighbour: a `promise` with a date, where the work goes on. The test: could it have been settled now?

**Two links,** each to an earlier point of either speaker:

**restates** (Restatement, ISO 24617-8, table E2): the same speaker says or asks the same thing again.
- "I was asking you earlier if everything we discussed before is already in. Did you reflect?" (16aa0675-1f08). The coordinator: "What's missing is your answer from the last message: launch it with three workers at once?" (37759c85-92b5)
- Neighbour: a further point on the same matter, which brings something new.

**replaces** (a link of IBIS, by the text of 1988): from now on this holds instead of the earlier one, whoever said that.
- "it changes item 14's default." (5e972848-106b), "The old 16-digit form goes completely" (b508899c-34d7)
- Neighbour: `retract` says that the old one was wrong. `replaces` says that a new one stands in its place. Both can hold.

### Where a name was explained

Not an extra but a line of its own, with the name and the words, since most explanations are no point.

**definition** (a category of Graesser and Person, "What does X mean?", used here for the text that answers it): the coordinator says in plain words what a name, a code or a figure stands for.
- ""Closing the tower" is not a programming closure." (eb52ede7-7357), ""Distance to the goal" is that count: 93 now, zero when one library serves both worlds." (a3192848-6697)
- Neighbour: a name that is only used, or explained by another unknown one. The test: does somebody who meets the name here for the first time know afterwards what it is?

## 6. The layers that need only the marks

A script takes the points out, with the paragraph around them. A cheap reader gives each a value. Nobody reads the talk again, so a change of these lists costs little.

### What a claim rests on

For each `inform` and `answer` of the coordinator's that states a fact, by its own words. Linguists call this evidentiality. The atlas has direct and indirect evidence, and divides the second in two. A script then sets the value beside the files that were in hand.

- **direct**: the speaker looked, ran, read or counted it. "So I've now measured it properly, over all 1.68M records" (40af3ebc-973f), "I read all your messages from this morning again" (82ed8c1f-bb5c). Neighbour: a worker's count is `quotative`.
- **quotative**: somebody else said it: a worker, a report, a document. "by the workers' reading of 12 episodes" (745cea2f-7912), "What the brief found, in the team's own words" (bad4d41d-5760). Neighbour: a source that the speaker opened for just this claim is `direct`.
- **inferential**: concluded from something in hand. "most of the last 14 minutes, in my view" (78b09f65-1ce5), "That's why it felt different." (da91ddf2-4c53). Neighbour: `memory`, where nothing was in hand.
- **memory** (ours): recalled or guessed, nothing looked at. "This is from memory. I haven't looked it up." (fc125eca-f1ef), "That is my guess; I did not check it." (0f3e30b1-15e1). Neighbour: `inferential`.
- **No value** if the words don't say. Query 15 then says just that. I expect it to be the most frequent case.

### What a question is after

For each `question`, one value out of the categories of Graesser and Person. Their rule for two that fit: the more special one goes before *verification*, and one that wants a long answer before one that wants a short one.

- **verification**: is it true, did it happen? Three finer values are ours, since 35 of the 112 questions of the trial fall here:
  - *state*: how far is it? "Does it work?" (68f28ffe-4a81), "Did it land?" (e42ad6ad-76f0). Neighbour: *coverage*, answered by holding two lists together, not by a stage of work.
  - *coverage*: is everything in? "Did you get all my points" (8bd0dd34-9c9b), "Did we write all the requirements down" (40c9a236-31ea). Neighbour: *state*.
  - *grounds*: what does it rest on? "did you check the full history of them?" (2a0cb49d-7f23), "Where does this come from?" (9052267d-56ba). Neighbour: *causal antecedent*, which takes the thing as true and asks how it came about.
- **concept completion**: who, what, which, when? "What was my last direct quote" (7def39bc-e572), "What are the two measures that are currently at 0" (fca48d75-7bee). Neighbour: *definition*, where the word itself isn't clear.
- **quantification**: how many, how long? "How long is the original?" (d9918a92-7fed), "how much overhead does the measuring machinery have?" (a5869751-2806). Neighbour: *judgmental*, where not a number but its weight is wanted.
- **definition**: what does X mean? "ten-process protocol?" (c40573e4-333e), "What counting order? What artifacts?" (90a56734-8867). Neighbour: *concept completion*, where the word is clear and a fact is missing.
- **comparison**: how is X like Y, or different? "So did you now tell me the same standards or different standards?" (35e663af-40fd), "Wasn't it much shorter previously?" (e0c763f4-552b). Neighbour: *verification*, where nothing is held against something else.
- **instrumental/procedural**: how is it done? "how are you recording times?" (a5869751-2806), "How do we set up backups of these lenses and Workbench substrate, the conversation?" (fb5d5dd9-c9df). Neighbour: *causal antecedent*: "because" answers that, steps answer this.
- **causal antecedent**: what led to it? "how did they drift away from that design?" (1e37b442-9959), "What's causing the does this time?" (6e5d381f-15ab). Neighbour: *goal orientation*, which asks for the purpose.
- **goal orientation**: what is it for? "what was the motivation there?" (e2715f24-38bd), "Why would you have to send Scout here?" (edc94f53-1885). Neighbour: *causal antecedent*, where nobody meant it so.
- **expectational**: why didn't it happen? "Why is our ASM story not up to date?" (b03e040d-bbb5), "is something preventing you from setting the correct dates on the transcript files?" (a8ac4045-b303). Neighbour: *causal antecedent*, about something that did happen.
- **causal consequence**: what follows from it? "how does that reflect on microGPT running fast?" (099dbbd1-01b5), "What does it mean for me?" (95487b84-0523). Neighbour: *judgmental*, which asks for its worth.
- **judgmental**: what do you think of it, how much does it matter? "How important was it for us to sort by date?" (e408740f-42f1), "Am I taking it too far?" (1f009bb9-f887). Neighbour: *verification*, which a fact can settle.

Beside it two yes-or-no fields. **check** (ISO Check Question): the asker believes that it's so and wants it confirmed, as in "You delegated this to worker and you'll review the diff, right?" (29abccd8-f64b) and "It starts working and you commit it later, right?" (c2622ea3-8415). And whether the question is about our way of working or about the work itself (query 7).

### What an episode is about

One value out of the four types of issue that IBIS names. Query 7 finds design and troubleshooting by it.

- **instrumental**, "Is X the appropriate means to accomplish Y in this situation?": how to do it. The files of the lenses (from b23ce94b-09fe), the filter of the conversation (from fb5d5dd9-c9df)
- **deontic**, "Shall X become the case?": whether to have it. Whether the monitor stays (from 9ea9c86c-4a50), whether one library serves both paths (from 1e9c357c-9a08). Neighbour: *instrumental*, once it's wanted. For query 7 both are design.
- **explanatory**, "Is X the reason for Y?": why it came about; troubleshooting and post-mortems. The test suites that ran for one letter (from 02b8669a-091e), the step that ran twice (from d1fe9426-84bb). Neighbour: *factual*, where nothing has to be explained.
- **factual**, "Is X the case?": where things stand. The landing and the pilots (from 2d38e0f9-dfe3), the hook and the check (from e78661dc-91fa). No value for a boot or a clear.

### Topics, closings, links over the borders of parts

As READING.md describes them, with the new names. **Topics** are grouped once from all subjects. **closings** has a line for each open point that a cheap session finds settled by a later point or a commit. **replaces** and **to** over the border of a part are found among the points of the same topic.

## 7. What a script makes of the marks

**What is owed.** What can wait: the curator's `question`, `request`, `suggest`, the `accept` of an offer, and all that is `standing`; the coordinator's `promise`, and its `accept` of a request. Its state:

- *open*: nothing leads to it but questions, or its own `restates`
- *taken on*: the coordinator's `accept` leads to it
- *put off*: `deferred`
- *said to be done*: an `answer` or `retract` leads to the question; `executionPositive` leads to the rest
- *refused*: the coordinator's `reject` leads to it
- *closed*: the curator's `accept` or `alloPositive` leads to what said it was done, or a commit is found for it

Silence closes nothing. So three marks can close a thing wrongly: `answer`, `executionPositive` and the curator's `accept`, each with a wrong `to`. PILOT-PLAN.md sets their bar highest.

**An example for query 4.** The curator's "Definitely, yes." (3bad5e5c-a7c5) leads to two offers that they quoted (10646962-2024, 32b2baa6-11b2). A third offer stood in a text between (27a99000-8b1e), and no `accept` leads to it. The script shows it as "not covered by this yes". Nine minutes later the curator asked just that: "Was this included in the test" (7bc86223-4c9a).

**An example for query 1.** The coordinator's offer to shorten the IDs (40af3ebc-973f), the curator's `accept` (806c0bd8-ab6a), "It's decided and underway" (b508899c-34d7, `accept`: taken on), "The IDs are now 12 digits" (e7f22f3d-60f9, `executionPositive`: said to be done). The commit 6553ef9ff7 of 11:47 closes it.

## 8. What goes into one question

**Two groups for the readers of the talk:**
- **A, who does what:** points with act and `to`, `executionPositive`, `standing`, `deferred`, `conditional`, `uncertain`, `negative`, the two links, the episodes. Queries 1 to 4 rest on it.
- **B, how it got across:** the five values of section 4 and the definitions. It needs both sides' texts, but few of its lines have to do with A.

A reader of large pieces gets A and B in one question, or in two. The pilot compares that. The trial's one question held 15 values that every point needed. A has 11 of these, and eight extras for some points.

**A question of its own, over the marks:** section 6. Each is one small choice about a short passage. That should be work for the smallest reader, and the pilot tries it so.

**Turn by turn,** right after something was said, A and B fit without change, as every value can be set from the message and the texts before it. Only `to` is a question of its own there: the reader gets the list of open points. The smallest reader isn't safe for it. In the test of 24 December it made 40 wrong ties beside 40 right ones.

## 9. From the marks of the trial to these

| Before | Now |
|---|---|
| question | `question`; "Do you understand?" gets `feedbackElicitation` |
| request | `request` |
| proposal | `offer` if the coordinator waits for a yes, else `suggest` |
| decision | `accept` or `reject` by its tie; else `decide`, or `request` for a go that nobody had asked for |
| correction | the curator's: `reject`, or `request` or `question` with `negative`; the coordinator's own: `retract` |
| criterion | the extra `standing` on whatever act it is |
| promise | `promise`; `accept` if it was asked for |
| report | `inform`, with `executionPositive` if finished |
| statement | `inform`; `answer` if it answers a question |
| answers, accepts, rejects | now in the act |
| takes up | `to` |
| repeats | `restates` |
| opens | `to`: "-" |

A script gives 654 of the 797 points of one reading their new act without doubt. Held against my own marks, 71 of 90 of these acts were the same. The extras can't be derived. So the three stretches of the trial serve as a check and are read anew. Nothing else had been read.

**The known trouble spots.** The counts are pairs of points that two readings of the trial marked differently.

1. **Opens against takes up** (15 of 319 of the curator's). "Opens" is no value any more. The reader gives the line that a stranger would have to read first to see why this was said, "before" if it isn't in the text, or "-". Where two readers differ, the line counts, not the "-".
2. **Rejects against takes up** (18 and 19 of 319). Few of these are plain refusals. Most are wishes, rules and questions that set something aside in passing, such as "The ones should sit next to the conversation, not in it." The wish now gives the act, and it leads to the same line for both readers. Whether a fault is named with it is left to `negative`. So part of the doubt stays, but there it costs query 6 a case and closes nothing.
3. **Accepts against answers, and answers against takes up** (20 to 29, and 19 to 27, of 457 of the coordinator's). What was asked decides. After a question: `answer`. After a request: `accept` while something is still to come, `executionPositive` at the end. A script can check this.
4. **Argument** (two readers agreed on 56 of 100). No value. The reason lies inside the words of its point and comes back with them. A reason said apart is an `inform` that leads to the thing. Whether it supports or objects (the words of IBIS) is asked in the study of deciding, over the points of an episode.
5. **Criterion** (64 of 100). It is no act but a property of one, so now an extra with a test. The trial called it QOC's word, and that was only half true: there, criteria are the reasons that argue for or against an option. A rule such as "ask me first" isn't one.
6. **Reproaches put as questions.** Always `question` with `negative`, if any answer could be given: "How can it be misconstrued as that?!" (15735804-0b65). An outcry that no fact could answer is a `reject`.
7. **Decisions made by a question.** Five of 16 known decisions had neither the kind nor the tie. The standard says: judge by the function, not by the form. "Can't we" is `suggest`, "How about you review" is `request`. A query for decisions asks for `accept`, `reject`, `decide`, `request`, `suggest` and `standing`, not for one kind.
8. **Several questions in one mark.** Each question is a point, unless it only says another again. A script lists every point with two question marks in its words, for one look.
9. **Words that no mark holds** (3 to 6 of 100 of the curator's). A script lists each run of 15 words or more, and the reader is asked for these once.
10. **Two kinds on one point** (one in ten). There is one act. What was the second kind is now an extra, or a second point.
11. **Report against statement** (12 and 16 of 457). Both are `inform`. Only `executionPositive` tells them apart, and for that something must be finished.
12. **A promise that is kept by a report.** The report leads to the promise too. A point may lead to two.

**What marking by hand showed.** I marked 159 points in two stretches (24 December from 11:20, 20 September from 14:48). Each value of sections 3 to 5 occurred there, `restates` and `replaces` only once or twice. 77 points had an extra. Nine times my first choice of the act had to be changed once the rules above were written: most often `reject` or `request` for a wish that finds fault, and `accept` or `inform` for work that was finished. The order in section 3 comes from these.

## 10. What is ours, and what is left out

**Ours, seven values:**
- `decide`: the standard has only answers to somebody's offer. Queries 2 and 14 ask for what was settled without one.
- `standing`: the standard's Request covers "how often", without a mark for it. Queries 1, 3, 12, 14 and 19 have to tell a rule from an errand.
- `deferred`: queries 1, 2 and 8. The standard has "Not now" only as a decline.
- `memory`: query 15. The atlas has no value for a speaker with nothing in hand.
- *state*, *coverage*, *grounds*: query 7. *Verification* holds a third of all questions and tells the coordinator nothing about what to look up.

**The standard's, used more widely than there:** `retract` (there only within one turn), `autoPositive` (also when it's put as a question), `negative` (only a named fault). `definition` is a category of questions, used here for the text that answers one.

**Left out of the standard:** the dimensions of turn taking, time, contact, slips of the tongue and courtesy, since no query needs them. Setting apart yes-or-no, who-or-what and choice questions: the categories of section 6 say more. Instruct, Confirm, Disconfirm and Correction, each a finer case of a value we have. Of the 18 categories of questions: disjunctive, feature specification, example, interpretation and enablement, which go to their neighbours, and assertion and request, which are acts here.

**Left out of the queries:**
- *Whether the next text misread them, or took only a part* (10). For each reply a reader would have to weigh two texts against each other, which costs nearly a second reading. The marks give what was dropped, and where somebody said that it was misread. The study asks the rest, over those cases.
- *For and against* (7, 8, 17) as a mark: see trouble spot 4.
- *Whether an answer held* (13): a later `reject` or `retract` shows it.
- *Where a fact was told, apart from a name* (18). Most of the coordinator's explanations have no point. A search for words finds them.
- *What was called for and not done* (12), who was at fault, how strong the words were. An agent's judgement over cases.
- *How firm a yes was,* in degrees. `uncertain` and `conditional` say it in two steps each. The standard's study found that this is enough to hold what people express.
