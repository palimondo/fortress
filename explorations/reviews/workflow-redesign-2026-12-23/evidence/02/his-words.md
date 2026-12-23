<!-- The curator's messages that placed or changed a step of the gate, each with its session, its UTC time and the words that decide; whole passages by evidence/01/transcript.py show TIME; 2026-12-23. -->

# His words on the gate's steps

Session B, `fe616d40`, for all. The sources of the other rules are in `../00-start/rules-of-the-gate-and-builds.md`.

- **2026-09-26T12:24:01, the distance stage.** "Agreed, option 1", to the coordinator's answer 11 of 12:21:03: the full measurement becomes a report-only stage of the gates of phase 3 (`POSITIONS-history.md`, P-39).
- **2026-09-29T18:52:49, what a suite is for.** "what is the purpose of a test suit that you just cannot run it and get a green? If everything that's encoded in it is, is okay and it turns red if it's not, why would you have to compare some values that it outputs?" (P-103's history.)
- **2026-10-04T20:19:25, the specification's examples.** "Are we running this? Have we run it at all, ever? Is that part of test suite (as in duplicated under testFast or the other gate)?" And 20:27:30: "Yep. Option one." Option one: `testSpecData` joins the gate, every example green (P-124's history).
- **2026-10-08T15:53:33, one thread.** "by setting the thread to one, we turned off parallelism, which is the native part of Fortress. We, we basically activated a blind spot, which is super mega stupid. The argument about flaky tests does not apply. [...] if parallelism makes something flaky, then the test is written wrong. Something needs to be atomic."
- **2026-10-08T18:11:36, four threads.** "Without it being pinned to four, the default would be two on this machine. Is that right? So yeah, pin it to four. That's good."
- **2026-10-08T17:49:22, the walk check of microGPT.** "it needs to run under a minute, okay? That's the goal." (P-30's history; two minutes for the three since 2026-12-09T15:07:33.)
- **2026-11-23T23:47:19, step 7.** "Exactly. That's the only logical conclusion.", to the coordinator's 23:45:16: a part of the interpreter's suite runs on the compiled path too, judged by its own asserts, with no baseline. And 23:49:08: "And it should grow. Like, isn't it now possible to run more than 85 of them with all the changes that we've been doing since it was introduced?" His words of 22:35 the same day, "There should be no comparison with previous runs", are quoted in `coordinator/process-engineering/output-comparisons-2026-11-23.md`, section 6; I did not find that message itself.
