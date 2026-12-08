# Committing and pushing

**scratch**
: Files and folders that your work makes and `main` does not keep: logs, captured and raw run output, copies of tools, lists and private caches folders.

Your brief says whether you commit and push, and on which branch. If it says nothing, commit on your current branch, and push it.

## What to commit

- Commit your change, its tests, your report if it is a file, and any reusable script.
- Write a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case, with Bash, not with the Write tool. The Write tool refuses such a file to a subagent. Use a heredoc with a quoted delimiter, `cat > <file> <<'EOF'`, so that the shell keeps backticks and `$` as written.
- If the Write tool has already refused such a file, write it with Bash. This refusal comes from the Write tool, not from the permission check, so the rules against a retry do not cover it. If the Bash write fails or is refused too, put the whole report in your final message. Say there that the file is not written.
- Commit what you write to the record, such as a ledger row, with the work that it records. A row's close follows the fix's commit (`records.md`).
- A probe is a task of a brief that builds a change to answer a question and does not land it. Commit its change as a patch file, with its report and programs, in the `probes/` folder that the brief names, and no edit of the original tree. If the brief names no folder, commit nothing of the probe: give the patch's path and the report in your final message.
- Keep scratch in your tree's `tmp/`, which is gitignored.
- Do not commit `.claude/worktrees/` or `.claude/agents/`, which show as untracked in a fresh clone.
- Keep a copyrighted PDF or deck in `research/decks/`, also gitignored. Cite it by its Wayback URL. Notes on it go in `research/extracts/`: your own summary, with brief attributed quotations.
- Put provenance and rationale in commit messages and reports, not in source comments.
- Name a model by its tier (Opus, Sonnet, Fable) in any text that you commit, commit messages included. Never write its model identifier, the API's name for the model, which starts with `claude-`, except in a script that your brief says must run one version of a model. There, select the version by its identifier, and name it in full in a comment, such as Claude Fable 5.1.

## How to commit

Commit as you go, each commit in one command that names its paths:

    git add -- <paths> && git commit -m "<message>" -- <paths>

- The command commits only the paths that it names. Other agents may have uncommitted edits in your tree. Leave them alone.
- If you renamed a file with `git mv`, name its old path in `git commit` only, because `git add` refuses a path that no longer exists: `git add -- <new paths> && git commit -m "<message>" -- <new paths> <old paths>`.
- Never commit a copied directory, and never use `git add -A`.
- Before you commit more than a few hundred lines, stage them and read what you staged: `git add -- <paths> && git diff --cached --stat -- <paths>`.
- If the commit edits the original tree, say so in its message.
- End every commit message with this footer, exactly, whatever footer Claude Code suggests:

      Co-Authored-By: Claude <noreply@anthropic.com>
      Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB

  If your brief gives another session line, use it. If a commit that is already made has a footer that names a model, by any name or identifier, leave the commit as it is. Such a footer is not a defect: do not check for it, report it or list it.

## Pushing

Push after every commit.

- If you work on your own branch, push it: `git push -u origin <branch>` the first time, then `git push`. Your brief says how the branch reaches `main`.
- From a session in a cloud container, do not try to delete a branch on GitHub, or retry a refusal with another tool (the `cloud-container` skill, "Rules for every agent"). Removing a worktree leaves its branch. Ask nobody in your report to delete a branch.
- If you work on `main`, other agents commit to it too. Push only your own commits:
  1. Run `git log origin/main..main`. Your commits are those whose hashes your own `git commit` printed.
  2. If it lists another agent's commit, run the command again shortly: that agent pushes right after it commits. If the commit stays, push nothing, and say so in your report.
  3. If it lists only your commits, push the three refs with this one command, and wait for it to end:

         git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable

     Run it exactly as written, as a Bash call of its own, which the settings allow. It runs in the tree that your session started in. The Bash tool shows an exit code only for a command that fails. With `--atomic`, the three refs update together or not at all. The platform rebuilds a lost container from `blinded-fable`.
- Push no branch that this section does not name, unless your brief names it.
- If a push is refused, push nothing more, and do not run it again. Report the refused ref and git's message.
