I updated the `fortress-repo` skill for climb batch 40's landing in two commits. Both pass the lint, and nothing is pushed.

## The commits

- `7bbdd2bc86`: installs the orientation update in `revival-changes.md` and adds its lines to `sources.md`.
- `1a650cbf16`: fixes `interpreter.md` and `records.md` and adds their lines to `sources.md`.

## The orientation install

The judge installed the whole text and held no section. Only "Dispatch and overloading" changed, at two lines. I copied `orientation.md` over the old part word for word; the file grew from 20,019 to 20,339 characters.

1. **A top-level function more specific than a functional method.**
   - **Was wrong:** it said walk runs such a function "unless both the function and the trait have static parameters". Beside a library trait's method, walk loads the function even when both are generic.
   - **Now says:** "Declare the narrower case as a functional method of the subtype, or give the function its own name. **Silent defect (R-1385, R-1425):** walk can load such a function. Beside a method of `FortressLibrary`, such as `Vector`'s `+`, the checker accepts it too. A call then runs the method under walk and the function on the compiled path."
2. **The Meet Rule beside the library's operators.**
   - **Was wrong:** it did not say that walk checks the pair only with an empty cache.
   - **Now says:** "**Silent defects:** walk refuses such a pair only with an empty cache, and loads it with a filled one (R-342). The checker refuses such a pair in one component, but accepts it against an operator of `FortressLibrary` (R-918)."

I added three dated lines to `sources.md`, as the mapping asks. They do not say that only a second run is affected.

## Each sentence changed

1. **`interpreter.md`, "Natives", the `ilkName` paragraph.**
   - **Was wrong:** "The compiled path under the one library still gives the object's name." That defect is fixed.
   - **New text:** "The compiled path under the one library gives the same names (`one_library_tests/ObjectIlkAtTraitOneLibrary.fss`)."
   - **Grounds:** ledger row R-1388 (fixed by `3a681df65`), F-123 and F-344. I checked that the test exists.
2. **`interpreter.md`, "Running a program", the thread count.**
   - **Was misleading:** the text let a reader assume that one thread means one busy core.
   - **Added:** "At 1, a quick microGPT program still keeps about two cores busy: one for walk, one for the JVM's compiler threads (F-480)."
   - **Grounds:** F-480, and the walk-check-time probe report, section 7.
3. **`interpreter.md`, "What walk checks", R-1385's bullet.**
   - **Why:** the judgement makes this change a condition of the install. Without it, this bullet contradicts the installed orientation.
   - **Was wrong:** two claims were stated for every trait, but they hold only for a trait of the program:
     - walk refuses the function when both declarations have static parameters;
     - "The checker refuses every such function".
   - **New text:** "Where both the function and a trait of the program that declares the method have static parameters, it refuses the function. … Beside a method of `FortressLibrary`, it loads also a generic function, and a call runs the method (ledger R-1425). The checker refuses such a function beside a trait of the program: '…'. It accepts one beside a method of `FortressLibrary` (ledger R-1425)."
   - **Grounds:** ledger rows R-1385 and R-1425, and F-429.
4. **`records.md`, "Timings and citations".**
   - **Was short:** a timing named the CPU only by its model name. Two hosts that report one model name ran the same stage in 90.2 s and 131 s.
   - **New text:** "Name the machine with every timing: `nproc`, the CPU, the boot time (`uptime -s`), the load at start, the JDK, `FORTRESS_THREADS`. For the CPU, give its model name, `cpu family`, `model` and MHz. Compare a timing only with one from the same host and boot time: two hosts with one model name can differ by 45%."
   - **Grounds:** the probe report, section 7, "For FACTS" item 3 and "Rules for the skills".

## The curator's changed decisions

None of the three needed a change. No sentence in the skill rests on the old words of P-30, P-185 or P-88.

## Choices I made

- **The R-1385 bullet in `interpreter.md`.** The data does not list this sentence; the judgement asks for it. I made it so that the skill does not contradict itself.
- **The wording "same host and boot time".** The probe's word is "placement". I used plain words instead of defining a new term.

## Decisions not taken

- **The judgement's other items in other parts.** I did not do these because the data does not ground them:
  - the scope of `interpreter.md:116`, "two or more" declarations of a name;
  - the walk departures R-1424, R-1427, R-1429 and R-1423 in "What walk checks";
  - F-478 and F-479 in `library.md`;
  - `compiler.md`'s rows that the batch closed and opened.

  The alternative is to have a later skill update make them, or to name a batch for each.
- **The judge's two open points on the orientation.** I did not act on either. One is how to see walk's refusal (`COLD_CACHE=1`). The other is one sentence on R-1385's effect beside a trait of the program.

## For the coordinator

- **`cloud-container`:** `machine.md` needs the same point about two hosts with one model name. It is outside my scope.
- **New traps from the review:** R-1426, R-1427, R-1428, R-1429 and F-479's two sizes. None of them has a sentence in the skill. You decide whether any reaches a skill.
- **Outside the skill:** `mg-run.sh`'s change, the boot note and F-53's account of the count stage are not skill work.
- **The orientation key:** `regression/key.md` and `questions.md` are still modified and not committed. The judgement lists the fixes they need before they are committed. I did not touch them.
- **A fault of the data:** `entries-report.md` writes "F-?1". The entry is F-480.
---
session 9c365f3e-617b-4184-a9dd-7dc2dd135775 turns 39 cache writes 74920 reads 2615819 output 16336 labels {'ephemeral_1h_input_tokens': 74858, 'ephemeral_5m_input_tokens': 0}
