<!-- Measured on 2026-12-23, 03:59 to 04:01 UTC: `nice` orders the threads of one Bash call only, not the programs of two agents, because the kernel shares the processors by session first. -->

# `nice` has no effect between two agents' commands on this machine

**What was seen.** At a load of 17 to 29 on 4 CPUs, the planner's byte oracle and demos, raised to nice -10, ran no faster than the rest, and a build at `nice -n 19` got as much of the processors as they did (top, 04:00:20 UTC):

    17759 root      39  19 ...  55.1  java     (a probe's build, nice 19)
    20802 root      20   0 ...  54.5  python3  (a research worker's script, nice 0)
     5494 root      10 -10 ...  51.8  java     (the byte oracle, nice -10)
    10268 root      10 -10 ...  22.3  java     (a demo, nice -10)

**Why.** `/proc/sys/kernel/sched_autogroup_enabled` is 1. The kernel then gives each session (each `setsid`) an equal share of the processors, and `nice` only orders the threads inside one session. Each Bash call of an agent is a session of its own: the oracle's was 31886 with autogroup 1197, the demos' 1437 with autogroup 29, the probe's build 22813 with autogroup 826.

**What works.** The session's own weight, written to its autogroup. After `echo -10 > /proc/<pid>/autogroup` for the first two sessions (top, 04:00:44 UTC, four seconds):

    20694 root      10 -10 ... 125.6  java     (a demo)
     5494 root      10 -10 ... 111.9  java     (the byte oracle)
    10268 root      10 -10 ...  35.0  java     (a demo)
    17759 root      39  19 ...  16.1  java     (the probe's build)

A command can lower itself in the same way, by `echo 19 > /proc/self/autogroup` before it starts its program; the session's later programs keep it.

**What it means.** The rule that a run beside a batch goes under `nice -n 19` (the `fortress-repo` skill, session.md, "Long commands") did not protect the batch from it. How long this has been so is not known: only this machine, started at 03:30 UTC on 2026-12-23, was read. A timing in the record that was called safe because the work beside it ran at nice 19 rests on the same assumption.
