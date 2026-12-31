<!-- What the marked conversation has to be able to answer: eighteen queries, for whoever makes the vocabulary. Written on 2026-12-24 out of two readers' collections, each quote checked by script against the message whose ID stands beside it. The curator has not yet confirmed the list. -->

# What the index must answer

The questions stand in the curator's voice: "I" is the curator, "you" the coordinator. "They" is the curator everywhere else. Times are UTC. The quotes are dictated text, unchanged.

**Two sorts of queries.** Where nothing is said, the curator asked that the workbench or the index answer it. **"Single cases"** means that they put the question to the coordinator in the talk, or complained, and never said that the index should answer it. That it should is an inference, drawn from how often it came.

**The past, or each turn.** "The past" means once over everything said until now. "Each turn" means that the answer must also be right a minute after the last message.

**What holds for every answer**
- A script gives it, ready to think with: "extract relevant parts from the transcript to always build new contexts for reasoning" (7591be80-0dca), "query using scripts and then get back relevant parts" (cc27fb93-7e63). So each passage comes word for word, with its ID, its time, who said it, what set it off and what came after. Nothing is retold.
- It leads to the words inside a message, not to the message: "some kind of a pointer of how to extract it from the conversation's message, like substring range? Will it get identifier so that we can then tie it" (1f009bb9-f887). Two things that the curator could answer differently are two entries.
- A subject is found whatever words were used for it then: "without searching through the transcripts using keywords, like an index" (0d8252c0-b828).
- An empty answer says which stretch was searched. An unsure one says that it is unsure.
- What the code does, what has landed and what is running stands in git, the record and the runs. The talk holds only what was said about it. Many answers need both, joined by a script.

## The curator asks, while we talk

### 1. What do you still owe me?
- **Comes back:** one entry for each thing owed: a question of theirs without an answer, a request, order or requirement not carried out, a promise of the coordinator's not kept. Each with the exact words, ID and time, what was done about it since, and, once it is closed, what closed it. Only a commit or the curator's own word closes it. That a worker was sent, or a new promise, doesn't. For a promise about the coordinator's own behaviour: which rule or hook now holds it, or none. An entry keeps its ID, so the next check needs only what is new and what is still open. Nothing may be closed wrongly.
- **Their words:** "go back through the conversation and do the inventory check. And we are now basically trying to mechanize this." (ed63b51f-05b0) "a result from such a check should be like a set of open questions, like, and when we later handle them, we should be able to connect those" (9eaafb46-816c) "here's an open point. And later we can just, through the script, check, was it answered?" (d7d3b0b5-707d) "Are you again making a promise you cannot keep? Unless you've put it as a rule for the skill writer next time." (912d76a1-0422) Confirmed as understood: 468829d7-df35.
- **When:** the past, and each turn. The coordinator asks it too: before a compaction, after a boot, and before it says that nothing waits.
- **A script finds already:** the commits between a request and the report on it, by time, from git; the workers launched after a message (`--workers`, `--brief`, `--report`); whether some words stand in the held list or a skill, and since which commit. Not that a question was asked or answered. The commits named in the talk help little: on 23 and 24 December, 1 of 550 texts of the coordinator's named one.
- **Try it on:** the 19 gaps that the check of 19 December found, and the two checks of 24 December. The curator confirmed this test.

### 2. I'm in the wall of text. Where does this start, where did I stop reading, and what of yours have I not reacted to?
- **Comes back:** the place where the thread began (ID, time, its opening words, to search for on the phone) and the shortest chain from there to now. The last passage of the coordinator's that they quoted or clearly answered, and the headings of what follows it unread. The coordinator's points and questions that they never reacted to. If questions were put as a list: for each, untouched, in discussion, settled with the words that settled it, or settled through another one. And the signal: how far back their quotes and references reach, in their own turns, and whether that grows. For the past: each spiral with its start, its end, and what ended it.
- **Their words:** "how far back in our conversation do I need to scroll to get to the core?" (3cc696fc-0a3a) "Can you confirm that I have materially responded to all relevant parts of your replies? And nothing open is left dangling." (a8f646c0-386d) "which of intermediate responses from you I didn't acknowledge at all" (8de89394-173f) "Where did I left my reading?" (ce790a0f-406b) "maybe the discussion about first question has closed the second one. Where are we in that list?" (5ccfab02-db00) "if you have the references and quotes, see, that would give you the signal, hey, he's getting into the spiral" (3d637d92-a077)
- **When:** each turn; the past once, for the study of the spiral that they asked for.
- **A script finds already:** most marked quotes (747 of 840) and the passages read out word for word, each with its source and how many texts lie between (`quotes.py`, on trial); how long the coordinator's texts were. Not what they refer to in their own words, and not whether a point was reacted to.

### 3. What did you put off with "this will come back to you", and what did you decide without me? (single cases)
- **Comes back:** each postponement and each default: the coordinator's or the worker's words, ID, the matter, how often it was put off, whether it came back. For a default: what was built on it, and whether the curator ever ruled on it. Those that never came back stand first, the ones with the largest consequence on top.
- **Their words:** "You keep telling me, this will come back to you." and "We swipe everything under the carpet and run with your poorly thought out defaults." (4346de23-0698) "read everything that you promised will come back to me, and order the asks" (6fed5a69-7455) "there was a decision that workers took without me" (06129a1c-acbe) "consequential decisions so that they do not land on defaults without my attention" (a29df3ec-5539)
- **When:** the past, and each turn.
- **A script finds already:** the items of the review queue and of the held list, with their dates and their history in git. Not what was only said in the talk, and not whether it came back under another name.
- **Try it on:** questions 9, 10 and 12 of the 28 (`explorations/reviews/project-memory-2026-12-24/QUESTIONS.md`).

### 4. What did my yes cover, what did you make of it, and where did it fall apart?
- **Comes back:** their yes, with how firm it was and under which conditions. The proposals that it answers, whole, with the cost and scope named there, also those that they didn't quote. Then side by side: what the brief said, what was launched and built, the commit or "not done", the promised effect and the measured one, and their next word on it. The step at which a part was lost or added: brief, build or report. How full the context was at each step. Where no yes is found: the remark that was taken for one.
- **Their words:** "Was this included in the test you launched on my "Definitely, yes." Even thought I didn't quote that passage?" (7bc86223-4c9a) "you are giving me perfectly aligned answers in the chat, reflecting back what I want to hear, and then when I tell you to go and implement it, it falls completely apart" (ef5c212a-3f73, asked for as a study of its own) "how did they drift away from that design?" (1e37b442-9959) "So which parts of these didn't land?" (5603c546-d1d8) "I phrased it with less certainty or commitment than yes, I approve this wording" (eff7ddf1-0e54)
- **When:** each turn that holds a yes, before the launch and again when the work comes back; the past once, for the study.
- **A script finds already:** the proposal, where they quote it; what was launched after the message, its brief and its report; the runs and their batches; the commits by time; the fullness of the context at any ID (`--at`). Not which proposal an unquoted yes answers, and not what was lost.
- **Try it on:** 7bc86223-4c9a itself; questions 2 and 17 of the 28.

### 5. Where do we stand on this: what is settled, what is open, what runs, and what waits for what?
- **Comes back:** for one subject a screen, for the whole project a few dense lines that put a fresh session into the right frame. The talk's episodes on it in order, a line each; what is settled; what is open, with what was said for and against it and what it waits for; what was overturned, and by what; what runs, and for what purpose, in the curator's words; which earlier subject it goes on from. From every line one step leads down to the passages.
- **Their words:** "what topic where we focus on in this part of the conversation, what are the connections between them, so that we can build a topical map" (0d8252c0-b828) "an inventory of what we worked on and what is still open" (feb8cc62-6c4e) "it keeps just the nugget of the information needed to move your headspace into the right context" (9b67a38f-1e86) "organizing the outstanding work, weighing the trade-offs and dependencies between them" (90b3d47a-d0f0) "What is the status of the workbench design?" (40c9a236-31ea)
- **When:** the past, then each turn; whole at each boot.
- **A script finds already:** the state of the code, the runs, the queue and the plan, now and at any earlier moment (`--file-at`); workers and runs with their times; names that stand in the text, such as P-165 or batch 42. Not which passages belong to a subject, and not that one thing overturned another.
- **Try it on:** questions 1 to 12 of the 28.

### 6. Did you tell me something different before? And where do you have it from? (single cases)
- **Comes back:** the coordinator's own statements on the matter in order of time, word for word: what is the same, what is new, what was dropped without a word, and the reason for a change if one was given. For each, what it said that it rests on: read, measured, told by a worker, remembered, made up, or not said. Whether it was later confirmed or taken back.
- **Their words:** "So did you now tell me the same standards or different standards?" (35e663af-40fd) "Is this vocabulary standard from somewhere? Or did you just invent it?" (5d5f8cc3-8d00) "previously you told me other numbers than you are quoting now" (e16375b5-253d) "the conversation is 44 megabytes while you were previously telling me it's around 20 something" (0bacf852-c03e) "Wasn't it much shorter previously?" (e0c763f4-552b)
- **When:** each turn, over the claims of a draft before it is sent; the past.
- **A script finds already:** the same number or name in earlier texts; which files the context held at that moment (`--hand`). Not that two sentences speak of the same thing, and not what a claim rests on.
- **Try it on:** 35e663af-40fd, which the coordinator answered at da91ddf2-4c53.

## The coordinator asks, before it answers or acts

### 7. Where did we talk about this, and what did I say?
- **Comes back:** every passage of theirs on the subject, from the first to the latest, also where it had another name then. Each whole, with the text of the coordinator's that it answers: an "agreed" comes with the proposal. Marked: the first one, which holds the original idea; the latest; what a later one changed or took back; and an idea thought aloud apart from a decision. Or "not in this conversation".
- **Their words:** "quickly find all the relevant references" (0d8252c0-b828) "To get you back the original idea behind this, why we are doing the clone copy." (62ee8f0d-a123) "recover my previous positions" (40ab641b-84b6) "you pick up only my agreement sentence and put that on the record, but the full meaning is apparent only when you check that timestamps in the transcript and see your and my messages together" (bd7a976e-0b66) "where did I discuss the different Unicode encoding formats and how it connects to tokenization in LLMs?" (d062918a-237e) "What did I say about blocking reserved words for types." (353b14ce-da87)
- **When:** the past, then each turn. The curator and the scouts ask it too.
- **A script finds already:** passages by their words, with the neighbours (`--grep`, `-C`). That is the search by keywords that they want to get away from: it misses other names and dictated misspellings.

### 8. Did I decide this already, does it still hold, and are those really my words? (single cases)
- **Comes back:** one verdict: decided by the curator, proposed and never answered, put off, taken as a default and by whom, or never spoken of. With it the question as it was put, the options, their answer word for word, and any later word that changed it. The entry of the record that carries it, and where the record says more or less than their words.
- **Their words:** "I believe we already decided and everything about those cases. Why do you think it's open?" (71d9c36b-f550) "I have a feeling we've already answered that several times" (441e68d1-31d7) "did we decide the probe was supposed to check which effort level was most appropriate?" (85ef4e17-5e70) "That is not my position. I never said anything about some 1.8%." (47eb1a9d-e0b8) "who decided this and based on what?" (dc883e94-45dd)
- **When:** the past; asked before each question that goes to the curator, and before "the curator decided" is written anywhere.
- **A script finds already:** the entry of the record and its history; whether it was in the context (`--hand`); from git, whether it landed. Not that a passage of the talk decides the matter, nor that nothing does.
- **Try it on:** questions 14 to 18 and 20 of the 28.

### 9. How did we arrive at this, who pushed for it, and on what evidence? (single cases)
- **Comes back:** the chain from today backwards, a link for each step: the message, find, proposal or landing, with its ID or commit, who said it, the reason given then, and what it overturned. Short enough to go whole into a worker's brief.
- **Their words:** "how did we arrive at this? Or something previous landed and this is a follow-up?" (2c109246-e232) "You need to bring the context for the worker about why this thing with general equals and removing the 82. That was you pushing strongly for it and like giving evidence" (0cdb4774-4fdd)
- **When:** the past, whenever it is asked. By the titles of the scouts, one of the most frequent needs.
- **A script finds already:** the commits that touched a line, the runs that landed them, the briefs and reports of the workers, a file as it stood then. Not the reasons, nor which talk led to which commit. For decisions of the original team, git and the papers, not the talk.
- **Try it on:** questions 27 and 28 of the 28.

### 10. What am I quoting or talking about, and what has become of it since?
- **Comes back:** the passage, word for word, with its ID and surroundings, in the same form whether they quoted it or dictated about it; the two likeliest where it is unclear. How far back it is, in their own turns and in compactions. Whether the point has been settled or overtaken since. For the past also: what the coordinator did before it answered (looked in the transcript, in the record, sent a worker, or nothing), whether the passage was still in its context or in the summary, and whether the answer held.
- **Their words:** "a lens that stores those quotation linking back to the passage correctly, like the next mechanical step is enabled by that" (3bad5e5c-a7c5) "Are you reaching through the transcript in that case? Are you answering from the compaction summary?" (eb1d74f7-b581) "how far back (in terms of user turns (and I mean MY exact words" (a2c29a11-b6d8) "Am I quoting something before we already resolved this?" (92157944-f7f7) "Have I answered this already?" (0f490838-5cb6)
- **When:** each turn, before the answer; the past once.
- **A script finds already:** most of it for literal quotes. `quotes.py` finds the source of 747 of 840 marked quotes, and 387 passages repeated word for word without a mark; how far back; and, where the raw transcript tells it, whether the passage was kept or stood in the summary. The calls before the answer come from the conversation. Not: references in their own words, whether the point was settled since, and whether the answer held.

### 11. Did you ever explain this name to me? (single cases)
- **Comes back:** for a name, a code or a number, and also for a fact or an answer: the first place where the coordinator explained or told it to the curator in plain words, with its date and how far back it is. Or that it was only used, how often and since when. What it refers to, and whether the curator ever used it themselves or asked about it.
- **Their words:** ""collector"? I don't recall you mentioning it before in chat..." (eca88a37-6662) "Remind me what was this?" (61800696-a615) "Did you mention to me previously that the specification had this duplication already in it?" (1afdfe77-d54a) "Did you tell me answer to the question whether you ran a clean test or was I imagining it?" (427cfe63-fd7b) That every name of a draft is checked before it is sent is the coordinator's proposal. The curator's answer to it: "I guess, yes, and probably more." (103e2b24-299f)
- **When:** each turn, over the names of a draft; the past.
- **A script finds already:** every place where a name stands, the first one, and who used it. Not whether it was explained there.
- **Try it on:** "W13" (c452eb28-c406), "28 questions" (edf046a8-f9ac).

### 12. How did we do this last time, and what did we agree on? (single cases)
- **Comes back:** the agreed way in the curator's words, a later change to it, the last time it was done right, as the example, the earlier corrections of the same slip, and whether a skill holds it or only the talk.
- **Their words:** "practice for naming or giving a description to the climb batch has slipped again. Please identify how we did it last time when we were discussing this." (8155a505-3bfb) "how did we successfully apply the record consolidation earlier" (0fa0bba0-0701)
- **When:** the past; asked before each such step: naming a batch, a brief, a launch, a page for the curator.
- **A script finds already:** what the skill says and since which commit; how earlier runs, workers and commits were named. Not where it was agreed, nor where it slipped.
- **Try it on:** question 21 of the 28.

### 13. Don't we have this already: a tool, a measurement, an attempt, something that a scout dug up?
- **Comes back:** what was built, tried or found on the problem, grouped by the problem, since the attempts had other names. For each: what it was sent to find, what came out in a line, the tool or report with its path, the date, why it was dropped or what has overtaken it. The passages that a scout brought back, and whether the curator accepted them. Whether they were ever told the result.
- **Their words:** "what those archaeology probes have dug up is something that the memory should retrieve" (22da7775-6933) "You just improvise the script. Don't we have a tool for this?" (61728c2b-2040) "We've tried several approaches" and "you first need to understand the problem space fully" (1e602538-5cdf) "I believe there was probed and you should have some report about it, so check index." (0cdb4774-4fdd) "those studies had requirements and we should check our design against those" (557e683b-e01a)
- **When:** the past, then each time that a worker reports; asked before "nobody has", before a worker is sent, before a script is improvised.
- **A script finds already:** the reports with their titles and dates, the index, the scripts; every worker with its description, brief and report; the messages that a scout's report repeats word for word. Not which attempts belong to one problem, nor what the curator made of a result.
- **Try it on:** questions 22 to 25 of the 28.

### 14. Which older parts of our talk belong to what I just said?
- **Comes back:** a few passages, only those that would change the answer: a decision, a correction, a find, an open point on the same matter, each with its ID and why it came. What the context already holds is left out. If nothing belongs there, nothing comes.
- **Their words:** "get older conversation" and "throw out irrelevant mentions, and then just keep tight irrelevant part" (dictated, "relevant" is meant), and "is it like a crazy idea to try later" (73d7007a-2528). But the marks are to be made for it now: "when we are doing this reading, it needs to build also building blocks for such a memory" (ef5c212a-3f73).
- **When:** each message of theirs, before the answer. Unlike 7, nobody names a subject and nobody knew that a search was needed.
- **A script finds already:** names that the new message shares with older ones; what the context holds. Not a shared matter in other words, nor whether it bears on the answer.
- **Try it on:** 71d9c36b-f550 and 441e68d1-31d7, where the curator had to remember it themselves.

## A worker asks, at its brief

### 15. What did I ask for on this piece of work, what still holds, and what of it is missing in your text?
- **Comes back:** all that a worker needs of the talk for this task, at a length that is given: what the curator ordered, required, refused, decided and corrected, with the reasons and the idea behind several single sentences; a later word marked where it replaces an earlier one; what is still open; what earlier workers found. For a document or a design: each wish held against the text as in it and where, missing, or changed in meaning.
- **Their words:** "get next time through mostly mechanical manners a correct context to worker" (ef5c212a-3f73) "It doesn't carry any other requirements I already told you about." (8450ee64-a40c) "focus on my words and the ideas behind them" (45c45c7f-0766) "I think I told you, and I don't see it in the design" (4fdea5a2-8af2) "Any other open points that you can see in my requirements that we haven't discussed yet?" (2d38e0f9-dfe3)
- **When:** the past, then each turn; asked at each brief, and again before a build starts.
- **A script finds already:** the entries of the record that name the matter; the cutting and joining, once the passages are known. Not which passages are requirements on this matter, nor whether a text carries them.
- **Try it on:** the talk on the workbench of 24 December until 11:20, held against its `REQUIREMENTS.md` of commit f7f005eb63, which the curator sent back at 11:26 as incomplete.

## An agent of a study asks

### 16. Where did you go wrong, what did you have in hand, and had it been said before?
- **Comes back:** each case whole: the coordinator's words or act (a launch, an edit) that was wrong; the curator's words that show it, also where it is only a polite question; whether they or a rule had said it before, where and when; whether the right text was in the context, reachable through the index, only in the repository, or not known yet; how full the context was; what the coordinator did next. Texts that didn't get across are cases too. Beside them like moments that went right.
- **Their words:** "all the failures you did. We should perform that analysis. Thorough, systematic" (223d9ff8-9c40) "at this point you had the right record in hand and you didn't apply something" and "it was in theory reachable through index, but you forgot to search the index" (9cfc03e6-fa55) "I'm not sure I understand what you're proposing." (648a1f75-adf4)
- **When:** the past; new cases with each turn.
- **A script finds already:** all that surrounds a case once its ID is known: what was in hand (`--hand`), the fullness (`--at`, `--state`), the rule and its date from git, the calls before. Not the case itself. A search among the trial's marks for corrections and rejections found 30 of 52 known cases; 11 of the 17 that were still missing after a second search were mere questions (`reading-trial/critic-queries.md`).

### 17. What do I do again and again when we design or troubleshoot something?
- **Comes back:** whole episodes of design, troubleshooting and post-mortem, all in the same form, so that they can be laid side by side: what set it off, the moves of both in order with their words, what each move reacted to, the options, what spoke for and against, what fell and why, how it ended. Ordinary episodes for comparison. And the questions alone: each question of the curator's whole, one entry each, with what it is after, its subject and episode, what set it off, what answered it, whether that satisfied them, and whether it is about our way of working.
- **Their words:** "not a single question here, but a pattern of questions" and "extract the relevant context and then search for a pattern and extract it" (409e5837-0563) "wherever I am doing process engineering or postmortems with you. How do I weigh choices? What questions I'm asking" (34a56dea-7037) "a script that extracts all the questions, and if we have questions tagged by topics or by episodes, then we build the study" (ef5c212a-3f73)
- **When:** the past.
- **A script finds already:** the messages of a stretch in order, with the work between. Not where an episode begins and ends, what a move reacts to, or what was a question: in dictated text the question mark is often missing or wrong.

### 18. How often does this happen, and has it become rarer since we have a rule against it?
- **Comes back:** a count for each week or context, set against the number of turns, with every case behind it by ID, so that it can be opened and corrected. The date of the rule, the hook or the practice. For a practice: followed unprompted, followed after a reminder, called for and not done. For something said again and again in other words: all the places, and whether it was true at that moment, contradictions first. The share at each fullness of the context.
- **Their words:** "evaluate the efficiency" and "since its introduction" (631d76d4-0faf) "How many times did you send a clone yourself" and "where you should have done it" (92efee4f-2ea9) "search for Nothing is waiting for you in your answers throughout the project history" (bf3575c4-c5cb) "this is why we are doing this correlation between the context length and your ability to follow instructions correctly" (ef5c212a-3f73)
- **When:** the past; again after each change of a rule.
- **A script finds already:** turns, tokens and fullness for any stretch (`--sum`, `--state`); the clones and other workers that were launched; the date of a rule from git; an exact wording. Not a meaning: "Nothing is waiting for you" stood there once word for word, and by a rough search 78 times in other words. Not where something should have been done.
- **Outside the talk:** how often workers do what the skills tell them (710c8e8c-6b69). It needs the workers' transcripts, and the curator said "not yet act".

## Asked for, and answered by a script without any mark

- **How full was the context at this moment, and what had been spent?** "a single call to a script" (93a08710-aa44): `workbench.py --at`, `--state`, `--sum`.
- **What work lay between two messages?** "a summary of what occurred in between" (e5f6bdde-7363): the lines of work in `workbench.py FROM TO`.
- **Where did we name this commit, and what did the repository look like then?** "references to snapshots of the repo" (83102581-34df): `workbench.py --commit`, `--file-at`.
- **Which files were in hand?** `workbench.py --hand`.

## What can be read in two ways, and how it is read here

1. **"First we must get the requirements for the job right"** (103e2b24-299f). Here: what one wants to be able to ask. The words before it speak of the pilot and of the design of its workflow, so "the job" can also be the marking itself: what a reader has to find, and how reliably. The curator hasn't confirmed the first reading. This is the one that would change the list.
2. **"After each conversation turn"** (d7d3b0b5-707d). Their only example is the open point. Here "each turn" stands wherever the answer would otherwise be stale. If it is to be open points alone, only 1 and 2 need it at once.
3. **"Relevant parts"** (cc27fb93-7e63). The bare passages, or a context ready to think with. Here the second, since they said it five minutes earlier (7591be80-0dca).
4. **"The questions … that I am asking when I'm making decisions"** (ef5c212a-3f73). All their questions, or those within decisions. Here all, each with its episode, so that both can be asked. The single questions serve the pattern: "these are good for building the substrate" (409e5837-0563).
5. **Whether "owed" has two sides.** ed63b51f-05b0 and the confirmed sentence name only what the coordinator owes. What the curator hasn't answered stands in 2, since they asked for it at the end of a spiral.
6. **"We can design interventions later"** (c6c53889-183f). Here: the marks for 16 and 18 are wanted now; causes and remedies are not ordered yet.
