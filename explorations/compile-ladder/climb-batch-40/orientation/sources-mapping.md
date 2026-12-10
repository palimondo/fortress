<!-- The orientation workflow's sources mapping, update mode, for climb batch 40's landing: each passage of the orientation that changed, its old words, its new words, and the entries and evidence behind the change. -->

# Sources mapping: climb batch 40

The base is the skill's `references/revival-changes.md` at `04687673df` (20,025 bytes). After the fix round the file is 20,345 bytes (+320). No heading is new, renamed or merged. Two paragraphs changed, both in "Dispatch and overloading".

## "Dispatch and overloading": a top-level function more specific than a functional method

- **Old:** "**Silent defect (R-1385):** walk runs such a function unless both the function and the trait have static parameters."
- **New:** "Declare the narrower case as a functional method of the subtype, or give the function its own name. **Silent defect (R-1385, R-1425):** walk can load such a function. Beside a method of `FortressLibrary`, such as `Vector`'s `+`, the checker accepts it too. A call then runs the method under walk and the function on the compiled path."
- **Why:** the old "unless" clause holds only for a trait of the program. Beside a library trait's method, walk loads the program even when both declarations are generic. The fix round added three things:
  - which body runs on each path (`preserve.md`, failure 1; `quiz-grade-1.md`, case 24);
  - the scope `FortressLibrary`, not any library api (`preserve.md`, failure 3);
  - a remedy, which the line lacked (`cold-read.md`, section 2, item 15).
- **Entries:** F-429. Rows R-1385 and R-1425, open; R-918, open, for the checker's half.
- **Evidence:**
  - `ProjectFortress/tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss`, run under walk with an empty caches folder: rc=0, it prints `5.0`, the library's `Vector` `+` (`admission.md`, "Inputs", the probe). R-1425: "the compiled run takes the program's body".
  - The scope: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:420-446` adds the functional methods of the apis that the unit imports by name or on demand, and only those, to `checkFancyRule` (`:682`). The implicit library (`:349-365`) is `WellKnownNames.defaultLibrary`: `FortressLibrary`, `FortressBuiltin` and `AnyType` (`compiler/WellKnownNames.java:141`). `Vector`'s `+`: `Library/FortressLibrary.fsi:1790`.
  - The remedy: the regression quiz's case 23 (a functional method of the subtype, without `override`) and case 24 (a function of its own name, `addEach`), in `explorations/coordinator/tools/orientation/regression/key.md`.

## "Dispatch and overloading": the Meet Rule and the library's operators

- **Old:** "**Silent defect (R-918):** the checker refuses such a pair in one component, but accepts it against the library's operator."
- **New:** "**Silent defects:** walk refuses such a pair only with an empty cache, and loads it with a filled one (R-342). The checker refuses such a pair in one component, but accepts it against an operator of `FortressLibrary` (R-918)."
- **Why:** walk skips its overload check on the library's entries that it reads back from its cache. The first round put "with an empty cache (R-342)" in the sentence before the list of remedies. The cold reader could read it two ways (`cold-read.md`, section 2, item 2), so the fix round moved it to the silent-defect line, as a separate sentence. The sentence before the list is again the base's. "The library's operator" became "an operator of `FortressLibrary`" for the same scope as above.
- **Entries:** F-429 ("only on a cold cache"), with F-269. Rows R-342 and R-918, open.
- **Evidence:** `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss`, run twice under walk with the same caches folder: refused at the first run, '... fails the Meet Rule ...'; rc=0 at the second (`admission.md`, "Inputs", the probe). `interpreter.md:116` gives the cache rule in full.

## For the skill's `sources.md`

- "Dispatch and overloading" needs three dated lines:
  - F-429, R-1425 and R-1385 for the silent-defect line on a top-level function, with the code lines above for the scope;
  - the regression quiz's cases 23 and 24 for the remedy;
  - F-429, F-269 and R-342 for walk's cache, in the line on the Meet Rule.
- Walk skips the check whenever it reads the library's entries from its cache, also at a program's first run (`preserve.md`, the first note). Do not write in `sources.md` that only a second run is affected.
