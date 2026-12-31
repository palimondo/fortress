<!-- The plan of Understudy, the study of how the curator questions and weighs: its question, its steps, how it is tested on messages that were kept back, the model and effort of each step with the reasons, and how it is launched. Fitted to the workbench's base. The pilot has run (PILOT.md beside it) and advises against the whole in this form. -->

# Understudy

**The question:** which questions does the curator ask before they decide something, in which order, and what makes a way fall for them? The aim is that the coordinator asks those questions first, and does the work that they lead to, before a thing reaches the curator. An understudy in a theatre learns the part of another, to stand in for them.

The answer is a text for the coordinator, `MODEL.md`, a page for the curator, `PAGE.md`, and the full record, `REPORT.md`. They will stand in this folder.

**State, 24 December 2026:** the pilot has run from the reading to the page, and `PILOT.md` tells what it found. Its text of eleven questions stands in `pilot/MODEL.md`. With it, a worker foresaw the curator no better than without it. So the pilot advises against the whole run in this form, and proposes another test: a worker that looks over a text before it goes out (`lookover.py`).

**The files:** `understudy.py`, `lookover.py`, `args-trial.json`, `args-whole.json`, `PILOT.md` and `pilot/MODEL.md`. The reading, the runner of the sessions, the plain code and the test are shared with the study of the failures, in `../reading/`. `../failures/README.md` describes them.

Every step runs in a session without tools: it gets its text with the question, and can open no file.

## The steps

1. **The reading** that both studies share has marked the messages in which the curator questions or weighs.
2. **Keep back.** Plain code cuts the passages around these messages. It puts a quarter of the contexts aside for test A and another quarter for test B. Nobody who writes the text gets them. A context is all that the coordinator had before it at one time. If it is kept back whole, no open passage shows a part of it.
3. **Read.** Readers draw from the open passages what the curator asked, what set it off, what they did with the answer, and which way fell for which reason. A checker holds each entry against the words. A script checks that each quote is word for word.
4. **Model.** Three workers write the text from three sides: the order of the questions, the occasions, and the refusals. Three judges compare the drafts, each with one question. One worker makes one text of them.
5. **Test A.** Workers see a moment that was kept back, up to the point where the curator writes, with the lines that the curator quotes. A moment is one message, and no worker gets two moments of one context, since the later one would show the answer to the earlier. They guess what the curator asks or chooses. One worker has nothing, one has what the coordinator has today (the curator's profile and the parts of the skill on their role), and one has the new text. A grader compares the guesses with what the curator wrote, and does not know whose they are. A second grader does the same, and the script counts how often the two agree.
6. **Revise.** One worker repairs the text where the misses share something.
7. **Test B.** The same on the other quarter. Nothing is changed afterwards, so its result counts.
8. **Page.**

## Why it runs apart from the failures

- **It must not see the answers.** The study of the failures reads every message. Whoever knows the kept-back messages can not be tested on them. So the two share the reading and nothing after it.
- **No session can look for them.** Only the graders and the reviser are given words that were kept back, and no session has a tool to open a file. The test checks this for every prompt.

## Models and efforts

The grounds are those of `../failures/README.md`. The table `ROLES` in the script holds each role with its reason, and `args.roles` changes it for one run.

- Sonnet, medium: the readers, since each has one small task whose quotes a script checks; and the grader, of another model than the guessers.
- Sonnet, high: the judges of the drafts, of another model than the writers.
- Opus, medium: the checker of the readers, since words must not be put into the curator's mouth; the writers; the guessers, since Opus is the model that would use the text; the second grader; the page.

The whole takes 56 sessions and 4.2M to 4.4M tokens after the reading. `../failures/README.md`, "What it costs", gives the grounds.

## The lenses

They stand in the workbench's base, on trial until the curator makes one permanent (`../DESIGN.md`, "Lenses"):

- `questions`, from the shared reading: the messages in which the curator questions or weighs, after the check. What each reader marked before it stands in that reader's own lens.
- `moves`: what a message asks or chooses, what set it off, what followed, and which way fell.
- `kept-back`: a passage, and the test that it was kept back for.

## The trial

Both studies share the trial, its five contexts and the key: `../failures/README.md`, "The trial, for both studies". The contexts of 8 November and 14 December are there for this study, since we know which decisions the curator took in them. The key's lines of kind `decision` are held against the questions that the readers marked.

After it, `args-trial.json` runs this script on what the trial's checker kept: at most 20 passages to read and 10 for each test. That tests the steps and shows whether the two graders agree. It says nothing yet about how well the text foresees the curator.

## How to launch it

1. For the whole run, make a worktree. This folder in it is `report`.
2. After the reading, run `python3 -I understudy.py ARGS.json` in the background with a log. A run that was stopped goes on with the same command.
