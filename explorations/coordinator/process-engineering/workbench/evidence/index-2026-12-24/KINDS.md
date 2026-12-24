<!-- The kinds of questions that the curator asks, found in 112 questions out of the trial of the reading, 24 December 2026; each with what somebody does before, so that it need not be asked. Lens on trial: kinds-lens.jsonl, a line for each question, by the ID of its point. -->

# The kinds of questions

**Meaning** (13). The curator wants to know what a word, name or passage of the coordinator's refers to, because it was used without being explained (Graesser: definition, concept completion).
- 90a56734-8867.1: "What counting order? What artifacts?"
- c40573e4-333e.1: "ten-process protocol?"
- Neighbour: Workings. In Meaning the curator can't yet tell which thing is meant, and one sentence that names it is enough. In Workings the thing is known, and its parts or steps are wanted.
- Before: Go through the draft for every name, short form and number that the curator hasn't used themselves. Search the conversation for each one. If it was never explained there, or only long ago, say in plain words what it is where it first appears, or drop the name.

**State** (14). The curator wants to know where a piece of work stands now: whether it is started, built, working, reviewed, landed, ready to begin or next in line (Graesser: verification, concept completion).
- 40c9a236-31ea.1: "What is the status of the workbench design?"
- 68f28ffe-4a81.1: "the hook for sending you to do the copies already in place? Does it work?"
- Neighbour: Coverage. State asks how far one piece of work has come. Coverage asks whether anything is missing from a set, such as the curator's points, the requirements or the record.
- Before: For each piece of work named, look up its present state at the source (the commit, the run, the file) and give it in one line: built or not, tested or not, live or not, what it waits for and what comes next. Report anything promised earlier when it lands, fails or stalls.

**Coverage** (12). The curator wants to know whether everything said, asked or decided has been taken in and written where it will be found again, and what is still missing (Graesser: verification; engineers call it requirements traceability).
- 40c9a236-31ea.2: "Did we write all the requirements down, compare them to different post-mortem studies that we did?"
- 8bd0dd34-9c9b.3: "Did you get all my points, or do we need to do that in a clear session to finish it?"
- Neighbour: State. If the answer is a list compared with another list, it is Coverage; if it is a stage of work, it is State.
- Before: Take the curator's points on the matter from the marked conversation, one by one. Set beside each the place where it is recorded or built, or 'missing'. Show the missing ones first, and do this before a clear, a launch or the word 'done'.

**Workings** (14). The curator wants to know how something is built, runs or is to be carried out, step by step and with its parts (Graesser: instrumental or procedural; Eris counts procedural questions among the deep-reasoning ones).
- a5869751-2806.3: "how are you recording times? Are you when are you printing? Are you storing the results? Like, how much overhead does the measuring machinery have?"
- fb5d5dd9-c9df.3: "how do we keep adding the transcript of the last change into the conversation using the script?"
- Neighbour: Reason. Workings is answered by steps and parts ('it does this, then this'); Reason is answered by 'because'.
- Before: Describe the thing as one pass from start to finish: what goes in, what each step does, who or what sets it off, where the result is kept and what it costs. If a step can't be filled in from the code or the script, read that first.

**Reason** (14). The curator wants the cause of something that happened, or the purpose of something chosen, often because it looks slow, odd or needless (Graesser: causal antecedent, goal orientation, expectational; Eris: deep-reasoning questions).
- 51f34bad-9fd1.1: "Why are you doing this work yourself instead of delegating to worker?"
- bc3f35a3-9d0d.1: "What is the gather doing that it takes 50 minutes to merge patches from 7 workers?"
- Neighbour: Grounds. Reason accepts that the thing is so and asks why; Grounds asks whether it is so, or what the claim rests on.
- Before: Look for whatever would surprise the curator: a long time, a repeat, a departure from the agreed way, an extra step. Find the real cause of each and state it with the fact. If no good reason is found, change the thing rather than explain it.

**Grounds** (9). The curator doubts a claim or a practice and wants to know what it rests on: which source was read, who checked it, and whether contrary facts were weighed (no close Graesser type; Toulmin's backing for a claim comes nearest).
- 2a0cb49d-7f23.2: "did you check the full history of them? Or did you go just by what's current?"
- 9e048745-a9d7.3: "Did a copy/clone give you this as summary from evidence?"
- Neighbour: Check me. In Grounds the coordinator's claim is being tested; in Check me the curator's own account is.
- Before: For each claim that a decision hangs on, write how it is known: read at the source, measured, reported by a worker, or only remembered. Read the history as well as the present entry, look for one fact that would speak against the claim, and mark whatever stays unchecked.

**Check me** (14). The curator puts their own account or conclusion into words and wants it confirmed or corrected (Graesser: verification, often shaped as an assertion; Clark would call it grounding).
- cd89f7ec-bc06.3: "Did I understand it correctly?"
- 29abccd8-f64b.1: "You delegated this to worker and you'll review the diff, right?"
- Neighbour: Follow me. In Check me the curator's grasp of the matter is in question; in Follow me it is the coordinator's grasp of what the curator means.
- Before: Read the draft as somebody who saw only the chat, and write down what they would now believe about who does what, what is covered and what happens next. Where a wrong belief is possible, state the right one, with what is not covered. If an earlier account by the curator was wrong, correct it openly.

**Follow me** (6). The curator wants to know whether the coordinator has understood what they mean and has the needed knowledge in mind (Graesser: common-ground monitoring, a source of questions rather than a type).
- ab69670a-8ff0.3: "Am I making sense? Do you know what I need?"
- d5620140-8073.2: "Do you know what I'm talking about?"
- Neighbour: Coverage. Follow me asks whether the meaning arrived; Coverage asks whether all points were kept. A complete list can still be misunderstood.
- Before: Before building, say back what the result will be, what it is for and what it is not, with one worked example rather than the curator's own words repeated. Fetch the earlier passage the curator alludes to and name it. Load the needed skill parts first.

**Effect** (5). The curator wants to know what a fact or choice leads to and how much it matters: for the goal, for the project or for their own work (Graesser: causal consequence, judgmental).
- e408740f-42f1.1: "How important was it for us to sort by date?"
- 099dbbd1-01b5.1: "how does that reflect on microGPT running fast?"
- Neighbour: Reason. Reason looks back to the cause or purpose; Effect looks forward to what follows and whether it is worth having.
- Before: After each finding or offered step, finish the sentence 'for the goal this means ...' and 'for you this means ...'. If neither can be finished, leave the item out or say that it does not matter.

**Proposal** (7). The curator offers an idea in the form of a question and wants to know whether it can be done, whether it is good and what it would cost (Eris: generative design questions, chiefly proposal, method generation and enablement).
- 8ab0b1c3-9b55.1: "Can't we speed up tail end of climb batch workflow by parallelizing independent parts?"
- 5cbca3e8-366c.1: "can a hook script examine user messages, detect quotes, find them in transcript and off they are from pre-compaction, insert the relevant context, before the assistant acts on it"
- Neighbour: Workings. Workings asks how a thing is or will be done; Proposal puts forward something that is not yet chosen. It asks for a judgement and is not a go to start.
- Before: Before showing a plan, look for the plain improvements the curator tends to suggest: do independent parts at once, let a script or hook do it, reuse what exists, skip a repeat. Give for each whether it can be done, what it gains and costs, and why it was taken or left.

