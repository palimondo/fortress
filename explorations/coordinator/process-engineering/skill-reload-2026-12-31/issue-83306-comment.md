<!-- Draft of a comment for https://github.com/anthropics/claude-code/issues/83306, which the curator posts himself. Written without having read the issue: this session's proxy refuses that page. The numbers: REPORT.md beside it. -->

Still the case in 2.1.358. I can add numbers from a long-running project: its working rules are in two project skills that change often, so every copy that was re-attached after a compaction can be compared with the versions of `SKILL.md` in git.

One session, December 2026:

- **Outdated:** 28 compactions on 2.1.347 to 2.1.358 re-attached the two skills, 56 copies in all. 39 copies were older than the file on disk, in 25 of the 28 compactions. 15 were older even than the version last loaded with the Skill tool.
- **Missing:** at 8 more compactions, on 2.1.348 to 2.1.353, neither skill came back, although both had been loaded.
- **Cut:** on 2.1.339 to 2.1.346, all 18 copies ended at 20,000 characters. Since 2.1.347 none was cut, up to 47,000 characters. The docs still say that the first 5,000 tokens of each skill are kept.

**The check already exists.** When a skill is invoked again, the Skill tool compares the copy in the context with the file. For these 56 copies it sent a short "was loaded earlier" note for the 17 that were current, and the full new text for the 39 that weren't. The re-attachment doesn't use that check. So the workaround above, invoking the skill again, works, but both versions then stand in the context.

**What would help:** make the same comparison when re-attaching, and attach the current text. If the snapshot is intended, the reminder could say that it is one, and whether the file has changed since.

**To measure it yourself:** in the session's `.jsonl`, each compaction is followed by an attachment of type `invoked_skills` with the text of each re-attached skill. Strip the "Base directory for this skill" line and compare the rest with `git show <commit>:.claude/skills/<name>/SKILL.md`, without its front matter.
