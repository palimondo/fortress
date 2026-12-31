<!-- A new form of `write.md`, drafted on 31 December 2026 from what six readers found when they held six accounts against their days (the reports beside this file). On trial on three accounts, in `new/`; `write.md` itself is unchanged until the curator has seen them. -->

# Write an episode down

An episode is some days in which the curator and the coordinator worked one topic through: something brought it up, one step led to the next, and they came to an end of it or let it lie. The curator leads the revival of Fortress. The coordinator is a session of a language model that plans the work and sends workers. Their whole talk is kept, and nobody will read it again. Your account stands in the project's memory in its place. The coordinator or a worker opens it months later, with the like work before them.

**Tell it as you would tell a colleague who takes this work over.** What brought the topic up. How it went from there: what was tried and how, what that showed, and why the next step followed from it. What came of it: what was found, what was decided, what was made and stayed in use. Then somebody who was there finds the days again in it, and somebody who was not there does the work better for it. The accounts before this brief sorted the days into what was wrong, why, what was done and whether it worked. Everything between these was lost: the occasion, a refusal that turned the work, a goal that had been misread and was put right, a tool that was made on the way.

**The room goes to what the next one needs.** "FACTS was cut from 302K to 90K characters" is a move, and nothing follows from it. What follows lies in how it was done: what was asked of each entry, by what instruction and up to what size, where the text went that was taken out, what brought the most, and how one saw that nothing needed was lost. In the same way a finding stands there itself, and not only that something was found. A try that failed stands there for the reason why it failed, and four that failed for one reason take a few lines. Whoever turned the work is named by role, with what they brought. Who was angry, and what was said well, helps nobody, and words are quoted only where the wording itself did something, as the sentence of a brief did that all workers followed.

**What was worked through together is one episode.** Several faults that came to light in one talk, each with its remedy, are its steps, and a file for each would tear them out of what connects them. What only fell on the same days is another episode, also if it was the first use of a rule that came out of this one: that it was used takes a sentence. The stretch that you are given was cut by somebody who knew only its headings, so you decide where an episode begins and ends.

**It says no more than the days show.** "Nobody had tried this", or that a way was new, speaks of all the time before, so it stands there only after a search of that time, or as what somebody believed. A decision, a refusal or a permission says how far it reached, such as for this night and this task. A proposal that nobody answered is still a proposal. A cause is somebody's finding, and a later measurement of these days counts more than an earlier message. A remedy was seen to work, or it was not.

**It ends with its days.** What became of the matter in later weeks is seen only across episodes, and the level above them will say it. In a single account it would judge people by what they could not know. So nothing looks beyond `when`. What you come upon about later days goes into your answer, with the day and the IDs, for `later.yaml`.

**It is memory and no message.** There is no I, we, you or our in it, and everybody in it is named by role, and by the model where that matters. The sentences are plain and literal, and one hearing is enough, since the curator has the file read aloud. A name that the project's skills don't explain is explained here.

**The form is YAML:**
- `episode` is the line by which the file is found, among hundreds. It begins with the thing that was the matter, under the name that a question would use, such as FACTS, the held list or climb batch 37, and says what happened with it. It stays under some 200 characters. Write it last.
- `when` gives the first day and the last.
- `matter` says what it was about, and what brought it up.
- `course` tells how it went, in the order of time, a paragraph for each step.
- `outcome` holds what came of it, and `open` what stood open at the end.
- What is better seen by itself, such as a method in steps, a test, or a row of tries with their numbers, gets a field of its own after `course`, under the name that another episode gave to the like (`episode.py --list` shows them).
- `from` gives for each field the points of the talk on which it rests, by their full IDs, such as `449d8d7d-2135.2` or `40232056-ea12.1,2`, with a space between them. `commits` and `workers` (agent IDs) have a few words each on what they were, `docs` the reports as paths below `explorations/`, `phases` the numbers of `map.py`, and `kind` one or two words from each of the lists `ABOUT` and `SORT` at the head of `episode.py`.

The curator hears it in five minutes, so all fields of text together have some 1,000 words, also where much happened. What goes first is what a report under `docs` holds and what would change nothing for somebody with the like work: the numbers beside the one that decided, the trials beside the one that taught something, what each of several workers did. What leads from one step to the next stays.

**How to get there.** Read the days before you write, the talk and what lay under it.
- `python3 /home/user/fortress/explorations/coordinator/process-engineering/workbench/phases/map.py N --episodes` shows what lies in phase N, and `map.py ID` the points of a chain of messages. `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py FROM TO --who both` prints the talk of a stretch of time, and `ID -C 3` a message with its neighbours.
- The talk says what was wanted and what came of it, and seldom how it was done. That lies with those who did it: `workbench.py --workers DAY`, `--brief AGENT`, `--report AGENT`, the commits with their messages, and the reports of those days. One sentence of a brief often explains a result better than all the talk about it.
- Type the fields as YAML with lines of any length. `python3 /home/user/fortress/explorations/coordinator/process-engineering/workbench/accounts/episode.py FILE` breaks the lines and says what is wrong with the fields, the IDs, the commits and the paths.
