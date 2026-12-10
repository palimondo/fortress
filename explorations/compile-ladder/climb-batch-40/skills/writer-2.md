I fixed the cold read's flags in one commit, `da957c7a6d`. I took 14 of its 18 flags and left 4. The lint is clean and nothing is pushed.

## What changed, and why

- **`interpreter.md`, "What walk checks", the bullet on a function more specific than a functional method.**
  - **The risk:** a worker could misread three things.
    - Whether the trait or the method had to have static parameters.
    - Whether a call runs the library's method for every such function or only a generic one.
    - Whether the last "It" meant walk or the checker.
  - **Now:** walk refuses the function only where the function and the program's own trait both have static parameters. Beside a functional method of `FortressLibrary`, walk loads the function also where both have static parameters. A call that both fit runs the method. The checker is named in its own two sentences: it refuses the function beside the program's own trait and accepts it beside `FortressLibrary`'s method. R-1425 is cited once.
- **`interpreter.md`, the two busy cores at one thread.**
  - **The risk:** the sentence gave a number with no step that used it.
  - **Now:** it sits in "The model program", next to the script that runs the three quick checks at once. Each check keeps about two cores busy even at one thread, so the three ask for about six cores. The time of each depends on the other two. I dropped the F-480 citation from the part; `sources.md` keeps it.
- **`records.md`, "Timings and citations".**
  - **The risk:** a worker had to search for where `cpu family` and `model` come from. "Host" was named by no field in a report. A worker could also compare with an old timing on the model name alone.
  - **Now:** it names the `model name`, `cpu family`, `model` and `cpu MHz` lines of `/proc/cpuinfo`. It says to set a timing beside an earlier one only where both name the same CPU lines and boot time. A timing that names no boot time is comparable with none. The figure "45%" is cut.
- **`revival-changes.md`, "Dispatch and overloading", the paragraph on a function more specific than a functional method.**
  - **The risk:** "the narrower case" was a coined phrase. "Walk can load" read as either "sometimes" or "is able to", with no pointer to the exception.
  - **Now:** "Declare its body as a functional method of the subtype…". Walk "loads such a function, except in the case that `interpreter.md`, "What walk checks", names". "A method of `FortressLibrary`" became "a functional method of `FortressLibrary`".
- **The same section, the cache defect of the Meet Rule.**
  - **The risk:** "such a pair" could be read as also covering a pair inside one component.
  - **Now:** walk refuses "a program's operator that overlaps the library's" only with an empty cache. The sentence points to `interpreter.md`, "What walk checks", which already says how to run with an empty cache.
  - **Also:** "`FortressLibrary` declares `+`, `-`, `MIN` and `MAX`…", so the paragraph names the library one way. I checked this at `Library/FortressLibrary.fsi:2875-2891`.

`revival-changes.md` grew by 155 characters, from 20,339 to 20,494, and stays over its budget. The new words are a pointer and a narrower wording; they add no new claim about Fortress, so the admission test does not stop them.

## Flags left

- **Traits in other components (`interpreter.md` and `revival-changes.md`).** The cold reader asked what holds for a trait in another library component, or in a component that the program imports. The record does not settle this. The judgement's reading of the code suggests that the checker does check the functional methods of explicitly imported apis, but no test shows it. A ledger row or a probe would be its home.
- **The `ilkName` names on the compiler's prelude, without `FORTRESS_LIBRARY=one`.** The flag is partly wrong: the old text also covered only the one library. No test asserts the prelude's names for a string. The prelude is deleted at the switch-over, and walk's names are the rule.
- **What a comparison of timings from the same boot may conclude.** This is a decision not taken. The alternatives:
  - say that only a pair taken in one run measures a difference, so a same-boot comparison only screens;
  - allow a comparison against the program's own last run, which is the change the curator approved for `mg-run.sh`.

  This waits for `mg-run.sh`'s change.
- **The library remedy in `revival-changes.md`, line 19.** The flag asked for a sentence saying that beside a library trait such as `Vector`, only a rename applies. It would add a claim that needs the admission test. Its home is the regression quiz's case 24, or a line in `interpreter.md`.

## For the coordinator

No flag taught a workaround, so I deleted none. The defects these passages describe are ledger rows R-1385, R-1425, R-342 and R-918, all open.
---
session 9c365f3e-617b-4184-a9dd-7dc2dd135775 turns 17 cache writes 20104 reads 809145 output 9615 labels {'ephemeral_1h_input_tokens': 20088, 'ephemeral_5m_input_tokens': 0}
