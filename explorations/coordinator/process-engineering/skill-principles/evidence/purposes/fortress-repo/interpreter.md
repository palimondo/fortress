# What the rules of `references/interpreter.md` and `references/toolchain.md` are for

This is for the writer of the two parts. `read/fortress-repo/references/interpreter.md` and `toolchain.md` hold their facts, with a mark `[[interpreter n]]` where a rule stood. The numbers are those below. Purposes 1 to 10 stand in `interpreter.md`, 11 to 14 in `toolchain.md`.

**curator**
: Person in charge of the restoration of Fortress. He dictates, so his words hold slips of dictation. They stand here unchanged, with `…` where something is left out.

**coordinator**
: Session that talks with him and sends the workers.

**worker**
: Agent that does one task. It is the reader of the two parts.

**walk**
: The interpreter.

How to read a purpose:

- **Moment:** when the worker should think of it.
- **Protects against:** what happened, or would happen, without it. Where nothing that happened is on file, it says so.
- **His words:** one message each, by its ID and its time in UTC.
- **Rests on:** whose word it is.

There are few rules here. Nearly all of both parts is facts, and most of these purposes are cases of a wider one in `SKILL.md`, `compiler.md` or a tests part. Each says so. The ones that belong to these parts alone are 7 and 12 to 14.

---

## Walk's faults

### 1. A test says what is right, also where walk answers wrongly today

**Moment:** a test comes upon one of walk's departures in "Numbers", and the value that walk prints is at hand to be asserted.

The test asserts the answer of the rules. It is written as an expected failure, so that it turns red on the day on which walk is mended. A test that asserts today's wrong answer would hold the fault in place, and would later look like a reason not to mend it.

One departure is different: a size of 2^31 or more, read as a value. The old text asked that no test assert any value for it. The reason was once that the rules gave no answer. That seems to be out of date. The row R-387 now says that such a size is to raise `IntegerOverflow`, and that `tests/NatBigSizeWalk.fss` asserts walk's `ZZ64`. So the exemption is for the coordinator to settle, and the writer should not write it anew.

**Protects against:** a wrong answer that becomes the expected one. No accident is on file.

**His words,** on the passages themselves. He would rather have the fault mended than taught:
- `024ac48b-e28f`, 11-08 07:51: "we need to resolve that ledger row so that it doesn't leak out and not extend the skill with knowledge about internal deficiencies of the walk interpreter."
- `5100b548-f69c`, 11-23 08:30, on a departure of walk in this list that is gone since: "Why do you keep pushing sit like this forward, inflating skills with workaround instructions, instead of fixing this properly?!?"
- `10c1b14a-8cc2`, 11-23 08:47: "Position: clean up as we go, to increase the coherence of the implementation on both paths, now that we are at switchover. Don't just document and swipe issues under carpet in the gap ledger."

**Rests on:** him for the mending (P-180). How a deferred fault is tested rests on `tests-writing.md`, "How a defect is recorded". The sentence here is the skill writer's.

**For the writer:** `tests-writing.md` is the home. Here a pointer is enough. Purpose 3 of `compiler.md` is the same thing for the compiled path.

### 2. The repair goes to the code that runs

**Moment:** walk is wrong at a coercion, a chained comparison, an assignment, a `case` or a `typecase`, and the worker has found the desugarer that treats this construct.

Both paths run the same phases, so the desugarer looks like the place. But walk has these desugarings switched off, and evaluates the constructs itself. A repair in the desugarer would leave walk as it was, and change the compiled path. The facts beside the mark say where walk does each.

**Protects against:** a repair that has no effect on walk, and an unwanted change of the other path. No accident is on file.

**Rests on:** the coordinator and the skill writer. The list and the rule came from `compiler.md` in October, after a cold read.

**For the writer:** with the facts in place, a strong model draws this conclusion by itself. `compiler.md` 5, to see the whole way of a feature before the edit, is the wider purpose.

### 3. An answer that is kept is given only to the same question

**Moment:** the way in which walk chooses a declaration for a numeral has just come to depend on something more.

Walk keeps its choices in a cache. The key has to tell apart whatever the choice now looks at. Otherwise walk gives one call the answer of another, without a message. The other side counts too: if whole classes of calls are no longer kept, walk chooses anew each time, and a program that compares numerals in a loop does not come to its end.

**Protects against:** both have happened, in one change of November. For `y: Byte`, the call with 300 after a call with 7 would have run the kept conversion of 7. The first repair kept no such choice at all, and the demo `BiCGSTAB`, otherwise done in about 70 s, was still running after 170 s (`explorations/compile-ladder/rung-numeral-most-specific/REPORT.md`, sections 1 and 9).

**Rests on:** the worker who mended it, and the coordinator who took it into the skill.

**For the writer:** the same purpose as `compiler.md` 7, for the checker's kept answers. One wording can serve both, with the name of the key at each place.

---

## Tests and evidence

### 4. A test rests only on what is the same at every run

**Moment:** a message of walk's about an ambiguous overload is about to go into a test's key, or into a comparison of two runs.

The message names the two declarations in an order that changes from run to run. A test that holds the order passes today and fails tomorrow, though nothing is wrong. The declarations, and that walk refuses, are the same at each run.

**Protects against:** a red suite, or a difference between two trees, that means nothing. On one test, the same declaration came first in 11 of 16 runs (ledger R-430).

**Rests on:** the coordinator, from the climb batch that found it (F-108).

**A strong model** does this once it knows the fact, and the fact stands in the copy. The rule adds little to it.

### 5. The test is one that can show the fault

**Moment:** a native has been bound in a method of a generic trait or object, and the program loads.

Walk looks at such a binding only when an instance is made. So a program that loads proves nothing here, and the test has to make an instance.

**Protects against:** a binding that is thought to be right, and stops the first program that uses it. A review of climb batch 24 found that such a program loads (ledger R-864).

**Rests on:** the coordinator and the skill writer.

**For the writer:** a case of `compiler.md` 8. The sentence in the copy carries it.

### 6. A claim about a limit is shown under the limit

**Moment:** the worker writes that a run fails, or passes, for lack of memory. Or a test passes, and the change was one that makes large values.

The setup's heap is sixteen times the one that a user gets. So what passes in the worker's shell can die for the user. The run with the user's heap shows it.

**Protects against:** what happened in September. A test for the integers passed at 4 GB and at the harness's 768 MB, for two rounds of repair. At 256 MB it died with `OutOfMemoryError`, because a shift built a number of some 268 MB before it looked whether the result fits (`explorations/compile-ladder/rung-int-semantics-walk/REPORT.md`, sections 3 and 4.4). It was a real fault, and it was mended.

**Rests on:** the coordinator, from that change.

The old rule spoke only of a claim "near a memory limit". The case was the other one: nobody claimed anything, and the test was green.

---

## Walk's speed

### 7. Walk's speed decides nothing, so no work goes into measuring or raising it

**Moment:** a run under walk is slow, and it seems natural to time it, to compare the old code with the new, or to make a hot spot faster.

Walk is there to be right. Fortress's speed is judged on the compiled path. He compares walk to a debug build in Swift. A timing of walk feeds no decision, and it takes the machine from others.

One comparison is wanted, and it is made by the script of the model program at each landing: whether a program has become much slower than at the last landing. It is there to catch a large slowdown that a change has brought. If a change makes walk several times slower, that is a fault of the change, and it is mended, as in purpose 3. The worker's own timings are not needed for that.

**Protects against:** the habit. In October the coordinator ran old and new code against each other, twice each, to explain a check that took a few seconds more. He had already had such measuring removed from the skill once, for the checker.

**His words:**
- `6620d095-7f3f`, 09-19 16:43: "I don't care how slow the interpreter is, because when we, once we get the compiler running, then we will be talking about performance. … we cannot judge performance on unoptimized builds in, in Swift."
- `3afca42d-7c3d`, 10-23 18:56, after the coordinator had quoted both sentences of the rule to him: "This rule is fine. It is telling you not to measure work."
- `6a2d0b58-fc9a`, 10-23 19:02: "it is clearly something you have an instinct from your pre-training to perform. … And I don't want to make another rule from it that prevents you to do anything about measurements. We are fine as we are. The rule is in."
- `8d6f9147-bd9f`, 12-09 15:07, on the check of the model: "You know that its purpose is to spot major performance regressions. Maybe we should be timing them individually and like considering their performance, that each of them runs approximately like it ran last time."
- `594a796e-9a80`, 12-10 14:25, when the check had become much slower: "we should investigate the performance regression and fix it."

**Rests on:** him (P-29, P-30). The rule's wording is the skill writer's, and he has confirmed it.

**The model does the opposite by habit,** so this one needs its place. It holds for walk. For the compiled path, speed is the goal.

---

## The model program

### 8. The check of the model is run by the one who lands, once, and in its quick form

**Moment:** an edit of the library or of walk is done, and the model program looks like a good last proof. Or the quick checks have passed, and the full ones seem safer.

Two forward and backward passes compared with reference values show that the mathematics still holds, and that a change of the library, of the arrays for example, did not break it. Whoever lands the work runs it, once, on the merged tree. A worker's own tests show the worker's own change. More passes show the same thing and take many minutes.

So the condition is the brief: it asks, or the check isn't run. The condition stands as a fact in the copy, for the check under walk, for the word `full` and for the compiled check.

**Protects against:** in October the check had run for five minutes, some 30 passes for each program, before he asked. In September about ten changes had each run the long checks, about 80 minutes each time (`explorations/coordinator/process-engineering/walk-timing-rule-archaeology.md`, 1.3).

**His words:**
- `367df0ef-ab18`, 10-08 16:20: "Yes, but only if they run few iterations. Not a full training that takes ages."
- `d0e6fb45-efe2`, 10-08 17:49: "we just need to check that the math works and … that the library modifications that we are running, like the arrays or something, that we do not break those. But like, it needs to run under a minute, okay? That's the goal. Otherwise, it's useless waste of time." The limit is two minutes since 12-09, for three programs.

**Rests on:** him, for the short form and its purpose (P-30). That the full checks run only when somebody asks is the coordinator's wording. He has not answered it. That a worker runs none of its own accord follows from `SKILL.md`: the whole is checked once, by the gate (`core` 10).

**Belongs elsewhere:** who runs it at a landing is in the role files, `explorations/coordinator/batch-roles/landing.md`, step 1, and `gate.md`, step 3. `library.md`, "Designing a change", has a line that sends its reader here without saying that a brief has to ask for it.

### 9. The checks give their own verdict

**Moment:** the model's checks have run, and their files are full of numbers.

Each program compares its numbers with the reference by itself and says whether all agree. So the verdict line and the exit answer the question. The printed numbers are not compared again by hand, nor with those of an earlier run.

**Protects against:** time spent on a comparison that the program has made already, and a finding from numbers that nobody asserts. No accident is on file for these checks.

**Rests on:** him, through P-103, that a suite's verdict is the check. His words are under `core` 9. For the model's checks, it is the skill writer's sentence.

**For the writer:** a case of `core` 9. The facts beside it say what a pass looks like.

### 10. The model's text is shown to him before it changes

**Moment:** a line of one of the three model programs would have to change to get past a check or a limit.

The three programs show what Fortress is meant to look like. The library and the vocabulary fit themselves to them, and not the other way round. So the first question is whether the repair can go into the vocabulary or the library. If a line of the model does have to change, he sees the old line and the new one, and decides. The worker's report carries them to him.

The loaders of the weight files are part of the programs, but they need no such question. The worker mends them, and the report says how and why.

**Protects against:** September, when a repair turned a `+` of the model into a function call, `planeSum(mask, …)`, to get past an overload check.

**His words:**
- `9540c681-87a1`, 09-19 18:13, under the two lines: "NO. NO! NOOOOO! That’s not Fortress!"
- `a9ed8f2a-9398`, 09-19 18:02: "if we found a minimal fix for the C4, like just show it to me."
- `594a796e-9a80`, 12-10 14:25, on the loaders: "they are model programs but you can fix them and inform me how and why without asking for my permission first."

**Rests on:** him (P-87). The decision says that the diff is shown before the change is built. The old sentence here said only that it goes into the report, which a reader can take for afterwards.

---

## The tools and the generated sources

### 11. An upgrade begins with what the last one taught

**Moment:** the version of the JDK, of Scala or of ASM is to change.

Each earlier step broke in places that nobody had predicted, and the plan says where and how each was mended. The next step meets the same places.

**Protects against:** finding these breaks a second time. For JDK 11 alone the plan lists three, none of which had been foreseen.

**Rests on:** the coordinator, from the audit of the skills (`explorations/reviews/skills-distillation-audit.md`, C2). The sources say that he approved its items on the review page on 2026-10-08, and give no words of his on this one.

**For the writer:** a case of `core` 4, that nothing is found out twice. Few workers ever come to this moment, so the pointer with its command is enough.

### 12. A generated file is changed through its input

**Moment:** a fault shows in a file under `nodes/`, in `FortressAst.scala`, in a parser or in `Operators.java`, and it could be mended right there.

The next build writes the file anew, and the edit is gone. These files are committed, so they look like sources that one may edit. That is what the worker has to know. The facts beside the mark say which input makes which file.

**Protects against:** a repair that the next build removes. No accident is on file.

**Rests on:** the coordinator. A strong model does this once it knows that a file is generated.

### 13. A change of the grammar reaches the second grammar too

**Moment:** a rule of `parser/*.rats` has just been changed, and the tests pass.

The template parser holds its own copy of each module. Without the same change there, the templates in a program's own grammar still speak the old syntax. The suites hardly look there, so they stay green. The two copies differ in places, so the change has to be made to fit, and not copied over.

**Protects against:** two syntaxes in one language, which nobody notices. No accident is on file.

**Rests on:** the coordinator, from the audit (A7). The sources say that he approved it on the review page on 2026-10-08, and give no words of his.

**For the writer:** a case of `compiler.md` 2, that a change reaches everything that holds the same thing. This place belongs to it by name, since nothing else tells the worker of the copy.

### 14. A generated source that changes by itself is a finding

**Moment:** after a build, `git status` shows a changed generated file, and the worker has not touched its input. The hand goes to `git checkout`.

The same input should give the same output. If it doesn't, something in the build, in a tool or in the input has changed without anybody meaning it. To put the file back hides that, and the next one has it again. So the worker looks for the cause.

If the input was edited, the new output belongs to the change and is committed with it.

**Protects against:** a difference in the generator that everybody reverts and nobody explains. No single accident is named. The sentence stood in the project's rules until 27 September and moved to `explorations/repo-internals.md` then.

**Rests on:** the coordinator. No message found.

**For the writer:** a case of `core` 7, that a fault is repaired where it arises. The model's habit is the opposite here, so the place deserves its sentence.

---

## Which rules a strong model follows without being told

I know this only by judgement. Nothing was tested.

- Follows by itself, once it has the fact: the repair in the evaluator (2); no order of declarations in a test (4); a program that makes an instance (5); the input and not the output (12).
- Does not know, since it is local: that a cache keeps walk's choices and what its key has to hold (3); that a user's heap is much smaller than its own (6); the second grammar (13); that the model's text is his to change (10).
- Does the opposite by habit: it times what is slow (7), it runs the larger check to be safe (8), and it puts back a generated file (14).

## Which rules only name one case of a purpose that has its home elsewhere

- 1: `tests-writing.md`, "How a defect is recorded".
- 3, 5 and 13: `compiler.md` 7, 8 and 2.
- 9, 11 and 14: `core` 9, 4 and 7.
- The half of 8 that speaks of running it once: `core` 10.

## What stayed in the copy, though it sounds like a rule

- **Remedies for walk's limits.** Walk sets them, and each belongs to the limit beside it: "Write the static argument", "Declare it at the top level", "Write the value at the declared type", "Declare the function at the parameter's arrow type", "Give such a type another name", "Write the return type", "Make each type that extends `T[\A\]` an `A`", "Give a program's own type another name", "Extend `WriteStream`", and the form of a native over `FlatString` with its overload over `String`. They go when the fault is mended, by P-180 and his words under purpose 1. He does not want more of them. So the writer can shorten how they are said, but the list is no place to grow.
- **What the tree sets:** a helper raises only an exception that both libraries declare as an object. The numeral cache's key has to tell apart the calls that choose differently.
- **How to use a command or a tool:** the empty cache that shows a refusal of two operators; the words that a `load_exception_contains` key can match; how the attempts of a `tryatomic` are counted; `-debug stacktrace`; the timeout and the background for the checks of the model; a `<work-dir>` of its own; a new `<work-dir>` for a time that is compared; ASM's constants written fully qualified; the `touch` and the build after arity errors in the `S*Pattern` nodes.
- **When a check of the model runs:** when a brief asks for it. This stands three times in the copy, as in the old text. Once would do.
