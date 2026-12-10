I brought the `fortress-repo` skill in line with climb batch 39d's landing in two commits. Nothing is pushed.

## Commits

- `6d7a31f517` fortress-repo: climb batch 39d's landing, the orientation update installed (`revival-changes.md`, `sources.md`)
- `5151dc396f` fortress-repo: climb batch 39d's landing, compiler.md and interpreter.md brought in line (`compiler.md`, `interpreter.md`, `sources.md`)

## Orientation sections installed

The judge installed the whole text and held no section. I copied `orientation.md` word for word over `revival-changes.md`. The file goes from 19,344 to 19,967 characters, which is still over the budget; the judge allowed this. Three sections changed:

- **"Numbers", the team's number names.** The old text said that walk binds an undefined name in a tuple arm to any value. That is no longer true. The text now says that a tuple arm reads each bare name as a type. So `(first, ZZ32) =>` is refused with 'first is undefined.' You bind an element as `name: Type`. A bare name beside such an element gets no static message, and the code generator and walk then stop at the clause (R-1418). Grounds: F-382, F-417, R-1064 fixed.
- **"Numbers", P-46.** "Strict subtypes" now says what they are subtypes of. Only the wording changed.
- **"Reductions and comprehensions".** The old text said walk refuses a `simpleJoin` that is "untyped". That was wrong, so "or untyped" is cut (F-469).
- **"Implementation limits", "Write every parameter type".** The old text said only that walk runs an untyped parameter. It now gives each case:
  - The compiled checker also takes a method's missing parameter type from the one abstract declaration that it implements.
  - Walk runs a function's untyped parameter at `Any`, and types an object's method from its abstract declaration.
  - Walk keeps a trait's such method at `Any`, so an object below it is refused at load.
  - An object expression's such method runs under walk and is refused compiled.

  Grounds: F-469, R-405.

The four other sections did not change. In `sources.md` I added a "Climb batch 39d's update" section, and added F-469 to the two older lines that the mapping named.

## Sentences changed

- **`compiler.md`, "What the compiled path cannot compile yet":** the bullet on a number type named as a value (`x: Object = ZZ32`) is cut. The code generator no longer meets this case: the checker refuses it first, 'ZZ32 is a type of many values, not a value.' Ground: R-1082 fixed, `XXXNumberTypeAsValueCompiled.test`.
- **`compiler.md`, "Traps of the compiled path", `try`:** the sentences that said `finally` does not run on an escape, and that a `try` with only `finally` fails verification, are cut. Both were fixed. Only the `forbid` sentence stays: "A `try`'s `forbid` clause lists exception types: an exception of a listed type that no `catch` clause took is wrapped in a `ForbiddenException`, which the `try` throws." Ground: F-468, R-890 and R-891 fixed.
- **`compiler.md`, the same list, forking:** the old text said arguments fork where they are calls of any function that the program declares. It now reads: "A call's arguments and an operator's operands fork where two or more of them are calls of functions that do work. Such a function runs a `while` or `for` loop, a reduction or a comprehension, or calls such a function of its component." Ground: F-350, R-987 fixed. I cut "as the rule says" to clear a lint hit.
- **`compiler.md`, the same list, late `exit`:** the bullet is cut. It said that a late `exit` ends a compiled program with an exception that no `catch` takes. Both paths now throw the library's `LabelException`, which a `catch` takes. Ground: F-373, F-470, R-1041 fixed.
- **`compiler.md`, the same list, `typecase` tuple bullet:** the old text said `(x, y)` and `(x, ZZ32)` bind over `Any`. It now reads: "Both paths refuse a bare name that names no type, as `x` in `(x, ZZ32)`: 'x is undefined.' Beside an element written as `name: Type`, as in `(x, k: ZZ32)`, the checker accepts such a name, and the stops above follow (ledger R-1418)." R-964's sentence stays. Ground: F-382, R-1064 fixed, R-1418.
- **`compiler.md`, "The checker's gaps", conditional extension:** the old text said an object's value parameters are checked under the condition. They are not. It now reads: "The condition holds while the checker checks the `extends` entry itself and every member. It does not hold for an object's value parameters, the other `extends` entries and the static parameters. Nor does it hold for the declaration's own `where`, `excludes` and `comprises` clauses." I split the last part in two to fix a 27-word sentence. Ground: F-255, `XXXCondExtendValueParamsCompiled`.
- **`interpreter.md`, `if` on a `Maybe`:** the old text said walk takes a `Maybe` as an `if` condition. It now reads: "Walk, as the checker, takes only a `Boolean` as an `if` condition: 'If clause did not return boolean'. Test a `Maybe` by a binding, `if r <- m`, or by `m.holds`." Ground: F-239, R-746 fixed. I checked `holds` in the code: `Condition`, at `Library/FortressLibrary.fsi:1018`, declares it.

`revival-changes.md:84` and `:122` were made true by the install. In `sources.md` I added a "Climb batch 39d's landing" section, with one dated line for each change.

## Lines already true, and lines I could not place

- None was already true, and I placed every line.

## Decisions not taken

- **Lint hit at `revival-changes.md:122`** (26 words): "Under walk, a trait's such method keeps `Any`, so an object below it is refused at load, 'does not define an abstract method declared in type'." I kept it because the task says to copy word for word, and 8 of its words are the quoted message. The alternatives:
  - split it in two at "so";
  - add it to the lint's ALLOW list. The lint is not a path that I write.
- **`try` bullet:** I did not add a positive sentence such as "`finally` runs on every way out". The data asked only for the cut.

## For the coordinator

- **Other skills:** no other skill names R-1082, R-890, R-891, R-987, R-1041, R-1064 or R-746, or `LabelExit`. No sentence of another skill is in conflict.
- **New traps from the review, with no sentence in the skill:**
  - R-1407: an ambiguous dotted call under conditional extension;
  - R-941 and R-1411: the refusal and the compiled body at an assumed receiver. `compiler.md:66` stays true.
- **A point about how agents work:** the auto-mode classifier refused a `ledger.py note`.
- **Boot note:** update it as the data states: run 4 landed (`f7f7f7edc`); the ladder after run 4 is in `fortress-ladder40`; the base build is `fortress-base40`; `fortress-loaders40` and `fortress-rehearsal40` stand. There is no change to the held list.
- **From the judgement:** `regression/key.md` is modified and not committed. Its "Skill" line for case 15 needs the change that the judgement names. The next step after this is the cold read of the installed part. The size choice at `:122` is still open for a consolidation run.
---
session 9a258fd9-185b-4a9d-98dd-00e820e69d64 turns 48 cache writes 85257 reads 2537820 output 14762 labels {'ephemeral_1h_input_tokens': 85197, 'ephemeral_5m_input_tokens': 0}
