<!-- The accounts of the episodes in which the curator and the coordinator worked on their own way of working: one told account for each, tied to its messages, documents and commits, made by a workflow in which one worker reads the talk and the reports and tells, and a second one checks and writes it better. How it came about, the briefs, how to run it, and what it is meant to become: a lens, of which the timeline is one view. -->

# Accounts of episodes

**Why:** on 31 December 2026 one worker made a timeline of sixteen rounds of process work in one go (`../../kaizen-timeline-2026-12-31/TIMELINE.md`), by six fields that the coordinator had ordered, in 15,000 characters for all of them. The curator could not recall some of the rounds from it and would have described others otherwise: "It feels like some of the episodes are pattern matched to the schema you gave it". And it left no lens behind. His proposal: "a custom harness that you'd read the report and the surrounding conversation together and then try to write a fairer summary, and other worker would check it and try to give it a better form", and "this timeline should become a lens characterizing episodes".

**What it is:** `stretches.py` cuts the stretches from the phases of the lens `phases` and writes `rounds.json`. `tell.js` is the workflow, three workers for each stretch: one tells it from the talk and the reports, by `teller.md`; a witness who doesn't see the account lists what the curator would remember, by `witness.md`; a third one checks and writes the account anew, by `checker.md`. The script holds no instruction, only the names of these files. The accounts lie in `told/`.

**Running it:** `Workflow({scriptPath: ".../accounts/tell.js", args: {ids: ["09-20-decided-without-them", ...]}})`, with ids of `rounds.json`.

**The trial,** on 31 December, with the two accounts `11-08-the-static-numerals` and `11-23-the-record-grew-back`: both held the curator's own words and what was not settled, where the timeline had one form for all. Its checkers had seen the account before they made their own picture, so the witness was added.
