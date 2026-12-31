<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 11-08-static-numerals

## 11-08-static-numerals

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/11-08-static-numerals.yaml`. `episode.py` calls it sound. It has some 1,400 words, over the 1,000, and waits for the cut. Nothing is committed.

**What changed against the old account**
- It tells how the coordinator's proposal became "the curator's decision": agreement, a paragraph that called the fields a detail of spelling, and a short assent. It also says that the curator let the fields pass later that night and used the word once.
- The old account said that no check compared with the curator's messages. That is put right: the fidelity review had them whole and still misread the assent.
- The disputed point is named: static parameters against fields. So are the curator's additions of 9 November and what the probe showed after "all of it is large".
- How the design was recovered stands in `method`, and the replays with the rules for reading stand in `test`.
- The cost is put right: 5.7M tokens is the post-mortem with its probe, and batch 29b's run took 3.25M more.

**What I left out that somebody may still look for**
- The dead code in eight places of the interpreter, and the three ways of the library's own types: `reviews/batch-29b-review.md`.
- The October rule that was in force and not applied: `REPORT.md`, section 3.
- The judge's six repairs one by one, and the stopped inquiry into the coordinator's other misstatements.

**For `later.yaml`**
- 2026-11-13: the rule for `u = 0` went into POSITIONS (P-46, P-49, P-173), commit 1c6a9db46f.
- 2026-11-16: by its message, commit b190b8eb25 built that rule on both paths. The curator then asked about a remaining difference between the paths (cefde7eb-895a, fe9f062f-78aa); I saw only the first lines of those answers.
- 2026-11-23: the design was misread again. The skill's example and the library called `v.asZZ32` in a coercion's body, which the curator rejected, since the body is a computation at compile time with no method call (03867625-53da, 08e07748-96f4, 9a1f8aec-1d65, 51969fad-40a1). P-174 had not recorded this.

The cut: fits

**cut.** 1,126 words now, down from 1,428, and sound by `episode.py`. That is still a little over the 1,000, because the reader's points on the default, `IntLiteral` and `FloatLiteral`, and the two designs' names went in.
Mended as well: each coercion is compiled as one method (the account had said its body is copied), `-3` stands among batch 29's faults, and the open differences between the paths are named.
Given up, and I would have liked to keep: the Opus recheck that found where "fields" came from but restated no design, and what the round-trip test shows to be lost.
Also given up: the token costs, the coordinator's word that no prototype was needed, and the size of `v` put to the curator again after they had settled it.
