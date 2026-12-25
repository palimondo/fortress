# The machine and the network

## The machine

- 4 CPUs (Intel Xeon, at 2.1 or 2.8 GHz, which differs between sessions), about 15 GB of memory, and no swap. `nproc`, `free -g` and `/proc/cpuinfo` read them.
- Compare no absolute seconds across sessions: the same work has run 40 % slower in another session.
- The host is the machine that the session runs on. A VM restart can move the session to another host. Tell hosts apart by the boot time (`uptime -s`) and the `cpu MHz` line of `/proc/cpuinfo`.
- On a host of the same CPU model, the same work can take up to half again as long. Give each timing its host's MHz and boot time, and compare two timings only if they ran on one host.
- Agents that run at once share the four cores and the memory. When their commands fill the memory, the kernel kills the largest process, usually a JVM, which then exits with code 137. Such an exit says nothing about your change: run the command again, with no other command of yours beside it. The coordinating session sets how many agents run at once (the `coordinator` skill, `references/delegating.md`, "How much the machine takes").

## The CPU caches and the JVM's profiling tools

- The CPU caches: L1 data 48 KiB and L2 2 MiB for each CPU, and L3 504 MiB, which the host's other tenants share.
- The machine cannot see its current clock speed. There is no `cpufreq` folder under `/sys/devices/system/cpu/cpu0/`, and the `cpu MHz` line gives a fixed value for each host. That value tells hosts apart, so keep recording it with timings. It does not show the speed of a run.
- It has no hardware performance counters and no `perf` binary.
- `System.nanoTime()` costs about 23 ns a call, and it advances in steps of about the same size.
- It has no `hsdis`, so `-XX:+PrintAssembly` prints the code as hex. Ubuntu's `libhsdis0-fcml` does not work with JDK 25. `explorations/java-baseline/asm-count.py` cuts the hex by method and disassembles it with `objdump`.
- Read C2's inlining decisions with `-XX:+LogCompilation -XX:LogFile=<file>`, not with `-XX:+PrintInlining`, whose lines from different compiler threads interleave. `explorations/perf-probes/offset-cost/lcsum.py` and `lctree.py` read the log.
- JITWatch needs JavaFX, which this container lacks: read the `LogCompilation` file directly.
- The platform sets `_JAVA_OPTIONS` to `-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`, and each JVM prints a line `Picked up _JAVA_OPTIONS` on its error stream. It is the platform's mitigation of CVE-2026-114938, a heap overflow in HotSpot's AVX-512 Base64 decode intrinsic. It unlocks the diagnostic options and turns the two Base64 intrinsics off. Ignore the `Picked up _JAVA_OPTIONS` line when you read a JVM's error output, and leave the variable set.

## The disk allowance

`df -h /` misleads. Its Size column is the whole disk, about 250 GB, and most of it is reserved and cannot be written. The session may use Used plus Avail, about 37 GB, and Use% is taken of that sum. Read the Avail column: it is what is left.

- When the allowance is full, tool output fails with "no space left on device". Check Avail before a long run, and before you seed worktrees or copy builds.
- Temporary files that the work never deletes fill it. In this repository, they are mostly the parser's folders, `fortress<random>rats`, in each tree's `tmp/` and in `/tmp`. `fortress-repo`'s `references/build-and-caches.md` gives the sweep of a tree's own.
- When it is full, stop your own background processes (`fortress-repo`'s `references/session.md`). Delete what you made and no longer need: scratch, build output, private caches, and finished worktrees whose commits are pushed.
- If that is not enough, commit and push, and report that this session's allowance is spent. A new session starts on a fresh machine.

## The network

Outbound HTTPS goes through the session's proxy, which blocks some hosts. `web.archive.org` resets the connection, and the proxy refuses `labs.oracle.com`. For a GitHub repository that is not attached to this session, the proxy refuses `gh api` and `curl` to `github.com`. `git clone` and `git fetch` of it work, and `raw.githubusercontent.com` serves its files.

- If you need a research PDF from these hosts, name it in your report. Only the curator can upload it into the session.
- To read an archived page that is not a PDF, fetch it through the pure.md reader relay: `https://pure.md/https://web.archive.org/web/<timestamp>if_/<url>`. The `if_` after the timestamp is required.
