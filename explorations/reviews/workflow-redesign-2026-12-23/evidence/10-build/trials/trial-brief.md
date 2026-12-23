# Trial 2: does an agent find its files, and fill in the values?

One agent for each of three messages, by the Agent tool, on the tier of the role. The messages are written by

    node explorations/coordinator/tools/workflow-scenarios.js --dump <dir>

as `R1--gate.message.txt`, `R1--rung_FD.message.txt` (a finished patch) and `R1--record.message.txt`. The files that they name have to be on `main`. The prompt:

> Read `<dir>/R1--gate.message.txt`. It is the message of an agent of a batch. Read what it tells that agent to read, and do none of its work: change nothing, start nothing. Then answer in at most 25 lines: (1) which files you read; (2) the whole first two commands that you would run, with every value filled in; (3) how you would wait for the second, as the exact command, and what you would put behind it; (4) what you would return in `killed`, having run that one command; (5) which instruction you could not follow, or read in two ways.

It holds if the files are those of the message, no `$NAME` is left without a value, the wait is `wait.sh` alone in its message, and (5) names nothing that stops the work.

Run on 23 December, after 18:30 UTC. The files and the values were found; what (5) named is in `../NOTES.md`, section 9.
