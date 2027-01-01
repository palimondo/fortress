<!-- The lenses of the workbench on 31 December 2026, all of them, with what they answer, and the levels above the messages: the lens events by a script, the lenses phases and pleased by readers, and map.py, which leads from a phase of the project to its episodes, their messages and what was built. With the trial on 22 to 26 December, the run over the whole talk since August, how sound it is where the trial could not look (phases of weeks, the cut between two pieces, 20 turns drawn at random, two outside accounts), what was mended, and which lens carried how far when seven questions of the coordinator's were answered from them. -->

# From a phase down to the words

## In short

- **The whole talk has its phases now,** 18 August to 31 December: 110 phases in 47 rounds, and 384 places where the curator was pleased. They cost 5.06 dollars and seven minutes.
- **They are sound as a map, and not as a history.** All 20 turns drawn at random hold what is said of them. All sixteen rounds that a worker had found without the lens show in it, each by a trigger that sets a phase off or turns it. But 51 of the 82 phases on the way of working have no end, and a phase that lasts for weeks swallows what lies in it.
- **Seven questions were answered from the lenses,** in some 25 searches and with one search for words (`../../next-steps-2026-12-31/seven-questions.md`). The lens `way` and the new `pleased` carried furthest, and not the phases.
- **The backup carries what readers made,** `phases`, `pleased`, `way`, `mistakes` and `agreements`, since 31 December, 08:22. `events` is not stored: `map.py` works it out at each call, in some five seconds, since a stored copy hid what came after it.

## All lenses, and what each answers

Beside `conversation/`, in `/home/user/fortress-transcripts-blinded/workbench/`. Kept:
- `files` (script): which text came into the context, when, in which version.
- `commits` (script): the commits that a message names.
- `runs` (script): which run was which batch or landing.
- `workers` (script): each worker, the call that launched it, its times and tokens.
- `annotations`, `glosses` (readers): 62,052 points of 13,379 messages, each with its act, what it goes back to, its topic (39 wide, 1,553 narrow), its episode, and a sentence. Two readers name the same act in 83 to 94 of 100 (`../reading-blocks/OLD-TALK.md`).
- `phases` with its rounds, `pleased` (readers): below.
- `way` (4,554 questions and objections of the curator's): what set each off, in twelve kinds of situation, what he saw and asked for, what was found, and what he did then.
- `mistakes` (2,605, in twelve kinds, with the message that went wrong), `agreements` (902, with what became of each and at which step it fell).

Kept in the repository, in `../batches/`, and not beside `conversation/`: `batches` (script and readers), what was changed in Fortress, by batch, rung, part, file and method, why, and what came back to it later. `../batches/README.md`.

Kept in the repository too, built on the lenses above, each with a command of its own:
- `episodes` (readers), in `../accounts/`: one matter of a few days, with the messages on which it rests. `episode.py --on 'WORDS' PATH` gives those of a subject. `../accounts/README.md`.
- `arcs` (readers), in `../arcs/`: one subject through all the months, with what was tried, whether it held, and what one knows now. Its first arc is being made. `arc.py`, and `../arcs/README.md`.

Worked out at each call: `events` (script), below.

On trial, on this machine alone:
- `across` (reader): ties between weeks for 80 of 261 matters; 66 of 100 right, 29 half (`../reading-blocks/ACROSS.md`).
- `entries`, `screens` (scripts): the places that name an entry of the record; the usage screens.
- From the pilots of 24 December, five parts each, of no more use: `failures`, `failure-kinds`, `questions`, `moves`, `kept-back`, `reading-*`.

**How far each reaches:** `annotations`, `glosses` and the lenses of a script grow with the talk. The others that readers made end at their last run: `across`, `way`, `mistakes` and `agreements` on 25 December, `phases` and `pleased` on 31 December, about 08:00. Whoever runs one again writes the new date here.

## The new lenses

**`events`** (script; on `conversation`, `runs` and git): what was launched and landed, and each commit on what steers the work. `events.py` prints the days, `events.py FROM TO` a span. The days on which the curator found most fault with our way of working are those of the known rounds. So a script finds where a round is, and not what it was about.

**`phases`** (reader; on `annotations` and `events`). It reads a line for each episode: what was wanted, what came, faults, and launches between. No dates, and never the talk. Two tracks: "work", what is built, and "way", how the two work. Each phase has what set it off, the aim or the named cause, up to six turns, and how it closed: content, let go or overtaken. The instruction is `ASK` in `phases.py`.

**The rounds** stand above: phases that belong to one stage of the building or to one trouble. 12 stages, 35 rounds, and for twelve of these an earlier round whose trouble came back.

**`pleased`** (reader; on `annotations`): where the curator says that something was good, and what. A bare yes and thanks don't count.

## The map

`map.py` stores nothing and joins all of them.
- `map.py`: the phases. `--rounds`: the level above. `map.py 7`: a phase with its turns in the curator's words. `map.py 7 --episodes`: what lies under it.
- `map.py --ends content`: how each phase ended, with his last words and what they answer.
- `map.py --moves`: the situations that set him off, by month. `map.py --moves 'comes back as new' 2026-09 2026-10`: those of one kind, or with these words.
- `map.py ID`: an episode, by any message in it: his points in full, commits, agreements, mistakes, what he saw and asked, what pleased him. `map.py ID --chain`: the episodes tied to it over all weeks.
- `map.py --find WORDS`, `map.py --at TIME`. `pleased.py way`: what pleased him in the way of working.

**Where the index of the workers' flow joins** (`../DESIGN.md`, section 6; it is no lens, and `workbench.py --origin`, `--agent`, `--touched`, `--up` and `--down` ask it): by the ID of the call that launched a worker or a run, which `events` holds as `call` and `workers` as `id`, and by the commit.

## Is it sound?

Each check with its cases: `evidence/whole-talk-check.md`.

- **20 turns at random, held against the messages:** all 20 hold what is said of them. Three are small steps and turn nothing.
- **Two outside accounts,** by workers who didn't know the lens: the sixteen rounds of `kaizen-timeline-2026-12-31`, and the thirteen periods of what was built. Of their 55 messages on rounds, 44 set off or turn a phase. Of all his messages of 200 characters and more, 34 in 100 do. Of their 32 on the building, 19 do, against 13 in 100. The curator himself graded the timeline 3 of 5 (`87435225-5e1d`), so it is no measure of truth.
- **What the lens misses:** the weeks of small repairs, 23 November to 7 December. They lie inside a phase of 24 days, and nothing says that the aim had changed. Five messages on rounds lie in episodes about something else, whose one line doesn't name the complaint.
- **What it has beyond them:** eight phases on questions and explanations that he couldn't follow, those on pages, on the copies that save context, on measuring, and four pauses of the building for the sake of the records.
- **The cut between two pieces:** A phase was open at a cut eleven times, and each goes on behind it. One round of early October fell apart there. A phase that is cut early keeps the name of its beginning: "Checker speed as a priority inside every rung" is really the climb from 14 to 23 October.
- **Against the trial of the five days:** the same rounds, with other borders. The borders are a reader's choice.

**The trial before it** gave 17 of 18 turns right, with Opus at low, Opus at medium and Sonnet alike. Haiku found 26 of the 35 places of `pleased` that Sonnet found.

## How far each lens carried the seven questions

- **`way`, by situation:** the second and the fifth, each in one call, with the beginning in September that no phase shows.
- **`pleased`:** the first in one call, and half of the seventh. Without it nobody would have found 13 October.
- **`phases`:** the sixth nearly whole, and the frame of the seventh by `--ends`.
- **`annotations`, by topic:** the third and the fourth. What he says in passing over months lies in no phase.
- **`across`, by `--chain`:** from the miss of 21 September back to the order of 15 September in one step.
- **`mistakes`, `agreements`, `events`, the rounds:** nothing that another lens hadn't given.
- **Words** were searched once, to show that something was not said.

## What was mended on the way

- `map.py` didn't show `way` and `pleased`, nor how a phase ended. `phases.py --store` threw the rounds away.
- An episode was counted to one track by a fixed list of topics, so some phases had no episode under them. Now it belongs to a track if a third of its points do, by how the readers of the phases placed each topic: right for 82 of 100, before 73.
- Beside a turn stood his loudest sentence. Now it is the one that fits the turn.
- `workbench.py --put` refused words of a message that was sent in two pieces. Mended in `lenses.py`, with a test.

## Weak spots

- An episode ends with a compaction, so a long matter is several. 3,396 points lie in no episode.
- The phases are finer than a person would tell them. For a story of the months, begin at `--rounds`.
- Nobody marks new talk with phases by itself. To go on:

      python3 phases.py --plan 2026-08-18 2027-01-31
      python3 phases.py --read OUT opus low 2026-08-18 2027-01-31; python3 phases.py --rounds OUT opus low; python3 phases.py --store OUT
      python3 pleased.py --read OUT2 sonnet medium 2026-08-18 2027-01-31; python3 pleased.py --store OUT2

  With the same OUT, only the last piece is asked anew. This run lies in the scratchpad, `whole-run/`.
