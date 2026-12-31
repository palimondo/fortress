<!-- The episodes of our work on our own way of working, one YAML file for each matter: what was the matter, what was wrong, why, what was done, whether it worked, what is open, each field with the points of the conversation on which it rests, and the commits and reports. The level of the project's memory between the phases and the messages. How they are made, checked and used, and what the first form got wrong. -->

# Episodes

**What it is.** The project's memory of its past has levels: phases (`../phases/`), episodes, messages with their annotated points. An episode is one matter, in `episodes/MM-DD-name.yaml`, about 2,000 characters: the substance in short fields, and below it the IDs, commits and reports as data. It is written for whoever was not there, names every actor by role and speaks to nobody. The curator approved the form on 31 December 2026, on `episodes/11-08-static-numerals.yaml`.

**How it is made.** `stretches.py` cuts the stretches from the phases and writes `rounds.json`. The workflow `episodes.js` has two workers for each: one writes by `write.md`, a second one checks at the sources by `check.md`. The script holds no instruction, only the names of these files. `check_episode.py` finds a wrong form, an ID that doesn't exist, a missing commit or report.

    Workflow({scriptPath: ".../accounts/episodes.js", args: {ids: ["10-19-the-wrong-model", ...]}})

**How the form came about,** all on 31 December. The timeline (`../../kaizen-timeline-2026-12-31/TIMELINE.md`) had fixed fields for sixteen rounds in 15,000 characters, and the curator could not recall some of them from it. The accounts after it had no form at all and told a story: "it reads like gossip. [...] The point is missing." They lie in `evidence/first-form/`, with their briefs and what their workers returned, which is used again. Then the curator asked for structured data, for the full ID of a point, and for a text that names the roles: "It is the hierarchical memory of the project built on top of the workbench, not a dialogue between you and me."
