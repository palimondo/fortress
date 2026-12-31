I settled all 14 flags of the cold read, in one commit that I did not push. I ran no build and no Fortress program. I checked each new fact in the code or in its entry.

## The commit

`f2141b89ad`, "fortress-repo: the cold read of climb batch 46's landing". It holds eight files of the skill, `sources.md` among them. The lint's remaining hits are long sentences that quote a message, sentences that open with "So", and "an edit of". I kept these.

## Each passage, and what I did

**What `fortress run` checks** (`SKILL.md`, "The caches"; `build-and-caches.md`, "Before you believe a result", "Building" and "Symptoms of a skipped step"). Fixed.
- One passage said that a run compares the jars only with each other, and two said that it refuses older code. A worker could believe that old code runs unseen after a build, or not know which to believe.
- The code settles it: a run also compares each jar with the present build. New: "It reads no source, but it checks the program's jars, the library's too. If one is not of the present build, or if two were compiled against different texts of an api, for example, it refuses the program (F-673)."
- "Symptoms" now says that the silent case is "an edit of a body in a `.fss` file", since a Java method has a body too.
- Ground: `ProgramParts.java`, `builds`; F-673.

**Which of several helpers is bound** (`compiler.md` and `interpreter.md`, "Natives"). Fixed.
- "The one that takes the least" did not say the least of what, so a worker had to guess.
- `compiler.md` now says when a helper fits. It adds that a helper's `Object` parameter takes a value of every type: "So several overloads can fit, and then the most specific is bound (F-666)."
- In `interpreter.md` I cut the choice. Walk takes no helper's `Object`, so for the types in its table two methods cannot both fit.
- Ground: `NativeTypes.java`, `choose`; `StaticNativeApp.java`, `carried`.

**Errors that the count leaves out** (`compiler.md`, "The count stage"). Fixed.
- A worker would have taken an error that appears after a right fix for a fault of the fix.
- New: "The checker leaves out an error that another one can have caused (`scala_src/typechecker/FollowUps.scala`; F-42). If it has a cause of its own, it shows once the other is mended." And: "So the count can rise after a right fix."
- The part also says now that a step names the earlier steps that must have ended, and those that must have found no error.
- Ground: the header of `FollowUps.scala`; `StaticChecker.java`, `Stage`.

**"Test a binding with `compile`"** (`compiler.md`, "Natives"). Cut.
- Against the one library, a compile accepts a string with a wrong package name, and only the call stops the run. A worker would have reported a broken binding as good.
- The right step, a compiled test that binds the helper, already follows. The case that does not stop a compile now stands outside the list of cases that do.
- Ground: R-1850, F-298.

**A tuple of indices** (`library.md`). Moved.
- The sentence stood among the curator's decisions, so a worker could have asserted the fault in a test.
- It now stands under "Here the paths fall short today": "On the compiled path, a `typecase` or a dispatch does not take a tuple of `Index` types for an `Index` (ledger R-1853)."

**The library jar of a seeded worktree** (`worktrees.md`, "Seeding a worktree"). Fixed.
- The text still judged by the jar's presence, so a worker could start on an older build's library. It now asks for a jar "of the present build (the check above)".
- Ground: F-100; the seeding script checks the prelude's jars only.

**The check of a base build's jars** (`worktrees.md`, "Finding or building a base build"). Fixed.
- A worker had to work out the command. New: "Each is a link, and `readlink -f` prints the `<file>` that it leads to. For each, `grep -cFf <it>/ProjectFortress/build/implementation.stamp <file>.fingerprint` prints 1."
- I tried the `grep` in the main checkout: it printed 1 for an entry of the present build and 0 for an older one.

**Varargs declarations** (`compiler.md`, "What the compiled path cannot compile yet"). Fixed.
- The advice stood between a sentence and its list. The condition now comes first, then the advice, then the two forms.

**`override` with a varargs parameter, and the type assumption at a tuple type** (the same section). Fixed.
- Both sentences could be understood only from their examples. New: "An `override`, if one of the two methods has a varargs parameter that the other lacks or has at another type". I added "or has at another type" to the proposed words, since the row has that form too (R-1725).
- The second entry now begins with its example.

**The library in the tree's caches** (`tests-running.md`, "The two suites"). Cut.
- The suites do not read that folder. "Compiled tests" says it where a worker needs it.

**"Carries" in two directions** (`compiler.md`, "Natives"). Fixed.
- The table now "pairs" types, and a type is or is not "in the table".
- The part also says how the prelude's list differs: `Character` in place of `Char`, `JavaString` in place of `String` and `FlatString`, and no integer type of 8 or 16 bits.
- Ground: `NativeTypes.java`, `PRELUDE`.

**`systemOps`** (the same section). Fixed.
- The reason could not be followed. New: "its `getArgs` answers an `FStringVector`, a class that only the prelude's list has".
- Ground: `systemOps.java`, `NativeTypes.java`.

**Things that know, see or set** (three places). Fixed in plain words, such as "The table only pairs types. It does not say for which of the seven a helper computes."

**The small ones.** All fixed:
- the links that `library-build.sh` removes
- "the build takes about 4 s"
- the folder of `CodeGenClassWriter`
- the definition of the distance stage
- the row `#crash`
- the seeding script's exit code 2

## Decisions not taken

- **"Give the varargs declaration its own name."** This is a workaround for R-1086 and R-1228. I kept it, since the first task's data says that the advice stays, and the section's opening rule allows such a step where the limit is not the subject of the work. The alternative is to cut it, and leave the workaround to the two rows, which hold it already.
- **No flag's fix changed what a rule means.**

## For the coordinator

- R-1853 now stands in the list of what falls short. When it is mended, that line goes.
- R-1850 is why a clean compile does not prove a binding against the one library.
- My first report's points for you still stand. The one in the coordinator skill is `references/batch.md:68`, on where the checker count stops.
---
session 726eccc7-75f5-485e-8865-ffa29508fb0d turns 38 cache writes 44513 reads 2793188 output 15365 labels {'ephemeral_1h_input_tokens': 44497, 'ephemeral_5m_input_tokens': 0}
