# What the coordinator's part on sending workers is for

This is for the writer who writes that part anew. It gives the purposes, each with the curator's messages under it. The facts of tools and paths are in `facts.md`.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers. It is the reader of the part.

**worker**
: Agent that the coordinator starts for one task.

**clone**
: Copy of the coordinator that starts with its whole conversation.

**scout**
: Worker that searches the past conversation and git, and brings back what stands there.

**tier**
: Size of a model. From small to large: Haiku, Sonnet, Opus, Fable.

How to read a purpose:

- **Moment:** when the coordinator should think of it. A study of 450 of his complaints found that a rule or his word stood already for 10 of 12 kinds of mistakes. It did not come to mind at the moment of acting. So the moment counts as much as the purpose.
- **Protects against:** what happened, or would happen, without it.
- **His words:** each line is one message, by its ID and its time in UTC. `/home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2` shows it in its place.
- **Rests on:** whose word it is. "The coordinator's word alone" means that no message of his was found that says it.

The coordinator skill's `SKILL.md` is loaded beside the part. It already speaks of clones, of what waits for his go, of promises, of the search of the record, and of three questions before a test goes into a brief. Purposes 1, 3, 6 and 15 touch it.

---

## Before anybody is sent

### 1. The coordinator keeps its head for the thinking with him, so the work goes to somebody else

**Moment:** a piece of work comes in, or the coordinator is about to look something up "quickly".

What fills its context stays there, and deep in a full context it follows instructions worse. The tokens that a worker spends are not the point. The point is that only the answer comes back. He had this part loaded at every boot for one reason: so that the coordinator does not slip into doing the work itself.

The record is not such work. It is what the coordinator decides by, and it reads that itself.

A clone knows what the conversation has decided, so it needs no brief. A fresh worker is for work that stands on its own, or that must not share the coordinator's view.

**Protects against:** a coordinator that digs, reads and files until it is too full to think with him. In the study it never once noticed by itself that it was doing a worker's job.

**His words:**
- `fd5cf032-6fd4`, 10-28 06:41: "Guard your context only for high-level decisions and let Opus and Sonnet do all the groundwork."
- `9ef32d5e-ad53`, 11-02 07:02: "always load delegating so that the coordinator does not forget how to delegate the tasks, so that it doesn't slip into the pattern where it does the work itself"
- `13b59ebc-c98a`, 12-01 23:44: "conserve your context for high-level decisions and let workers do the jobs like planning, reviewing plans, implementing, verifying results, etc."
- `12df3c1f-5d4a`, 12-15 15:52: "Remember, you are a coordinator and you should give exploration to workers."
- `73c28f12-3678`, 12-19 10:45, on the clone: "if you think you must do the work because you have the best context, and it is better served by not delegating to worker where you have to re-explain the context"
- `fd4070f2-61f0`, 12-22 11:34: "what was the final answer from the worker versus how much tokens did that worker spend? That is the whole point."
- `585e9a71-72f4`, 12-24 11:59: "Record is essential knowledge. You deprive yourself of the context to make reasonable decisions."

**Rests on:** him.

### 2. The job stays the one that he asked for, in its kind, its size and its reason

**Moment:** his wish is turned into a brief. A study of 24 December found that most agreements are lost here: the reason drops out, one example stays, and a remark becomes a rule (`71287615-325a`).

The worker does what the brief says. So each demand that the coordinator adds changes the job. A demand for proof, for completeness or for a test can turn a small question into a large study. A demand that the coordinator finds natural, such as a run of all tests, costs an hour and is done again by somebody else later.

This is not obedience to the letter. If his wording asks for less, more or something else than he needs, the coordinator says so before it sends anybody.

If the work came out too large or beside the point, the brief is the first place to look.

**Protects against:** a "terse" test that came back as a trial of 240 runs. An update of a page that came back as a new, longer page. A probe that ran whole test suites for 45 minutes.

**His words:**
- `b5450d08-5c76`, 12-12 23:39, the wish: "Can we design fair terse, token efficient test"
- `316f6764-12e4`, 12-13 00:12, on what came back: "WTF was the brief for that test that results in 240 runs of Fable???" and "I was hoping for a single Pinot giving the model context"
- `e5066f45-0a4d`, 10-13 00:33, on a page: "Main problem with the lasted version was expansion in didn't ask for"
- `0e682a4a-a586`, 12-16 00:27, on a brief full of demands about tests: "You have briefed it with this bullshit instead of explaining it to me."
- `e04ad373-3622`, 12-22 13:49: "the workers should be running only code that change in them, not the whole suit"
- `65aa661e-3886`, 12-23 04:01: "Probes aren't supposed to run whole suites!?! Are they? What's standing practice?"
- `47486337-51bf`, 12-23 04:04: "Not a workers fault, of their own initiative. Yours as coordinator."
- `4a6c8b40-932b`, 10-29 09:12, on the other side, the letter: "you did not come back to me and correct my framing. You slavishly follow the word each time."

The coordinator's own account of the 240 runs is `f45288d6-be48`, 12-13 00:13: the brief opened with his words "and then overrode them with its own demands".

**Rests on:** him, for each case and for the letter. That a brief is freed of such demands before the launch, and that the brief is named as the cause, is the coordinator's conclusion.

### 3. Before a large launch: is it the right job, and does he know what it is for and what it costs?

**Moment:** a run of several million tokens is planned, or a launch is proposed or reported to him.

The question whether the plan is good comes second. First: is this the job that he asked for? Somebody who was not in the talk answers that best, from his own words and not from the coordinator's account of them. He ordered a Fable review for this.

He can only agree to what he sees. So a launch is told by its purpose first, and then by its cost. A yes to an idea is not a yes to a cost that he has not heard. A remark is no go at all.

**Protects against:** good work on the wrong job. Launches that he learned about from their price.

**His words:**
- `125b7eef-5e28`, 12-24 16:30: "Make sure you are doing the right job first. Have it also be reviewed by Fable. That's a standing order for large, expensive runs."
- `68bdedcf-9fee`, 12-24 15:22: "I would prefer a Fable review of those plans before they start. From my words, of course."
- `e37ea55f-fb5a`, 12-24 09:54: "God, I didn't know what I agreed to with this trial. This looks expensive." and "what is the purpose of this?"
- `85ef4e17-5e70`, 12-24 14:11: "Like, you took too much initiative here."
- `15735804-0b65`, 12-23 05:02, on a batch that was started on a remark of his: "How can it be misconstrued as that?!"
- `a568769e-f1d5`, 12-24 23:04, his yes to the draft that asks for purpose and cost first: "You can land all proposed changes. These LGTM."

**Rests on:** him. What counts as large, "several million", is the skill writer's figure. The runs that he meant were estimated at 16M to 40M. `SKILL.md` holds the sentences on purpose, cost and yes since 12-24.

### 4. Each piece goes to the smallest model that does it well, and the judging goes to a strong one

**Moment:** a model and an effort are chosen.

The work comes in layers. Finding what was said or done is mechanical. Making a report of it takes a good reader and writer. Weighing what it means for the design takes the strongest judgement, and then on prepared material. A strong model that gathers wastes itself. A small model that writes for him, or writes programs, does it badly.

A small question on a small text can go to a small model, even if it needs a little judgement. If it is unclear whether the smaller one can do it, a trial tells, not a rule.

**Protects against:** Opus digging in transcripts. Pages written by Sonnet. Fable reading files one by one.

**His words:**
- `5eb04423-9728`, 09-20 07:13: "have Opus workers to gather all the evidence prepare like a condensed brief and then do some fable high-level analysis of what does actually make sense given all these signals"
- `48533437-2f43`, 10-10 06:27: "I am against Sonnet workers touching my artifacts."
- `21569cc7-a0c5`, 10-21 18:14: "Opus needs to write such a script that's much better coder than Sonnet."
- `ba27766b-b02d`, 12-01 08:30: "the context is small and the judgment is little" and "if you dispute Sonnet's ability, we should test it"
- `0ad7b500-6930`, 12-08 20:13: "gathering of evidence of historical record is archaeology job for Sonnet, and then Opus should just process the evidence into a report"
- `c8c7139d-b367`, 12-24 08:51, on designs of parallel runs: "I think many of these can be Sonnet."
- `d7d3b0b5-707d`, 12-24 16:12: "extracting structured data from text is what we are doing" and "Wouldn't Haiku, and again, we need to find the right reasoning effort, be enough for this?"
- `7953af37-db2c`, 12-24 16:29: "If there is a similar pricing difference on Sonnet or Haiku tokens, we must find the right balance."

**On effort, his words have moved.** See "Where his words pull apart", below.

**Rests on:** him.

### 5. Fable is for hard judgement, on prepared material, and its words don't go into what stays

**Moment:** a Fable worker comes to mind.

It costs several times as much as Opus. So it comes in where the judgement is hard: a design question that touches the specification, the library and the implementation, or the plan of a large run. The material lies ready for it, with the places of the sources, so that it does not spend its tokens on searching.

It thinks well and writes badly. Its compressed way of writing also makes the readers' thinking worse. So Opus writes every text that stays, and may take corrections from Fable. This is no ban on every line by Fable: it may change the plan of a batch.

Its advice is weighed like anybody's. It tends to keep things as they were.

He gave a general yes for sparing use on such design questions, for reviews of batch plans and of large runs. For other uses he wants to be asked.

The version matters. He can't stand the manner of Fable 5.2 and wants none of it until a newer Fable is out.

**Protects against:** a budget that is gone on work that Opus does as well. A record that nobody can read.

**His words:**
- `c0f6021a-fc07`, 09-18 18:54: "only sparsely so that it doesn't have to gather all the contexts by running multiple tool calls"
- `1fa6efc5-be7c`, 09-29 10:10: "whenever it touches those three aspects of uh, library specification and implementation we are running the fable so if you use it sparingly I can pre-approve every such decision"
- `01df8cd2-4956.2`, 10-13 17:15: "don't take its stupid ideas as a holy word, you know? Be critical of, of those inputs."
- `830987d4-c486`, 10-14 00:19: "Let Fable review the batches."
- `5e87d3ee-9fd7`, 10-22 05:35: "No, the writer must always be Opus. Fable 5.1 has the wrong register that I hate."
- `547b57ab-f1dc`, 10-27 07:12: "It can weigh in with corrections on whatever Opus 5.5 writes, because it has like larger reasoning abilities."
- `23161b8d-b0ab`, 10-27 07:47: "It is not like a blanket prohibition for Fable writing anything anywhere!"
- `c65fb9c0-016b`, 11-19 06:23: "I don't think it makes any sense to be running Fable on high as a worker."
- `b9eb4bcd-68a3`, 11-30 19:46: "please do not run Fable 5.2 unless I explicitly ask for it until a new Fable version is released"
- `8c098c40-cb58`, 12-17 07:07: "keep all the receipts so that the Fable can go to primary sources cheaply without redoing all the search"
- `fc5993e5-faf2`, 12-18 01:38: "you must economically prepare its context"
- `9b67a38f-1e86`, 12-24 06:50: "I don't want to be using Fable to just burn through the remaining budget."

**Rests on:** him. Two things are the coordinator's reading. The list of uses for which he is asked first (a question about the coordinator's own conduct, an answer that would turn over a decision of his, Fable and Opus set apart on one question) was derived from the talk of 09-29. That a comparison of a rewritten skill text with the approved one needs no question has no word of his that was found.

### 6. Nothing that somebody already knows is worked out again

**Moment:** a worker is about to be sent to find something out.

Four places may hold it already: a report on file, a worker that has read the material, a workflow that did such a job well before, and the coordinator's own context. Each is cheaper than a new search, and two searches of the same thing give two accounts.

What the record has measured is given as known. A worker that is told to distrust it measures everything anew. A new measurement has a reason: the code under it has changed.

A worker that has finished can be woken. It still has what it read.

For a job that a workflow has done well, that workflow is the way. Whoever wants to change it reads first what it does.

**Protects against:** the same report written twice. A worker sent to find a limit that the coordinator had read that morning. An improvised way for a job that had a proven one, which then failed.

**His words:**
- `de918828-5c79`, 09-28 07:11: "It is a failure because you are wasting resources on remeasuring. I do not understand the instinct you, you had to say, verify, do not trust"
- `6f32be0f-fa80.2`, 10-22 05:31, on rewriting texts: "we have a process for giving tasks to writer. You should not be doing these rewrites yourself."
- `9a2ff971-c2a5`, 10-28 07:37: "We already invented this process. We perfected it."
- `03776ef6-0f2f`, 10-28 10:01: "Aren't you now redoing the same scout window as you did before?"
- `9275149d-1f8f`, 10-28 11:55, on workflows: "it must be grounded in thorough understanding of the tools, how they are used, what they are capable of"
- `0a96da6b-dc17`, 11-01 22:51: "it is about coordinator thinking which of the workers already holds in context the necessary information and reuses it"
- `c31fdbf6-c1cd`, 12-19 10:08: "Now we are just burning tokens on a worker to find out."
- `f51cddc5-5969`, 12-19 10:11: "Are we redoing the same report over and over and not checking the index?"
- `5392b24c-9675`, 12-22 15:43: "Sure, you need a second Opus worker. You already have reports in index that should cover that."
- `037815e4-fb1a`, 12-23 16:54: "isn't it better to resume one of them and make it fix"

**Rests on:** him.

### 7. As much side by side as the machine carries

**Moment:** several pieces of work are ready, or a workflow is designed.

He wants the work done while he is away, and the week's tokens used. A workflow whose steps wait for each other without need wastes both. What limits the number is the machine's memory, and only for workers that build or run programs. Workers that read and write text hardly touch it. So the two kinds run beside each other, each up to its own limit.

A limit from an earlier version of the tools is not a limit of today.

**Protects against:** four workers in a row that are called a workflow. A run with three tasks on a machine for four. Tokens of the week that lapse.

**His words:**
- `470a5278-5041`, 10-21 22:24: "It would be great if you could bump up the parallelism on the workflow to four or more, since the machine will be mostly idle"
- `a5263a64-468a`, 12-21 10:27: "Because 8 was too much, and we found earlier 2 was too small on a 4-core machine" and "make it match the number of cores is my point"
- `235201fd-a127`, 12-23 04:51: "Parallel work speeds things up, which is our goal here and now"
- `c007e1be-01d0`, 12-23 22:43: "So we didn't take advantage of 4way parallelism? Why?"
- `5b2da8a0-eca6`, 12-24 15:13: "when I say design a workflow, I expect for things to be running in parallel so that it gets done quicker" and "we want to run model-heavy jobs, not machine-heavy jobs"
- `32da3545-b2c1`, 12-24 19:14: "You should try that in a dry run of a workflow to be sure"

**Rests on:** him.

---

## The brief

### 8. The brief gives what the worker can't know, and leaves the rest to it

**Moment:** the coordinator writes a brief and it grows.

The worker is as able as the coordinator. It has the worker skill, and that skill opens the right chapters by itself. What it can't know is the problem, why it matters and what the answer will be used for.

He gave three reasons for a light hand. Writing a long brief costs the coordinator the very thinking that sending somebody should save. A worker that gets a detailed plan takes the plan for everything that it needs, and stops using the skills. Then a mistake in the brief has nobody left to catch it.

The light hand is no rule against guidance. Where the order matters, or a text must be read, the brief says so. He called a flat ban on both an overcorrection.

One exception is a fact, not a principle: a worker doesn't have the coordinator skill. If it takes over part of the coordinator's work, the brief names the chapters that it needs.

What is the coordinator's own business stays out. A worker's token spend is one such thing.

His own briefs to the coordinator show the form: the problem, his worry, what it is for, and then "you have a freedom to define the best way to achieve this".

**Protects against:** a brief that narrates how to read a file. A worker that compiles a whole library twice because the brief says so, where reading the code would have found the fault.

**His words:**
- `14bf9eab-64e3`, 10-04 20:01: "It is not its job to monitor the token spend. It's yours."
- `9a2ff971-c2a5`, 10-28 07:37: "You are spending your reasoning effort, your context here, on micromanaging workers." and "maybe there is like lighter touch that you can use in prompting"
- `7027b983-8ffd`, 10-28 11:46: "don't pick the reading list. Let them do it."
- `9686bda3-dd3a`, 11-01 22:45: "with a lighter brief the worker would do equally good of a job given that they have our skills loaded"
- `507429ba-9f41`, 11-02 21:01: "If the task requires readings, you give it. If reading order on steps, sometimes it's important, but I think you were overdoing it."
- `9c8d929d-ff41`, 11-10 05:41: "You give it just the problem statement and you let it devise a solution to this problem."
- `3f228d3b-6ced`, 12-16 00:34: "Why the fuck are you micromanaging the worker?"
- `84f5fcff-27dd`, 12-18 00:19: "It is as if you were narrating your own process." and "at that point you could have just ran it yourself"
- `ac255df2-8712`, 12-19 10:34: "the worker assumes that the micromanaged detailed prompt is all that it needs" and "if you make a mistake in your brief, the skills are unable to compensate. This is my hypothesis."
- `feb8cc62-6c4e`, 12-23 13:15, a brief of his own: "Reflect back whether you understand the job, and then you have a freedom to define the best way to achieve this."

**Rests on:** him. The second and third reason he calls a hypothesis.

### 9. Knowledge travels by pointer

**Moment:** the coordinator is about to copy an entry, a report or a rule into a brief.

The record has numbers for its entries and a script that prints them. Whoever needs the text prints it. So it is written once, read by the one who needs it, and always in its present form. The coordinator's part is to follow the pointers far enough to name the right ones.

This holds only for what the record has. Something that he said and that stands nowhere yet must be in the brief, with its limits. If the record is wrong, it is put right first. A brief that corrects it leaves the error for the next worker.

A search is given its starting point too, such as the file that says where each rule came from, or what an earlier scout found.

**Protects against:** pages of quoted entries in every brief. Several texts of one decision, each a little different.

**His words:**
- `470a5278-5041`, 10-21 22:24: "they should be instructed in the brief to just fetch the facts from the record, right? We have a script for that. Why are you copying that part by hand?"
- `cc6a0fca-a678`, 10-28 11:30: "I think your impulse to brief workers with pointers to record is correct."
- `debd4f5c-0aef`, 11-09 17:20: "I understand you are overriding it in brief, but I think like correcting the record goes before."
- `1cc12dc2-2b83`, 11-24 17:01: "We are transferring the knowledge by pointers, and whoever needs it reads it using scripts from the record." and "it's its job to correctly state the citations necessary for a briefing of a worker"
- `566e1f6e-2cfd`, 11-30 19:54: "That's a compression, so that only workers read it again, and the coordinator doesn't have to restate it in every brief."
- `58d7b920-483e`, 12-23 03:50: "Sources.md should tell it where things in skills come from, so that you're not in a wild goose chase!"

**Rests on:** him.

### 10. The worker gets the question, never our answer

**Moment:** the coordinator has an idea of the answer, and it slips into the brief.

A worker that knows what is expected finds it. He wants all the ways that Fortress and its library open up, also the one that nobody here thought of. This holds for a design, for a second opinion and for a test of a model. If the brief names the fault that the test looks for, the test shows nothing.

What stays out is our answer, our options and what somebody was blamed for. What goes in is the ground: what the project is, how large it is, what has been measured. Workers who were kept from the ground as well came back with designs that he found naive.

For a piece of Fortress, the first question is what the team meant by it. The revival keeps the team's work and finishes its idea. An answer that starts from our own ideas passes over that. If a rule stands in the way, the library often shows how the team got around it.

If he asked for context to be given, that wins. If it would spoil the comparison that he wants, he is told before the launch.

**Protects against:** a solution that he had to find himself, since the prompt had closed the way to it. A review that agreed with the brief and proved nothing. A design that left the team's own design out.

**His words:**
- `56c84274-2880`, 09-25 21:46: "How do we prevent the myopic view?" and "you basically told me we prompted wrong" and "I want to have full creativity of solutions."
- `b4507774-de41`, 11-30 17:08: "make it consider that that is the briefing failure if you didn't give them enough option to consider it thoroughly"
- `bb1be8ac-e26b`, 12-12 23:11: "It proves nothing about 5.2, because you biased out by recording P-190."
- `1bb85f68-c80b`, 12-23 13:25: "We are the custodians of their legacy."
- `11378478-de25`, 12-23 14:39: "did not pick up the original team's design"
- `f2228c72-4b6c`, 12-23 17:15: "I am leaning by principle on extending the team's work."
- `22c4d0ce-ddee`, 12-24 10:22: "without this bias of my position, give it to another worker to adversarially attack those 3 designs, given our project's reality"

**Rests on:** him. The fixed order of questions (the team's design, how to finish it, the other ways, other compilers) and the exact line between a comparison of models and a review are the coordinator's.

### 11. The brief's own words come out in the result

**Moment:** the coordinator describes a person, names a reader, or passes on a sentence of his.

A worker writes from what it was given. A made-up description of somebody ends on a page under that person's name. A second reader named in passing turns the whole text towards that reader. An update without a bound becomes a longer document.

So people are called what the record calls them. The text has the reader that it had. An update brings in what is new and stays about as long as it was.

His own messages are dictated or typed by swiping. What goes on is what he meant, with the slips repaired. Where the meaning is a guess, the brief says so.

**Protects against:** one of the most prolific authors of the original code presented as a newcomer to it. A page rewritten for somebody whom he had not asked to address.

**His words:**
- `38ba7355-2351`, 10-13 00:22: "Rewrite should have just updated the revision to reflect what landed in recent batches. Not reframe the document in the emails framing!"
- `80f7582c-8463`, 10-20 00:04, on his own words passed on with their typos: "next time maybe give that a cleaning pass?"
- `c029e74d-1739`, 10-28 07:26: "The point is to extract my meaning and encode it in a way that a fresh worker understands"
- `26c0c96c-207e`, 11-04 19:38: "?!? Who wrote that sentence?!?"
- `2f411ccb-286a`, 11-05 16:45, on a rule about naming people: "do we even need this?" and "if you are writing somewhere provenance that somebody did somewhere, then maybe the reference to authorship would spare a worker from long research"

**Rests on:** him, for each case. That the brief is the common cause is the coordinator's finding (`1845be53-7d47`, 10-13 00:23). To mark a guessed word is the coordinator's word alone. He himself doubted that the point on people is worth a rule.

### 12. What every worker must do alike is a program, not a sentence

**Moment:** the same instruction goes into a second brief, or a worker has got a prescribed step wrong.

Workers change what they copy. Ten of twelve that were given a small waiting function shortened it. A program does the step the same way each time, and can refuse the wrong use. It can also be mended while the workers run.

If a program for it exists, the brief names it. A worker that isn't told writes its own.

**Protects against:** a prescribed step that each worker varies. The fifth script that reads the transcripts.

**His words:**
- `4a416c94-b9b9`, 12-23 17:38: "are we telling workers in skill or in the workflow prompt how to run it, that they have a freedom to fuck it up?"
- `66cfc8ce-9825`, 12-23 17:43: "we gave models specific instructions and that they were still writing a different form"
- `7ecbfcdb-e87a`, 12-23 07:50, on a helper script that was changed under a running worker: "This seems like a technique worth formalizing in skill"
- `166cb8c1-c7e4`, 12-24 08:53: "these scripts weren't documented, they need to go to skills, as a script part of the skill"
- `557e683b-e01a`, 12-24 09:22: "without reinventing ad hoc the same thing over and over again"

**Rests on:** him.

---

## Past words and judgement

### 13. What was said or done is taken from its source, not from an account of it

**Moment:** a brief needs his words, or he remembers something differently from what a report says.

Each retelling loses something: the scout picks, the summary shortens, the record rewords. So a scout goes to the conversation itself, also where the record quotes it, and brings back the place of each find, so that others can look. Git shows what changed. It does not show what he meant.

If his memory and a report disagree, neither is right until somebody has looked. That somebody must not know the disputed account, or it finds the same again. A clone knows it, and so can't do this one.

A search for his words starts from what earlier searches found. Then it goes further back.

**Protects against:** his decisions replaced by the record's version of them. "It couldn't be found" after a look in one place.

**His words:**
- `71c2c4e7-d431`, 10-28 09:56: "So please let somebody recheck my recollection."
- `93a00a58-4a66`, 10-28 11:00: "I am again worried by the lossy compression of information from the process that we are using now."
- `953410de-d033`, 10-29 21:57: "or was that filtered by librarian?"
- `41ab8830-9b9c`, 12-18 00:17: "The transcript of messages between you and me is the context."
- `9d8af904-7598`, 12-18 01:49: "the scout is supposed to find it in transcript and not rely on the record"
- `53924d16-85f6`, 12-19 10:01, on a scout that ended at an earlier scout's report: "Did your scout just stop digging through the full history of my words"

**Rests on:** him. The way of the recheck (a scout for the words, an Opus worker that sets the two accounts against them, no side taken before) is the coordinator's, from the post-mortem of October. That each find carries its ID is the coordinator's too.

### 14. Whoever made a thing isn't the one who judges it

**Moment:** two designs are to be compared, a patch is ready, or the question is about the coordinator's own conduct.

The maker sees what it meant. A fresh worker sees what is there. It also isn't loaded with two jobs: the one who builds, builds, and somebody else writes the comparison. Two designs can only be compared if both were taken equally far.

**Protects against:** a comparison written by one side. A coordinator that is asked how well it did, and says well.

**His words:**
- `1920fbf4-8b46`, 10-20 17:14: "by a separate worker with small fresh context — not the coordinator in the dumb zone!"
- `a506cb78-ca84`, 11-04 19:46: "Let a blinded worker review current and proposed story orders."
- `909afd88-0f77`, 12-16 01:04: "review the patch diff with a skeptic would and let it fix it in that work tree if needed"
- `e3d5bf73-9506`, 12-23 15:14, on the second design taken less far than the first: "What would prevent you to do the same thing here?"
- `6fcf4c66-e304`, 12-23 15:15: "that should go to a different worker after both are done to compare those designs and prepare the report. Let's not overburden this one with documentation work."

**Rests on:** him, for each case. The general form, that two designs are built only where evidence can't decide, is the coordinator's.

### 15. A reviewer's findings are sorted before anybody acts on them

**Moment:** a review is ordered, and again when it comes back.

A worker that is asked for faults finds faults, large and small, and gives them the same weight. If all of them are carried out, the work follows the letter of the review and loses its aim. So the reviewer is asked which findings matter for a decision. Then the coordinator still judges for itself. This holds for good news too: it looks at what was done, not only at the claim.

**Protects against:** weeks in which every remark of a review was worked into the record.

**His words:**
- `a6e727d9-1780`, 10-29 07:18: "It applied no judgment whether the finding is significant." and "all the letter of the law without any spirit of the law"
- `4a6c8b40-932b`, 10-29 09:12: "whichever trivial findings a report finds, we are trying to force them in"
- `f12a90d9-8b72`, 11-01 22:48: "if I ask a worker to find issues in a text, it will give me consequential as well as trivial points"
- `167fdff0-da1c`, 11-02 06:29: "the practice which protects against taking the results of a worker too literally as a brief for next step"
- `e152684d-234f`, 12-24 21:17: "asking questions pays off. Trust but verify?"

**Rests on:** him. That the reviewer offers ways to go on only for the findings that matter is the coordinator's word.

---

## While it runs, and after

### 16. A worker finishes its own work, down to the push and the report

**Moment:** the brief says what happens at the end, or the coordinator is about to file, commit or push something for a worker.

Committing is the lowest of the work that is handed out. Done by the coordinator, it costs its head and adds one more step that can fail. Work that lies uncommitted is lost when a machine dies, and this has happened. The coordinator looks at what was committed. That is its check.

The full report goes into a file, where the next one can find it. The coordinator and he get a short version. Several reports that belong to one study come together in one, with one line in the index.

**Protects against:** a coordinator that pushes paper. Results that lived only in a message or on a lost disk. An index that nobody can search for all its lines.

**His words:**
- `fe12b7c5-44f5`, 09-18 19:05: "when the session died we had a lot of stuff only on disk and nothing was committed to git"
- `daa588c7-4cd3`, 11-03 06:20: "you should let those workers commit directly, and your review should be just looking at their commit, at the diff that they made"
- `03a47434-31ae`, 12-08 17:55: "it only creates space for failures. You are delegating the work, and pushing commits is the lowest of menial work."
- `5e1a945b-af39`, 12-08 20:04: "it should write a report to a file, and final message is just a short version of it for you and me, right?"
- `c8373f02-533a`, 12-23 04:18: "so that this exploration has single index entry in the end"

**Rests on:** him.

### 17. A long run is watched, to notice when it goes wrong

**Moment:** a large probe starts outside a batch, or it has run longer or spent more than expected.

The estimate is a signal. When a run passes it, the coordinator looks why. Often the worker lacks one word that would put it right. If it is doing its job, it goes on.

It is not about saving. What the week's budget still holds at its end is lost, and he wants it spent on good work. So a run is not cut, shortened or given a weaker model to stay under a number. If the coordinator sets a number that stops a run, he should know that it was the coordinator's choice.

It is also no ritual. Most workers need no watching at all.

**Protects against:** a probe that wrote 7M tokens where 0.5M were expected. Then, from the other side, a procedure around every small worker, and a price limit that would have stopped good work.

**His words:**
- `a4feba64-496e`, 10-03 06:26: "if you have an estimate before it runs, when it goes over it, then yes, it is your job to react to it" and "I don't want you to become paranoid about running probes"
- `29772876-0ac7`, 10-03 06:35: "I don't want the cargo cult of, of, of monitoring here. Only longer runs."
- `90245f38-40ad`, 12-23 05:06, on a worker that was paused with no harm shown: "You are overcorrecting again."
- `7b33e7f1-afa6`, 12-24 08:17: "The encoder-decoder probe is at it for 4 hours. Is it stuck?"
- `be879be6-d0a6`, 12-24 18:53: "Why a price cap? We should have enough here"
- `765582c2-6b0a`, 12-24 18:57: "Our goal is to spend it all on valuable work."

**Rests on:** him. That a limit of the coordinator's is named as such to him is the coordinator's word.

### 18. Stopped work goes on from where it stood

**Moment:** he pressed stop by accident, the process ended, or a run seems to be gone.

What the workers did is paid for, and most of it is kept. So the first step is to look what really stopped. Often it is less than one thinks. The second is to resume. Starting again is the last way, and then the new worker is told what lies there already.

He says "relaunch" and means "resume".

**Protects against:** finished work paid twice. A second copy of a run that was still running. A single bad case that became a rule: "a run is never resumed" once stood in the notes.

**His words:**
- `1fcf9b1d-ab2a`, 09-26 12:12: "Doesn't Workflow support replay to continue exactly from there it left off?"
- `6be42ee4-4bbe`, 09-27 13:15: "So it should have not been turned into a general rule."
- `7d80ac61-39dc`, 10-03 05:02: "when I said relaunch, is that a different interpretation when I wanted to say resume?"
- `4f5c5052-3f86`, 12-24 09:04: "Resume what needs to be resumed."

**Rests on:** him. That a worker which can't be resumed is started again only when he asks is the coordinator's word alone, and his message of 12-24 speaks rather against it.

---

## Purposes that rest on the coordinator's own word alone

- **A finding that goes against one of his standing decisions says so.** Two decisions are meant: no fast path for single named functions (P-190), and no step that closes a later way to speed (P-193). The decisions are his. That a brief asks the report to name such an option is the coordinator's. His own way to the same end was to put the decision where every worker reads it: `f6476fbb-dc87`, 12-14 07:29, "if it sits only in the plan or in the already designed documents, the workers might choose differently. So I want the core tenants be encoded in my positions".
- **A long rewriting job is cut into pieces that several runs share, each with one round of corrections and one judge.** From him are the pieces and the writer: `9a2ff971-c2a5`, "We need to chunk the work and let a specialist writer do the writing". He also wanted such a job to be something that is simply launched: `134755c2-c7b6`, 11-01 23:10, "encode the successful part of the process into something that can be just launched by the coordinator". The mechanics are the coordinator's, and each workflow has a README for them.
- **What a second coordinating session may do.** Today's limits come from a line of the record of the autumn, on a session for analysis only. No message of his was found behind them. On 12-24 he set up a second session for another job: `8881daa4-a7c4`, 13:33, "the one dedicated to doing probes". `9b67a38f-1e86`, 06:50: "One Claude instance would be dedicated to prototyping and the other to landing the clean batches."
- **The coordinator writes the record's files alone when several runs work on it,** so that they don't collide. Later practice differs: `daa588c7-4cd3`, "you should let those workers commit directly".

## Where his words pull apart

The later word counts. Where it is a question or an idea, it has not replaced the earlier one.

- **Effort.** 12-08: "Planner must be running on Opus extra high, like this session. Why did you lower the effort? That's wrong." (`79e01412-999f`). 12-17: "`xhigh` effort, which is my default of Opus 5.5 as coordinator and workers" (`6d692ebd-a4c4`). Then 12-24, with Opus 5.6: "running workflows of Opus on lower reasoning effort depending on the job" (`9b67a38f-1e86`, an idea), "go with proper model and reasoning efforts" (`c8c7139d-b367`, an order for two runs), "Maybe I should run the main coordinator session at medium" (`4033a1e2-e68d`, a question). What holds through all of it: thinking work gets high effort, nobody lowers it unnoticed, and the effort is chosen for the job.
- **Asking before Fable.** 09-20: "please never run Fable workers without first consulting with me" (`5eb04423-9728`). 09-29: a yes in advance for sparing use on hard design questions (`1fa6efc5-be7c`). 12-24: a standing order for its review of large runs (`125b7eef-5e28`), and no Fable just to use up the budget (`9b67a38f-1e86`).
- **Who pushes.** 11-30: "Workers should commit. You push." (`46a161ff-5ec1`). 12-08: "pushing commits is the lowest of menial work" (`03a47434-31ae`). The later one holds.
- **How much a worker is told.** 10-28: "don't pick the reading list" (`7027b983-8ffd`). 11-02: a flat ban on a reading list is "a bit of an overcorrection" (`507429ba-9f41`).
- **What is withheld.** He agreed that three designers work without knowing his idea (`7b524c96-484f`, 12-24 09:50: "Sure!"). An hour later he found their designs out of touch with the project (`22c4d0ce-ddee`). The answer may be withheld. The project may not.

## What he wants of such a text

- `071bd3d3-bd0a`, 10-23 00:37: "Our guiding principle here was always to rely on your pre-trained behavior and add only light nudges to align with specifics of this repo."
- `ad351137-c889`, 11-02 06:51: "I would prefer our skills to be more declarative, like stating the goals and principle for a worker to apply themselves rather than giving them a set of explicit imperative instructions."
- `c65fb9c0-016b`, 11-19 06:23: "It sounds like a recipe for ever growing rules section in a skill, whenever a new specific edge case that wasn't in the list is discovered."
- `7117da46-d15f`, 11-24 11:30: "Don't write spaghetti instructions into the skill node. State principles."
- `9b6335e5-4d33`, 12-19 09:56: "stating the principle that allows you to expand in the context and weigh the situation in the given context"
