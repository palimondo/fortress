# What the revival changed in Fortress, the page about it, and where a worker learns of it (2026-10-08)

## What these days were, from the talk and the files

**What brought it up.** Early on 10-08 a fresh session had answered a quiz on Fortress from its training alone. An audit graded the answers, and a section "Fortress as a language" went into the opening of the `fortress-repo` skill to correct the wrong beliefs (94389008, 29ea375b). At 09:25 the curator asked for two things: a check of the ledger against the batch reports, and a retelling of the revival. Their suspicion was that part of the workers' "misconceptions" came from changes that the revival itself had already made to the library. They wanted a chronology "to calibrate ourselves", for their own learning and for the skill, and no "report for report's sake" (3d8e05a6).

**The evidence and the page.** A Sonnet worker went through the 122 commits since the team's last one (`fortress-changes-chronology.md`, 76002b0f89), and judged the skill's eleven points and the quiz's wrong answers: the team's Fortress, the revival's, or both. An Opus worker wrote `revival-story.md` from it, published as "Fortress Revival So Far" (9c6b3faf98, ce069272). The suspicion held. The team's interpreter library did nest the number types, and its walk did wrap on overflow and convert nothing.

**The first mistake: "ours".** The coordinator reported the flat number types as "ours", although the chronology's worker had named as a surprise that they are not. The curator corrected it: the team had left a contradiction between its sources, and the revival took the shape of the team's own compiler library. "What we are doing in this repo is resolving the contradictions the original team has left open" (34c750ab, 53c2e1cb). Meanwhile the coordinator had started a writer to put the marks into the skill. The curator stopped it at once: they had not read the page yet (e13c7a63, 0aaa1ac9).

**The reading, 11:32 to 12:49, fourteen versions of the page.** The curator read on the phone and listened. First came the form: the house style, a glossary without articles, a Select button for each part so that iOS can speak it, and evidence gathered at the bottom (96e89af6, 4364265c, ae0c4537, d7fbf28b). Then came part 6, "The team's Fortress or ours", which took six rounds:
- It was dense shorthand (a54b3ada), and used numbers of points that nobody had explained (f6e3a262).
- It gave no reasons, so the revival looked like somebody who knew nothing and changed things "willy-nilly" (3e0bfaff).
- It listed `SUM` under loops, where nothing had changed. It belongs to the numbers (1f1a2eb0).
- "I dislike this language of ours and teams": each item is to start with the original contradiction, then the resolution, then the reasons (f2e5ad02, 035022ea).
- "Reason: specification" says nothing. The reason belongs in the resolution, in full sentences (ae9c6470).

**The decision on where it lives.** The coordinator proposed a short mark on each point in `SKILL.md`, and the full form in a part (13684109). The curator refused to load the preamble with it. This is the delta from the original, the most compressed form of what was learned. It changes with every batch, while the skill should be timeless, so it needs a pointer with the right trigger (5729896e). At 12:48 they settled it: a separate part of the skill, loaded on demand and continually updated, with the origin of each fact in the skill's sources file, and the main `SKILL.md` not rewritten for it. The page's part 7, which still told the writer to mark each point, was deleted (8f20f72b, 87129138, POSITIONS in bb4dc760f9).

**What came of it.** In the afternoon the curator half remembered "something like revival changes" and asked what was in flight (c8d2a228). An outline placed the part and its trigger line (aa8f5d879a, 3b54b13f). The curator never got to read the outline. They approved the rest of the rewrite unread, late at night (01958ba0, taken as their yes in 75599d9c). `references/revival-changes.md` landed at 22:54 with fifteen changes, each as Original, Resolution and Reason, under the headings of "Fortress as a language" (24af7743b6). Its line in `SKILL.md` says when to load it: when a team source, an old note or your training disagrees with the skill. The `coordinator` skill got the line that each landing adds its changes there. Batch 11, that same night, was the first to do so, with five entries (369982d850, 2d22d3a35d, b872d65a16, cold-read in 9928f59d87), and the later batches followed.

**A side branch.** Point 7 of the page said that the suites run on one thread. The curator wanted that reopened (4ff6ad33). It was held, and came back only when the curator met it again in the skill at 15:31 (91e0d234). They then called it a blind spot and had it measured at once (291b1375). Both suites passed at four threads (7a12465684).

**What I would tell a successor.** Say of each change which sources of the team's contradicted each other, and which the revival followed. Never sort by "ours" and "theirs". Keep what changes with each batch out of the file that everybody loads. Don't turn a page into skill text before the curator has read it.

# The account held against these days

I read the account after the page above was saved, and checked its statements against the talk, the workers' briefs and reports, and the commits. Most of it is right, down to small figures: 122 commits, 70 changes, 15 entries in 8.1K characters, the two quoted sentences of the grading brief, the wording of the batch script. What follows is ordered by weight.

## What it has wrong

1. **It credits the coordinator with the curator's correction.** Under `method` 3 it says that, for the numbers, "the coordinator also found it wrong, since the team's compiler library had been flat already". It was the curator who said so, at 11:05, before reading the page: the revival took the shape of the compiler's library, not "on a whim", and "what we are doing in this repo is resolving the contradictions the original team has left open" (34c750ab). The coordinator had just reported the flat types as "ours" (ce069272), and conceded the point in its reply (53c2e1cb). The chronology's worker had also reported it, as its first surprise. This matters to both readers. Somebody who was there misses the turning point of the day. Somebody who was not there doesn't learn that the form "contradiction, resolution, reason" comes from the curator's own view of what the revival is, and takes it for a repair of the page's tone. The account does cite 34c750ab, but only under `why`, for the remark about what a model has learned.

2. **"This one stayed" is not quite so.** The curator first asked for three steps (f2e5ad02). After reading the result, they asked that the reason should "usually be integrated into the resolution" as its explanation (ae9c6470). Version 13 of the page did that, with two lines for each change (360c1190c2). The part of the skill then went back to three lines, because the outline said so, and no message shows that anybody noticed. Some of its reasons open with the kind of label that the curator had rejected at noon: "Reason: the paper's rule.", "Reason: the specification's rule." A sentence of explanation follows each, so the fault is milder than the first time. The account keeps only "The why has to be a full sentence", which is half of the remark. A writer of new entries would want the other half.

## What it lacks

3. **The curator never read the part, nor the outline that shaped it.** The account says that an Opus writer made the part from the page's sixth section. Between the two lay the outline (aa8f5d879a), whose six decisions were taken at their defaults, and a rewrite of the whole skill by sixteen writers. The curator, falling asleep, let that rewrite run without reading it first (01958ba0, 75599d9c). So the place and the purpose of the part are the curator's decision, and its wording is not. Somebody who later wants to change the wording should know that.

4. **The writer who was started too early.** At 10:57 the coordinator sent a writer to put "team's" or "revival's" on each point of `SKILL.md`. The curator stopped it within seconds: "We are not at that point yet" (e13c7a63, 0aaa1ac9). The reading that followed overturned exactly that plan. This is the clearest lesson of the day for a coordinator: a page that the curator is to read is not yet an input for the skill. The account has the plan under `not_taken`, but not that it had already been started.

5. **What became of the open question.** `open` ends with the worry that a worker loads the part only if it notices a disagreement by itself. That was true that evening, and the worry was sound: since 10-22 the skill has every worker on the original tree read the part whole, before work (b1c54a47b3). Batch 11 added the first five entries during the same night. The account hints at a later change three times ("By its line of that evening") without saying what changed. A reader months later can take loading on demand for the rule that holds, or for the lesson. One sentence, or a pointer to the later account, would close this.

6. **The page itself, and how it was read.** The topic names the page "Fortress Revival So Far". The account calls it only `revival-story.md`, "a page on which the curator could comment", and tells of its sixth section alone. It doesn't say that the page was also for the curator's own learning, which was the first purpose in the request (3d8e05a6), nor that it went through fourteen versions in an hour and a half. The demands that came out of the reading are missing too: a Select button for each part so that the phone can read it aloud, the evidence at the bottom of a part, no articles in a glossary. If another account tells these, a pointer is enough. Somebody who was there remembers the day by this page and its name.

7. **That part of the split was left open.** The curator also said that some of the changes do need to be preloaded (5729896e), and the decision on record leaves to the rewrite what `SKILL.md` preloads (bb4dc760f9). `not_taken` reads as if the curator had refused any mark in `SKILL.md`. So the gap that `open` names, that the points don't say which are choices of the revival, looks like the curator's wish. It was a question that nobody took up again that day.

## What it has that is not of these days' matter

Nothing that should go. The quiz and its grading belong to the same morning and explain why the section was wrong. The wording of the batch script belongs to the same evening.

## What it has better than my page

- **The cause.** It found in the grading brief that the difference between the 2012 language and this tree was asked for in the grading, and not in the draft of the section. It saw that the audit's own note lists the revival's deliberate changes first, and that the draft below it names none. I missed this. It is the most useful thing in the account: what a brief asks for in one task has to be asked for again in the next.
- **The method of the chronology's worker**: evidence that it read itself in the team's last commit, and no reliance on the earlier grade. Somebody can repeat that.
- **The rule for what goes into the part**: 15 of 70 changes, only those with a contradiction or a failing program behind them.
- **The care about the principle**: it says that the coordinator wrote it and that the curator did not object, and doesn't turn that into a yes.

## Three things at the end

**Would somebody who was there find the days again?** Mostly. The quiz, the suspicion, the sorting into "ours" and "theirs", the curator's anger at it and the decision for a part of its own are all there. They would miss the page under its name, their own correction about the number types, and the writer that they stopped.

**What would somebody with the like work before them do differently?** They would check each statement about Fortress against the team's last commit before they call it the language. They would write a change as contradiction, resolution and reason, without "ours". They would keep what changes with each batch out of `SKILL.md`. They would not learn to wait for the curator's reading before they start a writer, and they could believe that loading the part on demand had proved enough.

**Grade: 4.** It is accurate and would be useful as it stands. Points 1 and 5 should be mended, and points 2, 3 and 4 need a sentence each.

**What in its build brought the faults about.** The account is sorted by fields (`wrong`, `why`, `method`, `not_taken`, `done`, `open`), so the order in time is lost. The curator's correction came between the first report and the reading, and it fell between `why` and `method`. What was started and stopped has no field at all. `method` tells how the text was made as if it had been a planned procedure in four steps, and so the reader doesn't see that the curator turned it twice. `open` is fixed to that evening, and has no place for what came after.
