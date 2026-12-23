<!-- The curator's comments on published pages that bear on the climb batch workflow, 2026-10-06 to 2026-11-23, each with its UTC time and the answer in a line or two: the evidence of ../../01-words-and-choices.md. Written by build.py from page-passages.txt and the transcripts; do not edit by hand. -->

# His comments on the pages

The curator reads the skills and other texts as published pages and comments on them there. These comments are no chat messages, so a search of the messages does not find them: they stand in the transcripts only inside the results of the tool that reads a page's comments. All are of session **B**, `fe616d40-a9c6-56d7-9da1-7168a172765d`. `python3 transcript.py comments REGEX` prints them whole. The words in the quote blocks are his, copied by a program.


**2026-10-06 17:47** · session B · page of the fortress-repo skill, on running tests

> Yes, this is quite good but I think the point there is the detest suit is to be kept green so you can assume that when you start working that test you was green before you started you do not need to remeasure it so you start with your own workbook, creative, failing test, fix it and then whoever later verifies stuff like unless you have a reason that you didn’t not need when you are making local changes your measurements or rearing of this measurement is wrong word here we are not measuring any timings anywhere because these are functional test not performance test so we are only checking whether our edits have the desired effects and whether our tests are effectively pinning the desired behavior so that’s what I’m trying to say did you assume you the workers assume should assume that three is always in a green order and it is to keep it that way if it’s edits so like of course when you are editing library or a checker, you are edits have cascading effects and you need to measure a lot like you need to rerun at that point but when you are changing one thing, you shouldn’t not read on all tests unless there is a good reason for it that’s my point

Answer: 17:47 on: taken into the skill: a worker starts from a green tree, does not measure it again, runs its own tests for a local change, and "more only where its edit reaches" (`.claude/skills/fortress-repo/references/sources.md`, line 15).


**2026-10-08 12:03** · session B · page of the fortress-repo skill, on the suites' one thread

> Yeah, I’m not sure why it was changed like I think it is wrong that it was painted to single freight. I think there was some kind of impulse to get like a deter more deterministic output from the test suit and then we had a special for Fred section of the test suit which stresses the para parts spit in an attempt to reveal the gaps, but since the part is nondeterministic, it was separated and is just an indication and not a gate so it doesn’t stop something something it only floods something for review after the batch or something like that so I would relitigate that Pan to single threat because the original reason, for it was like just to pin the output comparing which I ruled against

Answer: 15:31 in chat: the question is put to him with the recommendation to measure first; his chat message of 15:53 settles it.


**2026-10-08 15:24** · session B · page of the fortress-repo skill, on testFast's tracks

> What is this? Is it like a parallel test runner in the build.XML that the ant is running when invoke with test fast what does it mean that each of them has its own cashes? Did we introduce? This? Was this during the modernization or was it some kind of later performance week? Just remind me because I do not recall.

Answer: 15:24: a parallel runner that the revival added on 2026-08-21; each track has its own caches folder because four JVMs in one folder "would overwrite each other's compiled files".


**2026-10-08 15:27** · session B · page of the fortress-repo skill, on the tracks' caches

> This seems to predate our other cash sharing or cash copying optimizations or is this fully integrated with them and I still am not sure like running a test does not compile a library or does ?

Answer: 15:27: not integrated with the seeding of worktrees; each track starts empty and compiles the library that it imports; "Starting each track from a copy of an already filled cache is possible and has never been tried."


**2026-10-08 15:34** · session B · page of the fortress-repo skill, on warm caches for the suites

> So I don’t know like should we redesign how and runs the system with those cashes that are warm or we shouldn’t touch that it’s it’s meant for like a clean run or at least when when I don’t know what’s going on here I still don’t understand the cashing and the splitting of the test suit so I’m just posing a general question if you get all the knowledge about optimizing builds times and and using warm cash like can this be used to speed up this thing?

Answer: 15:34: "Probably yes, and it does not have to give up the clean run"; a measurement first. Measured the same evening: a warm start halves both suites. Not built, because a library edit could then be tested against the old library with no warning (`explorations/coordinator/process-engineering/build-efficiency.md`, section 8.1). The chat message of 19:55 does not name the refusal; the note lists it as one of five defaults.


**2026-10-08 16:13** · session B · page of the fortress-repo skill, on harness-one.sh

> What do you mean nothing gets changed before batch 11? If we are wasteful in the harness one, we will redo it before we start batch 11 isn’t that clear enough from what I was doing up until this point?

Answer: 16:13: "You are right, and I said it wrong." Built the same evening: `harness-one.sh` keeps its cache, 17.6 s cold, 2.9 s warm.


**2026-10-08 21:30** · session B · page of the fortress-repo skill, on the whole part "Running tests"

> LGTM

Answer: 21:30 in chat: "You've approved all three testing parts. The whole-suite rule stays as written: a whole-suite run is required wherever an edit reaches." At 20:38 he had been told in chat that the part used to say "may", that "the writer made it required", and "That changes the rule's meaning, so it's yours. My default is to keep it required."


**2026-10-10 09:23** · session B · page of the coordinator skill, on the batch workflow

> We’ve been actively optimizing the batch workflow whenever we discovered there is an issue with it so the statement is written is incorrect. It is not out of scope. […]

Answer: 09:24 in chat: "The batch workflow is in scope. We improve it whenever it shows a problem".


**2026-11-23 22:31** · session B · page of the skill drafts, on what the gate compares

> I still don't understand what you are talking about. Sounds again as like some testing cargo cult you've invented. What is gate comparing with previous run? Where does this come from?

Answer: 22:32 in chat: step 7 compares 85 programs' output with a baseline of 2026-09-19.


**2026-11-23 22:35** · session B · page of the skill drafts, on what the gate compares

> […] I said that we are building the test suite, and that is our only gate. There should be no comparison with previous runs. […]

Answer: 22:45 in chat: "You're right, and the record kept your rule"; the comparison leaves the gate.
