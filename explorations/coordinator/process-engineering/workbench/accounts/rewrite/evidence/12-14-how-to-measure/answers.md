<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 12-14-how-to-measure

## 12-13-timing-on-the-jvm

**anew.** The new account is written and `episode.py` calls it sound: `/home/user/fortress/tmp/rewrite/episodes/12-13-timing-on-the-jvm.yaml`. Its text is still well over the 1,000 words, which I left for the cut.

**What changed against the old accounts**
- It tells one story, from the wish for a serious benchmark to the suite being put off on 15 December. The old files told two faults with their repair.
- **New in it:**
  - the curator's questions, and the objection that the coordinator ran too far ahead;
  - the ruling for micro-benchmarks now and scaling benchmarks later, with the cache as a factor;
  - the coordinator reading the Swift write-up itself;
  - the suite as a batch of its own, with rungs proved by tests until then;
  - compact object headers switched on, which makes the old baselines out of date;
  - the principles put to the curator and not yet answered.
- **Put right:**
  - The suite is to be designed together, and the coordinator presents the methods. The old files said that the curator would design it.
  - The tests of the collector followed the curator's question, which the coordinator sent on. They were not only the worker's own idea.

**What I left out that somebody may still look for**
- From the ten-process account: the three texts that the first worker had printed before it wrote the wrong sentence, the figures of the ten Swift series (minimum 823 to 905, p10 873 in eight of ten), and the name of the paper with its ten (Barrett and others, 2017).
- From the scatter account: the sampler that read `/proc`, the two speeds of the tail recursion, 22 to 24 percent apart, and checkpoint-restore as a third idea.
- In neither old file, and left out here too: the random-number benchmark that the curator proposed on 14 December (8ee3188d-0d41, 244562ea-761c, cd7cb8e516), and the yardsticks against Python, NumPy, APL and Java, measured on 15 December (180d1abc-e1e7).

**About later days, for `later.yaml`**
- 2026-12-20: the curator said yes to robustness by design, which became P-206 (e16375b5-253d, 29b0caac07). Micro-benchmarks now and the suite on a written method were called correct, but put on hold until the suite is designed between batches. Benchmark programs as pins for the path were refused as they stood and put on hold too (e16375b5-253d, 4de1ba95bb, bb45048d2f).

The cut: fits. The evening check of 14 December covered far more than benchmarks, and its other findings may belong to `12-14-promises-in-the-chat`, whose text I have not read. Only its benchmark findings are told here.

**cut.** The account now has 1,158 words, down from 2,441, and `episode.py` calls it sound. I stopped there because further cuts would have taken out steps that connect the course.
I mended what the reader found wrong: the bytes of a sweep differ by 16 percent between processes, the strike of the timing rules now comes before the evening's check, and the single processes are said to overlap with and without compact object headers. The thesis that a misbehaving benchmark is examined and not left out is in.
I gave up, and would have liked to keep: that the curator said the coordinator ran too far ahead; the limit of 10 to 15 percent for a gain and why it fell; and the p10 being clearly steadier than the median only for the `while` loop, with just that pair told to the curator.
Also gone are the limits of Epsilon (the collector that never collects), the JDK 25 cache for cheaper fresh processes, the principles still waiting for the curator's answer, and the yardsticks timed once on 15 December, which the reader had asked for.
