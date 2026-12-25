# Committing and pushing

**scratch**
: Files and folders that your work makes and `main` does not keep: logs, captured and raw run output, copies of tools, lists and private caches folders.

Your brief says whether you commit and push, and on which branch. If it says nothing, commit on your current branch, and push it.

## What to commit

**Commit what `main` is to keep, also on a branch of your own.** To commit logs and captured output as evidence feels careful, but your transcript is kept anyway, and whoever reads the tree in a year has no use for them. If you are about to rename a file so that git no longer ignores it, ask why it is ignored. Name each path, because you have looked at what you name. `git add -A` once took in a caches folder of 85 MB, which reached `main`.

**The history is public, and shows whose work it is.** So a commit that edits the original tree says so in its message. The message also says why a change was made, and a comment in the code only what the code does. What is under copyright can't be taken back out of a public history.

- A commit can hold your change, its tests, your report if it is a file, and any reusable script.
- Write a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case, with Bash, not with the Write tool. The Write tool refuses to write such a file for a subagent. That is a limit of the tool, and nobody's decision. Use a heredoc with a quoted delimiter, `cat > <file> <<'EOF'`, so that the shell keeps backticks and `$` as written. If the Bash write fails or is refused too, the whole report goes in your final message, which says that the file is not written.
- What the record gains from a piece goes in with that piece, so that no commit says one thing and the record another. A row's close comes after the fix's commit, because it names its hash (`records.md`).
- A probe's commit holds the change as a patch file, with its report and programs, in the `probes/` folder that the brief names, and no edit of the original tree. If the brief names no folder, nothing of the probe is committed: the patch's path and the report stand in your final message.
- Your tree's `tmp/`, the place for scratch, is gitignored.
- `.claude/worktrees/` and `.claude/agents/` show as untracked in a fresh clone, and are not for a commit.
- A copyrighted PDF or deck stays in `research/decks/`, also gitignored. It is cited by its Wayback URL. Notes on it go in `research/extracts/`: your own summary, with brief attributed quotations.
- A committed text, commit messages included, names a model by its tier (Opus, Sonnet, Fable), not by its model identifier, the API's name for the model, which starts with `claude-`. The exception is a script that your brief says must run one version of a model. It selects the version by its identifier, and names it in full in a comment, such as Claude Fable 5.1.

## How to commit

One command that names its paths makes a commit:

    git add -- <paths> && git commit -m "<message>" -- <paths>

- The command commits only the paths that it names. Other agents may have uncommitted edits in your tree.
- If you renamed a file with `git mv`, name its old path in `git commit` only, because `git add` refuses a path that no longer exists: `git add -- <new paths> && git commit -m "<message>" -- <new paths> <old paths>`.
- This stages paths, and shows how much of what is staged: `git add -- <paths> && git diff --cached --stat -- <paths>`. Before a commit of more than a few hundred lines, look at that, and read it.
- Every commit message ends with this footer, exactly, whatever footer Claude Code suggests:

      Co-Authored-By: Claude <noreply@anthropic.com>
      Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB

  If your brief gives another session line, that one stands in the footer. A footer that names a model, by any name or identifier, in a commit that is already made is not a defect. The curator has settled that, so leave such a commit as it is.

## Pushing

- If you work on your own branch, push it: `git push -u origin <branch>` the first time, then `git push`. Your brief says how the branch reaches `main`.
- A session in a cloud container cannot delete a branch on GitHub (the `cloud-container` skill, "Rules for every agent"). Removing a worktree leaves its branch. The curator knows of the old branches and deletes them, so nobody needs to list them or ask about them.
- If you work on `main`, other agents commit to it too.
  1. `git log origin/main..main` lists the commits that are not pushed yet. Your commits are those whose hashes your own `git commit` printed.
  2. Another agent pushes right after it commits, so its commit leaves the list shortly. If it stays, push nothing, and say so in your report.
  3. Once the list holds only your commits, this one command pushes the three refs. Wait for it to end:

         git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable

     Run it exactly as written, as a Bash call of its own, which the settings allow. It runs in the tree that your session started in. The Bash tool shows an exit code only for a command that fails. With `--atomic`, the three refs update together or not at all. The platform rebuilds a lost container from `blinded-fable`.
- The branches for you to push are those that this section or your brief names.
- Git's message names a refused ref. Report the message and what is not pushed, and look for no way around it (`session.md`, "When the automatic permission check refuses a call").
