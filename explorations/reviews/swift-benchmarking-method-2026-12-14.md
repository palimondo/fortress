<!-- The curator's own method for measuring the Swift benchmark suite (2017 to 2020), read from his write-up "Towards Robust Performance Measurement" at palimondo.github.io, his Swift Forums threads and his commits and pull requests to swiftlang/swift, with Benchmark Doctor's checks and their state on Swift's main today; then that method mapped onto this project's timings, with a diagnosis of the CC64 benchmark forms' ±10 % scatter from their own pass data and proposals, smallest first, none decided; written 2026-12-14 by a delegated worker (Opus) at the curator's request, reading only, no timing taken. -->

# The curator's Swift benchmarking method, and what it says about our timings

The curator asked, in his words: "go and read my Swift micro benchmarks ... some of those jitters you were mentioning, like we should be able to apply the principles I used for Swift's micro benchmarking ... bring you back ... what I know about benchmarking there and why I chose it and how it would apply to our work here." He added: read his pages at palimondo.github.io, his forum post about them, and Benchmark Doctor, and say whether Swift still uses it.

This note gives his method in his own words with its sources (sections 2 to 5), the project's discipline today (6), the CC64 scatter read with his tools (7), each principle mapped onto a JIT-compiled JVM in a shared container (8), and the report's proposals (9). He is named here by his handle, `palimondo`. Everything in section 9 is a proposal of this report; nothing is decided.

## 1. The answer in brief

His principles, one line each (section 4 gives his words, the reason and the source of each):

1. The noise is the environment's, not the benchmark's: make the measurement resilient instead of declaring benchmarks unstable.
2. Do not average: take raw samples of one iteration, because a long sample accumulates every interruption that falls in it.
3. Keep one sample well under the scheduler's time slice (he settled on 20 to 1000 μs), and change the workload without breaking the history (the legacy factor).
4. Spend the time budget on more samples, not on longer ones: scale the sample count to the budget, cap it, and calibrate from the minimum of a few short samples.
5. The noise is one-sided: cut only the top outliers (above Q3 + 1.5 IQR) and keep the minimum. The minimum, then Q1, is the most stable location under load, but not for every distribution.
6. Look at the distribution, not at a summary number: quantiles, the five-number summary, delta-encoded ventiles that show the modes, charts after the NIST handbook's exploratory analysis. The mean and standard deviation are wrong for a long-tailed distribution.
7. Independent runs beat more samples from one run: a run can settle at its own level, and a whole run can be an outlier (his "lucky" runs).
8. Watch the environment while measuring, and count only the benchmark's own share: involuntary context switches as a proxy for load, memory as a delta from a baseline.
9. Be a nice process: yield before the time slice runs out, so that each sample starts in a fresh quantum.
10. Remove systematic error at its source, and hold every benchmark to rules (Benchmark Doctor): runtime range, setup overhead found by varying the iteration count, setup time, constant memory, names.
11. Test the measuring method under controlled load before trusting it.
12. Decide a change by statistics, not by a fixed percentage between two minimums ("a wet finger in the wind").

The CC64 forms' ±10 % scatter, read with his tools (section 7): it is mostly not the noise his method was built against. His target was preemption by other processes, which accumulates in long samples as one-sided spikes. In the CC64 runs three of the four CPUs were idle, and only 2 to 3 % of single sweeps lie above his outlier fence. The scatter is slow drift: successive passes are correlated (lag-1 autocorrelation +0.41 to +0.62 in every phase of both default runs, where independent samples give about 0), and summing 16 sweeps into a pass leaves 5 to 6 % of scatter where independent noise would leave 2 to 3 %. On top of the drift, a whole run can shift: the stored form's second run is 8 to 9 % faster at every quantile, the minimum included. This is the other phenomenon he documented: "Sometimes the later series reach a different stable performance level after few seconds of successive execution", and his "lucky" runs. So, under his lens:

- the 16-sweep pass is the wrong unit: it hides the structure and buys almost no stability;
- the pooled median is the wrong location: a low quantile was far stabler between runs for the two arithmetic counters (p10 0.6 % apart for the `while` counter, against 4.3 % for the median; the minimum 2.1 % apart for the tail-recursive counter, against 12.2 % for the median), and no quantile helps against a whole-run shift;
- two pooled runs are too few: one run carries only about 7 to 27 independent samples' worth of evidence (n_eff, a statistical count over one JVM's correlated passes, not what Swift's driver calls independent samples, which are separate runs of the benchmark binary), so the median of one run is uncertain by several per cent, and two runs cannot tell a whole-run shift from the program's level; his change "from 5 to 10" (`3f179f39e`) is not a minimum for a measurement but the number of consecutive re-test rounds that the CI's smoke benchmark gives a suspected change before it reports it (see the correction at the end);
- the cause is not found because the instruments cannot see it: this guest has no hardware counters, no frequency readout, and steal time counts only descheduling. A canary loop timed beside the benchmark, the benchmark thread's own run-queue wait, and the JVM's event log would separate the candidates.

The three smallest proposals (section 9): (1) report the CC64 baseline's spread from data already taken: per-run p10 and minimum beside the median, the lag-1, and the tail-recursive counter's 12 % between-run difference, which F-511 states as 9 %; no run. (2) Make the benchmark forms print every sweep, with a timestamp, so that each sweep is a sample; about eight lines in two files. (3) A shared statistics script for every probe's timing lines: per-process five-number summary, p10 and p90, top-fence outlier count, lag-1, delta-encoded ventiles, and across processes the median of the per-process p10; about 80 lines of Python.

## 2. Sources, and how they were read

His own texts:

- "Towards Robust Performance Measurement", https://palimondo.github.io/robust-microbench/ and its pages `analysis.html`, `exclude-outliers.html`, `exclude-setup-overhead.html`, `detecting-changes.html`, `memory-use.html`, `corrective-measures.html`. The site's repository, https://github.com/palimondo/palimondo.github.io, was cloned at `872e187` (2019-05-16); its history runs from 2017-12 to 2019-05, with the write-up's text of 2018-03 and the `measure.py` script of 2018-06.
- Swift Forums, read through Discourse's JSON (`https://forums.swift.org/t/<id>.json?print=true`): "Towards Robust Performance Measurement", https://forums.swift.org/t/11490 (2018-03-29 to 2019-05-21, 30 posts, 14 of them his); "Measuring MEAN Performance (was: Questions about Swift-CI)", https://forums.swift.org/t/6106 (2017-06); "Towards Robust Swift Performance", https://forums.swift.org/t/18664 (2018-12); "Improved benchmarking for pull requests", https://forums.swift.org/t/15461 (the maintainer's announcement, 2018-08); "How to view the results of `@swift-ci benchmark`", https://forums.swift.org/t/56563 (2022-04, his post 2023-04-30).
- His commits to `swiftlang/swift`, read verbatim from a commits-only clone (`git clone --bare --filter=tree:0 --shallow-since=2017-03-01`, main at `aa5b06267`, 2026-12-13): 452 commits authored under his address from 2017-03 to 2019-08, 215 of them matching measurement terms (sample, outlier, quantile, noise, memory and the like). The unmerged "Robust Measurements" pull request's commits were fetched by `git fetch origin pull/26462/head`.
- Pull request pages, read through a web fetch, which returns quoted passages: https://github.com/swiftlang/swift/pull/12415, https://github.com/swiftlang/swift/pull/18124, https://github.com/swiftlang/swift/pull/18719, https://github.com/swiftlang/swift/pull/19011, https://github.com/swiftlang/swift/pull/19910, https://github.com/swiftlang/swift/pull/20212, https://github.com/swiftlang/swift/pull/20861, https://github.com/swiftlang/swift/pull/26462. A quote from a pull request's page is marked with its URL (and "PR conversation" when it is a comment); commit texts, cited by hash, are exact.
- The benchmark suite's files on main (`aa5b06267`) and at the tag `swift-5.3-RELEASE`, from raw.githubusercontent.com: `benchmark/scripts/Benchmark_Driver`, `benchmark/scripts/compare_perf_tests.py`, `benchmark/scripts/run_smoke_bench`, `benchmark/utils/DriverUtils.swift`, `benchmark/utils/TestsUtils.swift`, `benchmark/scripts/test_Benchmark_Driver.py`.
- MandelbrotSwifty, https://github.com/palimondo/MandelbrotSwifty (last commit 2018-06-03): its `Benchmark.playground` writes the Mandelbrot renderer as a Swift benchmark suite `run_` function with `CheckResults` on every iteration, the shape the CC64 benchmark forms keep (each sweep asserts its total).

The record already holds a survey of his public work, `explorations/coordinator/curator-profile/public-work.md` (2026-10-16). This note goes into the method. One of that survey's details is superseded: the Doctor's runtime limit of 2,500 μs was lowered to 1,000 μs on 2018-08-24 (commit `638f4f8e5`, "Recommended runtime should be < 1ms"); and one is confirmed: the Mann-Whitney test it "did not see land" never landed (main's `ResultComparison` still carries "TODO: Use a T-Test or U-Test").

## 3. The status quo he set out to fix

In 2017 the suite's harness scaled the iteration count N so that one sample lasted about a second, and reported the average time per iteration as the sample. The CI took 20 such samples (3 for a "smoke" run) and called a change wherever the minimums of two branches differed by 5 %. His account (robust-microbench, "Anatomy" and "Issues with the Status Quo"):

> The `N` is normally determined by the harness so that the benchmark runs for approximately one second per reported sample. ... The execution of the benchmark for `N` iterations is then timed by the harness, which reports the measured time divided by `N`, making it the average time per iteration. This is one sample.

> Performance test results reported by CI on Github often show false regressions and improvements, forcing the reviewers to perform frequent judgment calls. Even though there are 137 benchmarks excluded from the pre-commit test because they were considered unstable, the Swift benchmark suite does not appear to be exactly stable…

He measured on a 2008 MacBook Pro, drove the whole suite with his own Python driver (`diag.py`, later `measure.py`), stored every raw sample as JSON, and built a browser chart (`chart.html`) to look at them.

## 4. His principles, in his words

Each item gives the principle, his words, the failure of naive measurement that it prevents, and what became of it in Swift.

**1. The noise is the environment's, not the benchmark's.**
"There are no unstable benchmarks. Our measurement process is fragile — easily susceptible to the whims of varying system load." (`analysis.html`.) And on the forum: "Based on all the data in the report, I'm very strongly convinced there are no noisy benchmarks in Swift Benchmarking Suite. All the noise is external, from the environment. The key to minimizing its impact is improving the robustness of measurement process by making it more resilient." (t/11490, post 16, 2018-08-22.)
Prevents: excluding benchmarks as "unstable" (137 of them) and fighting noise by brute force. Limit, which he accepted: the maintainer showed one class of "noisy" results to be a "100% reproducible performance difference caused by different instruction alignment within a code page" (post 19); he answered that he had meant "same benchmark having various stable typical values between independent runs" (post 20).

**2. Do not average; take raw samples.**
"When the operating system's scheduler interrupts our process in the middle of timing a benchmark, the reported sample time also includes the time it took to switch context to another process, its execution and switching back. ... The higher iteration counts are averaging over longer stretches of time, therefore including more of the accumulated error." And: "I think it is safe to conclude that averaging multiple samples together, i.e. measuring with num-iters > 1, serves no useful purpose in Swift Benchmark Suite, only precludes the separation of signal from the noise." (`analysis.html`.) On the folklore of running longer: "The brute-force "solution" of running long doesn't solve the quality problem, it only prolongs time to get the wrong answer." (t/11490, post 22.) In the driver: "It is executed with `--num-iters=1`, because we don't want to average the runtimes, we want raw data." (commit `a04edd1d4`, 2018-10-10.)
Prevents: a sample that silently contains other processes' time slices, and a statistic (the minimum of averages) that is "looking for an outlier there: a minimum of the means, not a typical value!"

**3. Keep a sample under the time slice; keep the history when the unit changes.**
"By making the run time small, it takes less time to gather enough samples and their quality is better. By staying well under the 10 millisecond time slice we get more pristine samples and the samples that were interrupted by context switching are easier to identify." (`corrective-measures.html`.) "On a contested machine, measuring a benchmark with runtime longer than 10ms will always by corrupted, because it includes the execution of a different process." (t/11490, post 26, 2019-05-16; he gives Linux's slice as 6 ms in post 16.) The Doctor's range became 20 to 1000 μs (`638f4f8e5`; "Warn about runtimes under 20 μs and flag 0 μs runtimes as errors", `2096151ee`). To shorten benchmarks without breaking Apple's long-term tracking, the legacy factor: "allows for linear modification of constants that unnecesarily inflate the base workload of benchmarks, while maintaining the continuity of log-term benchmark tracking" (`a7f832fb5`, 2018-11-01), applied suite-wide by about a dozen "Janitor Duty" pull requests so that benchmarks "execute in the 20–1000 μs range" (t/11490, post 26).
Prevents: samples that cannot avoid interruption, and a measurement change that invalidates every earlier number.

**4. Spend the budget on more samples, not longer ones.**
"When measuring with specified number of iterations (generally, `--num-iters=1` makes sense), automaticially determine the number of samples to take, so that the overall measurement duration comes close to `sample-time`. This is the same technique used to scale `num-iters` before, but for `num-samples`." (`67b489dcb`.) Calibration: "Collect 3 samples with num-iters=1 (empirically: 1st sample is an outlier, but by the 3rd sample it's usually in the ballpark of typical value) ... Use the minimum runtime to compute the number of samples ... Round the number of samples to the nearest power of two" (robust-microbench index, "Increased Measurement Frequency"); the power of two keeps the iteration count, and so the memory use, stable between runs (https://github.com/swiftlang/swift/pull/12415, PR conversation). The cap: "Lowered the default sample cap from 2k to 200. ... Swift benchmarks have pretty constant performance profile over time. It's more beneficial to get multiple independent measurements faster, than more samples from the same run." (`9d6f7ad16`.)
Prevents: a fixed iteration count that is too few for a fast benchmark and too many for a slow one, and time spent on redundant samples of one run.

**5. The noise is one-sided; trim the top, keep the minimum.**
"In our case, we are only concerned with outliers that increase our error, so we will keep the minimum and only use the top inner fence (TIF = Q3 + 1.5 * IQR), if it exceeds the maximum. All samples above this value will be considered outliers." (`exclude-outliers.html`.) Implemented as "Values that are higher than the top inner fence (TIF = Q3 + IQR * 1.5) are excluded from the sample." (`397c44747`.) On the location: "it is indeed true that the minimum is the most stable estimator under varying system load. Next best is Q1, followed by Median, etc. ... So the use of minimum as robust location estimator makes some sense." But for a benchmark whose rare low values sit 50 μs below Q1: "In this case, the minimum doesn't appear to be a robust estimator." His next idea was the mode (`detecting-changes.html`, "Future Directions"). In 2020 he tried to pick, per benchmark, the most stable of MIN, P05, P10, Q1 and the median by their variance across runs (`7c5cead10`), and reported: "Switching away from MIN as location estimate on these benchmarks did backfire tremendously." (https://github.com/swiftlang/swift/pull/26462, PR conversation, 2020-03-04.)
On the mean: "Due to the systemic measurement error introduced from preemptive multitasking, which has very long tail and is therefore nowhere near normally distributed, the mean and standard deviation are poor estimates of a location and spread for raw benchmark measurements when the system is even under moderate load." (`analysis.html`.)
Prevents: interference inflating the location; a symmetric outlier rule that would throw away the best samples.

**6. Look at the distribution, not a summary number.**
"The default benchmark result reports statistics of a normal distribution — mean and standard deviation. Unfortunately the samples from our benchmarks are *not normally distributed*. To get a better picture of the underlying probability distribution, this adds support for reporting quantiles." (`022e1111a`.) The delta format "highlights modes and is easily digestible, giving you the feel for the underlying probability distribution of the samples in the reported results" (`8b3b1f695`). His chart puts a box plot, a scatter of samples, a histogram, the sorted "runtimes" curve and a lag plot, "that checks whether a data set or time series is random or not", side by side, "guided by the NIST Engineering Statistics Handbook, the section on Exploratory Data Analysis" (robust-microbench). Suite-wide totals went: "Aggregating MIN, MAX and MEAN values for all executed benchmarks together (with microsecond precision!) has no statistical relevance." (`c7fc745ff`.) For a doubtful comparison, print the ventiles "to enable humans to reach informed decisions about these performance changes" (`ed5940edc`, unmerged).
Prevents: a single number hiding several modes, a long tail, or a drift.

**7. Independent runs beat more samples from one run.**
"Single one-second measurement, even when it collects thousands of individual samples, does not fully represent the measured benchmark in every case. Depending on the particular benchmark, there are various effects (caching, state of branch prediction) that can produce different typical values between a series of measurements. Therefore it is still important to conduct multiple independent runs of the benchmark." (`exclude-outliers.html`.) Observed: "Sometimes the later series reach a different stable performance level after few seconds of successive execution. This level can be better or worse." (robust-microbench, "Sampling Strategies".) The runs merge into one distribution: "The measurements from `i` independent executions are combined to form the final empirical distribution, which is reported in a five-number summary" (`a04edd1d4`), without letting quantile repetition bias it (`0d318b646`). How many re-test rounds the CI's smoke benchmark (`run_smoke_bench`) gives a suspected change before it reports it: "Multimodal benchmarks with significant delta between the modes can report false performance changes when we gather too few independent samples. This increases the minimal number of independent samples from 5 to 10." (`3f179f39e`, SR-9907, https://github.com/swiftlang/swift/issues/52313.) In 2020: "It is more important to gather samples from multiple independent runs to cover the possible variations in distribution." (`a06cb2cbd`), and of the false changes left: "So far, it looks like the anomalous results are "lucky" runs" (2020-03-02), "the lucky runs are just shifted in location and we keep comparing the MINs" (2020-03-03), so he would "detect and throw out such outlier runs" (https://github.com/swiftlang/swift/pull/26462, PR conversation).
Prevents: taking one run's level for the program's level.

**8. Watch the environment, and count only the benchmark's own share.**
"I noticed that it also reports the number of voluntary and involuntary context switches. So I have started to collect this measure as proxy for sample quality that reflects the load of the system, the amount of contention between competing processes. ... The number of ICS correlates with the variability of samples." (robust-microbench, "Monitoring the Environment".) Memory and load from inside the benchmark, as deltas: "This direct implementation using `rusage` in the `Benchmark_O` improves upon it by reporting the delta of the MAX_RSS before and after the benchmark execution, effectively excluding any overhead caused by the measurement infrastructure. Same is true for the system load indicators." (https://github.com/swiftlang/swift/pull/18124, its description.) The baseline of the infrastructure itself was measured by "running Benchmark_O with nonexistent test 50 times" (`memory-use.html`), and logging was made to cost the same with and without `--verbose` (`0bdd3ef27`). The log can carry "PAGES – number of memory pages used, ICS – number of involuntary context switches, YIELD – number of voluntary yields" (`5571b8335`).
Prevents: reading the harness's own cost, or a loaded machine, as the benchmark's.

**9. Be a nice process.**
"It pays off of to be a nice process and yield the processor at regular intervals, to prevent having measured samples corrupted by preemptive multitasking. When the scheduled time slice (10ms on Mac OS) is probably about to expire during the next measurement, we voluntarily yield and resume the measurement within a fresh scheduler quantum." (`b482a049c`, "Gentleman yields. Don't be a CPU hog!", https://github.com/swiftlang/swift/pull/19011.)
Prevents: the scheduler's forced switch landing inside a sample.

**10. Remove systematic error at the source; hold every benchmark to rules.**
"The setup overhead is a systematic measurement error, that can be detected and corrected for, when measuring with different num-iters", by `setup = (i * j * (ti - tj)) / (j - i)` from the minimums at i = 1 and j = 2 iterations; but "Rather than automatically correct for the setup overhead, I believe it is best to manually audit the benchmarks ... and reassess what should be measured and what should be moved to the setup function outside the main workload." (`exclude-setup-overhead.html`.) A worked case: a loop over `0...m*N` runs `m*N + 1` times, and "The extra iteration then manifests as a mysterious setup overhead!" (`3ff92efda`). This is what the brief's "measuring the empty loop" turns out to be in his work: he did not time an empty loop; he measured the fixed cost by differencing two iteration counts, fixed the benchmarks, flagged a 0 μs runtime as a workload the compiler removed ("use `blackHole` function if necessary"), and subtracted the harness's memory by a baseline. The rules became Benchmark Doctor (section 5).
Prevents: a constant cost that the averaging used to hide and that raw samples expose; benchmarks that measure nothing.

**11. Test the method under controlled load before trusting it.**
"Python's multiprocessing.Pool was used to control the amount of contention ... Series d had 3 processes and series e had 4 processes measuring concurrently running benchmarks competing for the 2 physical CPU cores. All this is meant to simulate the effect of varying system load, that is outside of our control. ... we have to design our measurement process to be resilient and robust in this environment." (robust-microbench, "Controlling the Load".) He also varied the order: ascending (10 Series), reversed (10R) and interleaved (12 Series) iteration counts, to see "if --num-iters is a causal factor".
Prevents: a method that only works on a calm machine. His 2017 summary of the goal: "we need to differentiate between normal variation between measured samples under "perfect" conditions and samples that are worse because of interference from other background processes." (t/6106, post 6.)

**12. Decide by statistics, not by a wet finger.**
Of the 5 % rule on minimums: "Note that this "change detection" is not based on any statistical test of significance. It doesn't even consider the variance of sample population. It's more like a wet finger in the wind…" He proposed the Mann-Whitney U-test (`corrective-measures.html`), noting that "by using just a few of these extreme samples, I don’t think we can make many claims about statistical significance of detected changes" (`detecting-changes.html`). Why all this matters, in his words: "Without proper measurements, we don't know where we stand and where we to go. ... We must have trust in the reported results." (t/18664, post 1.)

Of the brief's six candidates: many small samples over one long average, verified (2, 7); a one-sided noise model with the minimum or a low quantile, verified with his own caveats (5); scaling to a fixed wall budget, verified in a changed form: he stopped scaling the iteration count and scaled the sample count (4); measuring the empty loop, not as such (10); distribution over summary, verified (6); independent processes over in-process repetition, verified (7).

## 5. Benchmark Doctor: its checks, why, and its state today

`BenchmarkDoctor` is a class in `benchmark/scripts/Benchmark_Driver`, run by `Benchmark_Driver check` (https://github.com/swiftlang/swift/pull/18719, merged 2018-08-22). Its docstring: "Benchmarks that are part of Swift Benchmark Suite are required to follow a set of rules that ensure quality measurements." His forum summary: the rules ensure "robustness when varying execution parameters like num-iters and num-samples" (t/11490, post 23).

How it measures one benchmark (main, `measure`): three calibration samples at one iteration; the minimum gives the samples per second, rounded to a power of two and capped at 200; then ten separate runs of the benchmark binary, each a fresh `Benchmark_O` process of at most 200 samples, five at one iteration and then five at two (the five-and-five split of his 10R series, in the ascending order of his 10 series), each with `--memory`.

| rule | threshold on main | his reason | since |
|---|---|---|---|
| runtime in range | minimum (less setup) over 1000 μs: warning, over 10,000 μs: error; under 20 μs: warning; 0 μs: error | short samples avoid accumulated error and the time slice; "Getting the runtimes down is quite crucial to driving the noise out as well as to speeding up the whole measurement" (https://github.com/swiftlang/swift/pull/18719, PR conversation); 0 μs means the workload was optimised away | `7725c0096` (2,500 μs), `638f4f8e5` (1,000 μs), `2096151ee` (20 μs) |
| no setup overhead | over 5 % of the runtime, by 2 × (min at i=1 − min at i=2); not computed under 20 μs | a systematic error that one-iteration samples expose; "Even 1μs change in 20μs runtime is 5%" (`8a8a3ad6d`) | `06061976d` |
| reasonable setup time | `setUpFunction` over 200 ms | "Given the typical benchmark measurements will last about 1 second, it's reasonable to expect the setup to take at most 20% extra, on top of that: 200 ms." (`a24d0ff7a`) | 2018-10-15 |
| constant memory | min pages at i=1 and i=2 differ by more than max(their ranges, 15 pages): error; a range over 15 pages between independent runs: warning | a workload that grows with N is written wrong; 15 pages from "the 13 page variance observed in my initial report" (t/11490, post 23) | `f38e6df91` |
| naming | UpperCamelCase, at most 4 words, at most 40 characters | readable report tables | `ab16999e2` |

Its state on Swift's main today (`aa5b06267`, 2026-12-13), read in the code, not run:

- **Still there and wired in.** `Benchmark_Driver` still has `BenchmarkDoctor` and the `check` command, with the thresholds above. `run_smoke_bench`, the measuring script "currently used by CI bots" in his words of 2019 (t/11490, post 26), still calls `check_added` unless given `-skip-check-added`: it runs the Doctor on every benchmark a pull request adds and writes its "Benchmark Check Report" table into the comment file. The Doctor's unit tests (`TestBenchmarkDoctor` in `benchmark/scripts/test_Benchmark_Driver.py`) remain. The scripts are still maintained: the CI's owner fixed `run_smoke_bench` on 2024-08-05 (`2960f472a`) and merged a `Benchmark_Driver` fix on 2025-12-17 (`ed63ede90`). Whether swift-ci still invokes `run_smoke_bench` today cannot be seen from the repository: the CI configuration is not in it. The last public sign of the CI job is the maintainer's post of 2022-04-06 on where its `comment.md` appears (t/56563), and the curator's own question there of 2023-04-30, "How can I help to fix this?", unanswered.
- **One rule is inert.** "Reasonable setup time" reads `PerformanceTestResult.setup`, which on main returns 0 under "TODO: Implement this", since Tim Kientzle's "Overhaul Benchmarking pipeline to use complete sample data, not summaries" (`971a5d854`, 2022-10-12). The rule can no longer fire.
- **Retired around it, by the same overhaul.** The outlier fence (`exclude_outliers`) left `compare_perf_tests.py`, and `Benchmark_O` lost `--quantile` and `--delta` in favour of `--json`, which carries every raw sample. Its message states the principle in a form close to his: "Statistical summaries (averages, medians, etc) should as a rule be computed for immediate output and rarely if ever stored or used as input for other processing. Instead, aim to store and transfer raw data from which statistics can be recomputed as necessary." The comparison still uses the minimum of the merged samples, with "TODO: Use a T-Test or U-Test".
- **Kept from his work.** In `DriverUtils.swift`: one-iteration sampling scaled to `--sample-time`, `--min-samples`, the cap of 200, the yield before the 10 ms quantum, the legacy factor, and the `rusage` metadata (MAX_RSS, ICS, VCS, yields). In `run_smoke_bench`: short samples (`sample_time=0.0025`) and re-runs of suspected changes.

## 6. This project's measuring discipline today

- The records part, "Timings and citations" (`.claude/skills/fortress-repo/references/records.md:30-35`): run nothing else beside a timing you keep; name the machine (nproc, CPU lines, boot, load, JDK, `FORTRESS_THREADS`); compare only timings with the same CPU lines and boot; "Only a pair of timings taken in one run measures a difference." It names no statistic, no sample unit, no count of runs.
- The CC64 benchmark forms (`explorations/cc64-stress/REPORT.md`, section 6; F-511): a probe sweep picks 16 sweeps a pass compiled; each counter runs 2 to 400 passes for 40 or 45 s; the baseline is the median of passes from the fifth on, two runs pooled; the scatter of about ±10 % and run medians "up to 9 %" apart are left unexplained (not the collector, not steal); runs at `nice -n 19`.
- microGPT's steady step (F-508): "the fastest of steps 100 to 300 of a 300-step run, taken as the median of five rounds", each round its own JVM: already his method (a low location inside a run, the median over independent runs).
- The naive-costs probe (`explorations/perf-probes/naive-costs/REPORT.md`, section 5, "How the step was timed"): the minimum over steady steps, because "Time slices of other processes only add to a step, so the minimum stands for the step's own cost"; a gain is "the median, over the rounds, of the difference inside each round"; its `table.py` offers median, q1 or min. Also his method, found independently.
- `explorations/coordinator/tools/mg-run.sh` (header, lines 2-42): the walk checks' wall seconds against the last landing, and with `MG_BASE` one base-then-tree pair per program on one host, with "SLOWER" at twice the time. One pair is one draw from each side; the 2x threshold is far outside the noise, so the alarm is sound, but the printed ratio (such as x0.87) is not evidence of a 13 % change.
- F-234: a fresh JVM costs little to start, so running more processes is cheap; the cost of a CC64 process is its 2 to 3 s of JIT warm-up.

So the project already uses his method in two places (F-508, naive-costs) and not in the CC64 baseline, and the records part does not say which.

## 7. The CC64 scatter, read with his tools

### The data

The runs of `cc64-stress/REPORT.md` section 6 printed every pass; the series are reproduced in Appendix A. Machine of those runs: 4 CPUs, Intel Xeon @ 2.30 GHz, family 6, model 173, boot 2026-12-13 22:14:43, JDK 25.0.5.1, G1, `-Xmx4g -Xss64m`, `FORTRESS_THREADS=1`, `nice -n 19` (REPORT section 6, "Machine"). Every JVM of those runs printed `Picked up _JAVA_OPTIONS: -XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`: the container sets these options for every JVM. Quantiles are of type R-1 (the inverse empirical distribution, his choice in `a9f0ce433`); lag-1 is the sample autocorrelation of successive values; n_eff = n (1 − r) / (1 + r) is the count of independent samples that would carry the same information under first-order correlation r.

Runs 2 and 3, ms per 16-sweep pass, passes 5 onward:

| phase, run | n | min | p10 | q1 | median | q3 | p90 | max | sd/mean | lag-1 | n_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `while`, 2 | 39 | 760 | 775 | 794 | 877 | 978 | 1059 | 1179 | 0.121 | +0.60 | 9.9 |
| `while`, 3 | 40 | 720 | 770 | 813 | 914 | 952 | 994 | 1030 | 0.098 | +0.62 | 9.2 |
| tail-recursive, 2 | 73 | 454 | 463 | 476 | 509 | 545 | 563 | 643 | 0.083 | +0.50 | 24.4 |
| tail-recursive, 3 | 65 | 464 | 502 | 536 | 571 | 609 | 659 | 828 | 0.118 | +0.41 | 27.3 |
| stored, 2 | 21 | 1477 | 1487 | 1592 | 1659 | 1806 | 1891 | 1992 | 0.087 | +0.49 | 7.2 |
| stored, 3 | 25 | 1351 | 1367 | 1464 | 1537 | 1610 | 1648 | 1679 | 0.066 | +0.52 | 7.8 |

Run 4, with `-Xlog:gc` (left out of the baseline): `while` n 37, min 856, p10 874, median 955, lag-1 +0.26; tail-recursive n 75, min 416, p10 455, median 504, lag-1 +0.55.

Spread of each statistic between runs 2 and 3, (larger − smaller) / smaller:

| phase | min | p10 | q1 | median |
|---|---|---|---|---|
| `while` | 5.6 % | **0.6 %** | 2.4 % | 4.3 % |
| tail-recursive | **2.1 %** | 8.4 % | 12.4 % | 12.2 % |
| stored | 9.3 % | 8.8 % | 8.8 % | 7.9 % |

An earlier run of the same forms at one sweep a pass (REPORT section 6, "Decisions": "passes of 55 ms plus or minus 10 to 20%"; called run 1 here) gives single sweeps as samples, from sweep 50 on:

| phase | n | min | p10 | median | p90 | max | sd/mean | lag-1 | lag-5 | lag-16 | above Q3 + 1.5 IQR | 16-sweep sums: sd/mean | same if sweeps were independent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `while` | 273 | 50.6 | 54.3 | 61.1 | 66.4 | 83.3 | 0.087 | +0.62 | +0.41 | +0.02 | 6 (2.2 %) | 0.057 | 0.022 |
| tail-recursive | 350 | 25.5 | 28.6 | 32.0 | 35.2 | 48.1 | 0.091 | +0.46 | +0.24 | +0.11 | 9 (2.6 %) | 0.053 | 0.023 |
| stored | 143 | 72.2 | 77.6 | 94.0 | 108.4 | 139.1 | 0.129 | +0.35 | +0.23 | 0.00 | 4 (2.8 %) | 0.061 | 0.032 |

The medians of successive 40-sweep windows of run 1's `while` counter: 62.9, 57.6, 61.6, 59.8, 55.1, 62.7 ms.

### What it is not

- **Not preemption, the noise his method was built against.** The `vmstat 5` log beside run 4 (the only run with such a log) shows `us` 25 to 27 % and `id` 73 to 74 % on 4 CPUs in every line after the first, `st` 0: one core busy, three idle (REPORT section 6 states the summary, "st 0 throughout, with one core busy"). With idle cores a runnable thread seldom waits for one. And single sweeps above his top fence are only 2 to 3 %: interruptions exist but are few.
- **Not the collector's sizing.** Run 4's collector log: from 1.8 s on, the committed heap stays at 990 MB, every young collection starts at 597 MB, and collections run at a steady 49 to 58 per 5-second window (866 in all, about 1.5 % of the time per the REPORT). Nothing in the heap changes on the timescale of the drift.
- **Not a JIT settling slowly.** The levels go down and up again (run 2's `while` counter: 806, 807, 958, 1074, 1059, ..., 783, 820, ..., 760, 772, 779, 912), which a monotone warm-up does not do.

### What it is

Slow drift, with a recurring fast floor, plus whole-run shifts:

- Successive samples are correlated over about 5 to 16 sweeps (0.3 to 1 s) at the sweep level, and successive passes still correlate at +0.4 to +0.6. So the passes are not independent samples: one run of 40 passes carries about 10 independent samples' worth of evidence (the `while` counter), 25 for the tail-recursive counter, 7 or 8 for the stored form.
- Averaging 16 sweeps into a pass removes little: the pass scatter is 5 to 6 % where independent sweeps would leave 2 to 3 %.
- The floor recurs: run 2's tail-recursive counter sits at 454 to 479 ms for stretches of five to seven passes, three times; run 3's at 464 to 471 for four passes. That is why a low quantile was stable for the arithmetic counters.
- Whole runs shift: the stored form's run 3 is lower than run 2 at every quantile, by 8 to 9 %; the tail-recursive counter's run 3 is higher above its minimum by 8 to 12 %. For the tail-recursive counter the drift alone does not explain this: with n_eff about 25 and sd/mean about 0.10, a run's median is uncertain by about 2.5 % (1.25 sd/mean / sqrt(n_eff)), so two medians 12 % apart are about three and a half standard errors of their difference apart. For the `while` counter the 4.3 % between medians is within what the drift alone gives (each median about ±4 %).

His nearest observations: "a different stable performance level after few seconds of successive execution. This level can be better or worse", which he saw in "the 3rd—6th series measured", that is, across successive one-second processes, not within one process as the drift here is; and "lucky" runs "just shifted in location" between runs.

### The brief's questions, answered under his lens

- **Is the median of 16-sweep passes the wrong statistic?** Yes. The noise is not mainly one-sided preemption, but the fastest state recurs, so a low quantile (p10, or the minimum) picks the same state in each run where the median picks a different mixture of states. Measured: p10 of the `while` counter 0.6 % apart between runs against 4.3 % for the median; the minimum of the tail-recursive counter 2.1 % against 12.2 %. It does not help the stored form, whose whole run shifted. His own experience says to keep a low location: moving away from the minimum "did backfire tremendously".
- **Are the passes too long or too few?** Too long to show anything, and the runs too few. A 16-sweep pass hides the drift's structure and buys little stability; two runs cannot separate a whole-run shift from the program's level. His change from 5 to 10 (`3f179f39e`) gives no count for this: it is the patience of the smoke benchmark's re-test loop for suspected changes (see the correction at the end); the case for more runs here rests on the whole-run shifts measured above.
- **Should the forms report a distribution?** Yes: per run the five-number summary with p10 and p90, the lag-1, and the count above the top fence; that table above is what such a report looks like, and it is what showed the drift.
- **Should separate JVM processes replace in-process pass pooling?** Yes, and more so on the JVM than in Swift: each JVM process makes its own JIT decisions and code and heap layout, the per-process analogue of the code-alignment effect the Swift maintainer found. The JVM's standard harness, JMH, forks several JVMs per benchmark by default for this reason. Within a process, keep many single-sweep samples and take the p10; across processes, take the median of the per-process p10s.
- **What would detect the source?** Not the instruments used so far. The next subsection gives the candidates and the test that separates each.

### What would find the source

Whatever drives the drift is slow and invisible to `vmstat` and to steal time. In his terms, the sample-quality proxy is missing. This guest cannot see the host: `dmesg` says "Performance Events: unsupported CPU family 6 model 173 no PMU driver, software events only." (read on this session's boot, 2026-12-14 07:04:07, the same CPU lines), the only MSR events are `tsc` and `smi` (no `aperf`/`mperf`), and there is no `cpufreq` directory. Steal counts only time when the vCPU was descheduled, not time when it ran slower. The candidates, each with the test that separates it:

| candidate | test |
|---|---|
| the benchmark thread descheduled by other work | its run-queue wait per sweep: the second field of `/proc/<pid>/task/<tid>/schedstat`, read by a sampler; his involuntary-context-switch proxy, in time units. Little wait while sweeps slow means the cause is elsewhere. |
| the host slowing the core (frequency, other VMs' cache and memory traffic; the guest reports one shared 504 MiB L3) | a canary: a fixed, allocation-free loop in a separate process on another vCPU, timing chunks of about 10 ms with `CLOCK_MONOTONIC` stamps. If the canary slows when the sweeps slow, the machine is the cause. |
| the JVM's own state (JIT recompilation or deoptimisation, safepoints, allocation locality) | a JFR recording with compilation, deoptimisation, safepoint, GC and thread-CPU events, set against per-sweep stamps; or the same with `-Xlog:jit+compilation`. A level change at a recompilation points here. |
| other agents' work on the other three vCPUs (shared memory bandwidth) | `vmstat 1` and per-process CPU from `/proc/stat` beside the run, and his controlled-load experiment: 0, 1, 2 and 3 busy loops on the other vCPUs, to see how far each statistic moves. |

Per-sweep stamps make all four line up: the forms already call `nanoTime()`, and on Linux both the JVM's `nanoTime` and Python's `time.monotonic_ns()` are expected to read `CLOCK_MONOTONIC` (to check once by printing both at a marker).

## 8. Each principle on a JIT-compiled JVM in a shared container

| his principle | transfers? | what it becomes here |
|---|---|---|
| 1. the environment's noise | in part | Within a settled JVM, yes. But each JVM process is its own environment (JIT choices, code and heap layout), so a process is a random draw of the program's level, not noise around it. |
| 2. raw samples, no averaging | yes | One sample is one sweep (34 to 100 ms), not 16. Timing calls stay outside the hot loops, so that the compiled code is the same. A collector pause then falls in one sample as a top outlier instead of being smeared across a pass. |
| 3. under the time slice; legacy factor | in part | A sweep cannot get under a millisecond without changing the benchmark, and preemption is weak here with idle cores. A per-row sample (about 0.1 to 0.4 ms) would meet the rule if per-sweep samples still hide the structure. The legacy factor's point carries: report ms per sweep, as F-511 does, so that earlier baselines stay comparable when the sample unit changes. |
| 4. count scaled to the budget | yes, with warm-up | Keep the time budget; let it, not a 400-pass cap, end the run. Warm-up must be cut, which Swift never needed: a stated count (50 sweeps, about 3 s, past the "2 to 3 passes" of REPORT section 6) or until the running minimum stops falling, reported with the result. The probe sweep is his three-sample calibration. |
| 5. one-sided noise, low location | in part | Preemption and collector pauses only add time, so inside a process the location is a low quantile (p10; the minimum is sensitive to one lucky sweep). The JVM adds two-sided states (a recompilation can make a process faster or slower) and whole-run shifts, so across processes take the median of the per-process p10s, never the minimum of the minimums: that is his "lucky run" lesson. |
| 6. the distribution | yes | Per process: five-number summary, p10, p90, top-fence count, lag-1, and his delta-encoded ventiles to show modes. Keep the raw sample lines, as Swift now does with `--json`. |
| 7. independent runs | yes, and more so | More JVM processes per measurement, each shorter (about 10 s measured after warm-up) instead of two of 40 s; ten of them take the same machine time. The count is this report's, not his: his runs were processes of about a second, and his 5 to 10 is a re-test patience, not a floor (see the correction at the end). Starting a JVM is cheap (F-234); the warm-up is the cost. |
| 8. watch the environment | yes, other instruments | His ICS becomes the thread's run-queue wait (`schedstat`); his memory delta becomes bytes allocated per sweep (JFR's thread allocation statistics, or the collector log's arithmetic); add `vmstat 1`, the load at start and end, the JFR event log, and the JVM options in effect, `_JAVA_OPTIONS` included. |
| 9. yield before the slice ends | no | Fortress has no yield, and preemption is not the problem on idle cores. The related lever is priority: at `nice -n 19` the benchmark gives way to every other agent's work whenever cores are busy, which is kind to the others and bad for the measurement (in his thread, one reply recommended raising the priority instead). The curator's to weigh (section "Questions"). |
| 10. Benchmark Doctor | yes, several rules | Below. |
| 11. controlled load | yes | The a-to-e experiment, here: 0 to 3 busy loops on the other vCPUs, a few minutes each, to see which statistic stays put. |
| 12. statistics for a change | yes | Compare two trees by interleaved processes (A B B A ...), at least five pairs, and report the paired differences of the per-process p10 with their range; naive-costs already reports "the median, over the rounds, of the difference inside each round". A rank test such as Mann-Whitney fits once there are 10 values a side. **Note of 2026-12-14:** "at least five pairs" and "10 values a side" are fixed counts; by the correction's principle (the correction sections at the end), counts and test units are decided by statistics at the design review, never fixed in advance. |

Benchmark Doctor's rules here, and whether each would have caught or explained the scatter:

| Doctor rule | on the JVM, in this container | would it have caught or explained the ±10 %? |
|---|---|---|
| runtime range (raw short samples) | the sample is one sweep; its spirit forbids the 16-sweep pass | yes: per-sweep samples are what show the lag-1 and the recurring floor (section 7); it would have explained the scatter as drift rather than noise |
| its protocol: 10 separate runs at two sample sizes | 10 JVM processes, half at 1-sweep and half at 2-sweep samples | yes: it exposes whole-run shifts (the stored form's 8 to 9 %), and its two sizes measure any fixed per-sample cost |
| setup overhead by differencing (2 × (min at 1 − min at 2)) | the check that shortening the sample adds no per-sample cost: the minimum of 1-sweep samples against half the minimum of 2-sweep samples | no; it guards the change of unit, not the scatter |
| setup time at most 20 % of the measurement | the JIT warm-up against the measured time (about 3 s against 40 s now) | no; it bounds the cost of more processes |
| constant memory; range between independent runs | allocation per sweep constant, and the same across processes; heap committed stable after warm-up | it rules out a heap explanation: run 4's committed heap is fixed from 1.8 s. A run-to-run allocation difference would flag a different compiled program |
| naming | not applicable | no |
| his ICS metadata | the thread's run-queue wait | it would say whether descheduling plays a part; `vmstat` suggests not |

No rule of the Doctor sees a slowdown of the host itself; that needs the canary.

## 9. Proposals, smallest first (the report's, none decided)

1. **State the CC64 baseline's spread from the data already taken.** No run. Beside the pooled medians, give per-run p10 and minimum, the lag-1, and the between-run spreads of section 7; and correct F-511's "the medians of separate runs differ by up to 9 %": that holds for the `while` counter, while the tail-recursive counter's two default runs differ by 12 % (509 and 571 ms, REPORT section 6's own table). Size: a few lines in F-511 and REPORT section 6, by whoever keeps the record.
2. **Print every sweep in the CC64 forms.** In each timed pass's `for sw <- seq(0#sweeps)` loop (`CC64MandelbrotBench.fss` lines 87 and 102, `CC64MandelbrotStoredBench.fss` line 72), take `nanoTime()` after each sweep and print `<counter> sweep <i>: <us> us at <ns>`; keep the pass lines and the budget, so that old parsers and the walk check still work. A `println` every 34 to 100 ms costs far less than 0.1 % of a sweep. Size: about 8 lines in two files, then one re-measure (a timing that needs a quiet machine).
3. **A shared statistics script**, `explorations/perf-probes/bench-stats.py`: reads lines of the form `<label> (pass|sweep|step) <i>: <us> us [at <ns>]` from one or more run files; drops a stated warm-up count; prints per run n, min, p05, p10, q1, median, q3, p90, max, the count above Q3 + 1.5 IQR, lag-1, n_eff, and the delta-encoded ventiles; across runs, the median of the per-run p10s and their range. naive-costs' `table.py`, F-508's step tables and the CC64 forms could all read through it. Size: about 80 lines, no run.
4. **The process protocol.** A baseline or a comparison is at least 10 JVM processes per counter (a fixed count of this report's own; `3f179f39e` does not support it, see the correction at the end), each about 10 s measured after 50 warm-up sweeps; a comparison interleaves the two trees process by process (A B B A ...). Location: median over processes of the per-process p10; spread: the range of the per-process p10s; a difference: the paired differences and their range. Size: about 30 lines of shell; the same machine time as two 40 s runs.
5. **An environment sidecar** for every kept timing: `vmstat 1` to a file, the load at start and end, the JVM options in effect (`_JAVA_OPTIONS` and `JAVA_FLAGS`; `mg-run.sh` unsets `JAVA_TOOL_OPTIONS` but not `_JAVA_OPTIONS`), and a 100 ms sampler of the benchmark thread's `schedstat`. Size: about 30 lines.
6. **The interference probe** (one session, the machine otherwise idle): the CC64 forms with per-sweep stamps, beside the canary on another vCPU, the `schedstat` sampler and a JFR recording; then the controlled-load series with 0 to 3 busy loops. It answers which of section 7's candidates drives the drift. Size: about 150 lines of scripts and 30 to 45 minutes of exclusive machine time.
7. **A second, noise-free metric for the unboxing work: bytes allocated per sweep.** Time cannot be made noise-free in this guest, but allocation can be counted exactly, and it is the very thing the unboxing work (P-17, P-192) removes. From run 4's collector log, the arithmetic form allocates about 75 bytes per orbit step today (506,738 MiB collected over 1,953 sweeps of 3,610,246 steps, both counters together). JFR's per-thread allocation statistics would give it per sweep and per counter. Size: a JFR option and a few lines in the script of proposal 3.
8. **Rules for the records part** (proposals only; the skill changes by its own method):
   - A kept timing names its sample unit (one sweep, one step), the warm-up dropped, the number of JVM processes, and its location and spread; proposed: the per-process p10, then the median and range over processes.
   - A timing reports its distribution: per process, the five-number summary, p10 and p90; and the lag-1 of its sample series. A lag-1 well above zero means the count of samples overstates the evidence.
   - A difference between two trees is measured on interleaved processes, at least five pairs, and reported as the paired differences with their range. (This refines "Only a pair of timings taken in one run measures a difference.") **Note of 2026-12-14:** "at least five pairs" is a fixed count; by the correction's principle (the correction sections at the end), counts and test units are decided by statistics at the design review, never fixed in advance.
   - The machine line names the JVM options in effect, `_JAVA_OPTIONS` included.
   - "Run nothing else beside it" cannot be enforced on a shared container; record what ran beside (`vmstat 1`, load), and prefer a statistic that tolerates it.
   - **Note of 2026-12-14:** the curator struck timing rules for workers on 2026-12-14 at 16:40 UTC ("I don't want rules for benchmarking for workers. We'll design a benchmark suite later-ish."); these candidate rules wait as the later design's input.
9. **A shared measurement convention under `explorations/perf-probes/`**: yes, as a convention, not a framework: the line format of proposal 2, the script of proposal 3, a small run wrapper for proposals 4 and 5, and a one-page note of the rules of proposal 8, so that every probe measures alike. Size: about 250 lines in all. Whether to build it is the curator's.

## Defects

None in this tree. One defect in Swift's tree, read in the code and not run there ("no run shows it"): Benchmark Doctor's "reasonable setup time" rule cannot fire on main, because `PerformanceTestResult.setup` returns 0 under "TODO: Implement this" (`benchmark/scripts/compare_perf_tests.py`, since `971a5d854`).

## Sentences of the specification made false

None.

## Decisions

- **No new timing was taken.** The brief allows changes only to this report and the INDEX, and the machine was busy (`/proc/loadavg` 9.41 5.11 2.38 when checked), so no timing taken now could be kept. The diagnosis uses the per-pass output of the CC64 runs already taken; those files were scratch, so the series are copied into Appendix A, where the analysis can be redone from committed text.
- **Quotes from commits are exact; quotes from pull-request conversations are marked.** Commit messages were read from a clone; conversations only through a web fetch that returns quoted passages. No decision of the curator covers this.
- **He is named by his handle only.** The brief names him; his public work carries the handle `palimondo`.
- **Statistics as he defined them**: R-1 quantiles (`a9f0ce433`), his top fence for outliers; the warm-up cut at pass 5 as the CC64 report did, and at sweep 50 for the one-sweep run (about the 35 to 50 sweeps REPORT section 6 gives for the JIT to settle).
- **Benchmark Doctor's state** is judged from the code on main and the dated commits, not from the CI's configuration, which is not public in the repository.

## Points to report

The brief's points: his principles with his quoted words and sources (sections 1, 4); the mapping (section 8); the proposals (section 9); the coordinator's added points, Benchmark Doctor's checks, why, which transfer, and whether Swift still uses it (sections 5 and 8); the standing items (this section and those around it).

## For FACTS

- **The CC64 benchmark forms' compiled passes are serially correlated, so the scatter is slow drift, not independent noise.** In runs 2 and 3 of `cc64-stress/REPORT.md` section 6, the lag-1 autocorrelation of the 16-sweep passes from pass 5 on is +0.60 and +0.62 (`while` counter), +0.50 and +0.41 (tail-recursive), +0.49 and +0.52 (stored); in a one-sweep-a-pass run of the same forms it is +0.62, +0.46 and +0.35 per sweep, and 16-sweep sums of those sweeps keep a sd/mean of 0.057, 0.053 and 0.061, where independent sweeps would give 0.022, 0.023 and 0.032. Limits: four runs on one boot (2026-12-13 22:14:43, Xeon @ 2.30 GHz, family 6, model 173, JDK 25.0.5.1, G1, `FORTRESS_THREADS=1`, `nice -n 19`); the cause is not found. What a later worker would get wrong: treating passes as independent samples, so that 40 passes look like 40 samples where they carry about 10. Evidence: the series in Appendix A of this report and the commands of Appendix B; measured, the per-pass output of those runs. Detail: this report, section 7.
- **The CC64 baseline's medians differ between runs by up to 12 %, not 9 %.** F-511 says "the medians of separate runs differ by up to 9 %"; that holds for the `while` counter (877, 914 and 955 ms); the tail-recursive counter's two default runs give 509 and 571 ms, 12 % apart (REPORT section 6, its table's last column). F-511 is wrong on this point. Evidence: the REPORT's own table. Detail: this report, section 7.
- **This container's guest sees no hardware counter and no frequency.** `dmesg` prints "Performance Events: unsupported CPU family 6 model 173 no PMU driver, software events only."; `/sys/bus/event_source/devices/msr/events/` holds only `smi` and `tsc`; there is no `/sys/devices/system/cpu/cpu0/cpufreq`. So instruction counts, `aperf`/`mperf` and the core frequency cannot be read, and a host slowdown is visible only by timing a known workload. Limits: read on the boot of 2026-12-14 07:04:07, same CPU lines; a container on other hardware may differ. What a later worker would get wrong: planning `perf stat` or an instruction-count metric. Evidence: those commands. Detail: this report, section 7, "What would find the source".
- **Every JVM in this container picks up `_JAVA_OPTIONS=-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`** from the environment, and prints "Picked up _JAVA_OPTIONS" first; `mg-run.sh` and `naive-costs/run.sh` unset `JAVA_TOOL_OPTIONS` but not this. Limits: harmless to the programs measured so far (it disables two Base64 intrinsics) as far as read; no run compares with it unset. What a later worker would get wrong: a machine line that omits a JVM flag in effect. Evidence: `echo $_JAVA_OPTIONS`, and the first line of each CC64 run's output. Detail: this report, section 7, "The data".

## Commands

- A commits-only clone of a large public repository, to read its commit messages: `git clone --bare --filter=tree:0 --single-branch --branch main --shallow-since=2017-03-01 https://github.com/swiftlang/swift swift.git` (77 MB, 165,919 commits); an author's commits: `git log --author='<address>' --format='%h %ad %s%n%b'`. Do not use a path filter on such a clone: it fetches trees one by one.
- An unmerged pull request's commits: `git fetch --filter=tree:0 origin pull/26462/head:refs/pr/26462`, then `git log main..refs/pr/26462`.
- A Swift Forums thread with every post: `curl -sS 'https://forums.swift.org/t/<id>.json?print=true'`, posts under `post_stream.posts[].cooked`.
- A file of the Swift tree at a tag: `https://raw.githubusercontent.com/swiftlang/swift/<tag-or-branch>/<path>`.
- The statistics of section 7: Appendix B.

## Rules for the skills

**Note of 2026-12-14:** the curator struck timing rules for workers on 2026-12-14 at 16:40 UTC ("I don't want rules for benchmarking for workers. We'll design a benchmark suite later-ish."); the candidate timing rules below (the lag-1 and `_JAVA_OPTIONS` ones) wait as the later design's input.

- In this container, `gh api` refuses repositories outside the session ("GitHub access to this repository is not enabled for this session"), and the proxy refuses `curl` of github.com pages for them. A public repository still reads by `git clone` or `git fetch` over https, by raw.githubusercontent.com, and by a web fetch of its pages. Evidence: the refusals and the successful clones above.
- Before treating repeated in-process timings as samples, compute their lag-1 autocorrelation: the CC64 passes show +0.4 to +0.6, so their count overstates the evidence (For FACTS, first item).
- Name `_JAVA_OPTIONS` in a timing's machine line (For FACTS, last item).

## Questions for the curator

- **Decision not taken: the statistic of a kept timing.** (a) The pooled median of in-process passes (the CC64 baseline now); (b) per JVM process a low quantile, then the median over at least 10 processes (his low location and independent runs adapted; the count of 10 is this report's, see the correction at the end; F-508 and naive-costs already close to it); (c) the minimum. Evidence: section 7's spreads and section 4, item 5. Acted on: none.
- **Decision not taken: the sample unit of the CC64 forms.** (a) 16-sweep passes (now); (b) one sweep, with a stamp (proposal 2); (c) one grid row. Evidence: section 7. Acted on: none.
- **Decision not taken: priority of timed runs.** (a) `nice -n 19`, kind to other agents (now); (b) normal priority for a kept timing, at the others' expense. Evidence: section 8, item 9; no measurement compares them. Acted on: none.
- **Decision not taken: a shared measurement convention** under `explorations/perf-probes/` (proposal 9), and the records-part rules of proposal 8. Acted on: none.
- **Decision not taken: when to run the interference probe** (proposal 6): before the unboxing slices are measured against the boxed baseline, or after. Evidence: section 7. Acted on: none.

## Appendix A. The pass and sweep series

Runs 2 and 3 of `cc64-stress/REPORT.md` section 6, ms per 16-sweep pass from pass 0, rounded (the analysis drops passes 0 to 4):

    run 2 while:           1314 1060 915 882 840 806 807 958 1074 1059 978 989 1068 1006 1179 1050 877 783 820 944 948 975 953 960 843 774 823 827 1019 819 791 783 958 985 794 775 840 782 760 772 779 912 926 856
    run 2 tail-recursive:  546 516 468 468 506 502 519 580 552 505 462 545 563 562 558 617 541 478 514 548 575 484 469 555 467 476 478 463 479 528 560 519 480 498 507 521 501 511 505 505 542 509 503 502 479 461 463 473 461 454 513 509 471 466 574 643 534 518 533 540 556 560 559 553 509 534 525 526 468 475 474 468 459 462 461 597 593 533
    run 2 stored:          2448 1987 1835 1939 1700 1891 1806 1880 1729 1992 1894 1582 1840 1659 1632 1592 1598 1565 1477 1485 1487 1758 1709 1637 1642 1680
    run 3 while:           1284 1029 903 757 765 874 748 818 941 952 1020 951 921 744 770 720 897 914 924 1030 987 946 824 813 801 815 942 973 994 985 941 960 997 964 914 811 772 777 785 862 813 869 934 899 1011
    run 3 tail-recursive:  626 572 580 570 554 571 584 572 522 632 580 609 708 643 582 582 598 613 582 503 464 469 469 471 522 622 595 526 582 828 547 559 554 659 578 584 586 567 561 573 563 554 572 606 529 682 665 647 770 649 551 490 499 502 563 569 643 655 632 558 562 670 556 519 509 502 558 571 536 509
    run 3 stored:          2099 1441 1353 1453 1393 1460 1393 1367 1596 1398 1351 1357 1526 1676 1622 1632 1593 1636 1648 1537 1515 1679 1604 1610 1594 1464 1529 1530 1561 1493

(The rounding to whole ms moves a few values by 1 ms against section 7's tables, which were computed from the printed microseconds.)

Run 1, one sweep a pass, ms per sweep from sweep 0 (the analysis drops sweeps 0 to 49):

    run 1 while: 247.0 155.3 62.0 64.9 57.9 150.3 100.8 55.7 57.0 55.6 55.8 54.9 56.6 55.4 54.0 56.1 54.2 53.9 53.3 56.4 57.3 59.5 56.8 61.2 59.5 57.5
    55.7 54.6 54.5 53.3 54.4 59.2 62.7 60.3 60.5 61.4 60.0 62.5 64.9 67.5 59.3 60.4 66.5 63.1 62.7 65.8 62.9 61.6 62.8 61.9 60.9 63.0 61.3 60.8 60.4 63.1
    63.2 63.8 63.5 62.4 64.5 62.7 64.3 64.0 64.0 60.2 62.0 64.2 60.0 61.7 63.5 66.4 63.4 63.0 66.0 62.4 63.7 64.8 67.0 63.7 62.9 56.2 73.1 56.5 56.9 56.6
    53.5 54.4 52.9 54.3 51.2 51.7 52.3 50.6 53.1 52.2 52.7 54.3 56.4 54.6 56.8 54.8 55.1 53.7 51.1 54.9 58.4 62.7 51.0 53.7 53.2 52.3 63.8 60.2 60.7 60.3
    60.3 62.3 66.7 69.4 69.4 66.4 60.9 60.9 63.6 63.4 61.2 61.1 63.2 60.1 54.4 57.5 63.3 60.4 62.0 62.9 64.1 59.8 61.1 61.9 59.7 61.9 62.7 59.2 59.6 60.7
    60.5 58.4 59.8 61.8 61.6 58.7 60.8 60.7 58.5 59.3 61.2 67.1 63.6 65.4 68.3 63.5 61.6 62.0 59.7 62.5 62.9 63.8 63.0 64.4 70.4 63.8 60.6 61.8 61.4 67.2
    63.4 63.1 61.6 62.5 64.8 61.3 58.3 57.8 60.7 59.4 54.9 55.3 57.6 58.7 60.3 62.1 63.8 56.3 54.2 54.7 54.5 53.1 56.3 56.2 60.4 61.6 60.4 57.7 58.2 55.4
    57.3 56.4 58.4 63.4 59.4 55.0 53.4 54.8 54.3 52.8 54.0 54.1 54.3 52.5 54.6 56.0 55.0 53.1 53.7 56.1 53.7 73.7 62.4 66.1 53.3 54.4 55.9 55.7 56.4 58.4
    58.0 52.0 56.1 54.8 55.2 56.1 55.0 55.5 54.8 56.3 60.7 62.0 69.1 63.4 64.6 61.6 65.2 66.3 64.5 63.7 76.1 68.6 65.5 66.8 66.2 77.3 63.6 75.3 72.0 58.7
    58.7 79.7 61.6 55.1 55.2 55.1 57.7 58.1 59.5 58.1 59.0 56.7 57.7 59.6 57.9 59.3 65.6 62.7 62.4 65.1 62.5 63.1 62.6 83.3 75.7 61.7 64.0 63.8 63.5 65.6
    61.9 60.7 61.2 63.8 68.9 65.6 65.9 67.3 66.4 60.8 62.3 62.4 64.5 61.4 61.0 64.2 62.6 64.5 71.6 63.5 62.6 67.1 66.9 65.9 65.0 62.4 73.1
    run 1 tail-recursive: 80.3 38.0 34.9 33.0 33.9 33.7 33.1 35.0 32.3 38.2 40.1 38.9 36.0 37.1 33.5 33.1 39.1 34.2 34.9 32.6 33.0 33.8 32.1 32.6 33.2
    31.8 32.5 34.1 32.2 32.4 33.8 32.2 32.3 33.8 34.0 34.8 32.4 33.5 35.5 33.7 32.4 33.8 31.3 31.8 35.5 32.0 33.5 40.9 33.1 28.5 45.9 34.2 35.8 35.8 34.6
    33.7 33.9 28.8 30.2 29.2 30.3 33.9 34.5 33.2 31.8 29.2 28.9 30.6 28.8 30.5 29.1 31.9 31.6 28.5 29.5 31.2 31.2 30.3 34.9 30.9 32.8 32.6 32.4 31.5 32.5
    29.7 32.9 31.0 31.2 33.5 28.8 28.7 31.5 29.1 27.8 31.9 30.9 29.5 31.4 29.2 30.4 30.6 30.4 31.2 30.4 29.3 33.9 33.3 32.9 33.8 31.8 31.8 33.4 32.4 32.6
    31.8 30.7 35.2 34.0 32.2 33.9 28.1 33.5 35.2 32.9 33.2 36.2 33.4 30.9 33.3 30.6 31.7 34.5 32.5 33.2 34.0 31.7 34.7 33.6 32.4 35.4 32.5 31.3 34.8 31.8
    31.5 33.9 38.0 30.4 30.5 28.6 27.7 29.7 27.5 32.8 34.5 33.1 33.9 33.8 26.5 29.0 27.6 28.4 30.0 29.1 28.8 30.4 30.0 30.4 32.2 30.1 31.8 28.7 29.4 29.0
    28.3 27.0 28.8 27.4 26.8 28.8 25.8 27.3 28.0 26.1 26.9 25.5 26.0 48.1 28.5 28.6 30.8 29.4 29.2 30.3 29.0 28.7 31.5 29.0 28.6 32.1 29.5 30.3 26.2 26.3
    31.8 30.4 35.2 39.6 34.0 31.9 35.9 34.7 43.3 31.7 30.4 30.6 30.2 29.4 32.8 31.8 32.8 36.3 33.0 32.9 33.9 32.0 32.3 34.1 31.8 31.6 35.3 33.1 33.2 36.6
    39.4 33.2 32.3 32.5 33.6 34.4 32.7 34.8 33.4 33.6 35.0 34.5 34.3 34.4 32.7 34.5 35.0 33.3 34.6 32.9 36.8 40.5 34.0 33.9 35.7 34.2 38.4 39.7 33.4 32.1
    35.2 34.4 33.5 34.6 35.4 36.1 33.2 32.8 34.8 32.1 32.7 34.0 32.2 31.6 34.6 32.2 33.0 35.5 32.4 34.0 35.7 33.8 36.6 36.3 32.1 36.5 33.1 32.6 33.7 31.3
    31.0 33.4 31.7 30.8 32.1 31.3 32.0 33.5 30.6 32.7 30.9 30.7 33.2 30.4 31.0 32.3 30.9 32.5 33.2 30.5 32.5 34.8 32.7 32.8 36.0 32.4 32.9 32.0 34.7 35.1
    37.2 32.3 33.8 31.0 33.3 33.4 31.1 31.5 34.3 31.9 32.3 35.4 37.4 40.5 39.4 35.9 31.6 28.9 28.5 30.2 27.7 28.2 32.5 30.8 31.5 32.2 29.9 30.4 33.1 31.3
    34.4 31.1 27.8 29.9 27.5 28.2 30.2 30.1 29.7 29.1 28.1 27.8 29.3 28.2 28.0 30.4 28.6 32.2 29.9 29.4 29.8 27.0 31.8 31.6 29.9 30.7 32.9 30.7 31.7 33.3
    30.8 31.6 32.4 31.6 33.6 32.2 32.4 34.4 31.6 31.5 33.6 31.8 31.2 32.7 31.9
    run 1 stored: 971.6 149.8 130.3 269.8 155.6 107.7 93.4 108.6 109.6 101.4 241.7 176.3 108.9 90.9 107.4 96.4 107.9 91.1 106.4 97.7 91.9 165.1 95.2 116.4
    108.8 106.9 94.7 98.9 113.5 94.0 107.7 98.2 105.9 94.4 93.7 103.2 91.1 105.8 90.5 103.7 91.8 88.6 102.8 88.7 105.8 92.2 105.0 90.9 93.5 102.5 91.9
    100.2 91.2 99.6 90.7 89.8 139.1 89.5 102.1 101.8 113.9 101.4 94.3 106.7 89.5 109.2 99.1 94.2 102.2 93.9 97.8 93.5 79.3 84.3 75.2 85.9 80.9 78.8 84.2
    74.0 88.4 74.9 77.1 84.6 74.9 96.4 90.6 90.3 133.7 89.5 95.3 75.7 72.2 80.5 74.3 82.8 75.1 75.3 95.3 97.7 96.5 108.6 93.3 95.0 77.6 77.0 84.9 76.3
    88.8 82.4 82.2 99.9 87.2 85.5 92.3 86.7 96.0 96.2 90.3 103.3 92.1 107.2 95.4 95.9 101.4 92.8 92.2 96.5 92.3 93.6 74.6 77.1 93.3 78.1 88.7 95.8 125.2
    106.3 104.4 113.0 93.7 95.1 105.4 100.4 96.3 102.6 100.9 106.7 98.7 90.5 108.4 94.0 111.7 94.0 91.9 103.0 78.6 80.3 91.3 86.7 101.3 90.7 85.1 93.6
    79.8 97.4 99.7 94.1 111.1 93.3 94.2 107.7 133.9 107.0 91.2 92.0 100.8 97.9 105.3 95.6 98.7 108.3 111.1 106.3 88.7 85.6 113.0 97.0 105.6 117.0 100.2
    111.9 83.2

## Appendix B. How the statistics were computed

Python 3, over the pass lines `<counter> pass <i>: <us> us` of each run's output, dropping passes 0 to 4 (sweeps 0 to 49 for run 1):

    def q(xs, p):                       # R-1 quantile, the inverse empirical distribution
        s = sorted(xs); return s[max(0, int(-(-len(s) * p // 1)) - 1)]
    def lag(xs, k=1):                   # sample autocorrelation at lag k
        m = mean(xs)
        return sum((xs[i] - m) * (xs[i + k] - m) for i in range(len(xs) - k)) / sum((x - m) ** 2 for x in xs)
    n_eff = n * (1 - r) / (1 + r)       # r = lag(xs, 1)
    tif = q(xs, .75) + 1.5 * (q(xs, .75) - q(xs, .25))      # his top inner fence
    blocks = [sum(xs[i:i + 16]) for i in range(0, len(xs) - 15, 16)]   # 16-sweep sums of run 1

`mean`, `median` and `stdev` are Python's `statistics`. The spread of a statistic between two runs is (larger − smaller) / smaller. The collector-log arithmetic of proposal 7 sums `before − after` over the 866 "Pause Young" lines of run 4's `-Xlog:gc` output (506,738 MB) and divides by 1,953 sweeps (122 passes of 16 and the probe) of 3,610,246 orbit steps.

## Correction of 2026-12-14: the driver's execution model, read from the code

The curator said that this note fundamentally misunderstands how the benchmark driver works: at section 1's "he raised Swift's minimum from 5 to 10 independent runs for exactly this kind of distribution", and at the coordinator's chat reading of it as support for "at least ten separate JVM processes". This section reads the code. Sources: `benchmark/scripts/Benchmark_Driver`, `run_smoke_bench`, `compare_perf_tests.py`, `test_Benchmark_Driver.py` and `benchmark/utils/DriverUtils.swift` from raw.githubusercontent.com at `3f179f39e` (2019-02-12) and on main (`971f004fd`, 2026-12-14); the commit's diff from a commits-only clone; the issue SR-9907 (https://github.com/swiftlang/swift/issues/52313) and pull request https://github.com/swiftlang/swift/pull/22546 (their conversations through a web fetch, which returns quoted passages; the issue's description through `gh api search/issues`, exact); his site's `measure.py`, `diag.py`, `chart.html`, `index.md`, `detecting-changes.md` (the source of https://palimondo.github.io/robust-microbench/detecting-changes.html) and raw data at `872e187`. The code was read, not run; the statistics over his raw data were computed here (Python 3, R-1 quantiles, each series cut at its own top fence as his chart's "Exclude Outliers" does, `chart.html:437-439` and `:1186-1189`).

### His page on CharacterLiteralsSmall: what independent runs are for

The curator pointed to his own page, `detecting-changes.html`, at `CharacterLiteralsSmall`, "an example of benchmark with multimodal distribution with 3 very distinct modes at 873, 898 and 920μs" (`detecting-changes.md:40-46`), charted from the c10 data: ten series, `i1a` to `i1f` and `i2a` to `i2d`.

- **A series is one process.** The `10` strategy (`diag.py:177-183`) names the series; `measure_series` (`:144-157`) calls `run(*run_parameters)` once for each; `run` (`:62-67`) calls `BD.run`, which in his snapshot of the driver (`Benchmark_Driver.py`, equal to Swift's at `3f179f39e` but for one column width) is one `subprocess.check_output` of `Benchmark_O` (lines 66-68, 146-149). `measure.py:40-41` and `:48-49` map `measure_series` over every benchmark. The c10 data predates that snapshot (committed with `d614506`, 2018-03-27, when `diag.py` called `BD.run(t, s, i, verbose, measure_environment=True)` on a driver not kept in the repository), but each series carries its own process counters (`involuntary_cs` 577 to 1,308 for the ten c10 series), his write-up calls them "10 independent one-second runs" (`index.md:78`), and Swift's driver before his work already ran one `Benchmark_O` process per `--iterations` (`instrument_test` at `swift-4.1-RELEASE`, `Benchmark_Driver:82-90`).
- **A series holds hundreds of raw samples.** `c10/CharacterLiteralsSmall c10.json` has 1,024 one-iteration samples in each `i1` series and 512 two-iteration samples in each `i2` series; below each series' top fence 439 to 943 remain, 7,284 in all.
- **The series merge into one distribution.** The chart pools the clean samples of all series (`chart.html:437-438`), as `Benchmark_Driver` merges its independent samples (`a04edd1d4`; layer 3 below). Independent runs are there to cover a multimodal benchmark's modes, not to contribute one summary number each.
- **He doubted significance from a few extreme per-run values.** His closing paragraph (`detecting-changes.md:46`): "Michael Gottesmann suggested we should use the Mann-Whitney U-test. ... I agree that if we use the minimums from 10 independent runs per benchmark as their location estimate, it might work better than what we do now. But by using just a few of these extreme samples, I don’t think we can make many claims about statistical significance of detected changes or present some confidence intervals etc…" The U-test never landed in Swift: main's `ResultComparison` still compares minimums, under "TODO: Use a T-Test or U-Test" (section 2).

What the same raw data shows about per-run statistics (μs):

| c10 | i1a | i1b | i1c | i1d | i1e | i1f | i2a | i2b | i2c | i2d | pooled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| clean n | 943 | 904 | 918 | 925 | 914 | 904 | 444 | 439 | 448 | 445 | 7,284 |
| min | 848 | 873 | 848 | 859 | 861 | 823 | 848 | 873 | 903 | 905 | 823 |
| p10 | 873 | 873 | 873 | 873 | 873 | 873 | 873 | 873 | 908 | 908 | 873 |
| median | 898 | 898 | 898 | 898 | 898 | 898 | 898 | 910 | 912 | 913 | 898 |

- The per-series minimum ranges from 823 to 905: the extreme samples he doubted (823 is his rare minimum, "literally 1-5 times in 7000 samples", `detecting-changes.md:44`).
- The per-series p10 is 873 in 8 of 10 series. The last two processes, `i2c` and `i2d`, sit a level higher as wholes (p10 908, median 912 and 913). In `c10R` the same: p10 873 in 8 of 10, and its last two processes, `i1d` and `i1e`, at 898 and 908. This is his "later series reach a different stable performance level", in his own data.
  - **Note of 2026-12-14, his correction of 15:42 UTC:** "the i2c and i2d were running alongside other benchmarks that were probably messing with their cache or branch predictor and created a lot of averages noise. In i2a and i2b ones were lucky and the multimodal structure was still apparent." On his own reading, contention beside `i2c` and `i2d` corrupted cache and branch predictor, with the averaging's noise on top, and `i2a` and `i2b` were lucky. The attribution in the bullet above to his "later series reach a different stable performance level" is withdrawn as the sole cause.
- So pooled raw samples are not independent draws, and a test that counts them as such finds changes that are not there. A two-sided Mann-Whitney U-test (normal approximation, ties corrected) over pooled clean samples of two measurements of this benchmark at the same load and the same iteration count, c10's six `i1` series (5,508 samples, median 898) against c10R's five `i1` series (4,355 samples, median 909): z = −23.5, p ≈ 8 × 10^-122. Against c10R's first three `i1` series alone, medians 898 and 898: z = −8.1, p ≈ 8 × 10^-16. Within c10, `i1a` to `i1c` against `i1d` to `i1f`: z = 1.4, p = 0.16. For a test, the unit of independence is the series, the process, not the sample.

### Where section 1 and proposal 4 stand after this

- **Section 1's sentence**, corrected above: his 5 to 10 is the patience of a re-test loop, not a run count for a measurement. His page says what the runs are for: enough independent series to cover the modes, merged into one distribution.
- **Proposal 4 and the first question's option (b)** (per process a low quantile, then the median and range over at least 10 processes):
  - The fixed count of 10 falls. His fixed ten-run designs, the Doctor's check and his `10` and `12` series, check a benchmark or serve his experiment; the one comparison of his that runs in CI, the smoke benchmark's loop, is sequential. The count is an output: enough interleaved series to cover the modes and answer the test, under a budget cap.
  - The median and range over processes falls as a way to decide a change: it is no significance test, and his page asks for one.
  - The per-process p10 itself is not the statistic his page doubts: he doubted "a few of these extreme samples", the per-run minimums, and in his data the per-series minimum ranges 823 to 905 where the per-series p10 holds at 873 in 8 of 10. It is still one number per run, which is what the curator's reading puts beside the method he doubted.
  - The replacement put forward in the coordinator's message, pooled raw samples across series and a test over the pooled distributions, fails on his own data as shown: whole series shift, so it reports a change between two measurements of one benchmark at p ≈ 10^-121. The pooled distribution is right for showing the modes; the test needs the series as its unit (a rank test over per-series statistics, or resampling whole series).
- **Decision not taken: the unit and the test of a comparison.** (a) Pool raw samples across series and test the pooled distributions with a U-test; (b) show the pooled distribution, and test over series: a rank test over a per-series statistic (p10 or median), or a resampling of whole series, with the series count set by the sequential loop; (c) proposal 4 as written, with no test. Evidence: the table and tests above. Acted on: none.

### The layers

1. **A sample** is one timed call of the benchmark's run function with N iterations, reported as the elapsed time divided by N. `DriverUtils.swift:452-460` at `3f179f39e`:

       startMeasurement()
       fn(numIters)
       stopMeasurement()
       ...
       return lastSampleTime.microseconds / numIters

   (Main: `DriverUtils.swift:501-509`, as a `Double`.) With `--num-iters=1` a sample is one iteration, raw.
2. **One `Benchmark_O` process** runs every benchmark named on its command line, one after another (`DriverUtils.swift:593-594`, `for (index, test) in c.tests { report(index, test, results:run(test)) }`), and for each its setUp, then N and the sample count, then the samples (`:513-525`):

       let numIters = min( // Cap to prevent overflow on 32-bit systems when scaled
         Int.max / 10_000, // by the inner loop multiplier inside the `testFn`.
         c.numIters ?? calibrateMeasurements())
       let numSamples = c.numSamples ?? min(200, // Cap the number of samples
         c.numIters == nil ? 1 : calibrateMeasurements())

   `--num-iters` fixes N; without it, N is scaled from one timed iteration so that a sample lasts `--sample-time` (default 1 s; `:494-498`). `--num-samples` fixes the sample count; without it the count is 1, or, when N is fixed, the number of samples that fill `--sample-time`, capped at 200 (main adds `--min-samples` as a floor, `:566-570`). Between samples the process yields when the 10 ms quantum would run out during the next sample (`:419-430`). The process takes one series per benchmark; it never repeats a measurement.
3. **`Benchmark_Driver run -i K`** (`--iterations` until `0438c45e2`, 2018-10-10, https://github.com/swiftlang/swift/pull/19910, "to clarify its true meaning and disambiguate it from the concept of `num-iters` used in Benchmark_O") starts K fresh `Benchmark_O` processes per benchmark and merges their samples. `Benchmark_Driver:185-188` at `3f179f39e`:

       return reduce(merge_results,
                     [self.run(test, measure_memory=True,
                               num_iters=1, quantile=20)
                      for _ in range(self.args.independent_samples)])

   Each `run` is one `subprocess.check_output` of the binary (`:146-149`; `_invoke` at `:66-68`; the command at `:153-174`). The unit test pins it: `test_Benchmark_Driver.py:331-337` sets `independent_samples = 3` and asserts 3 subprocess calls of `('/benchmarks/Benchmark_O', 'b1', '--num-iters=1', '--memory', '--quantile=20', '--delta')`. Main is the same (`Benchmark_Driver:243-258`; the test at `test_Benchmark_Driver.py:388-403`, with `--min-samples=2` in place of the quantile flags). So in Swift's vocabulary **an independent sample is one run of the benchmark binary**, a fresh OS process holding a series of up to 200 one-iteration samples; under the Doctor's ceiling of 1000 μs a benchmark, that is at most 0.2 s of measuring.
4. **`Benchmark_Driver check`** (the Doctor) starts one calibration process (3 samples at one iteration), then 10 processes per benchmark, 5 at one iteration and then 5 at two (`:534-558`).
5. **`run_smoke_bench`**, the CI's smoke benchmark, is where the count of `3f179f39e` lives: a sequential re-test, below.

### What `3f179f39e` changed

One line of `run_smoke_bench`, nothing else (`git show --stat 3f179f39e`: `benchmark/scripts/run_smoke_bench | 2 +-`):

    -    while len(changed) > 0 and unchanged_length_count < 5:
    +    while len(changed) > 0 and unchanged_length_count < 10:

The loop it sits in, `test_performance` (`run_smoke_bench:173-205` at `3f179f39e`):

- Round 0 measures every benchmark once per branch: one `Benchmark_O` process for the old build and one for the new, each running all the benchmarks with `--num-samples=3 --sample-time=0.0025` (`measure`, `:151-163`: `num_samples = min(i + 3, 10)`; `driver.run(num_samples=num_samples, sample_time=0.0025)`). A sample there is not one iteration: N is scaled so that a sample lasts about 2.5 ms.
- A benchmark is a suspected change when the minimum of its merged results differs between the branches by more than the threshold, 5 % by default (`compare_perf_tests.py:331`, `self.ratio = (old.min + 0.001) / (new.min + 0.001)`; `:518-521`). The results of that era carry no raw samples, so a merge keeps the minimum of the runs' minimums (`:301`, `self.min = min(self.min, r.min)`).
- Each later round i re-runs only the suspects, again one process per branch, old then new (`:192-194`), each holding all the suspects with min(i + 3, 10) samples of about 2.5 ms: 10 to 25 ms of measuring per benchmark, plus the process start, the calibration iteration and the benchmark's setUp.
- `unchanged_length_count` counts consecutive rounds in which no suspect dropped out (`:198-201`: `if len(old.tests) == len(changed)`, else reset to 0). The loop ends when no suspect is left, or when that count reaches the limit; the suspects left are reported.

So "the minimal number of independent samples from 5 to 10" means: a change is reported only after it has survived 10 consecutive re-test rounds (before, 5) in which no other suspect dropped out, each round one short process per branch. A reported change has then at least 11 runs per branch, round 0 included (before, 6): 3 + 79 samples of about 2.5 ms, about 0.2 s of measuring per branch. A benchmark not suspected after round 0 gets one run of 3 samples. Swift's default today is 8, not 10: Erik Eckstein made it an option, `-num-reruns`, "The number of re-runs until it's assumed to be a real change", default 8 (`81a5c0f47`, 2019-09-09, https://github.com/swiftlang/swift/pull/27662; main `run_smoke_bench:122-127`, the loop at `:253-267`).

SR-9907 is https://github.com/swiftlang/swift/issues/52313, "[SR-9907] DataAppendDataLargeToLarge benchmark is unstable", reported by the maintainer (`eeckstein`), assigned to `palimondo`, closed by https://github.com/swiftlang/swift/pull/22546. Its description: "no-op changes report a performance difference of 1.35x." His diagnosis (issue conversation, 2019-02-12): "OK, so `DataAppendDataLargeToLarge` has multimodal runtimes (2 major, and 2 minor modes)." "There is 36% difference between the major modes." "It has about 3:10 or 4:12 chance of not hitting the minimal mode." "But I think the most robust way to fix sporadic reports of this false change is to bump" "`unchanged_lenght_count` comparison in `run_smoke_bench` from 5 to 10". The odds 3:10 and 4:12 match his 10-run and 12-run series (below), so they are odds per process. With the minimum as the statistic, a false change survives only while one branch has missed the fast mode in every one of its runs: at 3 in 10 and independent runs, 0.3^6, about 7 × 10^-4, after 6 runs, and 0.3^11, about 2 × 10^-6, after 11 (this note's arithmetic, not his).

### His series a to j

In `measure.py` and `diag.py` (`robust-microbench/`, at `872e187`), each series is one call of `diag.run`, whose `r = BD.run(t, s, i, verbose=verbose, measure_memory=True)` (`diag.py:62-67`) is `BenchmarkDriver.run`, one `subprocess.check_output` of `Benchmark_O` (his snapshot `Benchmark_Driver.py` equals Swift's at `3f179f39e` but for one column width). So each series is a fresh process. Its sample count is the power of two nearest to one second's worth at its iteration count, capped at 2048 (`diag.py:29-38`, `:121-123`): a series lasts about a second, less for a benchmark under about 0.5 ms, and a calibration process of 3 samples precedes a benchmark's series. The strategies (`diag.py:169-192`): `10`, i1 a to f, then i2 a to d; `10R`, i2 a to e, then i1 a to e; `12`, i4, i2 and i1 interleaved, a to d. His words: "a total of 10 independent one-second runs" (`index.md:78`). The letters a to e of `measure.py` are load levels, a Pool of 1, 1, 2, 3 and 4 workers (`measure.py:33-34`), not runs. His "Sometimes the later series reach a different stable performance level after few seconds of successive execution" is placed "in the 3rd—6th series measured" (`index.md:70`): a level that set in across successive processes.

This note's "7 to 27 independent samples' worth" did not use his series: it is n_eff from this note's own pass series (Appendix B). The error was to set it beside his "independent samples", as if both counted the same thing.

### What the earlier text got wrong, and what stands

- Section 1, the sentence quoted above. (1) "Swift's minimum": not a minimum for a Swift measurement, but the stopping rule of the smoke benchmark's re-test of suspected changes; an unsuspected benchmark gets one run. (2) "independent runs": separate processes, yes, but a round is 10 to 25 ms of measuring per benchmark, not a run like this note's 40 s ones. (3) "exactly this kind of distribution": his case was a benchmark whose fast mode about 3 runs in 10 miss, compared by the minimum, where more rounds let both branches find the fast mode; this note's case is correlated drift inside a run and the standard error of a median, which more runs reduce for another reason. (4) The number on Swift's main is 8. Corrected in place.
- Section 4, item 7: "How many:" read his commit as a general count; it now names the loop. His quoted words are unchanged.
- Section 5: "his 10R-style series": the Doctor runs i1 first, as his `10` strategy does, with the five-and-five split of `10R`. Corrected in place.
- Section 7, "What it is": his "later series" quote was placed "within a run"; his series are separate processes. Corrected in place.
- Section 7, "His numbers: 10 independent runs at least, for multimodal benchmarks." Replaced in place.
- Section 8, row 7; section 9, proposal 4; the first question for the curator: the count of 10 JVM processes is this note's own, and now says so. The proposal itself is left for the curator's review.
- The coordinator's chat reading, that the commit supports "at least ten separate JVM processes", goes further wrong: it turns the cap of an adaptive loop into a floor; it applies to every measurement a rule that Swift applies only to suspected changes; it moves the unit from a series of 10 to 25 ms in a short process to a JVM run of about 13 s (3 s of warm-up and 10 s measured), some three orders of magnitude more per run; and it takes a remedy for a minimum that misses a fast mode as a remedy for a median under drift.
- What stands: in Swift's driver independent samples are separate processes (section 4, item 7's `a04edd1d4` quote, and its closing "independent processes over in-process repetition, verified"); the Doctor runs 10 separate processes per benchmark (section 5, and section 8's Doctor table, where each of his runs is at most about 0.2 s of measuring and each JVM process here would be about 13 s); section 1's reading of a whole-run shift as his "later series" phenomenon, since his series were processes; and this note's own evidence for more JVM processes, the whole-run shifts of section 7.

### What this does to the count question

The curator's objection to a fixed count ("Welcome to the performance cargo cult. Hell, no!", held for the suite's design review), and the shape put to him in reply, that the process count is an output and a comparison runs interleaved processes until its interval answers, under a budget cap, are not weakened by his commit: they are its shape. `run_smoke_bench` measures every benchmark once, re-tests only the suspects, alternates the two builds in each round, stops as soon as no suspect is left, and gives up after a stated number of rounds without progress. Its 5 and 10 (now 8) are the patience of that loop, set from one benchmark's odds of missing its fast mode, never a number of runs that a measurement must take. So this note cited his commit for a fixed floor that his code does not have, and the charge of a ritual count stands against this note's "at least 10", not against him. What is left to criticise in his loop is narrower and is his own point: it decides by the minimum and a 5 % threshold, the "wet finger in the wind" of section 4, item 12, not by a test.

### Standing items of this correction

- Defects: none in this tree.
- For FACTS: none; the findings concern Swift's tree.
- Decisions: the wrong sentences were rewritten in place, with his quoted words unchanged; proposal 4 and the first question were annotated, not rewritten, since the recipe is held for the curator's review; the header comment is unchanged, so its INDEX line still matches.
- Decisions, added on the curator's pointer to his page: every bare pull-request number in this note became a full https://github.com/swiftlang/swift/pull/ URL, since GitHub links a bare `#` number to this repository's issues; SR-9907 is cited by its issue URL; two quotes of his page now keep its apostrophe. The pooled-sample test proposed in the coordinator's message was checked against his raw data before anything was written on it, and is left to the curator as a decision not taken (above), not adopted.
- Commands: his raw data, `git clone https://github.com/palimondo/palimondo.github.io` (a public repository reads by `git clone`); each benchmark's series are `robust-microbench/<load><strategy>/<Benchmark> <load><strategy>.json`, with `series[].data` the raw samples in μs and `series[].involuntary_cs` the process's counter. One commit's diff from the commits-only clone of "Commands" above, `git show --stat 3f179f39e` and `git show 3f179f39e` (trees and blobs are fetched on demand, seconds for one commit); a migrated bugs.swift.org issue, `gh api -X GET search/issues -f q='SR-9907 repo:swiftlang/swift is:issue'` (the issue endpoint refuses a repository outside the session; search does not), and its comments through a web fetch of the issue page.
