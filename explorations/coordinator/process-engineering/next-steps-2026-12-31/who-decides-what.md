<!-- Which decisions the curator keeps for himself, which go on without him, and by which process each kind goes, from his own words with message ID and time, the latest word where it changed; then seven places where our texts depart from them, and what he has never said. It completes question 4 of seven-questions.md. The finds: evidence/who-decides-what-finds.md. -->

# Who decides what

31 December 2026. Times are UTC. Words in quotation marks are the curator's, unless a text of ours is named. `workbench.py CODE` prints the message. A **batch** is a set of changes that workers build side by side and that lands as one.

**In short.** Eight things wait for the curator's word: the direction, the go for a batch, what the evidence leaves open in the language, anything that reverses a decision of his, the replacing of a whole design of the team's, how he and the coordinator work together, large spending, and how speed is measured. The rest goes on without him, in one way. The evidence is gathered, the choice is weighed, a second reader checks it, it lands, and he can take it back. If much depends on the choice, it's brought to him before it lands. The work doesn't wait for his answer.

## What waits for his word

1. **The direction.** He sets the order of the work. The latest: "Before we can run fast, we must be correct." (31 December, 08:34, `03e68d48-e1e4`) Within that order "the coordinator picks the next area of work" (30 December, 03:35, `e67483f1-9a5d`).
2. **The go for a batch.** Once given, "it covers the whole batch", all its runs (19 December, 10:45, `73c28f12-3678`). He can give it ahead, "after proper planning" (24 December, 15:22, `68bdedcf-9fee`). A remark is no go (23 December, 05:02, `15735804-0b65`). In September one go covered a whole series. That has ended.
3. **What the evidence leaves open in the language.** "I can decide on edge cases of contradictions from the original designer's intent" (1 November, 22:56, `244700cc-97b1`). Where the specification contradicts itself, he keeps "the right to bend it" (8 November, 15:17, `8b9fd691-58bf`). Such a question comes to him one at a time, explained, after the research that he calls the nine steps. Until he answers, a recommended choice may land if it can be taken back.
4. **What would reverse a decision of his, and what touches microGPT's speed or readability.** The coordinator proposed both. He said: "Yes, that's how I want it." (14 October, 00:12, `42d5d100-f3c3`)
5. **A whole design of the team's that gives way to ours.** "Let me judge them." (23 December, 13:25, `1bb85f68-c80b`) Two days later he was asked about five ordinary clean-ups too, and answered: "Would you like to apply common sense reasoning?" (25 December, 10:56, `f0ca94c5-46c2`) So gathering and repairing their code needs no question.
6. **How the two work together.** Changes to his role, to how questions reach him and to how he is spoken to "wait for my approval" (17 October, 10:55, `01a3b7c4-9021`; the list since 5 November, 10:23, `19be77fd-4354`).
7. **Large spending.** For a study: "First, tell me how it would work, then I'll give you permission to launch." (24 December, 08:39, `223d9ff8-9c40`) The strongest model, Fable, was forbidden without his permission on 20 September. Since 29 September it may be used "sparingly" for hard design questions (10:10, `1fa6efc5-be7c`). Since 24 December its review of large runs is "a standing order" (16:30, `125b7eef-5e28`). He also picks the coordinator's model.
8. **How speed is measured.** "You'll need to present me your benchmarking methodologies." (14 December, 16:40, `37f357f7-7408`)

## What goes on without him

- **What research can answer.** On 15 September he wanted each case put to him. Since 20 December: "You gather the context, weigh the choices, let it review, and that's the decision that stands." (10:07, `1a598c8b-512e`)
- **What can be taken back.** "Don’t block start of next batches on these." (27 September, 05:47, `148c2212-db8b`) A run waits only if it rests on a question that nobody can answer with confidence (20 December, 09:50, `e16375b5-253d`). But a choice of weight must not land "without my attention" (22 December, 11:11, `a29df3ec-5539`).
- **Obvious errors.** They are mended on "my standing go" (8 December, 07:49, `3259407e-b79d`).
- **His own orders that got lost.** "Do you need my permission to undo your wrong interpretation and do as I told you the first time?" (28 December, 09:51, `ea18ec58-cb7c`) So they are restored at once.
- **The record.** "You don't need my approval to bring the record in line with reality." (31 October, 08:19, `f4a21c99-393e`)
- **The workers' skill,** and the rest of the coordinator's. A change lands after a fresh reader. He can see it on a page and reverse it (6 November, 05:28, `4e4fba90-d5ff`).
- **The review after each batch.** On 27 September it was "my call" (07:08, `1de9fcd9-bb02`). A day later he ordered it for every batch (14:31, `cd24532d-1ede`).
- **Deletions,** within limits. Code of the team's goes only if its idea lives on in what replaced it (23 December, 13:29, `4afafc84-adb0`). An entry of the record goes if it would "change nothing" for anybody (3 December, 23:26, `04bc8f90-0936`). Branches he deletes himself.
- **Commits and pushes,** "as you go" (19 August, 00:50, `4897c00f-49a3`). Everything is public.

**24 December.** He wrote that we "run with your poorly thought out defaults. This must end." (10:26, `4346de23-0698`) That answered the sentence "Nothing is waiting for you." His complaint was that promised questions never came back. That evening he approved the rule that a report says what was decided and what is open. The next day he was angry at a needless question. So I read it this way: the defaults stay, but nobody may tell him that he needn't look. He hasn't said so himself.

## Where our texts depart from his words

All seven are corrected since 31 December: `who-decides-what-old-and-new.md` beside this file has the old and new words. What follows is how it stood before.

Mostly they agree. They are the coordinator's skill, "The curator's role and decisions", in its part on batches, "The go", and in the decisions P-33, P-87, P-180, P-210 and P-213. In seven places they say more or less than he did.

1. **A line of microGPT: more than he said.** P-87: a repair that changes one "is shown to the curator as a diff before it is built". The coordinator wrote this on 19 September. He had just refused a line in which a plus had become a function call. On 27 September he counted such lines among the "reversible things I can review later" (`148c2212-db8b`). On 10 December: "you can fix them and inform me how and why without asking for my permission first" (14:25, `594a796e-9a80`). We took that for the programs' loaders alone, which the question was about.
2. **Conflicts between sources: more.** The workers' skill tells a worker that the curator "settles every conflict". By his words of 20 December, research settles them. The batch's role file has it right: only if "two defensible answers remain".
3. **Large runs outside a batch: less.** Our skill starts any Opus work without a question. It tells him the cost and has Fable check the largest. He said "permission to launch" (above), and of pilots: "you took too much initiative here" (24 December, 14:11, `85ef4e17-5e70`).
4. **What goes into a batch: less.** Our text shows him the defaults and the deletions. He also asked how the changes are chosen: "I would like to have some input on that front" (31 October, 08:21, `97a9d8ac-2ab9`).
5. **The prompts of our workflows: nothing.** On 19 December they were "fully delegated to the coordinator" (`ac255df2-8712`), and an open item still rests on that. Since 30 December they are to be "files that I can review" (03:54, `7c689500-94b3`).
6. **Going beyond the specification: less.** He wants to hear "wherever we are modifying or adjusting the language beyond whatever was specified" (16 October, 12:27, `a2f0c60b-4dfb`). P-151 and P-173 hold this, each for its own subject. The coordinator's list of what matters lacks it.
7. **A new thing to read or look after: more.** Our skill has it wait for his go. I found no such word of his.

Two more rules are the coordinator's words with his yes: the list of what counts as weighty, and that work waits for him where a step can't be undone. The section on who decides was written anew on 25 December, with his yes in advance. I found no sign that he has read it since.

## What he has never said

- From which size a run needs his permission.
- Whether a changed prompt needs his yes, or only has to be visible.
- Whether his word of 10 December covers every line of microGPT.
- How long a question waits before its default lands. Once, for one night, it was 30 minutes (8 November, 00:13, `e36721f5-7a1a`).
- What ends the consolidation. That question waits for him as item 726.
- Who decides what the README and our public web pages show. In August he wanted to approve the README.
