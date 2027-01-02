# Changing a skill

A skill steers everybody who loads it, and a change of one is small nearly every time: a rule, a sentence, a flag. That small change is the moment to think, because the skills did not grow by being written anew. They grew by one clause for each complaint.

**cold read**
: Reading of a changed text by a worker that has only the skill, as the skill's own reader would read it.

**draft**
: Change that waits for the curator's yes to its exact words. It stands on the page of skill drafts, under "Waiting for your yes".

## What a skill holds

**A skill lets the model's training work, and adds what it cannot know or would do otherwise.** That is what is local to this project, and where the curator's judgement differs from the model's habit. A rule that repeats the training costs context and can fight it. So before something goes in, ask what the reader would do without it. If the rule stood there already and was not followed, a second one will not help. Ask why it did not come to mind at that moment. And look first for the sentence of today's text that leads to the fault, since to strike it can be the whole repair.

**A rule says what to bring about, why, and when it comes up, and the reader weighs the case.** Such a rule also reaches a case that nobody thought of. A chain of steps, conditions and exemptions does not: several of them hold at once and pull apart, and the reader has to play lawyer and judge. Each complaint of the curator's and each flag of a test reader asks for one more clause. Meet it with a clearer purpose, or by a cut. A rule on failing tests once listed the kinds of failure, and a test reader's flag added one more kind. Facts are another matter: a command, a path, a limit of a tool stays exact.

**The text can be understood without the record and the talk.** Every agent starts without them. So the text defines its words, and leaves out how it came about, which `references/sources.md` keeps. An instance stays where it shows the reason. The coordinator takes over the way of speaking that it reads at the boot, so the register of this skill is also the one in which the curator is spoken to. The sentences of this skill follow the order on style there (`SKILL.md`, "Talking to the curator", from "active voice" to "semicolon").

**The skill teaches the best way that anybody here has found.** If workers seem to do something else than it says, a scout looks into their transcripts. They may have found a better way, or all go around the same obstacle.

**`fortress-repo` says how a thing is done, and the brief says who does it.** Every worker loads that skill, also one that is to find a new way of working. If it read there how our batch divides the work, it would divide the work in the same way. And what holds for one batch is out of date after it. So that belongs into the workflow or the brief.

**What only one kind of work needs goes into the part for that work,** since `SKILL.md`, `references/delegating.md` and `references/record.md` are read at every boot.

## The method

It is for words that change what somebody does. A dead path only has to be right: mend it and check it. What the record landing does of it without you: `references/batch.md`, "What the record landing leaves to you".

1. **Hand on what he means.** The curator's comment sits on one sentence, and points at a problem of the paragraph or the section. Whoever mends only the marked sentence gets the next comment beside it. So the writer's task holds his exact words, what went wrong, and what the text is to bring about. Small open points you settle from the record.
2. **The writer writes.** `explorations/coordinator/tools/skill-writer.sh new TASKFILE` starts a fresh one, with a clean head. `resume TASKFILE` gives the same one its next task within the hour that its cache lives. Take a fresh one after a pass over a whole skill, or after your own compaction. Its standing brief, `explorations/coordinator/skill-writer-brief.md`, has the register and how it commits, and sends it to "What a skill holds" above. The writer commits and pushes. Every agent reads the skills from the disk, so an edit in the main tree takes effect at once. A change of what somebody does is therefore written on a branch in a worktree, which your task names, and reaches `main` after the cold read and the fixes.
3. **A cold read finds what the writer could not see.** The writer knows what it meant. The reader shows what stands there: at which moment does this come to mind, and what would I do because of it that I would not have done? It is for words that nobody but their writer has read, so a draft that was rewritten on the curator's comments gets another one. Send an Opus worker with `explorations/coordinator/skill-cold-read-brief.md`, which asks these two questions, and as its task the skill, the commit before the change, and the changed parts. If you start the reader as a headless session, set `FORTRESS_HEADLESS=1` and give it a session ID of its own (`references/delegating.md`, "Ways to start a worker"), or a false alarm can reach the curator's phone. The reader stands where the skill's real reader stands, and for this skill that is the coordinating session. In the wrong role it finds faults that are not there, and the fixes once turned a rule around. For a rule of the curator's, its answers show whether his meaning came through.
4. **You judge the flags.** A flag is a question about the text, and no order to add to it. Judge what the writer proposes in the same way: what it protects against what it costs.
5. **The writer mends** what you upheld, and that needs no second cold read. Last it checks the paths and section names.
6. **It lands, or it waits, and the words that he approves are the words that land.** A change that needs no yes of his lands now. One that waits for it (below) goes on the page of skill drafts with its exact words, by a worker, and you put the question in the chat. All that can still change the words came before he reads. Until his yes the old text stands in the file. A draft that nobody gets to mends nothing, so bring it to him. After his yes, a wrong path or section name is still mended at the landing. Whatever else is changed is a new change.
7. **He can see every change when he likes.** After each change to the coordinator skill or to `fortress-repo` lands, have a worker update that skill's page: the page of skill drafts for the coordinator skill, the page of `fortress-repo` changes for `fortress-repo`. The boot note holds both links. Give the worker the page's URL, and have it publish by that URL. Then tell him in one line, with the commit and the link. `cloud-container` has no page, so tell him in the talk what changed, why, and which risk to watch. For all three, say first if a rule is new or means something else now. Watch both pages for comments sent to Claude: he can ask for a reversal there or in the chat. The writer then puts the old words back, with no cold read.

**All that he finds on these pages is new to him and worth his look.** What he has read goes away, and he has to say so only once. What he has not read shows the words of today. `explorations/coordinator/tools/record-landing/page.md` has the form of an item, and what stays and what goes. It is written for the page of `fortress-repo` alone, so your brief to a page's worker adds what it lacks:

- How far he has read. His word can stand on the page or in the chat. Write the newest one and its time in the boot note's "Pages" line of that page. The page's worker and the record landing both read it there.
- When the curator comments on an item, every item above it is read, unless he says otherwise.
- An item can have got a later change to the same passage. His word that he read up to it drops it only if that change was published before the word's time.
- The landing of words that he approved gets no item. If a path or a section name was mended there, one item shows the mend alone.
- For the page of skill drafts: its source, `explorations/coordinator/pages/skill-changes.py`, whose head says where a new item goes and which URL to publish to; the coordinator skill as the one that is compared; and a second section, "Waiting for your yes": the items that wait for the curator's yes, each shown against the text of today. When an approved item lands, a worker takes it off this section. The page of before 2 January 2027 is frozen, and nobody writes to it.

### What waits for his yes

What changes how the two of you work together. In this skill that is:

- who decides what: his role and his decisions;
- how questions reach him: the form of an ask, the review queue, and what is held for him on the held list;
- what he is told, and when, such as the line for each decision that landed;
- the register in which he is spoken to;
- a rewrite of `SKILL.md`, or of a whole part, since it can touch all of these.

If you doubt whether a change is of this kind, it waits. He is asked about few changes, since each costs him a reading. Everything else in this skill, and all of `fortress-repo` and `cloud-container`, lands without his yes.

## Writing a part or a skill anew

**Nothing that the curator ordered, and nothing that worked, gets lost unseen.** A new text can be better as a whole, and worse in a place that he had shaped. And an order that the old text had lost already stays lost if nobody looks further. This holds for every text that steers work. So a worker gathers what must survive from what he ordered on the subject (`marks.py --topic`, `references/analysis.md`). The old text adds each fact, what each rule is for, and what he read and liked. The writer does not read it, since it would pull the new one into its shape. The list is the writer's task. Before the cold read, a worker asks of the draft whether its reader would do what he ordered, and not whether each line is still there. If he had approved the old part, a Fable reader sets the two side by side. Where the old one was better, a third text takes the best of both.

**This skill is rewritten with more care than the others, since much of it works.** The session does several kinds of work, one for each part, and what goes well in one is easily lost while another is mended. How the curator is spoken to in each situation is among what must survive. Ask first what the model does well by itself, also in how it orders what it knows, and leave that alone. To fight it is the highest risk of the rewrite, in the curator's judgement. `explorations/coordinator/baseline-interview/README.md` asks a fresh model, before a new model takes over this session. The answers lie in `answers/` beside it, and there are none yet for Opus 5.6. But what a model says of itself and what it does differ in just the rules that matter. So a failure on record weighs more than its answer, and what guards against that failure stays.
