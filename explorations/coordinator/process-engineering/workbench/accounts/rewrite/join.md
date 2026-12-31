<!-- The first step of the rewriting of the old episodes (`run.py`): which old files of a stretch tell of one talk, and which one holds two. The next workers write one new account for each group that comes out of it. -->

# Put the old accounts together by the talks that they come from

In the revival of Fortress the curator directs, and the coordinator, a session of a language model, plans with them and sends workers. Their whole talk is kept. An account, `episodes/MM-DD-name.yaml` in `explorations/coordinator/process-engineering/workbench/accounts/`, tells of an episode in it. The accounts are being written anew, since the first ones were cut by faults: each fault that came to light in a talk, with its remedy, became a file of its own. So one talk about why the file FACTS keeps growing was spread over five files, and none of them told how one thing had led to the next. The opposite happened too: the account of a matrix also told of two questions about the specification, because a rule that had come out of the matrix was first used on them.

**An episode is some days in which the curator and the coordinator worked one topic through.** Something brought it up, one step led to the next, and they came to an end of it or let it lie. You decide for the old files of one stretch which of them are one episode, and which holds two. What you decide is carried out as it stands, and nobody looks at it before: for each group a worker who has not seen the old files reads the days, and writes one account of some 1,000 words in place of its files.

What holds files together is the talk: one message answered the other, a question led to the finding that another file tells, the two went on side by side as one piece of work. That two files are about the same thing is not enough, if weeks lie between them or the one knew nothing of the other. What was done about one subject over a longer time is told at another level, later. Nor is it enough that two things fell on the same day. Many files will stand alone, and that is a result too. Where you doubt, ask what the reader of the new account would lose: if two files are kept apart, the step that led from the one to the other, and if they are joined, whatever does not fit any more into five minutes of listening.

Your task names the stretch, its phases and its old files. Read these files. Then look at the talk where it decides: `python3 explorations/coordinator/process-engineering/workbench/phases/map.py N --episodes` shows what lies in phase N, `map.py ID` the points of a chain of messages, and `python3 .claude/skills/coordinator/scripts/workbench.py FROM TO --who both` prints the talk of a stretch of time. The IDs under `from` in each file say where its matter stands in the talk, and `python3 explorations/coordinator/process-engineering/workbench/accounts/episode.py --list` prints the first lines of all files, also of the other stretches.

Write what you decide into the file that your task names, as JSON:

- `pieces`: for each old file that holds more than one talk, its name, and under it a letter for each piece with a few words on what the piece tells, such as `{"09-24-diagonal-third-way": {"a": "the matrix and the three rules for briefs", "b": "how the specification marks a change"}}`. A file that stays whole is not named here.
- `groups`: one entry for each new account, in the order of time:
  - `name`: `MM-DD-short-name`, by the day on which the talk began. The name of an old file can stay, if it still says what the account is about.
  - `topic`: what the days were about, for the worker who is to read them with fresh eyes. So it names the thing and gives nothing away, neither what was wrong with it nor how it came out: "the diagonal matrix of microGPT", "the build and the caches that each worker's worktree needs".
  - `from` and `to`: the first and the last day, as `2026-09-24`. `phases`: the numbers of the phases that touch it, as a list.
  - `files`: the old files, or pieces as `09-24-diagonal-third-way/b`. Every old file of the stretch, or each of its pieces, stands in at least one group. What belongs to two groups stands in both.
  - `why`: one plain sentence for the curator, who has not seen the files: what makes these one talk, or why this piece is another one. A file that stays alone and whole needs none.
- `beside`: a list of sentences, each on a file of another stretch that seems to belong to one of your groups, with both names. You decide nothing about it.

You change nothing else and commit nothing. Your last message is one line.
