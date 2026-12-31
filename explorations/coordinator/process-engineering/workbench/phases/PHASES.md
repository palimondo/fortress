<!-- The lenses of the workbench on 31 December 2026, all of them, with what they answer; the coordinator's seven questions about how the work came to be, put to them; and the levels above the messages that were missing, built and tried on 22 to 26 December: the lens events by a script, the lenses phases and pleased by readers, and map.py, which leads from a phase to its episodes, their messages and what was built. With the instructions in the readers' words, the prices, how good the trial is, and what a run over the whole talk would cost. That run waits. -->

# From a phase down to the words

## In short

- **The episode was there already.** The annotations hold 2,212 of them, each a chain of messages with what the curator wanted and what came of it. A message can lie in several, and 2,076 of 13,379 do. No tool showed them.
- **Two levels above it were missing,** and one mark. They are built: `events` (a script), `phases` with the rounds above it (a reader), `pleased` (a reader), and `map.py`, one command for each step down.
- **The trial** on five days cost 25 cents for the phases, 6 for the rounds and 2 for what pleased. The whole talk would cost about 3 dollars and a quarter of an hour. It has not been run.
- **Three earlier studies had never come into the workbench.** Their finds over the whole talk, 123 dollars of reading, lay in a scratch folder. They are lenses on trial now: `way`, `mistakes`, `agreements`.

## All lenses, and what each answers

Beside `conversation/`, in `/home/user/fortress-transcripts-blinded/workbench/`. Kept:
- `files` (script, 25,012 lines): which text came into the context, when, in which version.
- `commits` (script, 1,579): the commits that a message names.
- `runs` (script, 171): which run was which batch or landing.
- `workers` (script, 15,658): each worker, the call that launched it, its times and tokens.
- `annotations`, `glosses` (readers): 62,052 points of 13,379 messages, each with its act, what it goes back to, its topic (39 wide, 1,553 narrow), its episode, and a sentence. The whole talk to 31 December, 07:30. Two readers name the same act in 83 to 94 of 100 (`../reading-blocks/OLD-TALK.md`).

On trial, on this machine only:
- `entries`, `screens` (scripts): the places that name an entry of the record; the usage screens.
- `across` (reader): ties between weeks for 80 of 261 matters; 66 of 100 right, 29 half (`../reading-blocks/ACROSS.md`).
- `way` (4,554 questions and objections of the curator's, with what set each off and what it brought), `mistakes` (2,605, in twelve kinds, with the message that went wrong), `agreements` (902, with what became of each and at which step it fell).
- `events`, `phases`, `pleased`, from this study.
- From the pilots of 24 December, five parts each, of no more use: `failures`, `failure-kinds`, `questions`, `moves`, `kept-back`, `reading-*`.

## The seven questions, put to them

By topic and act alone, without a search for words: 15 calls of 2 to 8 seconds, 80,000 characters to read, half of them from one topic asked without a stretch of time.

1. **When did the cycle work?** Not answered. The marks know fault and have no word for praise.
2. **What had happened when he ordered the index?** Half. `growth of the reports index and its study` gives his purpose, 29 September: "so that everybody working in this repository doesn't have to rediscover facts". The order itself isn't in the answer, and no other topic that I tried held it.
3. **Whose memory are the facts?** Answered. 24 November: "facts are recording the deviations from your knowledge". 30 November: "The facts must be in coordinator's context when it is making decision, planning the next batch", and the workers read those that the brief names. 25 December: an entry should retire when it no longer earns its place.
4. **Where did he see himself?** Half, scattered over ten topics: "help me with the high level judgment" (26 September), "want to supervise you more closely" (5 December), "I must grab hold of this project's reins" (24 December).
5. **When did the learning first not come through?** Answered, once `mistakes` and `agreements` were in: 19 August, a day after the start, an agreement of the day before was forgotten. In his words first on 20 September: "I don't know whose fault is it that we do not know what we already know".
6. **What was to pull the work after microGPT compiled?** Answered: 18 December, the clean-up, to "get to the best shape for doing the optimization work, which starts with the representation".
7. **What made him say "go on" after a post-mortem?** Not answered. Nothing said where such a round ends.

**What was missing:** a way to ask by time and phase; the end of a round; what went well; and one command from there to the words.

## What a script can tell, and what not

`events.py` joins the launches, the landings and 1,074 commits on what steers the work (skills, hooks, the batch's script and roles). Beside them it counts for each day how much of the curator's talk was about the way of working, and how often they found fault there. **The days with the most fault are those of the known rounds:** 27 and 29 September, 8, 12 and 20 October, 28 October, 1 to 3, 16 and 24 November, 30 November, 8 and 22 to 25 December. So a script finds where a round is. It can't tell what the round was about, what was named as its cause, or how it ended. For that a reader gets the episodes, and never the talk.

## The new lenses

**`events`** (script; on `conversation`, `runs` and git): `{"id", "timestamp", "event": launched, landed or changed, "of", "commit"}`. `events.py` prints the days, `events.py FROM TO` a span.

**`phases`** (reader; on `annotations` and `events`). It reads a line for each episode: number, what was wanted, what came, faults, and launches and landings between. No dates. The instruction is `ASK` in `phases.py`; its core:

> Say which stretches of this talk belong together as one phase, on two tracks that run side by side: "work": what the building of the language is aimed at. A new phase begins where the aim or the order of the building changes […] "way": a round in which the two work on how they work […] A round begins with a complaint, a doubt or a question of the curator's that is followed up over several episodes, and it ends when it is closed, let go, or when another takes its place.
>
> Somebody goes from each number to the words that were said, so a number has to hold what you say of it. Leave out what you can't tie to a number, and don't fill a gap with what seems likely.

It gives for each phase its name, first and last episode, what set it off, the aim or the named cause, up to six turns, and how it closed: content, let go or overtaken.

**The rounds** (`phases.py --rounds`, on the phases alone; `ROUNDS`): "Put them together as somebody would who tells of these months in ten minutes […] Phases belong to one round if the same trouble of the curator's set them off, or if one took up what another had found." With `again`, the earlier round whose trouble came back.

**`pleased`** (reader; on `annotations`): of the curator's points that find no fault, those that "say that something was good", with what pleased them. A bare yes and thanks out of habit don't count.

## The map

`map.py` stores nothing and joins all of them.
- `map.py`: the phases. `map.py 7`: one phase with its turns in the curator's words, how it ended, what was launched, landed and changed meanwhile. `map.py 7 --episodes`: what lies under it.
- `map.py ID`: an episode, by any message in it. The curator's points in full, the coordinator's answers as one sentence each, the commits, what was agreed and what became of it, the mistakes.
- `map.py ID --chain`: the episodes tied to it over all weeks. **Chains that overlap are made when asked and not stored:** joined once and for all, the ties make one lump of 2,053 episodes.
- `map.py --find WORDS`, `map.py --at TIME`.

**Where the lens of the workers' flow joins** (branch `wip/flow-lens`): by the ID of the call that launched a worker or a run, which `events` holds as `call` and `workers` as `id`, and by the commit. So the way goes from an episode to its launch, to the worker, to the report, and back up.

## How good is it?

The key, `key-22-to-26-december.json`, was committed before anybody read: seven messages from the timeline of the process rounds, five turns of the building work from the record.

- **All 12 lie in a fitting phase,** and 10 of them at a start or a turn, with each of three readers. Opus at low took 25 cents, Opus at medium 27, Sonnet at medium 14.
- **That is less than it sounds.** The readers name 84 to 111 of 268 episodes as start or turn, and half of any larger messages of the curator's would hit one: 56 of 100 with Opus at low.
- **18 turns drawn at random:** 17 hold what is said of them, by my reading. One is right and stands under the wrong phase.
- **The phases are finer than a person's:** 15 in five days, where the timeline has two rounds. The level above brings them to 13, still finer.
- **`pleased`:** Haiku found 26 of the 35 that Sonnet found, and three more, for 2 cents against 27.

**What it can't show:** whether the phases fit where one lasts for weeks, and across the cut between two pieces of 300 episodes. The trial was one piece.

## The whole talk

By `--plan`: 2,212 episodes, 415,000 characters, eight questions one after the other. At the trial's price about 2 dollars and ten minutes with Opus at low, the rounds some 20 cents more. `pleased`: 8,403 points, 34 questions side by side, 20 cents with Haiku or 2.70 with Sonnet.

    python3 phases.py --read OUT opus low 2026-08-18 2026-12-31; python3 phases.py --rounds OUT opus low; python3 phases.py --store OUT
    python3 pleased.py --read OUT sonnet medium 2026-08-18 2026-12-31

**Weak spots.** An episode ends with a compaction, so a long matter is several, and only `across` ties them, for 80 of 261 matters. 3,396 points lie in no episode. `phases/phases.json` holds the trial's five days alone.
