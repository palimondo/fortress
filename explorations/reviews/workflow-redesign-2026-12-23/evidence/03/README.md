<!-- What evidence/03 holds: the journals' and the platform log's extracts, the curator's words and the scripts behind 03-around-the-gate.md. -->

# The evidence of `03-around-the-gate.md`

Only what git does not hold elsewhere. A commit, a review or a batch record is cited in the report by its hash or its path.

- `his-words.md`: the curator's words that a stage's place rests on, with their times.
- `runs.py`, `runs.txt`: every climb batch run and every record landing, from its first agent to its last, read from the run journals and the agents' transcripts.
- `resumes.py`, `resumes.txt`: which agent calls started twice in a run, so that a stop had cut them, and what a resume kept. `resumes-runs.txt` holds fourteen of those runs call by call; `resumes.py RUN` prints any other.
- `gate-and-review.py`, `gate-and-review.txt`: when the gate and the review that started together each ended, in every run.
- `between-runs.py`, `between-runs.txt`: what stood between one run's commit stage and the next run's launch, from climb batch 26 on.
- `stops.py`, `stops.txt`: the stops of the session's process from 2026-12-08 on, with how long it had run. The log that they come from is lost with the container.
- `main-tree-commits.py`, `main-tree-commits.txt`: the coordinator's commits on `main` between a gather's start and the end of its batch's commit stage.

`gate-and-review.py`, `between-runs.py` and `main-tree-commits.py` read `../05/agents.tsv`. Two runs whose briefs give no batch name are named by hand in `runs.py`: `wf_aabc0cb2-d31`, the repair batch of 2026-09-18, and `wf_69fd75ae-f60`, climb batch 38.
