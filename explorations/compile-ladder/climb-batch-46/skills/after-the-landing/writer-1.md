All seven places are done, in two commits that I have not pushed:

- `67f93112f2`, `fortress-repo`, with two `Remedy-test:` lines
- `1b064c017e`, the coordinator skill

I ran the lint on every changed file. The hits that remain in `fortress-repo` are on wording only, and I left them: "So" as an opening, a few sentences over 25 words, and "the start of the JVM". The hits in `batch.md` and in the coordinator's `sources.md` were there before.

## What changed

| File | Bytes before | Bytes after |
|---|---|---|
| `tests-writing.md` | 21,252 | 22,662 |
| `records.md` | 24,280 | 23,937 |
| `gate.md` | 9,614 | 9,926 |
| `compiler.md` | 57,016 | 59,523 |
| `batch.md` | 21,565 | 21,525 |

**1. A new case goes to its family.**
- The skill was not silent on this. "A new one goes beside its like" stood at the end of the part, too late to be read. "Write `Name.fss`" and "in its folder" sent the reader to a new file before that.
- I struck those two phrases. The rule now stands first in "Where a test goes", with two ways to find the family, the limits and the rename.
- The bullet on step 7 of the gate moved there too.

**2. The hand-over of a fact.**
- Four things in place of eight points: the fact in a sentence; how far it reaches, and above all if a build had been changed; what shows it; the section of the report.
- A clause on what a later worker would get wrong is welcome, and its absence holds no fact back.
- A fact is now "a finding about the language or the original tree that holds beyond your task". The old definition asked the worker to judge its use.
- "Whoever writes an entry asks what a later worker would get wrong without it." So this question no longer falls on the worker who only hands over.

**3. Step 7.**
- The declaration and the fifth argument are gone. Under FAIL stands who may clear the line.
- New: a program at a time limit, or without a result, stays on the list and its line is red. A renamed program that fails leaves the list and is not red.

**4. Places that an edit of the compiler has to reach.** All are in `compiler.md`.
- "Before an edit": the type of a new node with its rule in `TreeCheck`, and a new row in `STAGES` with `COMPARING`.
- "What the code generator does": `CodeGen.compile(e, Wanted...)`, and `LinkCheck.stamped`.
- "The runtime": a run-time class names no class of the compiler.

**5. The checker's target.** A paragraph after "Correct first, and then fast". It says that this is not the time of the count stage.

**6. A small difference in speed.** The design with pairs in turn and the least step. The text says that it shows nothing of a program's start, and that the benchmark suite has no design yet.

**7. The checker count.** It is "the number of errors that a programmer is shown of the component `FortressLibrary`". The distance also counts errors that only follow from another.

## Where I left the task

- **A refused program can hold several cases (1).** The task says one, since the first ends it. That holds for walk at load and for a program that dies. The checker goes on after an error (F-42), and tests of the tree pin four errors in one file. The text says so.
- **A third cause of a red count stage is struck (7).** `batch.md` also named an instrumented copy of the checker. The stage runs the tree's own compiler now, and F-53 names two causes.

## What you may want to decide

- **A promoted `XXX` test keeps its own file.** P-203 could also mean that the repaired case moves into its family's file. I left "Promoting" as it is. The alternative means fewer files, but the promotion is then no longer a plain rename.
- **P-212 does not say whether the JVM is warm.** `tests/RationalTest` took 0.9 s in a warm JVM and 3 to 4 s in a new one (F-634). So whether it meets the target depends on the reading. The skill repeats only what P-212 says.
- **The P-190 question on a changed build now lies with the record's writer alone.** `batch-roles/record.md` asks it. For a worker outside a batch, nobody is told to ask it.
---
session 26be3433-7be1-4e59-98e6-62fd3bf2cfdc turns 94 cache writes 245827 reads 2530851 output 39640 labels {'ephemeral_1h_input_tokens': 245799, 'ephemeral_5m_input_tokens': 0}
EXIT=0
