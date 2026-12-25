# The Claude Code session: the Bash tool, long commands, waits and stops

**prompt cache**
: API's copy of a conversation's context. It lives five minutes for an agent and one hour for the main session. Each request to the API within that time reads the cache and renews it. The first request after a longer wait writes the whole context again: late in a long task, hundreds of thousands of tokens.

**interrupt**
: Stop of the session's turn, by the stop button. It kills every agent that runs in the background at that moment, of the Agent tool or of a Workflow.

**stop of the process**
: End of the session's Claude Code process. It kills every agent. It keeps the conversation, the transcripts and the disk: worktrees, uncommitted edits and logs. A command started with `nohup` (below) survives a stop, but not a restart of the machine.

**automatic permission check**
: Check that approves each tool call in auto mode. It can refuse a call, also a call that the curator approved in chat.

## The Bash tool and waits

The Bash tool stops a call at 120 s, unless the call passes a longer `timeout`, at most 600 s. It kills the command, or moves it to the background. It also refuses a command that starts with `sleep N` and goes on to another command, such as `sleep 60; tail build.log`. Wait with `wait.sh` instead (below).

**End each wait before your cache does,** or the next request writes your whole context again, for nothing. So one wait stays under 240 s, and the next one follows in a message of its own. Don't send waits together, as you would other independent calls: the calls of one message run one after another, and only the request after the last one renews the cache. For an hour, a worker that did so paid some 470,000 tokens each time.

- A wait under 240 s keeps an agent's cache alive, and a wait under an hour the main session's. The main session can also watch a run with the `Monitor` tool.

The place for your scratch is your tree's `tmp/`. The folder that Claude Code names as your scratchpad is shared by the main session and all its agents. If you need it, make a folder in it that is named for your task, and delete only that one.

## Long commands

**A long command outlives the call that started it, and leaves its result behind.** What runs inside a call, or in the tool's own background mode, is gone when the tool's limit or a stop of the session ends it. A suite once had to run again for 22 minutes, because its summary was lost with the call. So whatever takes more than a minute or two runs detached, and its log says later how it ended.

This starts a command detached with `nohup`, after the setup lines, whose exports it inherits. The command and the log stand in the line itself:

    nohup bash -c '( ant compileAll ) > tmp/build.txt 2>&1; echo EXIT=$? >> tmp/build.txt' >/dev/null 2>&1 &

Keep the setup lines and the `nohup` line as separate lines. `A && nohup B &` runs `A` in the background too, so its `cd` and its exports do not reach the lines after it in the same call.

The log gets the output, then a last line `EXIT=<status>`. Wait for that line with the main tree's script, whatever tree you work in:

    /home/user/fortress/explorations/coordinator/tools/wait.sh <tree>/tmp/build.txt [<other log>] [-g PATTERN]

Run it as the only call of a new message, with a `timeout` of 300000 ms, until it prints `EXIT=`. It returns within 240 s, with the log's last three lines, the lines that match PATTERN, and the last line of a second log.

To change a script that is running, write the new text to another file, and `mv` it over the old one. Bash reads a running script as it goes, so an edit in place breaks the run. The run goes on with the text that it started with. The new text takes effect at the next start.

## Beside a batch

A batch is a run of other agents that build and test at the same time. Your brief says if you run beside one.

The batch goes first: it decides when work reaches `main`, and yours can wait. The machine has four processors and no swap, so a second run can slow a suite of the batch, or make the kernel kill it. This line gives way to it. It stands between the setup lines and a command that starts a build, a suite, a stage of the gate or a Fortress program:

    echo 19 > /proc/self/autogroup; echo 1000 > /proc/self/oom_score_adj

What the call starts inherits both settings. The first gives it the smallest share of the processors while other calls run. `nice` orders only the programs inside one call. The second makes the kernel kill one of your programs, not the batch's, when the memory is full. An exit with code 137 says nothing about your change, so run the command again.

Beside a batch, there is room for one command of your own at a time that starts a JVM. The JVMs that it starts count with it.

- Such a command needs 6 GB or more in the `available` column of `free -g`. A loop that reads the column again waits for it. If the memory is still missing after 30 minutes, start nothing, and report that.
- A timed run of the checker is a plain run, under the rules for every other run here; it takes no lock and waits for no other work.

## Stopping processes

Your processes run under your tree's path. A process's path is in `readlink /proc/<pid>/cwd`, or in the paths of its arguments.

Kill by process id, with `kill <pid>`. A pattern, as in `pkill -f`, also matches other agents' copies of the same scripts, and your own call's shell, which it then kills.

## After an interrupt or a stop of the process

**Go on from what the disk holds, not from what you remember of your plan.** Often a command of yours still runs, and a build that is started again beside it spoils both. So go on at the first step whose log is missing, is cut off or shows a failure.

- `git log` and `git status` in your tree, and your logs, show what is on disk.
- If a step's log has ended and the tree has not changed since, the step is done. A log has ended if it has its `EXIT=` line, or its verdict or table is complete.
- If a log has no `EXIT=` line yet, its command may still run, as a process under your tree's path. `wait.sh` waits for it.

## When the automatic permission check refuses a call

**A refusal is an answer, and it goes into your report.** The next tool that gives the same result is no way around it. The way through is the curator's: manual approval for the session, or an allow rule for the command (`/permissions`). So go on with what does not need the call, and report what was refused and what stays undone. But look first whether you sent the command as this skill gives it. An allow rule matches the text as it is written, so a line of setup before it, or an `echo $?` behind it, can be the reason.
