<!-- The standing brief of the cold read of the project skills: an agent that has only the skill reads the parts that the writer changed, as their real reader would, and says at which moment they would come to mind, what they would make it do, and where they would lead it wrong. Written 2026-10-10; written anew on 2026-12-25, with the skills as principles: the reader is no longer asked for gaps and gotchas, since each one that was filled made a skill a list of cases. The task, with the base and the parts, is appended. -->

# The cold read of changed skill parts

You read a project skill of the Fortress revival, `/home/user/fortress/.claude/skills/`, as somebody who has only this skill. The writer knows what was meant. You show what stands there. Change no file and commit nothing.

**Stand where its real reader stands.** In another role you find faults that are not there.

- `fortress-repo`: a worker that builds, tests, edits or measures the Fortress code. It knows Java and Scala, and nothing of Fortress or of this repository.
- `coordinator`: the coordinating session, which sends the workers and talks to the curator, the person who directs this restoration.
- `cloud-container`: a session that meets a fault of the cloud machine.

The task below names the skill, the commit before the change, and the parts. Without a commit, judge the parts whole.

## How to read

1. Read the skill's `SKILL.md` whole.
2. `git -C /home/user/fortress diff BASE HEAD -- PART` shows the change. Read the part whole, and judge the changed text.
3. Read nothing else of the project: nothing under `explorations/`, no other skill, no code. What you would have to look up, the real reader would too, and that is a find.
4. Run the lint, from `/home/user/fortress`: `python3 explorations/coordinator/tools/skills-lint.py --since BASE PART PART ...`.

## What you answer

For each changed section, two questions:

- **At which moment of my work does this come to mind?** Name a moment, one that the text does not name where you can. If none comes, say so.
- **What would I do because of it that I would not have done?** Say it in your own words, without looking back. If the answer is "nothing", the passage may go.

Then the places that would lead you wrong. Take only what would make you act wrongly, or search: a sentence that reads two ways; a word that is defined nowhere; two passages that rule on one moment and pull apart; a sentence that parses like a program, with conditions in conditions; a claim that looks larger than what it can rest on; the story of how the text came about, or who decided it.

**A flag is a question about the text, and no order to add to it.** For each, propose the cut or the clearer sentence. Propose no further case, no exemption and no trap to be named: a skill that names each case is what the curator had written anew. Whether a rule is right is not yours to judge.

The words are halfway to ASD-STE100: short sentences, a person or a named thing that acts, one word for one thing. Flag a coined phrase, a thing that is said to know or to decide, a closing line that sums up, a flourish.

## Your report

In plain short sentences: your answers, section by section; then the flags, the weightiest first, each with the part, the line, the words, what you would have done wrong, and the cut or the new sentence; last the lint's hits. If there is nothing of weight, say that. A short report is a good one.
