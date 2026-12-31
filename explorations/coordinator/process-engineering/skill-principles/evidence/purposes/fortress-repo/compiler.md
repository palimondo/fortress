# What the rules of `references/compiler.md` are for

This is for the writer of the part. `read/fortress-repo/references/compiler.md` holds its facts, with a mark `[[compiler n]]` where a rule stood. The numbers are those below.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers.

**worker**
: Agent that does one task. It is the reader of the part.

**reviewer**
: Agent that checks a worker's change before it lands. The batch's file for it is `explorations/coordinator/batch-roles/skeptic.md`.

**prelude**
: Three files of the compiler's own library, which the compiled path uses until the switch-over.

**count stage**
: Script that runs the compiled checker over the interpreter's library and prints the errors in a table.

How to read a purpose:

- **Moment:** when the worker should think of it.
- **Protects against:** what happened, or would happen, without it. Where nothing that happened is on file, it says so.
- **His words:** one message each, by its ID and its time in UTC.
- **Rests on:** whose word it is.

---

## Where a change goes

### 1. The prelude is about to be deleted, so work goes where it lasts

**Moment:** a program fails on the compiled path because the prelude lacks something or does it wrongly.

The one library replaces the prelude at the switch-over. The switch-over is there so that nobody ports the interpreter's library into the compiler's. A declaration added to the prelude, or a repair of its own text, is lost work.

The purpose is to save lost work. It is not to leave the prelude wrong. A piece of the prelude that moves into the one library has to be correct, so its defect is mended there. Otherwise one test means two things, by the library against which it runs. He had to tell the coordinator this in December, when it held on to the rule against its purpose.

The copy keeps what the decisions settle: no new declaration, the two exceptions, the piece that moves, and the wrong helper that is mended in its Java. P-38 also says that the rest of the prelude's text is not repaired. The old text of this part didn't say it. `revival-changes.md` does ("Do not fix them in the prelude").

**Protects against:** in December the prelude's operators that saturate and those that wrap had each other's spelling. The coordinator wanted to leave that to the switch-over, because of this rule.

**His words:**
- `6b7a61d1-3d3d`, 09-20 14:39: "I fully believe that the compiler second library is just a bootstrap and we need to get rid of it."
- `6311a6f2-dd6e`, 10-26 04:47: "The whole point of the switchover is to avoid the need to port walks library into the compilers library."
- `8b9fd691-58bf`, 11-08 15:17, behind the two exceptions, as P-37's history quotes it: "We must fix it once and for all, even before switchover, and bring the two implementations to do the same thing."
- `74aafbfb-2529`, 12-16 01:36: "you are creating a problem for yourself that the same tests have different meaning depending on against which library they go. … You are creating a problem for yourself by holding on to this rule. Its purpose was different."
- `e433947e-e5d3`, 12-16 01:38: "this piece of work is moving from prelude to the one library. So it needs to be correct. Therefore, we have to fix it."
- `fcfd6d16-ea01`, 12-14 12:31: "carry over every newer word from those compiler things where they are better than what is in the interpreter library."

**Rests on:** him (P-37, P-38).

### 2. A change reaches everything that holds the same thing, or that a test has pinned, in one commit

**Moment:** a class, a message or a helper's result has just been changed, before the commit.

Three cases stand in the part, and each has its fact in the copy: a class that `src-one` holds a second time; a diagnostic whose whole text a `.test` file pins, also by line numbers that move; and a compiled test that pins the old result of a helper. The tool that finds the pinned places is the `grep` in the copy.

**Protects against:** the two libraries behaving differently without anybody having wanted it, and a red suite at the gate for a message that somebody improved. On 8 October, 224 of 549 `.test` files pinned a whole diagnostic. No accident is on file.

**Rests on:** the coordinator and the skill writer. The rule on pinned messages comes from an audit of the skills (`skills-distillation-audit.md`, A6). The sources say that he approved the audit's items on the review page on 2026-10-08, and give no words of his. For the helper's test, P-38 stands behind it.

### 3. A limit of today's compiled path is met in the program, and stays visible

**Moment:** the compiled path refuses a program or a test, for a reason that isn't the subject of the work.

A program writes the form that compiles. The one library's text is right as it is, and isn't bent to a limit of the prelude, which goes away. If the limit itself is what the test needs, the test names it as an expected failure. Then the day on which the limit falls is seen. Beside it, a test of the checker alone keeps what already works.

It isn't the rule for a gap of the one library or for a fault of our own code: these are mended (library 3, tests 4). It is for a limit that goes away with the prelude, or that isn't what the worker was sent for.

This purpose is part of a larger one in `tests-writing.md`, how a defect is recorded. That file is the better home for the form of the two tests.

**Protects against:** the compiler's gaps written into the library, and a gap that nobody notices when it closes. No accident is on file.

**Rests on:** the coordinator and the skill writer. The bound on the library's text came in when a fresh reader asked for which programs the workaround was (sources, the cold read of 2026-10-30). The pair of tests follows a pair that stands in the tree (F-437).

### 4. What is decided or known about this place is read before work on it

**Moment:** about to change how the class writer finds a common supertype, how numbers or arrays are stored, or about to dig into a class that doesn't load.

These places look like open engineering questions, and the obvious way is one that was weighed and not taken. For the common supertype, the obvious way is ASM's own, which loads classes. For storage, six decisions together say what it is to be. For a class that doesn't load, two rows of the ledger already name causes.

The entries' numbers stand in the copy. `SKILL.md` has the general rule, to look for a defect's rows before the investigation. These are cases of it.

**Protects against:** a design that has to be taken out again, and a cause that is found a second time. For the frames, P-200 says what the old way did: it loaded a second copy of each library class that it asked about.

**His words,** on how the line about the arrays should look, not on the rule:
- `aebafbd7-325a`, 12-13 01:39: "Why not shorter array design section call bit names? Why quote size of what it returns?!"
- `eba48116-c094`, 12-13 01:51: "Full tool path wastes tokens! Positions are enough."

**Rests on:** the decisions are recorded in POSITIONS. That they are read first at these places is the coordinator's word.

### 5. Before an edit, the worker sees the whole way that a feature takes through the system

**Moment:** a feature is to be added or mended, or an edit in one phase needs what comes before and after it.

A feature runs through the grammar, the checker, walk, the code generator and the prelude. Walk and the compiled path part after the phases. The two notes show all places at once, so the edit goes where the fault is and not where it shows.

The notes were written in September, before most of the revival's work. So they are a map to the places, and no proof of a state. The code and the ledger are.

**Protects against:** a fix in the wrong place, and a claim taken from a note that has become false. The audit found two such: that walk has no coercion, and that the checker can't check `nat` parameters.

**Rests on:** the coordinator, from the audit (`skills-distillation-audit.md`, C3 and C4). The sources say that he approved it on the review page on 2026-10-08, and give no words of his.

A strong model greps for a line number anyway. It doesn't know that the notes exist, or that they are old.

### 6. A new case goes through the place that decides such cases

**Moment:** a new kind of place in the generated code needs a descriptor, and a boolean parameter would do it quickly.

One function knows how a tuple is spread, and each caller names the role of its place. A flag, or a second walk over a tuple's elements, brings back the many small deciders that this function replaced. Then two places disagree about one value, and the JVM refuses the class.

**Protects against:** the state before December, when several functions spread tuples, each in its own way (F-561). F-561 calls the flag the choice that a later worker would get wrong.

**Rests on:** the worker who built the function, and the coordinator who took it into the record and the skill.

---

## How a change is shown to be right

### 7. An answer that is kept is given only to the same question

**Moment:** the checker's choice of a declaration comes to depend on something more, or a memo is added to make the checker faster.

The key has to hold everything that the answer reads. If it lacks something, the checker gets faster and silently accepts a wrong program, or chooses another declaration. No message shows it. So the reuse is held against a fresh computation: two calls that differ only in the new thing, or an audit of one full run in which each reused answer is computed again. One difference means that the reuse is wrong. It is mended or dropped, and what was shown before is shown again.

`interpreter.md` has the same purpose for walk's cache of choices (`Numerals.Keys`).

**Protects against:** what was found in December in the patches for the kept choice, by asking what the answer reads that the key does not hold. The key did not tell a folded quotient from a folded negative constant, so the program compiled and gave another value. The second gap refused a valid call (`explorations/compile-ladder/rung-checker-choice-of-declaration/REPORT.md`, section 3). On the good side: the checker's speed-up of October recomputed every reused answer and found no difference (F-235).

**Rests on:** the coordinator and the workers. The coordinator explained it to him on 10-14 at 19:18 (`5519ef78-f7b7`): "If the memo's key is too coarse, it reuses an answer where it doesn't apply." He asked for plainer words (purpose 11), and did not object to the thing. The audit's steps are the coordinator's.

### 8. The test is one that can show the fault which this change can bring

**Moment:** choosing what to run after an edit.

Some faults pass every test that one would run by habit. The copy names, for each of these, the kind of change and what sees its faults:

- A binding moved onto another helper: the checker accepts a signed helper for an unsigned type. Only values that the two readings tell apart show it, on each path.
- The array store: walk never runs it. Its own unit test does.
- The generated code, the class loader or the library: a call of a method that isn't there is found only when a program comes to it. The link check reads all classes.
- Transactions, top-level mutable state, the class loader's first load: they fail only when tasks run at once. The runs at four threads see it.
- The checker's kept choice: purpose 7.

These are cases of one thing. The conditions under which each run is right are facts, and they stand in the copy. Whether a new finding of the link check is mended or recorded is the rule of `tests-writing.md` for every defect.

**Protects against:** a green run that proves nothing. No accident is on file for these places.

**His words,** on the tools that no part named, the link check among them:
- `166cb8c1-c7e4`, 12-24 08:53: "these scripts weren't documented, they need to go to skills, as a script part of the skill"

**Rests on:** the coordinator. That the link check stands in the skill at all: him.

### 9. A change that is meant to change nothing is shown to have changed nothing

**Moment:** code of the checker or the code generator was only moved, joined or made faster.

The suites can't show it, since they look only at what they assert. So the outputs are compared whole: the class files for the code generator, and the count stage's two tables and whole output for the checker. A difference is read, not waved through. Then the change is mended, or the report says why the difference does no harm. An order that moved is a difference too, since the output's order is now fixed.

A comparison that couldn't have seen a difference proves nothing. So a failed negative control means that there is no result.

After a second pass that made the checker faster, its results are held against those of the correct change, not against the old code.

`SKILL.md` says the same of a refactoring, in one sentence, and points here.

**Protects against:** a speed-up or a tidying that quietly changes what the checker accepts. See purpose 7 for a real case. The allowance for lines that only moved was dropped because it was no longer needed.

**His words:**
- `f940a611-001b`, 10-16 19:47: "Seems like we can simplify things when the hashes are now stable, so dropping it will simplify/speed-up things? Then go for it."

**Rests on:** him, for the order and, through P-148, for a speed pass that leaves the results as they were. The comparison of class files is the coordinator's, from the review of climb batch 42b.

### 10. A quick try answers a question, and the built tree gives the result

**Moment:** the class compiled into the scratch folder works.

The quick way puts one class before the build's. The build is the only place where the whole tree is compiled together, with the caches made by it.

**Protects against:** a result that holds for a mixture that nobody will ever build. No accident is on file.

**Rests on:** the coordinator and the skill writer. A strong model does this without being told. The conditions of the quick way itself, such as the fresh copy of the caches, are facts and stand in the copy.

---

## The checker's time

### 11. The checker stays fast enough to use, and whoever changes it sees to that in the same task

**Moment:** a change of the checker is correct, and its tests pass.

Correctness comes first, and speed right after it. The checker may become slower when it learns something new. But new checks made it slower many times over, until the gate ran out of time and nothing could land. Each time, one more pass made it faster than before. That pass belongs to the task, so that nobody has to do it by hand after the landing.

What follows from this, as steps:

- The correct change is committed by itself first. So the speed pass has something to be held against (purpose 9), and can be dropped.
- The base build and the change are timed, one after the other, also where the brief gives an older time of the base: a time holds only for its machine and its boot (record 5).
- The speed pass starts from a profile. Where the profile shows no gain, there is nothing to do, and the report says so.

**Protects against:** October, when the count stage took 959 s on an idle machine, past its own limit of 900 s, so rungs could not land (`5eaa881e-4de1`).

**His words:**
- `25d6da7e-8db1`, 10-14 19:03: "there is no such a thing as too fast a checker … ensuring the correctness is priority number one in ensuring performance of type checking is priority number two. Or even one and a half."
- `51b630e7-2c41`, 10-14 19:16: "after checker changes we always measure the performance impact and after the initial correctness pass we follow it up with a performance optimization pass. Ideally this would be done within the worker's rung and validated by the skeptic. Not as an extra post landing manual process that we are doing now."
- `a3533eb4-2dfc`, 10-14 19:20, on the coordinator's phrase "keeping every answer": "That compressed phrasing isn't obvious to me and I doubt fresh workers would get your meaning either."
- `00fc395b-1c03`, 10-21 22:41, the reason: "the motivation here is to as we are extending the type checking, not to make it so slow that it's unusable. … it is not that the checker cannot ever slow down if it gains new functionality. It is that usually it got orders of magnitude slower, and then another focused optimization pass has made it even faster than …"

P-148 in POSITIONS says that this part, "The checker's time", gives the steps, their commands and what is reported. So the section keeps its name, and the steps stay findable there.

**Rests on:** him (P-148). The commit of its own and the profile are the coordinator's.

### 12. The timing only has to catch a checker that is several times slower

**Moment:** the two times are there, and they differ a little. Or the machine is busy, and one wants a better measurement.

One run of each tree is enough. The worker says what it saw, and goes on. A small difference deserves no second run, no waiting for a quiet machine and no paragraph.

**Protects against:** what the coordinator had built by 16 October: a lock, runs in a fixed order, three rounds with medians, the load written into each log, and a limit of 6 %.

**His words:**
- `39762a49-53ee`, 10-17 10:28: "we are... trying to address slowdowns that are orders of magnitude. You do not need to over-engineer the measurement strictness by locking and excluding other parallel activity on the machine"
- `d31310e8-d782`, 10-17 10:29: "we don't need to run it 3 times. That's also over-engineering in this case."
- `9ae06bfb-b7ae`, 10-17 10:30: "It is basically a smoke test. … you will see whether the new checker implementation is 3 times slower than the old one … So formulate the description of this in the skill in a vague way, sufficiently vague way, so that you do not sweat bullets"

**Rests on:** him. He also said how it is to be written: vaguely.

### 13. Whoever reviews a change of the checker measures it himself

**Moment:** a review of such a change begins.

The reviewer runs the count stage himself, once on the base build and once on the change, and sees whether the times are about the worker's. If a speed pass changed code after the correct commit, he also sees whether the results of the two commits are the same. For each commit that he runs he needs a worktree seeded at it (`worktrees.md`).

**Protects against:** a claim about the checker's time or its results that only its author has seen. No accident is on file.

**His words:** `51b630e7-2c41` (purpose 11): "validated by the skeptic".

**Rests on:** him, that the reviewer checks it. The way of doing it is the coordinator's.

**Belongs elsewhere:** it is a step of the reviewer's role. `explorations/coordinator/batch-roles/skeptic.md:26` already has it, for a batch, and points to this part's section on the checker's time. It has the count run once on the base build and once on the rung, and neither again after the reviewer's own repair. The old text here asked for the worker's correct commit and for the head. The two agree where no speed pass changed code. Where one did, the look at the two commits is what this part adds. So the section must keep a sentence for the reviewer, since the role's file sends him here, and it needs no steps.

---

## What is told, and what is run again

### 14. The report carries what the next one needs in order not to run it again

**Moment:** a run has given its result, or something was decided on the way.

For the comparison of class files: its line of totals, or the difference and why it does no harm, or that the control failed and there is no result. For the checker's time: the commit of the correct change; the seconds of each run; whether the tables and outputs are equal; that the results after the speed pass are those of the correct change; what the profile showed where nothing was gained; the number of reused answers in an audit and how many differed. A long method that was put on the list in `MethodSizeJUTest`. An order in the output that moved and stays moved.

**Protects against:** a reviewer or a gate that has to repeat a run of half an hour, and a departure that nobody hears of. No accident is on file.

**Rests on:** the coordinator. What every report holds stands in `records.md`. Here only what is special to these runs is needed, and most of it follows from purposes 9 and 11.

### 15. A run is repeated only when the code has changed

**Moment:** the second pass is over, and the list of steps seems to ask for all runs again.

If the pass changed code, the count stage and the nearest tests run once more. If it changed nothing, the earlier results stand and are cited.

**Protects against:** minutes of a busy machine for a result that is already there. It came in after the review of a climb batch.

**Rests on:** the coordinator. It is one case of the rule in `SKILL.md`, "Reuse each result", and needs no words of its own here.

---

## Which rules a strong model follows without being told

I know this only by judgement. Nothing was tested.

- Follows by itself: a real build after a quick try (10); a grep for a line number (5); reading a class on both sides when it differs (9); no repeat of a run without a change (15).
- Does not know, since it is local: the prelude goes away (1); the second copies in `src-one` (2); the pinned diagnostics (2); that the maps exist and are old (5); that the checker's speed is part of the task (11); which run sees which fault (8).
- Does the opposite by habit: it measures too carefully (12), and it holds on to the letter of the rule on the prelude (1).

## What stayed in the copy, though it sounds like a rule

- **Remedies of the compiler's limits,** such as "Give the varargs declaration its own name", "Write `NOT (r = 0)`" or "Compare strings without an assumption". The compiler sets them. Each belongs to the limit beside it. They serve purpose 3.
- **Conditions of a tool or of the JVM:** the frame writer to use, a `static final` field written only in `<clinit>`, a signature that maps to Fortress for each method of a helper class, how the tasks of a JUnit test start, a fresh copy of the caches for each quick run, a new scratch folder for a timed run, a run only after a compile that exits 0, the length of a method and what to lower or split.
- **How to use a command,** in "The `fortress` commands", "Running", "Before an edit" and "Testing an edit here".
