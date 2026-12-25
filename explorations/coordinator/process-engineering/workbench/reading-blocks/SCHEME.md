<!-- The annotation scheme for marking the conversation between the curator and the coordinator, made backwards from the nineteen queries of index-requirements.md, 2026-12-24; mended the same evening after two critics had tried it on the queries and on 30 messages. For whoever changes the reader's text (instruction.py), the check (marker.py) or the queries (marks.py): which marks answer each query and which of them a script sets; the layers, their fields and their values, each with the standard's definition, two real examples by ID and its nearest neighbour; what goes into the first and into the later goes; what a script derives, above all what is owed; how the marks of TRIAL.md carry over, with a rule for each known trouble spot; what is ours, what is left out; what the critics found and what became of it. Changed the same evening by the pilot: three values went, two became a step over the points, three acts got new borders; PILOT.md beside it holds the numbers. Mended once more that evening, after two judges and a review of the pilot: what makes two points of one, what a tie has to say, and that only a commit or the curator's own word closes a line; the step "closings" is gone. Section 7 rewritten the same night, when the queries were mended: "done" by a tie to the very point alone, the groups of what is owed, a yes with its whole message, the coordinator's side in a worker's context. All this is called the annotations of the conversation; one of them is a mark. The curator has not seen it. -->

# The marks and their values

## In short

- **A mark is a dialogue act** as ISO 24617-2 defines it: a stretch of words, what the speaker does with it, and what it goes back to. The old scheme had nine kinds and six ties. Here one value says both, since in the standard "accept" and "answer" are functions that point back.
- **Each point has one act, out of eleven.** Everything else is an extra that most points don't have. In the standard, one stretch of words may have a function in each of several dimensions. That is the curator's "multiple tags" (1f009bb9-f887).
- **The first go reads the talk:** the act, what it goes back to, whether it says that work is finished, which words were wrong, where a name was explained, and the episode.
- **What closes a line** is a commit or the curator's own word, and nothing else (468829d7-df35). That the coordinator says it is done stands beside the line, with its words, and the line stays on the list.
- **The later goes read only the points:** which point holds two things, how a point is meant, whether it got across, what says an earlier point again or takes its place, whether a claim is somebody else's, then the topics. None of them closes anything. The critics found that a reader who is asked for everything at once passes the extras over. A later go costs less and can be repeated.
- **Of 44 values, 34 are the standards' own.** Ten are ours. "What is ours" gives the reason for each. The pilot struck three: `direct`, `inferential` and `memory`.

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
| 1 What do you still owe me? | the curator's `question`, `request`, `suggest`, `decide`, their `accept` of an offer or of a listed way, all that is `standing` or `autoNegative`; the coordinator's `promise` and `accept`; what leads to them: `answer`, `executionPositive`, `reject`; `deferred`; `restates` | the state of each and its group (section 7); the commit whose message names it; other commits and workers after it; whether a skill or hook holds a promise | an entry for each thing owed, on its matter, with its words and the promises that hang on it: first what was found wrong again, then what was promised, asked for, put off. What is said to be done is counted, and printed when asked for |
| 2 What did you put off, or decide without me? | the coordinator's `decide`; `deferred`; a later point that leads to it | which never came back; the review queue and held list with their history | the postponed ones and the defaults, those that never came back on top |
| 3 What did I ask for on this work, and what of it is missing? | all points of the curator's on the topic, whatever their act: an idea such as "That's the vision of associative memory" (ef5c212a-3f73) is an `inform`; `replaces` | the points of both sides that a tie joins to the matter; the cutting and joining to a given length; the scouts' reports | the curator's words on the matter in order, a replaced one marked; between them, named as the coordinator's, its answers, decisions, promises and postponements; what waits for the curator. Whether a text carries them is an agent's question, with this in hand |
| 4 What did my yes cover, and where did it fall apart? | the curator's `accept` and the offers it leads to, with every place that `restates` them; `conditional`, `uncertain`; later `reject`, `negative`, `alloNegative` on the same work | the offers of the last ten texts that no yes leads to; what was launched in that turn, also where nobody had said yes to it; the brief, the run, the commit; how full the context was | the yes in its whole message, the whole text that it answers, its offers; every other offer around it, put off, refused, spoken to or untouched; then brief, work and the next word |
| 5 Where did we talk about this? | topic, act, what it goes back to; `replaces`; `uncertain` on a thought said aloud | first and latest; a search for words beside it | every passage with the one that it answers |
| 6 Where did you go wrong? | the curator's `reject` and `negative`; `autoNegative`, `alloNegative`; the coordinator's `retract`, and what it `retracts`; `restates`; an earlier `standing` on the topic | what was in hand; how full it was; the rule and its date | each case whole, ready to be sorted by cause |
| 7 What do I do again and again? | episodes, also two that run side by side; acts in order; what each goes back to; later, over the marks, the kind of each question and of each episode | laying the episodes side by side | episodes as lists of moves; all questions alone |
| 8 Where do we stand on this? | episodes, topic, `decide`, `accept`, `replaces`, `deferred` | the states of query 1; the runs, commits and workers | a line for each episode, then settled, open, waiting |
| 9 I'm in the wall of text | what each act goes back to; `autoNegative`; `restates` | the quotes and how far back they reach; the coordinator's points that nothing of the curator's leads to | the start of the thread, the way from there, what has no reaction |
| 10 Did you get what I meant? | the five values for "did it get across"; `restates` | the curator's points that nothing in the next texts leads to | where the meaning was lost, said again, found |
| 11 What older talk belongs to this? | topic; what it goes back to | shared names; what the context holds | candidates. A cheap model drops what changes nothing |
| 12 How often, and rarer since the rule? | any act or extra, by topic | weeks, turns, the rule's date | a count with every case behind it |
| 13 What am I quoting, and what became of it? | what an act goes back to, for references in their own words; `replaces` | marked and spoken quotes; the state | the passage, and whether it is settled |
| 14 Did I decide this already? | the curator's `accept`, `reject`, `decide`, `request`, `standing` on the topic, a bare "2" with the way that it chose; the coordinator's `offer`, `suggest` and `decide` | an offer without a yes; the entry of the record | decided, offered and never answered, put off, or taken by the coordinator |
| 15 Did you tell me something else before? | the coordinator's `inform` and `answer` on the topic; what they rest on; `retracts`, `replaces`, `uncertain` | every number with its unit in the sentences on a matter (`marks.py --figures`), also where no point stands; the files in hand at that moment | the statements in order of time, each with its ground |
| 16 Don't we have this already? | `executionPositive`; claims that rest on somebody's word (`quotative`); the curator's act on them | the workers with briefs and reports | the attempts on one topic, what came out, what the curator said to it |
| 17 How did we arrive at this? | the chain of what each goes back to; `replaces`; episodes | commits and runs by time | the chain backwards, a link for each step |
| 18 Did you ever explain this name? | `definition` | every place where the name stands, and who used it first | the place where it was explained, or "only used" |
| 19 How did we do this last time? | `standing` on the topic; `accept`; later `retract` and `negative` | how runs and commits were named; what the skill says | the agreed way, a later change, the last time it went right |

What no mark answers, on purpose: whether a text carries a requirement (3), what was lost between a brief and the work (4), whether a practice should have been followed (12). An agent thinks about these, with the passages that a script cut for it.

## 2. The lines

### What is stored

Two lenses of the workbench, `annotations/` and `glosses/`, beside `conversation/` in its folder. They have a file for each part of the conversation, from one compaction to the next, and in it a line for each message or text that holds marks. The scripts read this form. `annotations.py` makes it once a part is read, from the files that the steps of the reading leave.

    {"id":"8f9fb423-d47b", "episode":"e0c763f4-552b.1", "subject":"checks after repair", "topic":"the time that the gate takes",
     "points":[{"n":2, "at":[352,704], "act":"answer", "to":["5603c546-d1d8.2"], "subject":"gate duration"},
               {"n":3, "at":[726,817], "act":"retract+autoPositive", "to":["5603c546-d1d8.5"], "retracts":["ee7a19e2-556f.1"], …}, …]}

- **The message's ID stands once.** `n` is the point's number in its message, and `8f9fb423-d47b.3` points to it. The number never changes, and the points stand in the order of the text, so a point that is found later can go between two others.
- **What the points share stands beside the ID:** the episode, the subject and the topic that most of them have. A point with another one names its own, and `null` says that it has none.
- **`act` holds the extras too,** joined with "+".
- **A place is one string:** `5603c546-d1d8.2` a point, `56a5e8c7-fa69[8:11]` words that no point holds, `9dfdfe34` work or a whole message, `?only what changed` words from before that a script has to look for, `page` the passage of a page.
- **A topic is its name in words,** the narrow one. `topics.json` in the same folder has each wide topic once, with its narrow ones.
- **`opens`** stands on the first point of an episode, with its `subject`, `wanted` and `came`; what is empty is left out. **`names`** beside the ID: the name that is explained, from where, to where. **`gone`**: the numbers that have fallen away. **`unread`**: no reader gave a line for the message.

**The gloss** of a point is the reader's one sentence on it. The lens `glosses` has a line for a message, each sentence by its point's number:

    {"id":"8f9fb423-d47b", "glosses":{"2":"The design landed: one JVM compiles everything and a script runs programs two at a time.", "3":"…"}}

A query fetches a gloss where the words of a point say too little by themselves, or are cut, and sets it behind them: "Can you cost it?" (gloss: The curator asks what the voice exchange cost.) It also looks for a word there, since the dictation has garbled some. Without the glosses all queries work, and find a little less.

**The join checks itself,** and `annotations.py --check` checks it again: a number stands once in its message, one that fell away is not given again, a number keeps its words, every pointer leads to a point that is there, and every word that is not the reader's own stands in the talk. The conversation still has to be the one that was read, since ranges count its characters. If one of these fails, nothing is written, and a message says why. `check_forms.py` beside this page holds two forms against each other, by the queries, by keys of seven days and by the scripts of studies: run it after a change of the form.

**Its size,** on 58 contexts with 18,177 points: 0.77 characters for one of the talk, and 0.46 more for the glosses. The files of the steps have 2.5. All queries give the same answers from both forms (PILOT.md, "The queries, mended").

### What the steps write

Each step has a file of its own while a reading runs. The fields mean the same as in the stored form.

**points**, one for each thing that goes its own way from here on. **The test for one or two: could the one be settled while the other still waits, or still holds?** Then they are two, and in doubt they are two. For a script follows each point alone, and what lies inside another point shares that one's end. "One use case for the workbench is the analysis of the wall of text spiral pattern of mine. Was this part of your use cases …?" (3cc696fc-0a3a) was one question in the pilot. It counted as answered, and so the use case was gone from every list. The five steps of 90394fdb-996b were one promise, and the second step finished all of them.

    {"id": "c2622ea3-8415.1", "at": [0, 24], "act": "accept", "says": "The curator wants the hook switched on at once.", "subject": "copy hook",
     "episode": "68f28ffe-4a81.1", "to": [{"id": "cd095b97-1d78.3", "at": [852, 944]}]}
    {"id": "8f9fb423-d47b.4", "at": [726, 817], "act": "retract", …, "to": [{"id": "5603c546-d1d8.2", …}],
     "retracts": [{"id": "ee7a19e2-556f.1", "at": [113, 175]}]}

- `at`: the words, from the first to the last, with reasons, doubts and examples.
- `act`: one of the eleven values of section 3. `was` holds what the reader had said, where a script changed it.
- `more`: `executionPositive`. The extras of sections 4 and 5 stand in a lens of their own, `extras`, by the point's ID.
- `to`: the point, the words or the work that it goes back to: the standard's functional and feedback dependence. **An answer, a yes, a no and finished work lead to the very thing:** both passages name the same, and the one settles the whole of the other. That something was said right after it, or as a reply to it, is no tie. Every other point leads to what set it off. Empty if nothing did. A place that lies before the text that the reader got has `seek`, words to search for.
- `retracts`: a further place in the same form, only where it applies (section 5). `restates` and `replaces` are the same, from a later go.
- `says`: one plain sentence, at most 20 words. It mends the dictation, and the later steps read it instead of the talk. No query gives it back in place of the words. In the stored form it is the gloss.
  - It can be left out: `"says": "never"` in the arguments of marker.py or annotate.py, or `"needed"`, only where the words can't be understood alone. The later steps then read the subject and the words. Without the setting it is `"always"`.
  - Tried on the evening of 24 December 2026, each form three times on the two known stretches and the one of October, the step `cut` made. "Always" has the older readings of these stretches too. In brackets the lowest and the highest reading:

    | | always | never | needed |
    |---|---|---|---|
    | curator's points found, known stretches | 94 (91 to 95) | 92 (87 to 99) | 89 (86 to 94) |
    | with a line of their own, known; October | 96; 92 | 96; 90 | 95; 91 |
    | coordinator's points found, known | 82 (80 to 83) | 78 (71 to 85) | 80 (78 to 81) |
    | the act right, known; October | 90; 87 | 91; 85 | 91; 82 |
    | leads to the right text, known | 91 | 90 | 92 |
    | cents for the three stretches: reading | 69.9 (67 to 74) | 66.2 (59 to 72) | 77.6 (75 to 83) |
    | the same: the step `again` | 19.8 | 24.2 | 27.0 |

  - The sentence doesn't help the reader to get the act right, and leaving it out saves nothing: the reader writes 10,000 tokens less for the three stretches and thinks 6,600 more, and the later steps have the longer words to read. By "needed" the readers still wrote it for 83 of 100 points.
  - Over the same points of the key, `again` finds other repetitions from the words than from the sentences: 55 to 57 of 100 alike, where two runs over the sentences have 70. Of the topics, 69 to 82 of 100 pairs of points stay together, where two runs have 91. The key's own repetitions were found from sentences, so this shows a difference and not which is better. Over the readings themselves both forms found about as many of the key's repetitions, 22 of 27 and 18 of 25.
- `subject`: two to five free words. Queries 3, 5, 8, 11 and 14 to 19 stand on the topics made from it.
- `episode`: the first point of the episode that it belongs to.
- `made`: "script". Where the curator goes back to words of the coordinator's that hold no point, a script makes one, an `inform` with the whole sentence. So no reader has to guess what the curator will take up.
- `whole`, `cut`: the go "cut" has taken a piece off this point, or this is the piece (section 8).

**names**: `{"id": …, "at": …, "name": "distance to the goal"}`, one for each name that is explained.

**episodes**: the first point, `subject`, `wanted`, `came`. Two may run side by side, since each point names its own. On 24 December the length of the gate was talked about at 15:09, 15:17 and 15:44, with the workflows in between (5b2da8a0-eca6).

Who speaks and when is in the record. Whether a point is open is worked out each time anew.

## 3. The act: eleven values, one for each point

From the standard's general-purpose functions, in the dimension Task. **The reader goes down this list and takes the first that fits:**

1. Takes back or admits something of their own: `retract`
2. Says yes to what the other put forward, or chooses among ways that were listed: `accept`
3. Gives the words that a question asked for: `answer`
4. Wants something: words, `question`; to have it done or be so, `request`; to have it considered, `suggest`
5. Says no, or that it's wrong, and not how it shall be instead: `reject`
6. Binds themselves: if the other agrees, `offer`; anyway, or already at it, `promise`
7. Settles how something shall be, and nobody had put it to them: `decide`
8. None of these: `inform`

**An order stays a `request`,** also when it replies to a question or finds fault. "JSONL" (0dbff12e-a9d5) replied to "What's still missing or wrong?". It is a request, since it is owed from then on. For the same reason `reject` stands behind the wishes: "The ones should sit next to the conversation, not in it" says no in passing, and what counts is the wish.

**question** (ISO Question): the speaker wants words: to know something, to hear a view, to have a thing explained or said back. In any form, since the standard goes by the function: "tell me", "explain", "Can you reflect back to me?" (fb5d5dd9-c9df).
- "What is the gather doing that it takes 50 minutes to merge patches from 7 workers?" (bc3f35a3-9d0d). The coordinator: "What's still missing or wrong?" (82ed8c1f-bb5c)
- "I don't know what this means." (40623277-b896) is one too, whatever its form: an explanation is owed.
- A question with a reproach in it stays a question if any answer could be given: "How can it be misconstrued as that?!" (15735804-0b65). An outcry that no fact could answer is a `reject`.
- Neighbour `suggest`: a question wants to know how it is. "Can't we do it so?" puts a way forward. A rhetorical question is none.

**request** (ISO Request, with Instruct): the speaker wants the other to do something, in the manner or as often as stated. Whatever the curator wants of the coordinator is one, in any grammar: "I'd like", "we need to", "it must".
- "Read the conversation from the past session and then fix it." (8450ee64-a40c). The coordinator: "Please wait with the clear until run 2 has landed" (c90466ea-1c46)
- Neighbour `suggest`: after a request the thing is owed. After a suggestion an answer is owed. "Let's" and "then we'll" request; "can't we" and "could a script" suggest. Neighbour `decide`: nothing is left for the other to do.

**suggest** (ISO Suggest; a position in IBIS, an option in QOC): the speaker wants the other to consider a way. If the coordinator lists ways to choose from, each is a point of its own, so that a bare "2" (5844cbeb-4ec4) leads to the way that was chosen.
- "Can't we speed up tail end of climb batch workflow by parallelizing independent parts?" (8ab0b1c3-9b55). The coordinator: "What I'd take: the 2K limit." (b088c242-61a5)
- Neighbour `offer`: an offer waits for a yes, and then the speaker acts.

**offer** (ISO Offer): the speaker will do it on condition that the other agrees.
- "Shall I shorten the IDs from 16 to 12 digits in the workbench?" (40af3ebc-973f), "May I start the two pilots now, for about 5M tokens?" (d4ca84af-0fc5)
- Neighbour `question`: here a yes sets work going, also after "Do I have your go to launch climb batch 43" (b3bedd21-3a58) and without a question mark: "the launch waits for your go" (03a3d6dd-9d20). An ask for two things is two offers.

**promise** (ISO Promise): the speaker binds themselves to do it, does it already or has set a worker to it, whether it was asked for or not. All work that isn't finished is one.
- "I'll commit the repository's version when run 2 lands." (00df1f9c-d0b2), "When you are back I give you the timeline in plain English" (ab4bfd4f-e80e)
- Neighbour `accept`: only the bare yes. Two readers could not tell whether the curator had asked for just this (0.74 for each of the two), and query 1 treats both alike. By what it leads to a script calls it acceptRequest.
- Neighbour `decide`: work is never decided. Where the first form let "I've added a sixth research worker" (c16a509e-b84e) be a decision, two readers agreed on `decide` in 0.56 of the cases, now in 0.83.

**accept** (ISO Accept Offer, Accept Suggest, Accept Request, Agreement): the speaker says yes to it or chooses it. Of the coordinator's, only the bare yes.
- "Of course, switch it on." (c2622ea3-8415), "1" (a434c1ab-e084), which leads to the first of two listed ways. The coordinator's "I'm rewriting it now." (b16d334b-2cfe) is a promise.
- Neighbour `answer`: a yes to somebody who wanted to know is an answer. Readers took the one for the other in 3 of 12 cases, so a script has the last word: whatever says yes and leads to an offer or a listed way accepts. Work that is finished is `inform` with `executionPositive`.

**reject** (ISO Decline Offer, Decline Suggest, Decline Request, Disagreement): the speaker says no to it, or holds what the other said or did to be wrong, and doesn't say how it shall be instead.
- "Welcome to the performance cargo cult. Hell, no!" (c67e9844-c87d). The coordinator: "That is not a small prototype." (a97589dc-3c8d)
- Neighbour `request`: if the words say how it shall be instead, that counts. "This is still bullshit. Read the conversation from the past session and then fix it" (8450ee64-a40c) is two points, one of each.

**answer** (ISO Answer, with Confirm and Disconfirm): the speaker gives the information that the other asked for.
- "Merging the patches took only about three minutes, and there were ten of them, not seven." (78b09f65-1ce5), "Nothing is dangling." (36c9422f-e9d4)
- Neighbour `promise`: "I'll look" answers nothing. Finished work ends a request by `executionPositive`. If only words come back to a request, the script says "answered" and keeps it on the list.

**inform** (ISO Inform): the speaker makes information available, and none of the others fits.
- "So now I have reached the moment of your last compaction" (9d342a9f-2286). The coordinator: "220 of them share their time with another one" (bc72c45f-4a45)
- Neighbour `decide`: an inform tells how it is, also when it tells of finished work.

**retract** (ISO Retraction, widened by us): the speaker takes back something of their own, said or done, or admits it as a mistake.
- "I should have waited for a clear yes" (dc7657a4-c4f8), "You asked about that this morning, and I left it out." (0812b0b7-ae5d)
- It goes back "to" what made the speaker see it, mostly the curator's message. Which words or which work were wrong stands in `retracts` (section 5).
- Neighbour `accept`: "You're right" alone accepts. As soon as the speaker's own fault is named, it's a retraction, also inside an answer. A script counts it as an answer too.

**decide** (ours): the speaker settles something, or takes it as settled, and nobody had put it to them.
- "I've told the builder to drop them unless it finds a real need." (f58b80b9-c1c2). The curator: "I decided that uh, maintaining compiler library and interpreter library is wrong." (b093c6c6-0377)
- Neighbour `promise`: work, also where the coordinator started it alone. `decide` is a name, a form, a rule, an order, what is left out or stopped. So query 2 no longer sees work that was started without being asked for, except by the launches without a yes that `marks.py --yes` lists.

**The standard's full name comes from a script,** by what the point leads to. `accept` that leads to an offer is acceptOffer, to a suggestion acceptSuggest, to a request acceptRequest, to anything else agreement. In the same way `reject` becomes declineOffer, declineSuggest, declineRequest or disagreement. So the reader has two words for these eight. The standard's notes name just these two, Accept and Reject, as the terms of an older scheme for the same functions.

**What the reader takes from the coordinator's long texts:** what it asks, offers and suggests, each listed way; what it promises, puts off and settles; finished work; admissions; the answer to each question; the curator's meaning as it said it back; and a number, a cause or a finding on which an offer, a suggestion or a decision of the same text rests (query 15). Its other explanations have no point. If a reader gives some all the same, no list shows them.

## 4. Did it get across?

A later go sets these values and those of section 5, over the points. They are the standard's dimensions Auto-Feedback (the speaker's own understanding) and Allo-Feedback (the other's). At most one for each point, beside its act, and only where the words say it. By annex A.1.4, understanding that merely follows from a fitting answer isn't marked.

**autoNegative**: the speaker says that they couldn't process what was said: not understood, lost, too much at once. The standard's value also covers what somebody couldn't judge or act on. We take only the understanding. Of the curator's, such a point always waits for an answer.
- "I don't know what this means." (40623277-b896), "I'm not sure I understand what you're proposing." (648a1f75-adf4)
- Neighbour: a plain `question`, whose asker has understood the text and wants to know more.

**autoPositive**: the speaker shows how they understood it, by saying it back in other words, also as a question.
- "What you're after is the family of files around each transcript", and "Is this the structure you mean" (both 3d1984a3-2fb2). The curator: "is this correct understanding of the problem?" (3d439130-1603)
- Neighbour: `accept`, a yes that says nothing back. If a text says it back in several points, each has it.

**alloPositive**: the speaker says that the other understood rightly.
- "I'm confirming this is the correct understanding." (468829d7-df35), "We are aligned" (f1b3d478-24d7). The coordinator: "Your understanding is right, with one nuance." (ab4bfd4f-e80e)
- Neighbour: `accept` alone is a yes to the plan. This is a yes to the reading of it. Both can hold.

**alloNegative**: the speaker says that the other did not understand, or misread.
- "I still see you do not understand what I'm aiming for with the workbench as a substrate." (b23ce94b-09fe), "That's not what I meant. There is a script that counts your token spent." (2498890d-dadc)
- Neighbour: `reject` alone, where the meaning had arrived and the thing is wrong.

**feedbackElicitation**: the speaker wants to know whether the other understood.
- "Do you understand the task?" (34a56dea-7037). The coordinator: "Are we aligned" (cd272d8d-d916)
- Neighbour: every "Did I get you right?" is about the speaker's own understanding, so `autoPositive`.

Of the coordinator's four words, "understood", "not understood" and "misread" are here. "Too much at once" is not a value of its own: no query asks for it apart from "not understood".

**executionPositive** (ours, with a name from annex E.4.4): the speaker has carried out what was asked, accepted or promised, and it is finished. The annex takes the name over from an older scheme, where it says only "has acted on what was said". The standard itself leaves such levels out, since annotators can't tell them apart reliably. Ours asks something easier: is it finished? The first go sets it, because query 1 rests on it.
- "The gentler hook is on now." (b88d0dc8-768f), "The four explainers are committed" (150f8897-71b4)
- Neighbour `promise`: "running", "started" and "sent a worker". The test: is anything of it still to come? How the work went and how long it took is an `inform` or an `answer`. The act beside it is set by script: `answer` if a question had set it off, else `inform`.

## 5. How the act is meant

Extras to any act, set by the later go. The first two are the standard's qualifiers with its default: without a mark the act is certain and unconditional. The third is its sentiment qualifier.

**conditional**: the speaker will do it, wants it or agrees only if something holds. As in the standard it stands only with acts about something to be done, not with an `inform`.
- "unless there is a really big conflict with something in our project" (09cf4026-ccfe). The coordinator: "If it stays green, … the worker replaces the print with an assertion in both tests" (1fb54ae4-fab3)
- Neighbour: a time. "When run 2 lands" is no condition. Nor is "if you want": every offer waits for a yes.

**uncertain**: the speaker says that they aren't sure that it is right, or that they want it. The standard has it for information and for promises. We take it for wishes too, since the curator doubts those most.
- "I guess, yes, and probably more." (103e2b24-299f). The coordinator: "By my estimate, it would have saved about 35K of the 112K" (da489415-dcf0)
- Neighbour: politeness. "I think" and "like" alone are no doubt, a question isn't uncertain because its asker doesn't know, and that something is unsettled is a finding.

**negative**, only of the curator's: the words also say that the coordinator or a worker did or said something wrongly, needlessly or too slowly.
- "Why are you doing this work yourself instead of delegating to worker?" (51f34bad-9fd1), "why did you have to call it 3 times?" (1127997e-367a)
- Neighbour: `reject`, which says it already and doesn't get it; a script strikes it there and from the coordinator's points, since no query asks for those. Anger alone is no fault, and neither is a fault of a program. The standard means any displeasure with the content; we take only a fault that is named.

**standing** (ours): it is to hold beyond this one time: a rule, a requirement, a measure to judge by.
- "The ones should sit next to the conversation, not in it." (b23ce94b-09fe), "But not compromise integrity." (8687bc2f-0712)
- Neighbour: a `request` that is over once it's done. The test: would a later change still have to obey it?

**deferred** (ours): the matter is put off: not now, later, it will come back.
- "we should discuss first, but later, hold for now" (7ecbfcdb-e87a). The coordinator: "That comes back to you as a plan after the trace lands" (447d92ba-0258)
- Neighbour: a `promise` with a date, where the work goes on, and "I'll tell you when it's done". The test: could it have been settled now, and is left for later instead?

**Three further places** beside `to`, each an earlier point, words or work. The first go sets `retracts`, for every `retract`. It found `restates` and `replaces` badly: two readers agreed on 0.62 and 0.50 of them, and after a mending on 0.52 and 0.31. Asked over the sentences of a part's points in order, the middle and the large reader agree on 0.79 and 0.89, also on the place. So these two are a later go, `again`. The small reader can't do it.

**restates** (ours): the same speaker says or asks the same thing again. Table E2 of the standard has a relation Restatement, but for one situation seen "from different perspectives", not for saying it again.
- "I was asking you earlier if everything we discussed before is already in. Did you reflect?" (16aa0675-1f08). The coordinator: "What's missing is your answer from the last message: launch it with three workers at once?" (37759c85-92b5)
- Neighbour: a further point on the same matter, which brings something new. The test: whoever has answered the one has answered the other. The proof broke on this once: the offer of 27a99000-8b1e, which adds ranges, quotes and open points to the offer before it, was taken for the same. So `--yes` now shows an offer that a yes covers only through a repetition apart from the others.

**replaces** (ours): from now on this holds instead of the earlier one, whoever said that. The text of 1988 on IBIS names such a link in a chart and doesn't define it.
- "it changes item 14's default." (5e972848-106b), "The old 16-digit form goes completely" (b508899c-34d7)
- Neighbour: `retracts` says that the old one was wrong. `replaces` says that a new one stands in its place. Both can hold. The test: whoever went by the earlier one would now do it wrongly.

**retracts** (ours), only with the act `retract`: the speaker's own words or work that were wrong.
- "I told you the demos run one after another. That was wrong" (8f9fb423-d47b) goes back to the curator's question (5603c546-d1d8) and retracts a sentence of nine minutes before (ee7a19e2-556f).
- Neighbour: something left out, where no words were wrong. Then only `to` stands.

### Where a name was explained

Not an extra but a line of its own, with the name and the words, since most explanations are no point.

**definition** (a category of Graesser and Person, "What does X mean?", used here for the text that answers it): the coordinator says in plain words what a name, a code or a figure stands for.
- ""Closing the tower" is not a programming closure." (eb52ede7-7357), ""Distance to the goal" is that count: 93 now, zero when one library serves both worlds." (a3192848-6697)
- Neighbour: a name that is only used, or explained by another unknown one; the number or the heading of an item in a list of the same text. The test: does somebody who meets the name here for the first time know afterwards what it is?

## 6. The layers that need only the marks

A script takes the points out, with the paragraph around them. A cheap reader gives each a value. Nobody reads the talk again, so a change of these lists costs little.

### What a claim rests on

**Only `quotative` holds** (0.85 between two readers). `direct` and `inferential` stayed under their bar of 0.80 also after a mending, at 0.77 and 0.69, and `memory` occurred too seldom to be judged. They stay in the question, so that each point finds its place, and the script shows none of them. Query 15 loses by it whether the coordinator had measured, concluded or recalled a thing; which files it had in hand comes from a script. The step can be asked again at any time, since it needs only the points.

For each `inform` and `answer` of the coordinator's that states a fact, by its own words. Linguists call this evidentiality. The atlas has direct and indirect evidence, and divides the second in two. A script then sets the value beside the files that were in hand.

- **direct**: the speaker looked, ran, read or counted it. "So I've now measured it properly, over all 1.68M records" (40af3ebc-973f), "I read all your messages from this morning again" (82ed8c1f-bb5c). Neighbour: a worker's count is `quotative`.
- **quotative**: somebody else said it: a worker, a report, a document. "by the workers' reading of 12 episodes" (745cea2f-7912), "What the brief found, in the team's own words" (bad4d41d-5760). Neighbour: a source that the speaker opened for just this claim is `direct`.
- **inferential**: concluded from something in hand. "most of the last 14 minutes, in my view" (78b09f65-1ce5), "That's why it felt different." (da91ddf2-4c53). Neighbour: `memory`, where nothing was in hand.
- **memory** (ours, struck): recalled or guessed, nothing looked at. "This is from memory. I haven't looked it up." (fc125eca-f1ef), "That is my guess; I did not check it." (0f3e30b1-15e1). Neighbour: `inferential`.
- **No value** if the words don't say. Query 15 then says just that. I expect it to be the most frequent case.

### What a question is after

Later, since only query 7 needs it and the points are enough for it. One value for each `question`, out of the categories of Graesser and Person. Their rule for two that fit: the more special one goes before *verification*, and one that wants a long answer before one that wants a short one. In a critic's try two readers gave 19 of 25 questions the same value.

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

Beside it one yes-or-no field: whether the question is about our way of working or about the work itself.

### What an episode is about

Later too, for query 7: it finds design and troubleshooting by it. One value, out of the types of issue that IBIS names.

- **deontic**, "Shall X become the case?": what shall be, and how it's to be done. This is design. Whether the monitor stays (from 9ea9c86c-4a50), the files of the lenses (from b23ce94b-09fe). IBIS has a type of its own for the how, *instrumental*. No query needs the two apart.
- **explanatory**, "Is X the reason for Y?": why it came about; troubleshooting and post-mortems. The test suites that ran for one letter (from 02b8669a-091e), the step that ran twice (from d1fe9426-84bb). Neighbour: *factual*, where nothing has to be explained.
- **factual**, "Is X the case?": where things stand. The landing and the pilots (from 2d38e0f9-dfe3), the hook and the check (from e78661dc-91fa). No value for a boot or a clear.

### Topics

**Topics** are grouped from all subjects, in two levels, as READING.md describes them. The list grows with the talk: a later part puts its subjects under the topics that are there, and makes a new one only where none fits. What a reader calls the subject of a point is one word for it among several, so `--about` and `--context` look into the words of a point too, beside its subject and its topic.

**`closings` is gone.** It asked a model, for each open point, whether a later point on the same topic or a commit settles it, though nothing leads to it. Two of 40 were wrong, and by the curator's rule a guess closes nothing. What was put off and came back in other words therefore still shows as put off (query 2).

## 7. What a script makes of the marks

**What is owed** (`marks.py --owed`). What can wait:
- of the curator's: `question`, `request`, `suggest`, `decide`; `accept`, unless it says yes to finished work or to a mere sentence; a `reject` of anything but an offer, also where the coordinator has admitted the mistake, since what they corrected has to reach the record; all that is `standing` or `autoNegative`
- of the coordinator's: `promise`, and its `accept` of what the curator wanted

**"A line stays open until a commit or your own word closes it"** (468829d7-df35, "I'm confirming this is the correct understanding"). So two things close:
- *closed*: a commit whose message names the point in a line "Closes: 776a5446-c482.1". Or a word of the curator's: their `accept` or `alloPositive`, without a condition, a doubt or a fault in it, that leads to what said that it was done, or to the answer if they had asked for words; or their own `executionPositive`
- *taken back*: the curator's `retract` leads to it

A later fault of theirs opens it again. Every step of that way is a tie that a reader has read in the talk, to this very point. **Nothing closes over a repetition, a topic, other work for the same message, or a word that takes an earlier one's place.** These come from later goes or from a rule of ours, so they stand beside the line as something to look at.

All other states leave the line open. The last word that leads **to this very point** gives them, or for a yes the last word on the offer that it takes. What is said of a point that `restates` this one is shown as a hint: "said to be done, if ... says the same". Only a question counts as answered together with its repetition, since no more than words are at stake there.

Nobody says that it is done:
- *open*: nothing leads to it but questions, or its own `restates`
- *taken on*: the coordinator's `promise` or `accept` leads to it
- *written down* (new): finished work leads to it, but its words say no more than that the thing was put on a list, into the queue or into PLAN. For a correction, a rule or a wish to write something down, that is all that was wanted, and it counts as done
- *put off*: `deferred`. A part that is put off in the text that takes on or answers the rest puts off that part alone
- *words only*: an `answer` to something that wanted more than words. Such a request is still to be carried out
- *open again*: the curator rejects what said that it was done, or finds fault with it. An answer that they find wrong stays an answer, for the fault is a point of its own and waits by itself

The coordinator says so, and its words stand beside the line:
- *said to be done*: `executionPositive` leads to it
- *answered*: an `answer` leads to a question or a suggestion, or words of another act to a question
- *admitted*: the coordinator's `retract` leads to a `reject`. What the curator corrected still has to reach the record
- *refused*: the coordinator's `reject` leads to it, or the curator's to a promise

**A promise is seen to by itself.** It hangs on the wish, or on the earlier promise, that it takes on. That the wish is said to be done doesn't finish it: in the pilot, two promises of a page that was never made counted as done, since other work for the same message was (90394fdb-996b.5, c0bc903d-7511.9).

**What the list puts first.** The question is "what do you still owe me?", and nearly every line is open by the rule: the curator hardly ever says that finished work will do, and no commit names a line yet. So the list is ordered by what the curator can do with a line, and the rest is counted. An entry is a wish with the open promises on it, or a promise that no open wish of theirs set off. The groups, in this order:
1. *You found fault with what was said to be done.* The fault stands with it, and not a second time below
2. *Promised or begun, and nobody says that it is done.* A long group falls into matters, by the episodes. An answered question stands here too, if the answer promised more
3. *You asked for it, and no word leads to it.* The things of one message stand below its line, with what became of the others in it
4. *Put off*
5. *Perhaps done:* words where more was wanted; a wish that was said to be done after the last promise on it; a wish of which every promise is said to be done; and something under way ("the scout is out") on whose subject there was finished work within a day. This last is a guess, so it moves a line down and never off the list
6. *Corrected or settled, and nobody says where that went*
7. *It waits for you:* offers and questions without a yes or a no. Of those that say the same, the latest

**Over more than one context,** and over sixty entries, the list is a map: a line for each matter, the latest first, with how many things of each group stand on it, and `--matter ID` opens one. Two dense days, 22 and 23 December, had 336 entries on 70 matters.

**What is left out** is counted below, each with the word that prints it (`--said`, `--answered` and so on, or `--all`): what is said to be done, answered, refused or closed; small steps that the coordinator told between two calls; yeses on a page; what it settled or suggested by itself, which is query 2; words that no mark holds. The list says there that these are open too.

**Words of the curator's that stand in no point** are counted, a run of six or more, and printed with `--loose`. A reader passes over a sentence now and then.

Silence closes nothing. What can still go wrong: a yes of the curator's, or finished work, with a wrong `to`.

**An example for query 4.** The curator's "Definitely, yes." (3bad5e5c-a7c5) leads to two offers that they quoted (10646962-2024, 32b2baa6-11b2). A third offer stood in a text between (27a99000-8b1e), and no `accept` leads to it. The first go gives just that. The later go `again` then took the third for a repetition of the second, so the script shows it as "covered, if it is the same offer as …". Nine minutes later the curator asked just that: "Was this included in the test" (7bc86223-4c9a). An offer that the coordinator had put again in other texts counts once: the yes of 68bdedcf-9fee quotes 0f211e1a-79b3, and covers the same two offers in the three texts after it. The yes of 15:22 (68bdedcf-9fee) also put one offer off, the reading of the whole talk for 20 million tokens. The script had left it out, since the curator had reacted to it. Now every offer of the ten texts before a yes is listed, whole and with what became of it. The message with the yes and the text that it answers stand there whole as well: the last proof showed "Recommendation: 2." for a yes, and neither the way of that number nor the doubt in the next sentence. An offer whose text got a yes to other words of it shows as "perhaps covered", no longer as "untouched"; one that is covered only if it says the same as another begins with "no word on it". Beside each yes stands what was launched in its turn, with the way to its brief and its report. A launch without any yes shows there too, as after "This is the substrate" (a6be0257-6c18).

**An example for query 1.** The coordinator's offer to shorten the IDs (40af3ebc-973f), the curator's `accept` (806c0bd8-ab6a), "It's decided and underway" (b508899c-34d7, `promise`: taken on), "The IDs are now 12 digits" (e7f22f3d-60f9, `executionPositive`: said to be done). There it stays, though the commit 6553ef9ff7 of 11:47 did the work: its message doesn't name the line.

**An example for query 3.** A worker who got the curator's words alone, on the transactions of 8 December, took a settled thing for open, and missed what the coordinator had narrowed and put off. So `--context` now gives both sides, in order of time: those points that fit the matter, and those that a tie joins to one that fits, since a bare "yes" names no matter. The coordinator's stand under its own name, each with its act ("answers", "settled it alone", "promises", "put off", "takes back") and with "no word of the curator's on it" where that is so. At the end stand the offers and questions that wait for the curator, also one that only shares a name with a promise on the matter, such as the batch that it goes into. When the length is short, the coordinator's words are cut first.

## 8. What goes into one question

**The first go, over the talk** (`marker.py`): points with act and `to`, `executionPositive`, `retracts`, the episodes, the explained names. Queries 1 to 4 rest on it.

**The later goes, over the points alone:**
- `cut`, before the others: does a point of several sentences hold two things? The first go lets one of ten of the curator's points swallow another, however it is told. The small reader gets the sentences of each such point with a letter before each, and says which belong together. A script makes points of the pieces, and what led to the whole leads to the piece with the words that it named
- how a point is meant and whether it got across: ten values. The reader gets each point's words and the words that it goes back to, and gives a line for each point, also if none holds
- `again`: which points say an earlier one again or take its place, over the sentences of a part's points in order
- what a claim rests on, of which only `quotative` holds
- topics

**Why not all at once.** A critic asked for everything in one question, message by message, and got `deferred` on 1 of 8 clear cases and `alloPositive` on 1 of 6. In a try over 44 points, three readers of different size, asked later and point by point, each found `deferred` four to six times, and all of them the same `conditional`, `autoPositive` and nearly the same `uncertain`. Asked in the first question, the extras came out well there too, for less than half the price of a later go by the same reader. On the next exchanges, though, that way found `deferred` once and the later go four times. The smallest reader's later go cost a tenth of that. The pilot then compared the three (PILOT.md): in one question for everything, `standing` came to 0.42, `deferred` to 0.53 and `conditional` to 0.40 against the key, and the small reader's later go to 0.91, 0.78 and 0.94, for a tenth of the middle one's price.

**Turn by turn,** right after something was said, the first go fits without change. The reader gets the last six texts, a list of the points that still wait and of the episodes so far, and marks the message with its answers. The smallest reader isn't safe for `to`. In the test of 24 December it made 40 wrong ties beside 40 right ones. So where it marks, it leaves `to` out.

## 9. From the marks of the trial to these

| Before | Now |
|---|---|
| question | `question`; "Do you understand?" gets `feedbackElicitation` in the later go |
| request | `request` |
| proposal | `offer` if the coordinator waits for a yes, else `suggest` |
| decision | `accept` or `reject` by its tie; else `decide`, `promise` for work, or `request` for a go that nobody had asked for |
| correction | the curator's: `reject`, or `request` or `question` with `negative`; the coordinator's own: `retract` |
| criterion | the extra `standing` on whatever act it is |
| promise | `promise` |
| report | `inform`, with `executionPositive` if finished |
| statement | `inform`; `answer` if it answers a question |
| answers, accepts, rejects | now in the act |
| takes up | `to` |
| repeats | `restates`, in a later go |
| opens | `to`: "-" |

A script gives 654 of the 797 points of one reading their new act without doubt. Held against my own marks, 71 of 90 of these acts were the same. The extras can't be derived. So the three stretches of the trial serve as a check and are read anew. Nothing else had been read.

**The known trouble spots.** The counts are pairs of points that two readings of the trial marked differently.

1. **Opens against takes up** (15 of 319 of the curator's). "Opens" is no value any more. The reader gives the line that a stranger would have to read first to see why this was said, "before" if it isn't in the text, or "-". Where two readers differ, the line counts, not the "-".
2. **Rejects against takes up** (18 and 19 of 319). Few of these are plain refusals. Most are wishes, rules and questions that set something aside in passing, such as "The ones should sit next to the conversation, not in it." The wish now gives the act, and it leads to the same line for both readers. Whether a fault is named with it is left to `negative`. So part of the doubt stays, but there it costs query 6 a case and closes nothing.
3. **Accepts against answers, and answers against takes up** (20 to 29, and 19 to 27, of 457 of the coordinator's). What was asked decides. After a question: `answer`. After a request: `promise` while something is still to come, `executionPositive` at the end. After an offer or a listed way a script turns `answer` into `accept`.
4. **Argument** (two readers agreed on 56 of 100). No value. The reason lies inside the words of its point and comes back with them. A reason said apart is an `inform` that leads to the thing. Whether it supports or objects (the words of IBIS) is asked in the study of deciding, over the points of an episode.
5. **Criterion** (64 of 100). It is no act but a property of one, so now an extra with a test. The trial called it QOC's word, and that was only half true: there, criteria are the reasons that argue for or against an option. A rule such as "ask me first" isn't one.
6. **Reproaches put as questions.** Now in the definition of `question`; the reproach itself is the extra `negative`.
7. **Decisions made by a question.** Five of 16 known decisions had neither the kind nor the tie. The standard says: judge by the function, not by the form. "Can't we" is `suggest`, "How about you review" is `request`. A query for decisions asks for `accept`, `reject`, `decide`, `request`, `suggest` and `standing`, not for one kind.
8. **Several questions in one mark.** Each question is a point, unless it only says another again. A script lists every point with two question marks in its words, for one look.
9. **Words that no mark holds** (3 to 6 of 100 of the curator's). A script lists each run of 15 words or more, and the reader is asked for these once.
10. **Two kinds on one point** (one in ten). There is one act. What was the second kind is now an extra, or a second point.
11. **Report against statement** (12 and 16 of 457). Both are `inform`. Only `executionPositive` tells them apart, and for that something must be finished.
12. **A promise that is kept by a report.** The report leads to the promise too. A point may lead to two.

**What the first three studies found, 25 December.** Their scripts asked the marks for 121 mistakes, 49 agreements and 13 episodes that earlier studies had found by other means (`studies/STUDY-CUTS.md`). Nothing in the instruction is changed by it yet. By weight:

13. **A fault without its mark.** Of the 121 mistakes, 76 have `reject`, `negative` or `alloNegative` on the words that show them. 11 more were found, since an admission of the coordinator's leads to those words, and 12 have `autoNegative` alone. 6 have the fault or the admission on another point of the same message, 12 have nothing, and in 4 no point holds the words. On the days that the instruction was tried on it is 50 of 67, on others 26 of 54. What the reader passes over is mostly the reproach in a calm question, "are they recorded with these points as well" (709f1903-708b), and the correction that comes as a wish or as information: "No need for workers to report this" (1caec4a6-ebf6), "True in the past. Now we'll run at four" (235201fd-a127), "I bet you a dollar this is already in skills" (f5d30bc5-ddc8). The definition of `negative` covers the last three. The first needs the answer to be read as well: "No, that stood only in my last message". So a later go over each question with its answer could set it.
14. **An admission as an answer.** The coordinator's "No, that ordering existed only in my last message" is an `answer`, though section 3 has it as a `retract` as soon as the speaker's own fault is named.
15. **What was agreed is often only said.** In 7 of the 49 agreements no point of the messages where it was agreed has `accept`, `request`, `suggest`, `decide`, `promise` or `standing`: there the words stand as an `inform`, a `question` or a `reject`, such as "We have the literals defined using this radix type" (8bfbc889-ca31). In one of the 7 the coordinator's promise stands in no point: "The probe holds its timed runs while any build, test or microGPT check of the main tree runs" (6c871ad8-cfbd). A query for agreements has to take these acts too.
16. **Which agreement a fault breaks** is said by no mark, and topic, ties and words lead to it among the first eight candidates in 32 of 67 cases. The studies ask a reader for it, over the points (the "pairs").
17. **That one episode carries on another.** A long matter fell into three to six episodes. A script joins them by ties, topic and time, and then most lie in one or two.
18. **What a question is after, and what an episode is about** (section 6) are still not asked, so the study of how the curator works can't pick design and troubleshooting by a mark.

**What marking by hand showed.** I marked 159 points in two stretches (24 December from 11:20, 20 September from 14:48). Each value of sections 3 to 5 occurred there, `restates` and `replaces` only once or twice. 77 points had an extra. Nine times my first choice of the act had to be changed once the rules above were written: most often `reject` or `request` for a wish that finds fault, and `accept` or `inform` for work that was finished. The order in section 3 comes from these.

## 10. What is ours, and what is left out

**Ours, ten values:**
- `decide`: the standard has only answers to somebody's offer. Queries 2 and 14 ask for what was settled without one.
- `executionPositive`, "it is finished": query 1. The name is the standard's annex's, the narrower meaning ours.
- `standing`: the standard's Request covers "how often", without a mark for it. Queries 1, 3, 12, 14 and 19 have to tell a rule from an errand.
- `deferred`: queries 1, 2 and 8. The standard has "Not now" only as a decline.
- `restates`: queries 1, 4, 6, 9 and 10. A thing said twice was not heard the first time, and an offer put twice is one offer.
- `replaces`: queries 3, 5, 14, 15 and 19.
- `retracts`: queries 6 and 15 ask which words were wrong, and `to` leads elsewhere.
- *state*, *coverage*, *grounds*: query 7. *Verification* holds a third of all questions and tells the coordinator nothing about what to look up.

**The standard's, used otherwise than there:**
- wider: `retract` (there only within one turn), `autoPositive` (also when it's put as a question), `uncertain` (also of wishes)
- narrower: `negative` (only a named fault), `autoNegative` (only what wasn't understood)
- `definition` is a category of questions, used here for the text that answers one

**Left out of the standard:** the dimensions of turn taking, time, contact, slips of the tongue and courtesy, since no query needs them. Setting apart yes-or-no, who-or-what, choice and check questions: the categories of section 6 say more. Instruct, Confirm, Disconfirm and Correction, each a finer case of a value we have. Of the 18 categories of questions: disjunctive, feature specification, example, interpretation and enablement, which go to their neighbours, and assertion and request, which are acts here.

**Left out of the queries:**
- *Whether the next text misread them, or took only a part* (10). For each reply a reader would have to weigh two texts against each other, which costs nearly a second reading. The marks give what was dropped, and where somebody said that it was misread. The study asks the rest, over those cases.
- *For and against* (7, 8, 17) as a mark: see trouble spot 4.
- *Whether an answer held* (13): a later `reject` or `retracts` shows it.
- *Whether the curator had asked for just this* (2), over the coordinator's promises and finished work. Tried in the pilot as a later go, and at 0.78 after a mending, under its bar of 0.80.
- *Where a fact was told, apart from a name* (18). Most of the coordinator's explanations have no point. A search for words finds them.
- *What was called for and not done* (12), who was at fault, how strong the words were. An agent's judgement over cases.
- *How firm a yes was,* in degrees. `uncertain` and `conditional` say it in two steps each. The standard's study found that this is enough to hold what people express.

## 11. What the critics found, and what became of it

One tried ten of the queries on two cases each. The other marked 30 messages and had two readers do the same. Nearly all of it is taken in above. What I did otherwise:

- **"Every `accept` of theirs can wait."** Not a yes to finished work, which closes it, nor one to a mere sentence, which asks for nothing. Where a script had made the point that the yes leads to, it does wait, since a reader had overlooked what stood there.
- **"Let `answer` close requests."** It doesn't. An ask for words is now a `question`, and an answer to it stands on the list as "answered". A request that got only words stands there as "words only". Otherwise "I'll need a day for that" would take a wish off the list.
- **"A script drops the coordinator's plain `inform`."** It keeps them and shows them in no list, since a later go or a later part may need one. The reader is asked for fewer, and a script makes a point where the curator goes back to words without one.
- **"Topics are unpiloted."** Not quite: the trial grouped 329 subjects, and two readers' words for a point landed in one topic in 91 of 100. But the plan had no step for them. It has one now, with the critic's pair of messages as a test.
- **"A choice is `accept`" and nothing more.** A choice against the recommended way isn't a value of its own. The text with its recommendation comes back beside the chosen way.
- **Wishes as requests** make a hope such as "I'd like us to be faster" an open point as well. That lengthens the list, but it loses nothing.

**What is still weak,** after the pilot: `uncertain` (0.75 between two readers, then 0.58 without a change of its text; its sentence was mended after that and not measured again), `alloNegative` (ten uses, 0.73 and 0.60), `replaces` (18 uses), topics (two readers' words for a point in one narrow topic for 84 of 100, the bar was 90).
