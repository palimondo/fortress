# Committing and pushing

**scratch**
: Files and folders that your work makes and `main` does not keep: logs, captured and raw run output, copies of tools, lists and private caches folders.

**Whoever makes a thing commits it, and pushes it at once,** each piece as it is finished. A lost machine then takes nothing, and everybody can see the work on GitHub. Your brief can name the branch. If it names none, it is your current one.

## What to commit

**Commit what `main` is to keep, also on a branch of your own.** To commit logs and captured output as evidence feels careful. But the lines that carry a result stand in your report, and whoever reads the tree in a year has no use for the rest. A file that git ignores is ignored for a reason, so don't rename it to get it in.

**Look at what you name.** You answer for each line under your commit. A folder that you name is not yet a folder that you looked at: a worker once copied its scratch folder into the tree as evidence and added it by name, and 85 MB of caches reached `main`. A file that you name can hold somebody else's edits beside yours. So read the diff of what you name before you commit it, and with a large commit first the list of its files.

**The history is public, and shows whose work it is.** So a commit that edits the original tree says so in its message. The message also says why a change was made, and a comment in the code only what the code does. What is under copyright cannot be taken back out of a public history. A copyrighted PDF or deck stays in `research/decks/`, which is gitignored, and is cited by its Wayback URL. Notes on it go in `research/extracts/`: your own summary, with brief attributed quotations.

- A commit can hold your change, its tests, your report, and any reusable script.
- What the record gains from a piece goes in with that piece, so that no commit says one thing and the record another. A row's close comes after the fix's commit, because it names its hash (`records.md`).
- A probe's commit holds the change as a patch file, with its report and programs, and no edit of the original tree. They go in the `probes/` folder that the brief names. If it names none, you choose the place under `explorations/`, and your final message names it.
- Your tree's `tmp/`, the place for scratch, is gitignored.
- `.claude/worktrees/` and `.claude/agents/` show as untracked in a fresh clone, and are not for a commit.
- A committed text, commit messages included, names a model by its tier (Opus, Sonnet, Fable), not by its identifier, which starts with `claude-`. A script that your brief says must run one version of a model selects it by the identifier, and names it in full in a comment, such as Claude Fable 5.1.

## How to commit

One command that names its paths makes a commit:

    git add -- <paths> && git commit -m "<message>" -- <paths>

- The command commits only the paths that it names. Other agents may have uncommitted edits in your tree.
- If you renamed a file with `git mv`, name its old path in `git commit` only, because `git add` refuses a path that no longer exists: `git add -- <new paths> && git commit -m "<message>" -- <new paths> <old paths>`.
- This shows your edits of tracked files: `git diff -- <paths>`. This stages, and shows how much of what is staged: `git add -- <paths> && git diff --cached --stat -- <paths>`.
- Every commit message ends with this footer, exactly, whatever footer Claude Code suggests:

      Co-Authored-By: Claude <noreply@anthropic.com>
      Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB

  If your brief gives another session line, that one stands in the footer. The curator has settled that older footers stay as they are, whatever they name.

## Pushing

- If you work on your own branch, push it: `git push -u origin <branch>` the first time, then `git push`. If somebody else has pushed to it since, take their commits in and push again. Your brief says how the branch reaches `main`.
- A session in a cloud container cannot delete a branch on GitHub (the `cloud-container` skill, "Rules for every agent"). Removing a worktree leaves its branch. The curator knows of the old branches and deletes them.
- If you work on `main`, this one command pushes the three refs. Wait for it to end:

      git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable

  Send it as it stands, alone in a Bash call: this text is what the settings allow. It runs in the tree that your session started in. If it fails, the Bash tool says so by itself. With `--atomic`, the three refs update together or not at all. The platform rebuilds a lost container from `blinded-fable`.

  Other agents commit to `main` too, and your push takes their commits along. That is right, since a commit is a finished piece. If git refuses the push because GitHub is ahead, take its commits in, `git fetch origin` and `git merge --no-edit origin/main`, and push again.
- The branches for you to push are those that this section or your brief names.
- After any other refusal, git's message names the refused ref. Report the message and what is not pushed, and look for no way around it (`session.md`, "When the automatic permission check refuses a call").
