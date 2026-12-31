<!-- Draft of a comment for https://github.com/anthropics/claude-code/issues/83306, which the curator posts himself. Written without having read the issue: this session's proxy refuses that page. The numbers: REPORT.md beside it. -->

Still the case in 2.1.358, with numbers from a long-running project. I keep my working rules in two project skills that change often, so I could compare every copy that Claude Code re-attached after a compaction with the versions of `SKILL.md` in git.

One session, December 2026:

- **Outdated:** 28 compactions on 2.1.347 to 2.1.358 re-attached the two skills, 56 copies in all. 39 of them were older than the file on disk, in 25 of the 28 compactions. 15 were older even than the version that the session had last loaded with the Skill tool.
- **Missing:** at 8 more compactions, on 2.1.348 to 2.1.353, neither skill came back, although both had been loaded.
- **Cut:** on 2.1.339 to 2.1.346, all 18 copies ended at 20,000 characters. Since 2.1.347 I've seen none cut, up to 47,000 characters. The docs still say that the first 5,000 tokens of each skill are kept.

**What it does.** The copy looks like the current instructions, so Claude follows it. In October I deleted a file that one skill had told Claude to read first, and took it out of the skill. Within a week, Claude still tried to read it after six compactions. Reading `SKILL.md` with the Read tool didn't help, because the next compaction re-attached the old copy again. Only invoking the skill again does.

**What works today.** Invoking the skill again after each compaction. The Skill tool does compare with the file: for these 56 copies it sent only a short "was loaded earlier" note when the copy was current (17), and the full new text when it wasn't (39). So the check exists, but the re-attachment doesn't use it. And when the skill has changed, both versions then stand in the context.

**What would help:** read `SKILL.md` again when re-attaching. If the snapshot is intended, say in the reminder that it is one, when it was taken, and whether the file has changed since.

**How to measure it:** in the session's `.jsonl`, each compaction is followed by an attachment of type `invoked_skills`, which holds the text of each re-attached skill. Strip the "Base directory for this skill" line and compare the rest with `git show <commit>:.claude/skills/<name>/SKILL.md`, without its front matter.
