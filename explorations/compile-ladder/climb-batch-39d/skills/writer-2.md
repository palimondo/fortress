I fixed the cold read's flags in one commit, `04687673df` ("fortress-repo: the cold read of climb batch 39d's landing"). Nothing is pushed. The lint is clean on all four changed files, including the hit at `revival-changes.md:122`.

## What changed, with the net change of both tasks

**`compiler.md`, "Traps of the compiled path"**
- **`try` bullet:** after the first task cut the `finally` text, only the definition of `forbid` was left. A worker would look for a compiled-only trap that no longer exists. The bullet is now gone.
- **Forking of arguments:** "functions that do work" was unclear. A worker could not tell whether recursion, a dotted method call or a call into another component counts. It now says that arguments fork where two or more are calls, written `f(x)`, of the component's functions that do work. Such a function's body holds a `while` or `for` loop, a reduction, a comprehension, or a call of another such function. A recursive function counts. A dotted method call and a call of another component's function do not. I checked this in `ParallelismAnalyzer.java` (lines 191–281): its set of working functions keeps a function that calls itself, and it counts only plain function calls. F-350 agrees.
- **`typecase` tuple bullet:** it used two names for the same `x` and gave two examples of one case. It now starts from the real trap: beside an element written `name: Type`, the checker and walk's load accept a bare name that names no type, as `x` in `(x, y: ZZ32)` (R-1418). The code generator then stops, and walk stops when it evaluates the pattern (R-964). The refusal of `(x, ZZ32)` is stated once, in `revival-changes.md`, "Numbers".

**`compiler.md`, "The checker's gaps", conditional extension**
- A worker could not tell whether an object's value parameters count as "members". The text now says "every member declared in the body". The parts checked without the condition are a list. Ground: F-255.

**`interpreter.md`, `if` conditions**
- The text did not say when walk stops, and a worker new to Fortress could not write the `Maybe` test. It now says that walk stops when the `if` runs. To test a `Maybe` value `m`, write `if r <- m then ... else ... end`: the `then` branch binds `r` to the value in a `Just`, and the `else` branch runs for `Nothing`. Or test `m.holds`, which is `true` for a `Just`. Grounds: F-239, `tests/maybeTest.fss:21-24`, and `Library/FortressLibrary.fss:1846` and `:1876`.

**`revival-changes.md`, "Numbers"**
- "Bind an element" could lead a worker to type only the element that it uses. It now says "Bind each element".
- "Draws no static message" was a coined phrase. It now says that the checker and walk's load accept the bare name. Ground: F-382.

**`revival-changes.md`, "Implementation limits", "Write every parameter type"**
- The paragraph used "implements" where the part says "defines", and "such method" made the reader look back.
- It did not say which path is wrong for an object expression. A worker fixing R-405 could not tell which answer to assert. It now says that the rule covers an object expression's method, that walk follows it, and that the compiled checker refuses it.
- Walk's behaviour is now stated as the types that walk gives.
- The 26-word sentence is split in two.
- The differences between the paths are named as defects (R-405).
- Grounds: F-469, which cites `Specification/basic/traits.tex`, "Method Declarations".

## Each flag

| Part and passage | What I did |
|---|---|
| `compiler.md`, the `forbid` bullet | Deleted. |
| `compiler.md`, "functions that do work" | Fixed: the term is now defined in the next sentence. |
| `compiler.md`, the forking limits | Fixed from the code: recursion counts, dotted calls and other components do not. |
| `compiler.md`, the `typecase` tuple bullet | Fixed: restated as the flag proposed, without the duplicate first sentence, and split to keep each sentence short. |
| `compiler.md`, the conditional extension sentence form | Fixed: the parts checked without the condition are now a list. |
| `compiler.md`, "member" against value parameter | Fixed: "declared in the body". |
| `interpreter.md`, "as the checker" | Fixed: "like the checker", and walk stops when the `if` runs. |
| `interpreter.md`, `if r <- m` and `m.holds` | Fixed: both explained. "Binding" is no longer used there. |
| `revival-changes.md`, "an element" | Fixed: "each element". |
| `revival-changes.md`, "static message" | Fixed. |
| `revival-changes.md`, the lint hit and "such method" | Fixed: split in two. To avoid a sentence that opens with "So", it now opens "Walk then refuses". |
| `revival-changes.md`, "implements" against "defines" | Fixed: "the one inherited abstract method that it defines". |
| `revival-changes.md`, the loose verbs | Fixed: walk "gives ... the type `Any`". |
| `revival-changes.md`, the object expression | Fixed: the compiled path is the one that departs (F-469). |
| `revival-changes.md`, "these differences" | Fixed: "These differences between the paths are defects (R-405)." |

None of the fixes adds a workaround, and every fix changes text that was already there.

## Size

- `revival-changes.md` grows from 19,973 to 20,025 bytes. Almost all of the growth is the sentence that says which path is wrong for an object expression, which the cold read asked for.
- The reworded part of "Write every parameter type" is a few characters longer than the text that it replaces.

## Decisions not taken

- **A method with several abstract declarations.** The cold read asked what happens when a method defines two abstract declarations. F-469 says that the parameter then stays untyped and is refused. I kept "the one" and did not add a sentence.
  - The alternative is to add one sentence in "Implementation limits", which would cost size there.
  - Its other home is the R-405 row.

## For the coordinator

- **R-405** still holds two defects: walk keeps a trait's method's untyped parameter at `Any`, and the compiled checker refuses an object expression's untyped method parameter.
- **R-1418 and R-964** are the bare name in a tuple arm.
- **R-405's row text** still says "Workaround: write the types", against P-180. That is for the coordinator, since the ledger is not a path that I write.
---
session 9a258fd9-185b-4a9d-98dd-00e820e69d64 turns 28 cache writes 31213 reads 2790922 output 14591 labels {'ephemeral_1h_input_tokens': 31169, 'ephemeral_5m_input_tokens': 0}
