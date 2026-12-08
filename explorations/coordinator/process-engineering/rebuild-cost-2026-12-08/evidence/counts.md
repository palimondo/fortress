# Rebuild cost: counts (2026-12-08, counted 00:30 UTC)

Rebuild: `uptime -s` gives `2026-12-07 23:35:24`. Tokens written = input + cache creation; read = cache read; per transcript, deduplicated by message id. K = thousand, M = million. Method and script: `sum.py` beside this file (`sum.py <start> <end> <file>...`: messages whose `timestamp` is in the span; spend.py's rule, but by span and without its filter on the coordinating session). Every figure below comes from it, or from the same loop over a whole file.

## Totals

| Item | Written | Read |
|---|---|---|
| 1a. Lost: first launch's gather, gate, review (measured to 22:50:24, a lower bound) | 971.0K | 97.8M |
| 1b. Lost: other work (arrays correction 453.6K, skill writer 150.9K, cold read 119.9K, page agent 740.3K) | 1,464.7K | 34.9M |
| 1 total | 2,435.7K (1,695.4K without the page agent, whose page survived) | 132.6M |
| 2a. Done again, measured so far (relaunch `wf_a85d06bd-d57`, 00:30) | 1,477.2K (852.6K from finished agents; 624.6K from two skeptics still running) | 76.4M |
| 2b. Done again, projection (stages not yet run, first launch's measured cost) | 2,051.8K | 214.2M |
| 3. Restoration outside the relaunch (to 00:08:30) | 488.3K | 63.2M |

Delay (item 5): first launch reached its review stage at 22:21:34 UTC; the relaunch is projected to reach it at about 02:35 UTC on 12-08, 4 h 13 min later (see section 5).

## 1. Lost

The first launch is `wf_cee35a67-7b3`, in the backup under session `925d7fbd-f14c-4f3f-96c6-199d3c5d929f` (the /clear session; the `fe616d40` copy of that run folder holds the first start's 17:33:35 to 17:38:29, and its 17:38:44 to 17:46:41 is in `925d7fbd`'s folder: disk, rung O, rung T; the run was not hung; outside this count).
Backup's last snapshot before the rebuild is `3888790576` at 22:50:25. The next is 23:54:26 (after the re-arm). So the 45 minutes from 22:50 to 23:35 are not in any transcript: gate and review were still running at 22:50 (their last records are tool waits "still running after 240s"), so their true cost is higher than measured. I do not extrapolate.

```
$ git -C /home/user/fortress-transcripts-blinded log --format='%h %ci' -3
7ec60fe4a5 2026-12-08 00:27:35 ... (after the rebuild); the last one before it: 3888790576 2026-12-07 22:50:25
$ (loop over wf_cee35a67-7b3/agent-*.jsonl, label from .meta.json "description")
gather     21:25:37-22:21:32  184 calls  written 452.3K  read 59.40M   (journal: result, head 680e0c8559bf)
gate       22:21:32-22:49:44   34 calls  written 118.3K  read  3.44M   (journal: started, no result)
review     22:21:34-22:50:23  128 calls  written 400.4K  read 34.93M   (journal: started, no result)
```
Gate and review started together after the gather (journal order: gather result, gate started, review started). Gather = 452.3K is complete (it had a result). Gate and review are cut at the snapshot.

First launch, whole, for the stage costs used in 2b (written / read):
```
rung:O 366.3K/45.84M  rung:T 475.4K/71.47M  rung:V 403.1K/54.74M  rung:M 517.5K/89.45M
skeptic:O 450.4K/50.36M  skeptic:T 464.6K/59.47M  skeptic:V 356.7K/43.48M  skeptic:M 401.7K/49.25M
judge:T 214.5K/7.66M  gather 452.3K/59.40M  gate 118.3K/3.44M (cut)  review 400.4K/34.93M (cut)
```

Other lost work (unpushed at the rebuild; the last commit on `main` before it is `a2016e9bdb` at 19:38:15, everything on `main` after that was lost, and `git log` of `origin/main` at 23:36 shows nothing later):
```
$ sum.py 2026-12-07T21:28:26 2026-12-07T22 .../agent-adbff732e7856fb95.jsonl   (Review for the arrays-timing ask, the coordinator's correction message at 21:28:26)
47 calls written=453.6K read=18.68M
$ sum.py 2026-12-07T22:17:00 2026-12-07T22:30 skills-1204b/a423a0ff-....jsonl   (skill writer: tasks 22:17:05 to 22:29:00)
39 calls written=150.9K read=5.84M
$ sum.py 0 9 .../agent-a3c147c2138bb0056.jsonl   (Cold read of the diff-only page rule, 22:21 to 22:28)
20 calls written=119.9K read=2.22M
$ sum.py 2026-12-07T22:16:50 2026-12-07T22:30 .../agent-ae7bead8ff4990a94.jsonl   (page agent, messages of 22:16:50 and 22:26:55)
24 calls written=740.3K read=8.13M
```
The page agent's 740.3K is mostly cache re-creation after its 2 h 40 min idle (19:34 to 22:16). The page it published (version 45) survived on the artifact server; only its source file was lost (recovered by the coordinator, `c92485b4`). Counted separately for that reason.
Not counted: the writer's task of 19:22 to 19:32 (drafts to `tmp/`; their text is on the pushed page source `7bbbc8cdac`); anything started after 22:50 (not in the backup); the coordinator's own pre-rebuild turns (the commits it made, 19:38 to 22:50: 89.0K written, 31.3M read for that span, not counted as lost since it mixes normal work).

## 4. Pushed or not

| Lost item | Pushed before 23:35? | Evidence |
|---|---|---|
| Rungs O, T, V, M and their skeptics, judge T | Yes. Not lost by the rebuild; the relaunch redoes them anyway because its journal is gone (the roles "take over" the branches) | `origin/wip/rung-*` carry `2dcf8005d6` (20:16), `e7e92911dd` (21:13), `47861caa08` (21:06), `3f5503c85d` (21:24) |
| Gather (merged diff, head `680e0c8559bf`) | No. Unpushed merge; the object does not exist now | `git cat-file -t 680e0c8559bf` in the new clone: `fatal: Not a valid object name`; no branch holds it |
| Gate, review | No. Never had output files pushed; still running at 22:50 | journal has no result line; no commit |
| Arrays review's correction | No. The original review was pushed (`cd8ec00702`, 19:04); the correction of 21:3x was not | no commit after `a2016e9bdb` on `main`; redone as `55b092aa44` |
| Skill changes | No. Writer's branch unpushed | redone as `793ed1d85f`, `3e76915c48`, `73dcb93092` (23:39 to 23:41) |
| Page source, version 45 | No. The page itself was published; its source was not pushed | recovered `c92485b45d` (23:37:39) from the published page |
| Cold read of the 22:2x skill commits | No. Read a lost branch; not redone | no later cold-read agent |
| Review-queue item 635 | Filed after the rebuild only (00:08); the earlier filing and the boot note were unpushed | `8b81e564b2`, boot note `a115211fe2`, `45b0b4bff4` |

Whatever was unpushed was lost because it was unpushed; the pushed rung work lost nothing, but its journal went, and so the relaunch's rung, skeptic and judge agents redo reading and checking work.

## 2. Done again, the relaunch

Journal: `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_a85d06bd-d57/journal.jsonl`. Launched 23:45:38 (launch call; disk agent 23:45:39).
```
role        window            calls  written  read     state at 00:30
disk        23:45:39-23:45:42   2     65.9K    0.06M   done
rung:O      23:45:42-23:58:47  47    243.4K    8.71M   done (rungs run two at a time)
rung:T      23:45:43-00:15:48  61    169.7K   10.22M   done
rung:V      23:58:47-00:08:40  56    219.3K   10.62M   done
rung:M      00:08:40-00:15:08  33    154.3K    5.15M   done
skeptic:O   00:15:11-00:29:36 101    359.9K   24.73M   running
skeptic:V   00:15:50-00:29:05  76    264.7K   16.88M   running
```
Measured so far: 1,477.2K written, 76.4M read (finished agents alone: 852.6K, 31.8M).
The relaunch's disk agent is counted as repeated work (the first launch's disk agent `aea03d504e7729efe` is not in the `925d7fbd` backup folder; its cost there is unknown).

Projection (not yet run: skeptic:T, skeptic:M, judge:T, gather, gate, review; each equal to the first launch's measured cost): 464.6 + 401.7 + 214.5 + 452.3 + 118.3 + 400.4 = 2,051.8K written (reads 214.2M). Gate and review are the first launch's cut figures, so the projection is a floor. Not in the projection: the remainder of the two running skeptics, 450.4K - 359.9K = 90.5K for skeptic:O and 356.7K - 264.7K = 92.0K for skeptic:V, if they cost as in the first launch (182.5K).

## 3. Restoration outside the relaunch

End chosen: 00:08:30 UTC, the coordinator's message "Both items owed after the rebuild are done and pushed" (`55b092aa44`, item 635 `8b81e564b2`, boot note `45b0b4bff4` at 00:08:25). After it the transcript holds the curator's question about a compaction (00:12), the compaction (00:13) and a boot after it (00:18); those are normal work (the compaction is not caused by the rebuild). The environment itself was back by 23:54:51 ("the transcript backup is re-armed"); the remaining span to 00:08 is the review's correction and item 635.
```
$ sum.py 2026-12-07T23:35:24 2026-12-08T00:08:31 fe616d40-....jsonl     69 calls  written=95.6K  read=41.24M
  (to 23:47:55, the boot note rewrite: 82.3K / 30.51M; 00:08:31 to 00:25:54, the compaction and boot: 251.3K / 4.23M, not counted)
$ skill writer redo, session 4df45f79, 23:38:06-23:41:44 (redo of 793ed1d8, 3e76915c, 73dcb930)   47 calls  written=86.9K  read=4.03M
$ agent a02a1680ddb680317 "Redo the arrays review's correction", 23:56:42-00:07:44   87 calls  written=305.8K  read=17.91M
```
Total 488.3K written, 63.2M read. The coordinator's own tool work (setup.sh, base build 23:42 to 23:45, page recovered by `Artifact read`) is inside its 95.6K; the page recovery's summarizer tokens, if any, are not in any transcript I can see. The base build's compute is wall time, not tokens. Not counted: `agent-a7df016d1fd1847dd` (this counting task), the relaunch.

## 5. Wall-clock delay

First launch: launched 17:33, stopped at 17:46 by the coordinator after a /clear that did not hang it, then resumed; skeptic M ended 21:25:37; gather 21:25:37 to 22:21:32; review and gate started 22:21:32/34. Review stage reached 22:21:34 (4 h 47 min after the launch, 4 h 35 min after the resume).
Relaunch: launched 23:45:38; now (00:30) rungs done, skeptics O and V running; not started: skeptics T and M, judge T, gather. Rungs finished faster (takeover, 00:15:08, 1 h 29 min; first launch 20:33, 2 h 47 min).
Projection with the first launch's durations and two agents at a time: skeptic V ends 00:15:50 + 33.6 min = 00:49; skeptic O 00:15:11 + 40.7 min = 00:56; skeptic T starts 00:49, +42.9 min = 01:32; skeptic M starts 00:56, +25.6 = 01:21; judge T 01:32 + 6.3 = 01:39; gather starts 01:39 (after the last of them), +55.9 min; review stage about 02:35 UTC.
Delay: 02:35 - 22:21 = 4 h 13 min (stage reached later by that much); from the rebuild itself, 23:35 to 02:35 is 3 h. Rough: +/- 30 min.
