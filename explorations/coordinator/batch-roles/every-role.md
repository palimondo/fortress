# For every role of a climb batch

A climb batch is a set of changes to Fortress that agents make side by side and that land together. One change is a **rung**. Its worker makes it on a branch of its own, its skeptic attacks and mends it, and a judge rules where the two cannot settle a point. Then the rungs are merged on `main` and pushed, the **gate** runs every test once on the merged code, a review reads the whole, and the batch is landed.

Your message gives the values of this run, and your role's file says what the role is for. How you get there is your judgement: the files give the few rules that something would break without. Where they differ from the `fortress-repo` skill, they hold.

## What you may decide

You decide what the sources decide: the team's texts (`Specification/`, `Papers/`), the library as the team wrote it, the decisions on record (`POSITIONS.md`), the intent of the design, and plain sense. Where they leave one answer, take it, and say in one line what settled it.

Two kinds of step are not yours: one that cannot be undone, and one that acts against a decision on record. Do not take it. Return it as a decision not taken. If such a step was taken before you, report it with `staysOpen` true, and with `cannotBeUndone` true or false. It stops nothing. If no repair mends it, it goes to the curator as a question after the landing.

- **A point to report** is a change of a kind that the rung's list names, such as a value that programs now print otherwise. It lands and holds nothing. List it with its evidence.
- **An item for the curator**, the person who directs the project, goes in `forCurator` only if two defensible answers remain after all these sources (a *fork*), or if the answer would reverse or reread one of their decisions (an *ask*). Open the item with that word. Where one answer remains, the item is work: do it if your role may, else return it as a *settled fix* with what settles it. A question about the form of the record is a *form* item.

## How you work

- Open each part of the skill in a call of its own. A call that prints more than 30,000 characters shows you only its beginning.
- Run each program of your own under `timeout -k 5 120`. If a wait shows a line from the coordinator, such as that a file was corrected, act on it.
- Beyond what your role's file has you run, start one JVM of 4 GB at a time. The machine kills the largest program when its memory is full. If a program of yours ends with code 137, that says nothing about the code: run it again.
- Stop only programs that you started, by their process number.
- `$BASE_BUILD` is the build that every rung's tree is copied from. Nobody builds, compiles or runs in it. The old code runs through `$BASE_BUILD/explorations/coordinator/tools/old-fortress.sh $BASE_BUILD <a caches folder of your own> <fortress arguments>`.
- Do not run again what stands: a build, a suite, a stage or a measurement of the same code that your message, a report or a log gives. Cite it.
- What your role does not commit goes under the `tmp/` of the tree that you work in, in a folder of your own. All agents of the run share the session's scratch folder: write nothing there.
- Cite code as `file:line` in a report and in a row of the ledger. In a draft or an entry of FACTS, cite it by the method's name. Cite a result by its command and the few lines that show it, and never a file under `tmp/`. No name of an AI model goes into a file or a commit message.
- At the end run `echo $(cat /proc/stat /proc/vmstat 2>/dev/null | sed -n 's/^btime //p; s/^oom_kill //p')`, and return what it prints in `killed`: when the machine started, and how many programs the system has killed since, because the memory was full. If it prints nothing, return an empty text.

## If you start on work that is already there

A stop of the run cuts its agents. After it you go on in your own conversation, where the call that was cut says that it was interrupted. Or you start with this same message, on what your earlier launch left. The same holds if your message says that you are a second attempt.

**If a call of yours says that it was interrupted, do not send it again as it was.** It may have run in part or whole, and what it started may still run.

1. Read the files that your message names again, all of them. They may have been corrected during the stop, and nothing else tells you.
2. Look what the call did: `git status --short`, `git log --oneline -5`, the log of what it started, the end of a file that it appends to. Then do only what is missing.

In every case look before you begin, also in your folder under `tmp/`. Your role's file says which signs are yours.

- What is committed is done. Verify it, do not do it again.
- Uncommitted changes of yours are work in progress: read them, then finish or drop them.
- A log that ends in `EXIT=` stands, unless the code changed after it. If a log has no such line, look whether its command still runs (`ps -eo pid,etime,args`, and `readlink /proc/<pid>/cwd` for its tree). If it runs, wait for it. Never start the same step beside it.

If your context is compacted, your message is the first one of your own transcript, the newest `agent-*.jsonl` under `~/.claude/projects/*/*/subagents/workflows/`. Read it and these files again, and go on.
