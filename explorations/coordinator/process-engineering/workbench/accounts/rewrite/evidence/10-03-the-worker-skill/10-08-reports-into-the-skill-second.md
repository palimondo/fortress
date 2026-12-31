# 8 October: the record's other files, the large notes, and what a model already believes about Fortress

## The days, read before the account was opened

**What brought it up.** The curator was reading the `fortress-repo` skill on the review page, part by part. In `records.md` they came to "The record's other files", four pointers (`PLAN.md`, the territory map, `repo-internals.md`, the handover) and a sentence on the READMEs of 2012. They asked why a worker should care about it (dfdb2087, 05:19). The coordinator first wanted to split the list: keep the map and `repo-internals.md`, drop the rest (907b63dc). The curator agreed, but went on: what does this entry do that the INDEX line does not? A mention does not make an agent open a file at the right moment. "if it's in large reports nobody will read them", so the nuggets have to be distilled into the skill (b9f73373, 05:31). The coordinator gave up the split and proposed two steps: drop the whole section, and have one reader compare the map notes and `repo-internals.md`, about 370K characters, with the skill's parts (76632ace).

**The yes brought two things more** (94389008, 05:42). A pointer that stays needs a trigger, and an economical way to read a large file. And the skill lacks a description of Fortress as a language. Perhaps quiz a worker on what it thinks from pre-training: the skill is there to correct those wrong assumptions.

**What was done, within 70 minutes.**
- The section went, with nothing in its place (3d994da56f, 05:43). The writer listed four remaining pointers without a trigger or a narrow read.
- The quiz: a fresh Opus session, started outside the repository without tools, ten topics, a confidence on each claim (9764aefe10; `explorations/reviews/fortress-pretraining-quiz.md`).
- The audit (91906f99a2; `explorations/reviews/skills-distillation-audit.md`): 16 items that daily work needs and the skill lacked, the quiz graded, the four pointers, a draft on the language. Of 67 claims 56 were correct, 7 wrong, 3 outdated. The model was right on the core (dispatch, juxtaposition, parallelism) and wrong, often while sure, on what the revival had changed, on what is specified but not in the library, and on which of the two implementations does what. It warned that the map's surveys predate the batches and are false in places.
- The items went into the parts by five commits (2a4a4b2940 to 333351df3e), each checked on the tree. The two on the gate's report stages and on the debug switches I do not find there. The skill grew by about 15K, to 91K characters.

**The language section.** The curator closed the thread at 06:47: the reply was too long, they had read up to "Traits and objects", and the open points should come up in the chat (c33704ef). The coordinator put one question there: into the opening of `SKILL.md`, about 950 tokens for every agent, or into a part with a trigger. "Since almost everybody reads it", the opening (9cd997e3, 06:50; dce219dbad). POSITIONS took both rules (3e49c5e929).

**The wider question.** At 06:21 the curator asked the same of the whole record: is it a write-only repository in which workers rediscover things (c2153d52)? The context study of batch 10 answered at 08:58 (d0c0f908): looking up again what the record held in full cost about 1% of the reading; what workers relearn is methods; the cost lies in wrong decisions and rework, 28% of the batch (2974daed).

**The correction.** At 09:25 the curator suspected that some of the "misconceptions" came from the revival's own changes to the library (3d8e05a6). The chronology (76002b0f89) bore that out: for instance, the team's interpreter library did nest the number types. The coordinator then wrote "your suspicion was right" and called the flat numbers "ours" (ce069272). The curator refused both (34c750ab, 11:05): the workers had learned the specification, which was never what the repository implemented; the flat shape is that of the team's own compiler library; the revival resolves contradictions that the team left open. The coordinator took it back (53c2e1cb).

**Where the revival's changes went.** The coordinator wanted a mark on each point in `SKILL.md` (13684109). The curator found that excessive (5729896e): this is the most compressed record of the delta from the original, it changes with every batch, and `SKILL.md` should be timeless. Decision at 12:48: a part of its own, loaded on demand and renewed after each batch (8f20f72b).

**The end.** The curator finished the language section and approved it at 15:04 (2ed595db). At 15:07 the audit and the changes part were inputs of the outline (9c6e8778). In the evening it showed that the audit had spread the architecture over the parts and nobody had planned it as something that every worker reads first (2e49c7ae, 19:01). The curator stalled for more than an hour in `build-and-caches` for want of it. "How a program runs" was written into `SKILL.md` from `repo-internals.md` and the threads, and approved at 20:58 (78a27b6e). `revival-changes.md` landed at 22:54 with the rewrite of every part (24af7743b6).

**What I would tell a successor.** A list of files changes nothing. Put the knowledge where the agent stands when it decides, or give the pointer a trigger and a query that prints a few KB. Ask a fresh session what it believes before you write what to correct, but grade its answers against three things: the specification, the team's tree and today's tree. And ask what every reader needs first: a list of missing items does not show that the base is missing.

## The account held against the days

Read: `tmp/rewrite/account/10-08-reports-into-the-skill.yaml`. The weightiest point stands first.

**1. Wrong: the account ends the matter of the revival's own changes at a reading that the curator refused an hour later (course 7).** It says that the curator suspected the revival's changes behind part of the model's errors, "and it was so", with the number types as the example: nested in the team's library for the interpreter, "and the revival had made them flat". That is the coordinator's message of 10:26 (ce069272). At 11:05 the curator answered "Those are not my words" (34c750ab). Their point was this: the model learned the specification, and the specification was never what this repository implemented. The flat numbers are the shape of the team's own later library for the compiler. The revival took it over because it was the workable one, not on a whim. "So what we are doing in this repo is resolving the contradictions the original team has left open". The coordinator took "ours" back as wrong (53c2e1cb). It gave the reason in the type system: with `ZZ32` below `ZZ64`, one type would extend two instantiations of one generic trait.
- The one who was there misses their own correction, and finds the refused reading told as the result.
- The one who was not there learns that the flat numbers are an invention of the revival. They would mark points as "the team's" or "ours", which is what the curator turned down. `revival-changes.md` rests on the corrected view: it opens with the team's three forms of Fortress "which disagree in places", and lists each change as an original and a resolution. The account names that part without this idea.
- The lesson of the quiz is lost with it. A model's answer has to be graded against three things: the specification, the tree that the team left, and today's tree. "Wrong" in the audit often meant "right about the specification".

The example also does not fit its sentence. The quiz said nothing on how the number types relate, and the audit graded that point "missing", not wrong. Examples that fit are walk's coercion (the quiz guessed that it had a part of the rules) and the rules for overloads.

**2. Lacking: the curator's wider question of the same morning, and its answer.** At 06:21 they asked whether the whole record is write-only, so that workers rediscover what is known (c2153d52), and at 11:05 they called this the central question. A study of batch 10 answered it (d0c0f908, 2974daed). Looking up again what the record held in full cost about 1% of the reading. What workers relearn is how to work, not facts about the tree. The cost lies in wrong decisions and in rework, 28% of that batch. The account takes one number from this talk (one of 21 agents) and one line for `open`, and does not say that the question was asked and measured. For somebody who plans the like work this says what to distil first: methods and reasons before facts. If another account tells the study, one sentence here is enough. If none does, this is a real gap.

**3. Small.**
- The limit of 1,200 words for "How a program runs" (course 9) was an aim: "aim under about 1.2K words, and less is better".
- `open` says that the quiz was not repeated. That holds for the day. The commits of December name a "regression quiz" that is brought up to date at each landing. I have read only their subjects. A pointer would keep a later reader from building it a second time.
- The course has nine paragraphs, and 8 and 9 belong to the evening's reading of the testing parts. They earn their place through the cause that they give, but 9 could be half as long.

**What it has better than my page.**
- It explains why the architecture was missed. The coordinator's proposal named "the architecture of the two paths", the reader's brief did not, and it asked for pieces of one to three sentences, "and so it got pieces". I checked the brief, and this is right. It is the most useful sentence for anybody who orders such a comparison. My page tells only that it was missed.
- It says why two of the 16 pieces were held back: one was on measurements that the curator wanted out of this skill, and one on switches that nobody had run. I had only seen that they were absent. The writer's report confirms both reasons.
- `method` gives the reader's brief in four lists that can be used again as they stand, and `test` gives the rule on what stands in `SKILL.md` and what in a part.
- It tells that the example program was run, and that one test reader was asked directly and guessed.

The other figures and times that I checked hold: 370K characters, 28 citations, 67 statements with 56 correct and 7 wrong, 14 pieces in seven parts, two minutes for the quiz, 950 tokens.

## The three things

**Would somebody who was there find the days again?** Yes, nearly whole and in the right order, from the question about the list to the approval in the evening. They would stop at paragraph 7, because their own correction is missing there.

**What would somebody with the like work do differently?** They would not add a list of files. They would give each pointer an occasion and a narrow query, quiz a fresh session first, copy the four lists for the reader's brief, and ask in that brief for the base that every reader needs, beside the missing pieces. From paragraph 7 they would also take a wrong picture of whose the flat numbers are.

**Grade: 4.** One paragraph has to be mended, and one sentence on the wider question added. The rest can stand.

**What in the way it is built brought the fault about.** As far as I can see, the thread of paragraph 7 was followed by its reports and not by its answers. Its sources go from the coordinator's result at 10:26 (ce069272) straight to the decision at 12:48 (8f20f72b). The curator's answer lies between them, at the end of a long message that is mostly about the order of the work, and neither it nor the coordinator's withdrawal is among the sources. A check would catch this: for each result that the coordinator reports, read the curator's next message to its end.
