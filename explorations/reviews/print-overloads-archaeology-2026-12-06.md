<!-- The archaeology of the one library api's print, println and errorPrintln at Number and Boolean (item 616, R-1098), 2026-12-06: when each declaration entered the api and the component, what written reason the tree holds, how the compiler's prelude declares its prints, and which callers need the narrow overloads. -->
<!-- History. Written by the coordinator from a Sonnet scout's report of 2026-12-06, about 23:4x UTC; the scout read git and the tree only (the clone is not shallow; `git log -S` with a path filter misses most of the history before `5a68404fd`, where the conversion cut parent links, so the entry commits were found by `-S` with no path filter and confirmed with `git show`). -->

# Why the api declares prints at `Number` and `Boolean`

## 1. When each declaration entered

- **The component's natives, the origin.** `4e0aa3604`, 2007-01-23, jm143038, "toString() methods!". In `ProjectFortress/FortressLibrary.fss` it replaced one untyped native, `print(a(*:Any*)):() = builtinPrimitive("...StringPrim$Print")`, with natives at `String`, `Number` and `Boolean`, all bound to the same `StringPrim$Print` and `$Println`, beside `print(a:Any):() = print(a.toString())`. The message gives no reason for the typed forms.
- **`Any` by concatenation.** `3290c7fab`, 2007-03-28, jm143038: `print(a:Any)` becomes `print("" a)`.
- **The comment.** `7200ffc1e`, 2008-08-28, black, "String comparison passes tests!", whose body says "Un-broke the printing of tuples, and added tests so that I'll notice next time that I break them": `print(a:Any):() = print("" a) (* These use concatenation rather than .toString because the formulation with concat also works for tuples *)`.
- **The first api, a mirror.** `1c492019f`, 2007-12-13, jmaessen: "Built first cut at FortressLibrary.fsi. This is untested, but is something we can work against in revising the linking phase." It declared `print` and `println` at `String`, `Number`, `Boolean` and `Any`, as the component then had them.
- **The component drops them; the api keeps them.** `bfe7a5ced`, 2008-06-03, jmaessen, "Grrr, the last commit happened from a subdirectory and omitted FortressLibrary. Quite an oversight, apologies." Its diff removes the component's natives at `Number`, `Boolean` and `Char`, keeps the `String` natives and `print(a:Any) = print("" a)`, and leaves the api's `Number` and `Boolean` lines. The message is only the apology; the intended change is its parent, `c07ae816b`, "Implemented opr ||, opr |||, opr //, opr ///, along with BIG ||...".
- **"The new world of printing."** `9afe5fb39`, 2008-12-11, black: the component's `String` prints on `stdOut.write`, the `errorPrint` family added, and in the api `errorPrint` and `errorPrintln` at `String`, `Number`, `Boolean` and `Any`, the narrow ones in the api only. At `a874948ac` the api has `errorPrintln` at `Number` and `Boolean` but no `errorPrint` there; the commit that removed those two was not found.

## 2. Written reasons in the tree

- None for the narrow api lines. The one comment explains why `Any` uses `"" a`.
- The specification's library chapters (`basic-lib`, `advanced-lib`, in `Specification/` and `Specification-1.0-frozen/`) do not mention `print` or `println`. No circularity between the specification and the code: the lines are the library api's alone.
- `ProjectFortress/tests/printTests.fss`: "we can test that there is an overloading for each formulation". It checks that each call resolves, not which overload runs.

## 3. The compiler's prelude, the team's later library

- `Library/CompilerLibrary.fsi` declares no print. The prelude's prints are in `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (lines 54-76) and `.fss` (429-461): `print(x:Object)`, `println(x:Object)`, `errorPrintln(x:Object)`, with bodies such as `jPrint(x.asString.asJavaString)`, and `println` of two to four `Any` arguments through `str(a)`.
- Its typed forms are all commented out: `String`, `JavaString`, `Character`, `ZZ32`, `ZZ64`, `RR32`, `RR64` (as `(*) println(x:ZZ32):() = jPrintln(x.asString)`), and tuples of five to seven. No `Number` or `Boolean` form, live or commented.
- So a compiled test that prints a number today reaches `print(x:Object)` or `println(x:Object)`, by reading.

## 4. Callers that need the narrow overloads

None found by reading. From 2008-06-03 the component has none, so under walk every `Number` or `Boolean` argument has run `print(a:Any)`, `print("" a)`, for four years of the team's tree.

## What the history does not show

- Why `4e0aa3604` added the typed natives (a guess, unverified: to skip `toString` for primitive values).
- Why `bfe7a5ced` removed them from the component but not the api: it reads as a side effect of an unrelated change.
- Why `9afe5fb39` added the narrow `errorPrint` lines to the api only, and when `errorPrint` at `Number` and `Boolean` left it.
- Whether walk checks that each api declaration has a component body, and whether any run-time path tells `Number` or `Boolean` from `Any` for these prints.
