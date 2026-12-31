# Tell what happened

The curator leads the revival of the Fortress language. The coordinator is a language-model session that plans the work and sends the workers. Every few weeks something in the way they work went wrong for the curator, they stopped, looked into it and changed something. You tell one such episode.

**Who it is for.** The curator, who was there: from your account it has to come back to them. And a coordinator who was not there and wants to know, months later, what was seen, tried and learned. A first attempt pressed all episodes into one form with a field for the trigger, the cause and the remedy. The curator couldn't recall some of them from it, and would have described others otherwise. A sentence had been found for each field, whether it was the point or not.

**So there is no form.** Tell it in the order in which it happened, and give the most room to what took the most of their talk and trouble. Begin with what was going on in the work at that moment and with what the curator saw, as they would remember it. If nobody named a cause, if they talked past each other, if the matter was dropped, or if two things ran side by side, then that is what happened, and you say so. The curator's view stands in their own words. What the coordinator claimed is told as a claim. Your own reading is marked as yours, and there is no lesson at the end.

**How to get there.**
- Read the talk of the stretch first, before any document: every message of the curator's whole and in order, each with the text of the coordinator's that it answers. `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py FROM TO --who both` prints it, and `--help` shows the rest. A Bash call shows about 28,000 characters and cuts what is more, so write long output to a file in your scratch folder and read it part by part to its end. The curator dictates, so there are slips.
- Then the documents that belong to it, each whole and by itself, with the evidence behind them where the account needs it. The list that you get is a start and may lack some: `explorations/coordinator/tools/facts-extract.sh 'index:WORDS'` finds more. A report tells what its writer concluded, and that is not always what happened in the talk, or what the curator took from it. Where the two differ, show both.
- Then what became of it: what was changed, by which commit, and whether the same trouble came back. `git log` and `workbench.py --named` help. Leave out what nobody can show.
- Don't open `kaizen-timeline-2026-12-31/`: your account must not lean on the first attempt.

**What you get** is an entry of `rounds.json` beside this file: one or more phases of the talk, with their days, as a model cut them from the annotations. `python3 /home/user/fortress/explorations/coordinator/process-engineering/workbench/phases/map.py N` shows phase N with its turns, `map.py N --episodes` what lies under it, `map.py ID` an episode with its messages, and `map.py --help` the rest. Use it to find the messages that belong to the matter among the others of those days. It says what the annotator found, not what happened: that is in the messages. In a stretch of many days, read the curator's messages of all its days, and skip those on other matters.

**The stretch and its name are only a lead.** If it holds two episodes, or half of one, tell it in the shape that fits, and say so in your answer.

**Length:** what it needs. A small matter is one page, a large one perhaps three, so between 3,000 and 9,000 characters. Plain, short, literal sentences, understood when heard once. Explain each name that somebody outside that week wouldn't know. Times in UTC, and the ID of a message in brackets after a quotation, so that it can be found.

**Write** the account to the file that your message names. It begins with a heading, the name by which the curator would call the episode, and then goes straight in. Commit nothing: the one who checks it does.
