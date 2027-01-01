<!-- The task of the session that the curator asked for on 1 January 2027: his words on what a long context does to the coordinator, and the questions that he would ask about it. Written by the coordinator, whose own conduct is part of what is looked at. -->

# What does a long context do to the coordinator?

## What he asked for

The curator wrote this on 1 January 2027 at 07:18 UTC (`aa4bb2fe-d071`). The quoted lines are the coordinator's, from the night before:

> > One finding goes against what we both like to believe. On 25 December my mistakes were counted, and they didn't rise between 250K and 785K tokens of context. What a full context costs is room. So the cloning helps, but perhaps not for the reason we thought.
>
> You repeatedly keep gaslighting me about this. Worth an autonomous workbench session that does thorough analysis of my words on the subject and asks questions in my style, before you keep referring back to one single study of your you did, whose methodology I never checked. I don't even recall ever commissioning out and engaging with its results in depth. But you keep bringing it up like a climate denialist or tobacco industry lobbyist.

You are that session. He directs this project from a phone and has talked with the coordinator, a long-running Claude session, every day since August. So he has seen it work at every size of its context. What he observed is the subject here. What the coordinator has said about it, the message above included, is material to look at and no ground to stand on. That goes for this brief too, since the coordinator wrote it.

What hangs on it: how large the boot may be, when to compact, what goes to a clone and what to a fresh worker, and whether he can trust what he is told about it.

## How

1. **His words first.** Gather all that he said about it since August, in his own messages: what he saw, when, what he took it for, what he proposed, what it made him do. He has several names for it, and often describes it without any. For each, look at how full the context was, what the coordinator had just done, and what it answered. Keep them in `evidence/`, each with its message ID.
2. **Then the questions that he would ask,** before you look for answers. How he asks is described in `process-engineering/question-walkthrough-2026-12-25/` (`WALKTHROUGH.md`, which shows it at work, and `evidence/23-how-he-asks-update.md` and `24-the-method.md`) and in `process-engineering/workbench/evidence/index-2026-12-24/WAY.md`. Write them down before you go on, so that one can see what the answers added.
3. **Then follow them** through the talk, the workbench and git, one answer leading to the next question. Look at cases and not only at counts.
4. **The count of 25 December** (`process-engineering/full-context-2026-12-25/`) comes only now. Take its method apart for him, who never saw it: what it set out to answer, what it counted and what not, and whether that bears on what he says. Look too at how it came about and at each time that the coordinator brought it up to him.

If you find that something can be told only by a trial, say which, what it would cost, and what each outcome would mean. Run none.

## What you hand over

- **`WALKTHROUGH.md` in this folder, for him.** He hears it read aloud, so plain short sentences, no tables and no shorthand, and at most some 1,500 words. It goes through the questions in the order in which they arose, each with its answer. At the end: what is known, what is not known, and what follows for how the coordinator works. His words are quoted, with the time. Say of each finding how you know it.
- **`evidence/`**: his words, your questions as they stood at step 2, and what you counted, with its scripts.
- A line in `explorations/coordinator/INDEX.md`. Commit by named paths and push each finished piece, as the `fortress-repo` skill says (`references/committing.md`).
- Your last message: the answer in a few sentences, and what you could not settle.

## What you need to know

- Paths without a root are under `/home/user/fortress/explorations/coordinator/`.
- The talk is asked with `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py` (`--help`; `ID -C 3` prints a message in its place) and by the lenses in `process-engineering/workbench/` (each folder's `README.md`; `STUDIES.md` lists what was studied already). `.claude/skills/coordinator/references/analysis.md` and `workbench.md` explain them. Many messages that look like his are notices of the system or words of a worker: the workbench marks his as `curator` and `typed`.
- The accounts of past episodes were written by sessions like you, from the coordinator's words as much as from his. They tell you where to look.
- You work alone, without agents of your own. Nothing is built or measured on the machine, so no suites and no builds. Other sessions commit in the same tree.
