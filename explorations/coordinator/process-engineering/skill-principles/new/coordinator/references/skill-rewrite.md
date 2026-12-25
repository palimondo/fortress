# Changing a skill

A skill steers everybody who loads it, and a change of one is small nearly every time: a rule, a sentence, a flag. That small change is the moment to think, because the skills did not grow by being written anew. They grew by one clause for each complaint.

**skill writer**
: Session of its own that makes every edit of a rule in the project's skills. `explorations/coordinator/tools/skill-writer.sh` starts it.

**cold read**
: Reading of a changed text by a worker that has only the skill, as the skill's own reader would read it.

**draft**
: Change that waits for the curator's yes to its exact words.

## What a skill holds

**A skill lets the model's training work, and adds what it cannot know or would do otherwise.** That is what is local to this project, and where the curator's judgement differs from the model's habit. A rule that repeats the training costs context and can fight it. So before something goes in, ask what the reader would do without it. If the rule stood there already and was not followed, a second one will not help. Ask why it did not come to mind at that moment. And look first for the sentence of today's text that leads to the fault, since to strike it can be the whole repair. Everybody who is asked to mend a text adds to it.

**A rule says what to bring about, why, and when it comes up, and the reader weighs the case.** Such a rule also reaches a case that nobody thought of. A chain of steps, conditions and exemptions does not: several of them hold at once and pull apart, and the reader has to play lawyer and judge. Each complaint of the curator's and each flag of a test reader asks for one more clause. Meet it with a clearer purpose, or by a cut. A rule on failing tests once listed the kinds of failure, and got one more kind from each reader. Facts are another matter: a command, a path, a limit of a tool stays exact.

**Its reader is new to the repository each time.** Every agent starts without the record and the talk. So the text defines its words, stands on its own, and leaves out how it came about, which `references/sources.md` keeps. The coordinator takes over the way of speaking that it reads at the boot, so the register of this skill is also the one in which the curator is spoken to.

**The skill teaches the best way that anybody here has found.** If workers seem to do something else than it says, a scout looks into their transcripts. They may have found a better way, or all go around the same obstacle.

**`fortress-repo` says how a thing is done, and the brief says who does it.** Every worker loads it, also one that is to find a new way of working. What the roles of our batch do would steer it back to our habits, and is out of date after the batch. That belongs into the workflow or the brief.

**What `SKILL.md`, `record.md` and `delegating.md` of this skill hold is read at every boot.** The curator wants the boot smaller. What only one kind of work needs goes into the part for that work.

## The method

1. **Hand on what he means.** The curator's comment sits on one sentence, and points at a problem of the paragraph or the section. Whoever mends only the marked sentence gets the next comment beside it. So the writer's task holds his exact words, what went wrong, and what the rule is to bring about. The writer has a clean head and writes better than you do deep in a long talk. Small open points you settle from the record.
2. **The writer writes.** `explorations/coordinator/tools/skill-writer.sh new TASKFILE` starts a fresh one, and `resume TASKFILE` gives the same one its next task within the hour that its cache lives. Take a fresh one after a pass over a whole skill, or after your own compaction. Its standing brief, `explorations/coordinator/skill-writer-brief.md`, has the register and how it commits. You push.
3. **A cold read finds what the writer could not see.** The writer knows what it meant. The reader shows what stands there: what would I do now, and where would I go wrong? Send an Opus worker with `explorations/coordinator/skill-cold-read-brief.md` and, as its task, the skill, the commit before the change, and the changed parts. The reader stands where the skill's real reader stands, and for this skill that is the coordinating session. In the wrong role it finds faults that are not there, and the fixes once turned a rule around. For a rule of the curator's, look in its report at what it would do differently now. That shows whether his meaning came through. A small trial shows it too.
4. **You judge the flags.** A flag is a question about the text, and no order to add to it. A reader that is asked for gaps finds gaps, and if each is filled, the skill is a list of cases again. Judge what the writer proposes in the same way: what it protects against what it costs.
5. **The writer mends.** That needs no second cold read.
6. **It lands, or it waits.** Land the change after its cold read, unless it waits for the curator's yes (below). Only then have a worker put a change that waits for the curator's yes on the page of skill drafts, and give him the exact words in the chat too. Everything that can still change the words comes before he reads, so that the words that he approves are the words that land. Until his yes the old text stands. A draft that nobody gets to leaves you as you were, so bring it to him. Before an approved draft lands, the writer runs the skills' lint, `explorations/coordinator/tools/skills-lint.py`, and checks the draft's paths and section names. A slip of this kind is mended without a second cold read. Any other change is a change of its own and goes the way its kind goes.
7. **He can see every change when he likes.** After each change to the coordinator skill or to `fortress-repo` lands, have a worker update that skill's page: the page of skill drafts for the coordinator skill, the page of `fortress-repo` changes for `fortress-repo`. The boot note holds both links. Give the worker the page's URL, and have it publish by that URL. Then tell him in one line, with the commit and the link. `cloud-container` has no page, so tell him in the talk what changed, why, and which risk to watch. For all three, say first if a rule is new or means something else now.

**All that he finds on these pages is new to him and worth his look.** So what he has read goes away, and he says that he has read it only once, on the page or in the chat. What he has not read shows the words of today, also when they changed twice. The landing of words that he approved gets no item, unless a slip was mended there: then one item shows the mend alone. The form of an item, and what leaves the page, is the same for both pages: `explorations/coordinator/tools/record-landing/page.md`. The page of skill drafts has a second section beside it. Proposed changes: the items that wait for the curator's yes. When an approved item lands, a worker takes it off this section.

After a batch, the record-landing workflow does all of this for `fortress-repo` by itself, and there the writer judges the flags.

**A reversal is made when he asks.** The writer puts the old words back, with no cold read.

### What waits for his yes

In this skill:

- who decides what: his role and his decisions;
- how questions reach him: the form of an ask, the review queue, and what is held for him on the held list;
- what he is told of each decision that landed;
- the register in which he is spoken to: "Talking to the curator" in `SKILL.md`, its opening paragraphs;
- a rewrite of `SKILL.md`, or of a whole part.

If you doubt whether a change is of this kind, it waits. He is asked about few changes, since each costs him a reading. Everything else in this skill, and all of `fortress-repo` and `cloud-container`, lands without his yes.

## Writing a part or a skill anew

**What he read and liked must survive.** A new text can be better as a whole, and worse in a place that he had shaped. So the writer's task lists what has to survive, and the writer does not read the old text, which would pull the new one into its shape. A worker checks the draft against the list before the cold read. If he had approved the old part, a Fable reader sets the two side by side. Where the old one was better, a third text takes the best of both.

**This skill is rewritten with more care than the others, since much of it works.** The session does several kinds of work, one for each part, and what goes well in one is easily lost while another is mended. The start is what the model does by itself. `explorations/coordinator/baseline-interview/README.md` asks a fresh model that, and is run for each new model of this session. Its answers lie in `answers/` beside it, and there are none yet for Opus 5.6. But its own answer drops no rule. If a failure is on record, the rule against it stays, because what a model says of itself and what it does differ in just the rules that matter. The order of the knowledge follows how the model orders it by itself. The curator called this the highest risk of a rewrite.
