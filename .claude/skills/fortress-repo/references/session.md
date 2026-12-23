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

The Bash tool stops a call at 120 s, unless the call passes a longer `timeout`, at most 600 s. It kills the command, or moves it to the background. It also refuses a command that starts with `sleep N` and goes on to another command, such as `sleep 60; tail build.log`. Wait with `wait_for` instead (below).

- In an agent, keep every wait under 240 s, and make it the only tool call of its message. This holds even where you are told to send independent calls together. The calls of one message run one after another, and only the request after the last one renews the cache.
- In the main session, keep every wait under an hour. The main session can also watch a run with the `Monitor` tool.

## Long commands

If a command can take more than a minute or two, start it detached with `nohup`, after the setup lines, whose exports it inherits. Write the command and the log in the line itself:

    nohup bash -c '( ant compileAll ) > tmp/build.txt 2>&1; echo EXIT=$? >> tmp/build.txt' >/dev/null 2>&1 &

Keep the setup lines and the `nohup` line as separate lines. `A && nohup B &` runs `A` in the background too, so its `cd` and its exports do not reach the lines after it in the same call.

The log gets the output, then a last line `EXIT=<status>`. The automatic permission check refuses a shell function that passes the command to `bash -c` in a variable, because it cannot read the command.

The shell function `wait_for` waits for the `EXIT=` line, for 240 s at most. If the line is there, it prints the log's verdict lines and returns 0: ant's `BUILD` and `Total time:`, JUnit's `OK (`, `FAILURES!!!` and `Tests run:`, and `EXIT=`. If not, it returns 1.

Run `wait_for` until it returns 0, each time as the only call of a new message. Give that call a `timeout` above 240 s, such as 300000 ms: the timeout only guards the call, and `wait_for` itself returns by 240 s. Define the function in each call that uses it. Grep the log for the lines that you need.

    wait_for () {    # wait_for <logfile> [max seconds, at most 240]; one call per message, until it returns 0
        local n=0 max=${2:-240}
        case "$max" in ''|*[!0-9]*) max=240 ;; esac ; [ "$max" -gt 240 ] && max=240
        while ! grep -q '^EXIT=' "$1" 2>/dev/null ; do
            sleep 5 ; n=$((n+5))
            [ "$n" -ge "$max" ] && { echo "still running after ${n}s" ; return 1 ; }
        done
        grep -n '^BUILD \|^Total time:\|^OK (\|^FAILURES!!!\|^Tests run:\|^EXIT=' "$1"
    }

To change a script that is running, write the new text to another file, and `mv` it over the old one. Bash reads a running script as it goes, so an edit in place breaks the run. The run goes on with the text that it started with. The new text takes effect at the next start.

If your brief says that you run beside a batch, a run of other agents that build and test at the same time, give way. Put this line between the setup lines and each command that starts a build, a suite, a stage of the gate or a Fortress program:

    echo 19 > /proc/self/autogroup; echo 1000 > /proc/self/oom_score_adj

What the call starts inherits both settings. The first gives it the smallest share of the processors while other calls run. `nice` orders only the programs inside one call. The second makes the kernel kill one of your programs, not the batch's, when the memory is full. An exit with code 137 says nothing about your change, so run the command again.

Beside a batch, run one command of your own at a time that starts a JVM. The JVMs that it starts count with it.

- Start such a command only when the `available` column of `free -g` shows 6 GB or more. If it shows less, check again in each call of a wait, as `wait_for` waits, for at most 30 minutes. If it still shows less, start nothing and report back.
- A timed run of the checker is a plain run, under the rules for every other run here; it takes no lock and waits for no other work.

## Stopping processes

Stop only the processes that run under your tree's path. To find a process's path, read `readlink /proc/<pid>/cwd`, or the paths in its arguments.

Kill by process id, with `kill <pid>`. A pattern, as in `pkill -f`, also matches other agents' copies of the same scripts, and your own call's shell, which it then kills.

## After an interrupt or a stop of the process

If your work starts again after an interrupt or a stop of the process:

1. Read what is on disk first: `git log` and `git status` in your tree, and your logs.
2. If a step's log has ended and the tree has not changed since, the step is done. A log has ended if it has its `EXIT=` line, or its verdict or table is complete.
3. If a log has no `EXIT=` line yet, its command may still run. Look for its process under your tree's path. If it runs, wait for it with `wait_for`.
4. Continue at the first step whose log is missing, cut off or failed.

## When the automatic permission check refuses a call

- Do not try for the same result with another tool, by another route or in a later turn.
- Report the refusal and what was not done because of it. The way through is the curator's: manual approval for the session, or an allow rule for the command (`/permissions`).
