# The chat message in every brief, 7 to 17 November

## The days, before the account was opened

**What the tool does.** When the coordinator calls the Workflow tool in a turn in which the curator has written, Claude Code puts his latest message of that turn in front of the brief of every agent of the run, under the heading "[Workflow harness — user request]". It says that this message is "the only user voice in this task" and that "where the computed task conflicts with this request, this request wins". It does so also with a message that he sent while the turn was already running. The brief itself follows as "computed task", without the user's authority. The coordinator cannot word this text. It can only choose the turn from which it launches: a turn that a worker's report, a check-in or a restart notice opened adds nothing.

**How it came up.** On 7 November the coordinator launched climb batch 27 in a turn in which the curator had just written, angrily, about one word in a sentence on deleting branches (5ec384e4-3763 at 06:31, the launch 6ebb14e1-5bde at 06:34). 29 agents got that outburst as their highest order. Nine of them searched for the quoted sentence, eleven filed an item on it, they read it in three ways, and the review of the merged tree edited the coordinator's held list on it. No agent changed its rung's code for it. The post-batch review explained the mechanism that same day, with the clean launches of batch 26 as the counter-example, and proposed the remedy: launch only from a check-in's turn or one whose latest message is the go itself, and let the briefs say that a message which does not name the batch is out of scope (`explorations/reviews/batch-27-review.md`, section 7, point 3, and process finding 1). It named the place: the coordinator skill's `references/batch.md`, "The go".

**How it went on.** Nobody took this up. The record landing filed only the quarrel over the word, as review-queue item 389, and not the mechanism. Two hours after the review, that landing's own run carried "What was holding the push? You have a go." (2e0114a5-1536). On 8 November all 20 agents of batch 28 got "Boot light." (09fa418f-8694, launch 5c988155-54db); its review wrote that the finding "was not taken up". The runs of batches 29, 29b and 30 were clean, and I found no sign that this was on purpose: the reports of workers happened to open those turns. On 13 November the resumed record landing of batch 30 got "Boot light. We'll continue on Fable only mode." with his usage panel (f5097322-9ef9, launch e64b2f53-006c). I found nobody who remarked on it.

On 15 November batch 32 was launched in the turn of a question about SVG output (c0fa443b-5932, launch 0004e98a-ae7c). Five agents got it before the machine restarted; two wrote that they could not answer it, two searched the tree. The agents started after the resume, which a restart notice had opened, got nothing. The review found the mechanism again and proposed the same remedy, in the same place (`batch-32-review.md`, section 7, process finding 1). This time the coordinator checked it in a transcript, told the curator, and put it on the list for the post-mortem (fb7ee75d-8355, 16 November 06:02).

The post-mortem's analysis counted 594 agents in 40 runs that had got such a message, and proposed a hook that shows it at each launch (6f3d05db-2fb7, b57b31b8-2abe, dc584881-c3c3). The curator refused, as part of all four hooks: "I don't like the idea with hooks for everything" (806253a9-ca86, 16 November 20:41). He said nothing on the launching turn itself.

**What came of it.** The coordinator wrote the rule into its boot note as a step of the next launch: from a turn that a worker's notice or a check-in started, never from one that a message of his started (`2e639b3314`, 16 November 23:08). Batch 31 (5965fa79-1d0a), its second run (b320fa01-8026), batch 33 (318d4767-f666) and the record landings between them were all launched so. I read the first agent's brief of each run and it is clean, and the three reviews say the same of the batches. A go of the curator's was no obstacle: it was answered in its own turn, and the launch came when the last check before it reported back.

**What was left open.** The rule never reached the coordinator skill, the batch manual or the agents' role files. It stood in the reviews and in a boot note that was rewritten the next day. The skill writer's task after the post-mortem did not hold it either, as far as the commits show. On 4 December two runs of another kind again carried a message, "Continue." and "2" (agents accdee567fd0dc23f, a9d716973e4eb7f58).

**What I would tell a successor.** Before each Workflow call, also a resume, ask what opened this turn and whether he has written in it since. If he has, answer him, end the turn, and launch from the next notice or a check-in armed for it. And a process finding of a review is lost unless somebody carries it to the text that is read at the next launch: this one was found, explained and answered on the first day, and met three more times.

## The account, held against the days

**Two corrections to my own page.** The finding was met four more times after the review of 7 November, not three: the record landing of the same day, batch 28, the resumed landing of 13 November, and batch 32. And that first landing was launched an hour and a half after the review was committed (12:35 and 14:01), not two hours.

**What I checked.** I read the opening records of every agent of the 18 workflow runs that started between 7 and 17 November. The account's numbers are right: 29 of 31 in batch 27, all 25 in its record landing, all 20 in batch 28, five in batch 32 and none of the 16 after its resume, 14 before and 14 after the resume of the landing of batch 30, and none in the six runs of 17 November. The boot note did hold the rule at the first four launches of that day, and lost it at 10:51 (`c3b16ef2d1`), two minutes after the fourth. I found no false statement in the account.

### Where it falls short, the weightiest first

1. **The proof that the remedy works is weaker than "worked" lets it seem.** Eight runs between 8 and 16 November were clean too, before anybody followed the rule: the record landing of batch 28, batches 29 and 29b with their landings, batch 30 and the first part of its landing, and the landing of batch 32. The launches that I looked at happened to come in turns that a worker's report had opened. The account tells of the five runs that had the message and the six of 17 November that had not, so a reader takes it that every launch went wrong until the rule came, and none after. In truth it went wrong whenever the curator had just written, which is why it could be forgotten for a week. The mechanism is certain all the same, from the comparison of launches and from the two resumed runs. One sentence in `worked` would put this right.

2. **It does not say what to do when the curator has just given his go.** That is the usual case, and the one in which the coordinator wants to launch at once. The days have the answer: on 16 and 17 November each go was answered in its own turn, and the launch came when the last check before it reported back (the go at 23:04 and the launch at 00:05; the go at 06:39 and the launch at 06:54; the go at 17:13 and the launch at 17:42). The account gives only the case of the check-in set two minutes ahead, which is the right way when no worker is about to report. It also passes over that the reviews' first remedy allowed a launch in the turn of the go itself, while the boot note's rule was stricter and allowed no message of his at all. A reader cannot tell which of the two holds.

3. **"In the chat the coordinator told the curator of it only on 16 November" is true and still misleads.** The reviews of batches 27 and 28 each told him in their section "For the curator", and the coordinator gave him the link to the first in the chat on 7 November. So he had been told in writing, twice. What nobody did was put it to him, or carry it into the skill. The curator, who was there, would object to this sentence.

4. **Whether the rule has a home today is left hanging.** `open` ends on the morning of 17 November. I searched on 31 December: the coordinator skill's parts on batches and on delegating, the batch manual, the agents' role files and the manual of the record landing still say nothing of it, and on 4 December two runs again had such a message ("Continue." and "2"). This lies after the days of the account, so its writer did not have to know it. But for a reader it is the difference between an old story and a trap that is still open.

### What it has better than mine

- It explains every term that a stranger needs (run, record landing, check-in, boot note, held list) in the sentence in which it first uses it. My page takes them as known.
- It found that the boot note lost the rule between the fourth and the fifth launch of 17 November, and says honestly that nobody knows why the last two were still clean. I had only that the note was rewritten.
- It tells of the check-in that the coordinator set for itself in order to launch. That is the one act of these days that a successor can copy as it stands.
- It keeps apart what a source says and what none says ("Why nobody had acted, no source says").

Nothing in it is foreign to the topic.

### The three answers

**Would somebody who was there find the days again?** Yes. The word in the rule about branches, "Boot light.", the question about the picture, the refused hook and the check-in are all there, in their order. They would miss that the clean runs in between were luck, and the curator would miss that the reviews had told him.

**What would somebody with the like work do differently?** Before calling the Workflow tool, also for a resume, they would look at what opened the turn, and launch from a check-in or a worker's notice. They would know that this rule stands in no skill, as of 17 November. With a fresh go in hand they would have to work out by themselves that they answer it first and launch in a later turn.

**Grade: 4.** It is right in every number that I checked, complete in its line, and useful. Points 1 and 2 are worth a sentence each, point 3 a changed sentence.

**What in its build brought the faults about.** The account is cut into what went wrong, why, what was done and what worked. A run in which nothing happened fits none of these, so the eight clean runs fell out, and with them the measure for `worked`. The way to act is spread over `why` and `done` as things that happened, and no part asks for it as a whole, so nobody noticed that the case of the go was missing.
