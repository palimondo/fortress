# Task: install the orientation's consolidation of 2026-12-06 into `fortress-repo`

Work in `/home/user/fortress-skills-1204b` (branch `skills-2026-12-04b`, now at `main`). Edit only there. The run's output is in `/home/user/fortress/explorations/coordinator/orientation-2026-12-06/`; read it there. The curator gave his go to land this consolidation without his review of the text.

The orientation workflow consolidated `fortress-repo`'s revival part, `.claude/skills/fortress-repo/references/revival-changes.md` (34,184 characters), into a new text of 16,386 characters. Its judge installs all seven sections and holds none (`judgement.md`, "Verdict" and "Per section"); the size is over the README's budget of 8K to 12K, and the judge lets the exception stand ("Size").

Install it, by `judgement.md`, "What the install carries with the text", and the README of the tool (`explorations/coordinator/tools/orientation/README.md`, "Installing its result"):

1. Replace the part's text with `orientation.md`, keeping the part's own header comment form, if it has one, brought up to date.
2. In the same commit, the moves M1 to M13 and M15 to M17 and the core edits C1 to C4, as `disposition.md:60-94` gives them. M17 also takes the two points of the judgement's item 2. M9 keeps D1 open (`disposition.md:96-104`): it must not say both "three forms" and "a trait's or object's own constraint is checked where its type is used". Check that every place each move lands, and every name the core edits point to, exists.
3. Add `sources-mapping.md` to the skill's `references/sources.md`, where the part's lines are.
4. Update the core's line for this part in `SKILL.md`, "The parts", and the skill's description, together, so that both describe the new part.
5. Run `python3 explorations/coordinator/tools/skills-lint.py` on the changed files and fix its hits.

Leave the judgement's "Points for the next update" for the next update. Commit in the worktree with `git add -- <paths>` and `git commit -- <paths>`, and do not push. Your report: the commit, each move and core edit with where it landed, any that you could not place and why, the lint's result, and the part's size before and after.
