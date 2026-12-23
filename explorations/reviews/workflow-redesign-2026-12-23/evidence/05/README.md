<!-- What evidence/05 holds: the scripts that read the climb batches' times out of the transcripts, the gates' summaries and git, the tables that they wrote, and how to add the next batch. -->

# The evidence of `05-where-the-time-went.md`

**To add the next batch:** once it has landed and its transcripts are in the backup, run `./run-all.sh`. It reads everything again and writes `../../times.tsv`. It takes a few minutes of one processor and puts itself behind other work. Four things need a hand:

- `runs-by-hand.tsv`: a run that did not commit its gate's summary itself. `batches.py` prints `?` for a run that it cannot place.
- `BUILT` in `waits.py`: when the gather's merged build was ready, read from `gather-steps.py BATCH`. Without it the whole gather counts as the merge.
- `tracks.py BATCH`, while the gate's logs are still in the main tree's `tmp/`: the seconds of each test track, each shard and each queue of step 7. Git does not hold them.
- `loads.py BATCH ... > loads.tsv`: the load and memory that agents printed during a gate. It writes only the batches that it is given.

`run-all.sh all` also reads every other worker of the session, which takes longer.

| file | made by | what a line is |
|---|---|---|
| `launches.tsv` | `launches.py` | a launch, resume or stop of a run, from the coordinating session's transcript |
| `agents.tsv` | `agents.py` | an agent of a run: first answer, last line, minutes, minutes inside shell calls |
| `batches.tsv` | `batches.py` | which run belongs to which batch |
| `gate-steps.tsv` | `gate-steps.py` | a step of a gate: start, end, and how the end is known |
| `summaries.tsv` | `summaries.py` | a landed gate, from git: tests by track, ant's times, the machine, the length of step 7's list |
| `pushes.tsv`, `demos.tsv` | the script of the same name | the push that moved `main`; the gather's run of the team demos |
| `waits.tsv` | `waits.py` | a batch's clock from launch to push, split in classes |
| `others.tsv`, `beside.tsv` | the same | the coordinator's other workers with heavy commands; which of them ran beside a batch or a gate |
| `loads.tsv`, `tracks.tsv`, `floor.tsv` | the same | the readings, the tracks, and the estimate of the gate's work over four processors |
| `gather-steps.txt` | `gather-steps.py 41 42 42b 42c 42d` | the last five gathers, call by call |

`table.py [BATCH ...]` prints one line for a batch from `times.tsv`. `sources.py` says where the transcripts are. The coordinating session's transcript was cut three times, so its older parts are read from the history of the branch `transcripts-blinded`.
