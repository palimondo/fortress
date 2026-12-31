# Write an episode down

An episode is one matter in the way the revival of Fortress is worked on: something went wrong or was to be made better, it was looked into, and something was done, or not. The curator leads the project. The coordinator is a language-model session that plans the work and sends workers.

**What you write is memory, not a message.** The conversation has thousands of points. Above them the lens `phases` shows what was going on when. Between the two stands the episode, so that somebody who was not there loads two thousand characters and knows the matter, instead of days of talk. It is read by a coordinator months later, by a worker with a question, and by scripts. It speaks to nobody: whoever acts in it is named by role, as the curator, the coordinator, a worker, a reviewer, and by the model where that matters. There is no I, we, you or our in it, and nobody has to work out who is meant.

**It holds the substance.** What was the matter, so that a reader understands it without the talk? What was wrong, and how does one know? What caused it, by whose finding? What was changed, and did that work? A programmer who opens the file wants to be able to go on from there, or to see that the same thing was tried before. Who was angry, and what was said beautifully, helps nobody. A wording stands there only where the wording was the matter.

**The form is YAML,** as in `episodes/11-08-static-numerals.yaml`, which the curator approved:
- `episode` names the matter so that a search finds it, `when` its days.
- `matter`, `wrong`, `why`, `done`, `worked` and `open` hold the substance, in plain, literal sentences. They are there for what the episode has. A field for which it has nothing is left out. If a cause was looked for and not found, or named by one and doubted by another, `why` says that. If something needs a field of its own, it gets one.
- `from` gives for each field the points of the conversation on which it rests, by their full ID: twelve digits, a dot and the number of the point, such as `449d8d7d-2135.2`. Several points of one message share its ID, as in `40232056-ea12.1,2`. The IDs have a space between them. A claim that rests on a report and not on the talk has the report under `docs`.
- `commits`, `docs` (paths below `explorations/`), `phases` (the numbers of `map.py`), and `kind`: what sort of matter it was, in a few plain words, so that a script can bring together the episodes of one sort. More than one is allowed, with commas.

About 2,000 characters are enough for most, and 3,000 are the most. Say what one can say with certainty, and what a report concluded as its conclusion.

**How to get there.** Your message names an entry of `rounds.json` beside this file: phases of the conversation, their days, and documents.
- See first what is there already: `evidence/first-form/` may hold an account of this stretch, a list of its moments by a witness, and in `returned.json` the turns and documents that an earlier worker named. That account was refused, since it told a story and missed the point, but its finds are paid for. Check what you take from it.
- `python3 /home/user/fortress/explorations/coordinator/process-engineering/workbench/phases/map.py N` shows phase N with what set it off and its turns, `map.py N --episodes` what lies under it, `map.py ID` the points of a chain of messages in order. From there go to the messages themselves: `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py ID -C 2`. The annotations say what a reader found. What happened is in the messages.
- Read the reports of the stretch, each by itself and whole, and look what became of the measures: in git, in later reviews, in the same trouble coming back. `workbench/STUDIES.md` begins with what was found on many of these matters.
- If the stretch holds several matters, write a file for each. If a matter reaches beyond it, follow it.

**Then let the script write it.** You type the fields as YAML into `episodes/MM-DD-short-name.yaml`, by the day on which the matter began, with lines of any length. `python3 .../accounts/episode.py FILE` writes the file anew with every line under 80 characters, since the curator reads it on a phone, and says what is wrong with the fields, the IDs, the commits and the paths. Run it after each change of the file. Commit nothing.
