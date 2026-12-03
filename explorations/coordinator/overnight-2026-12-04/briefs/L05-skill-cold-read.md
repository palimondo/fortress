<!-- The task of the two cold readers of the night of 2026-12-04's skill changes, one for coordinator and one for fortress-repo, appended to the standing cold-read brief. -->

# Your task: the cold read of tonight's skill changes

Your standing brief is `/home/user/fortress/explorations/coordinator/skill-cold-read-brief.md`: read it and follow it. Tier: Opus, effort high. This task gives what that brief says the coordinator's task names. Your launch message names your skill, `coordinator` or `fortress-repo`, and the base commit.

## Where the changes are

The skill writer changed the skills in the worktree `/home/user/fortress-skills-1204`, on its local branch `skills-2026-12-04`, not in `/home/user/fortress`. So read the skill, show each change and run the lint there:

- the changed parts: `git -C /home/user/fortress-skills-1204 diff --name-only <base> HEAD -- .claude/skills/<your skill>/`;
- each change: `git -C /home/user/fortress-skills-1204 diff <base> HEAD -- <part>`;
- the lint: `cd /home/user/fortress-skills-1204 && python3 explorations/coordinator/tools/skills-lint.py <parts>`.

If `/home/user/fortress-skills-1204/tmp/overnight-12-04/skills/drafts.md` exists, it holds drafts of sections that wait for the curator's yes: read each draft of your skill as the new text of its section, and flag it as you flag a changed part.

The changes bring the form of a FACTS entry into the skills. Read `coordinator` as the coordinating session that writes and consolidates entries, and `fortress-repo` as a worker new to the repository who hands over a fact.

## Your report

Write it, in the order that your standing brief gives, to `/home/user/fortress-skills-1204/tmp/overnight-12-04/skills/cold-read-<your skill>.md`; that file is the one that you write. Your final message: its path, and the count line of the report's last item.
