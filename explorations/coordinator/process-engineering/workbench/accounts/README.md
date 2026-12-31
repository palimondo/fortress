<!-- The accounts of the episodes in which the curator and the coordinator worked on their own way of working: one told account for each, tied to its messages, documents and commits, made by a workflow in which one worker reads the talk and the reports and tells, and a second one checks and writes it better. How it came about, the briefs, how to run it, and what it is meant to become: a lens, of which the timeline is one view. -->

# Accounts of episodes

**Why:** on 31 December 2026 one worker made a timeline of sixteen rounds of process work in one go (`../../kaizen-timeline-2026-12-31/TIMELINE.md`), by six fields that the coordinator had ordered, in 15,000 characters for all of them. The curator could not recall some of the rounds from it and would have described others otherwise: "It feels like some of the episodes are pattern matched to the schema you gave it". And it left no lens behind. His proposal: "a custom harness that you'd read the report and the surrounding conversation together and then try to write a fairer summary, and other worker would check it and try to give it a better form", and "this timeline should become a lens characterizing episodes".

**What it is:** `rounds.json` names the stretches, with their times, a working name and the documents known to belong to them. `tell.js` is the workflow: for each stretch one worker tells, by `teller.md`, and a second one checks and rewrites, by `checker.md`. The script holds no instruction, only the names of these files. The accounts lie in `told/`.

**Running it:** `Workflow({scriptPath: ".../accounts/tell.js", args: {rounds: [...]}})`, each round as it stands in `rounds.json`.
