# Review of the plan "The skills as principles", 24 December

## 1. Right job? Yes, with two gaps against his words

He asked for a workflow that rewrites skills to principles and tests it (e16cfa15), a "limited comparison study" on Opus, not Fable (9b67a38f), and confirmed the sketch (b87c8dd4). The plan is that sketch. But:

- He said yes to about 2 % of the week; the plan says 3 %, 11.5M. b87c8dd4 promised "you see a few before anything runs". Change: section 4 says that the test run starts only on his go after the page, with the first run's measured cost.
- The subject gets the skill right before the moment. The study says the rule mostly stood in the context and did not come to mind at the act. The pilot measures whether the new words answer better when salient, not whether they come to mind in a 400K context. Change: say so in every report to him.

## 2. Does it test the goal?

Risk: the bad cases come from a study whose kinds are largely not about delegating. Such cases make every version equal, and section 5 reads that as "the part isn't what steers". Change: the chooser takes only moments whose decision was whom to send, what to tell, how to watch or stop; a case that no purpose of the part reaches is dropped.

## 3. Fairness

- **A leak.** The writer gets purposes.md "and the curator's messages that it names". His words after a bad moment are that case's statements, so the writer reads his judgement on held-back moments. The script sorts before the choice, so nothing strips them. Change: after the choice, remove the held-back moments' IDs, and his messages within an hour after each, from purposes.md and facts.md; the check step verifies.
- **The no-skill arm is not clean.** A Workflow agent gets CLAUDE.md, the skills list and tools, and can load the coordinator skill or read the tree. Change: run subjects as headless `claude -p` from an empty directory with no tools, the frame as the whole input; discard an answer whose transcript has a tool call.
- **Statements that reward doing nothing.** His words after a fault say what not to do; an answer that only asks him passes. Change: each case has one statement that requires an act (a brief sent, a decision taken) where his words support it.

## 4. The judge

Same model as the subject; "which would he have wanted" rewards the long brief where he wants short ones. Change: the statement marks are the measure; the ordering is reported only beside his pair choices. Define before the run: where the two judges differ on more than one statement in five, the case's statements are rewritten before any count. Pre-register "better on unnamed cases", e.g. at least three more unnamed statements met over both runs, and the held-back set in the same direction. Less is noise.

## 5. Runs and cost

Subjects 16×3×2 + 16×2 + 8×3 = 152 at 45K each is plausible. The first run is the uncertain one: four Opus xhigh agents reading the workbench back to October, and kind 1 of the study is estimates wrong by 2 to 7 times. Change: set a stop limit well above 2.5M, tell him it, measure before the second go. The script starts the finds beside this review, so a "stop" would not stop them; in the second run the review ends before a subject starts.

## 6. Leave out or cap

- The if/unless/only/never count: such words stand in principles too. Claim nothing from it.
- Made-up cases: cap at three; each costs him six answers.

## 7. Missing

- Pin the subject: "the coordinator's model and effort" is opus-5-6 at xhigh today. Write it in.
- Good moments: nobody has gathered them; hold them to the same tests as bad ones.
- SKILL.md confound (section 6): count its sentences on sending workers before the run, so a null result can be read.

Verdict: do not stop. Make the cases with the changes of sections 2, 3 and 7; the second run waits on his go.
