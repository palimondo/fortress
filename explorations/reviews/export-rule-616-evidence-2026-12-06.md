<!-- All the evidence on review-queue item 616 (R-1098), gathered on 2026-12-06 for a Fable review, reading only, from `main` at `30dd12420`: the question, the probe's measurements, the archaeology of the api's prints at `Number` and `Boolean`, the specification's export text with the team's notes and their dates, the team's and the revival's export checks and the code generator's comments on api wrappers, R-834 and R-769, the four ways with what each touches, and the curator's leaning, quoted and not weighed. -->
<!-- History. 2026-12-07: corrected and completed from Fable 5.1's review (`reviews/evidence/export-rule-616/fable-review-2026-12-07.md`, its corrections and the facts of its findings 2 to 5), each checked again in git and the tree at `main` `aa41be33d`, where the cited files are unchanged since `30dd12420`: the covering form's direction and dates (5.2, 7.2), the history of the code generator's api-wrapper comments (5.4), the removal of `errorPrint` at `Number` and `Boolean` and the window of the prelude's `(*)` prints (3.1), the order of the text and the note (4.2), P-181, P-158's last sentence, R-841 and the Appendix I sentences (3.1, 6.5, 7.1, 9); two of the review's statements on 5.4 corrected by git (5.4). Pointer to the probes of 2026-12-07 (7.7). -->

# The evidence on item 616 (R-1098): which export rule, and the api's prints at `Number` and `Boolean`

Every quote below is verbatim, from the file or the command named beside it. Line numbers are `main`'s at `30dd12420` unless a commit is named. Where a note of the record gives other line numbers, both are given. This file weighs none of the ways; section 7 says what each changes and touches, and section 8 quotes the curator's leaning as a leaning.

## 1. The question

In plain words: the one library's api, `Library/FortressLibrary.fsi`, declares `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, beside the same names at `String` and `Any`. Its component, `Library/FortressLibrary.fss`, declares them only at `String` and `Any`. A compiled call whose argument is statically a number or a boolean names the api's narrow declaration, which the component's class does not have, so the compiled program dies with `NoSuchMethodError`; walk chooses among the component's declarations at run time and prints.

The api, `Library/FortressLibrary.fsi:2730-2749` (the record's older citation: `:2725-2730`):

```
 2730  print(a: String):()
 2731  println(a: String): ()
 2732  errorPrint(a: String):()
 2733  errorPrintln(a: String): ()
 2734  
 2735  print(a:Number):()
 2736  println(a:Number):()
 2737  errorPrintln(a:Number):()
 2738  print(a:Boolean):()
 2739  println(a:Boolean):()
 2740  errorPrintln(a:Boolean):()
 2741  print(a:Any):()
 2742  println(a:Any):()
 2743  errorPrint(a:Any):()
 2744  errorPrintln(a:Any):()
 2745  (** 0-argument versions handle passing of () to single-argument versions. **)
 2746  print():()
 2747  println():()
 2748  errorPrint():()
 2749  errorPrintln():()
```

The component, `Library/FortressLibrary.fss:4809-4824` (the record's older citation: `:4798-4810`):

```
 4809  (* First the ones that do the work *)
 4810  print(a: String):() = do stdOut.write(a); stdOut.flush() end
 4811  println(a: String): () = do stdOut.write(a || newline); stdOut.flush() end
 4812  errorPrint(a: String):() = do stdErr.write(a); stdErr.flush() end
 4813  errorPrintln(a: String): () = do stdErr.write(a || newline); stdErr.flush() end
 4814  
 4815  print(a:Any):() = print("" a)           (* These use concatenation rather than .asString because the formulation *)
 4816  println(a:Any):() = println("" a)     (* with concat also works for tuples *)
 4817  errorPrint(a:Any):() = errorPrint("" a)           (* These use concatenation rather than .asString because the formulation *)
 4818  errorPrintln(a:Any):() = errorPrintln("" a)     (* with concat also works for tuples *)
 4819  
 4820  (* 0-argument versions handle passing of the empty string to single-argument versions. *)
 4821  print():() = print("")
 4822  println():() = println("")
 4823  errorPrint():() = errorPrint("")
 4824  errorPrintln():() = errorPrintln("")
```

At the team's last commit the same lines stand: `git show a874948ac:Library/FortressLibrary.fsi` holds them at `:2408-2427`, and `git show a874948ac:Library/FortressLibrary.fss` at `:4129-4143`, with the same text.

The measured failure, from `explorations/reviews/export-rule-616-2026-12-05.md`, "The question" (quoted whole in section 2): `println(k)` for `k: ZZ32` and `println(3)` die with 'NoSuchMethodError: ... FVoid fortress.FortressLibrary.println(fortress.FortressLibrary$Number)'; `println(b)` for `b: Boolean` dies at `println(com.sun.fortress.compiler.runtimeValues.FBoolean)`; `println(a)` for `a: Any = 7` prints `7`.

The record's statement of the question, `explorations/coordinator/review-queue.md:16` and `:746-751`, whole:

> - **616.** R-1098, which export rule holds where a component declares a function at a wider type than its api: the text's, so that the one library's component declares `print`, `println` and `errorPrintln` at `Number` and `Boolean`, or the team note's, so that the code generator calls or bridges to the covering declaration. No default on record; as landed, neither rule built; the review proposes the note's rule.
>
> 616. **Which export rule holds where a component declares a function at a wider type than its api: the text's, or the team note's (R-1098, `CONTESTED`)?** C.worker.1 and C.skeptic.1 of climb batch 34b's rung C. The one library's api declares `print`, `println` and `errorPrintln` at `Number` and at `Boolean` (`Library/FortressLibrary.fsi:2725-2730`), and its component declares them only at `String` and `Any` (`Library/FortressLibrary.fss:4798-4810`). A compiled call names the api's declaration, so a compiled `println(q)` of a `QQ` against the one library dies, 'NoSuchMethodError', where walk prints the half. The text asks that the parameter types of the satisfying declarations together make up the exported declaration's (`Specification/basic/components/source-code.tex:356-361`). The team note beside it lets a wider declaration satisfy it (`:364-369`). The team's export check follows the note (`coverOverloading` at `a874948ac`, `OverloadingChecker.scala:611-621`), and so does the revival's `uncoveredDeclarations` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:281-285`). R-834 asks the same of return types. No answer of his is on record: P-158 settles only an api's abstract members. By the review it is routine if the dates of the note and of the covering form confirm the principles, and it touches no model line.
>    - Landed: Neither rule built; the row `CONTESTED`, with `ProjectFortress/one_library_tests/XXXOneLibraryRunHalf.test` as its expected failure. No default on record. The review proposes the note's rule, with the code generator's half sized by a probe beside R-834, after a scout dates the note and `coverOverloading`'s covering form from the history before `5a68404fdf`.
>    - The other way: The text's rule: the component declares the six at `Number` and `Boolean`, and the compiled export check refuses a component that does not. The note's rule: the code generator calls the covering declaration, or emits a bridge at the api's descriptor.
>    - Its cost: Not sized: no probe has designed the code generator's half of the note's rule. The text's rule changes the library and the export check.
>    - Home: PLAN, "Climb batch 34b, listed for his review", C.worker.1; `reviews/batch-34b-review.md`, Part 1, finding 1, and section 2; R-1098 and R-834; POSITIONS P-158
>    - Needed by: the batch after climb batch 37, whose list holds R-1098 once it has its default (PLAN, "Where we stand", "Next", and phase 4, climb batch 36's line; `coordinator/CLIMB-BATCH-36.md`, "What the batch leaves out") (set by the landing workflow).

## 2. The measurements: `explorations/reviews/export-rule-616-2026-12-05.md`

The probe's note, quoted whole from its first heading to its end (its two header comments say it was written by the coordinator from the probe worker's report of 2026-12-05, measured on `main` at `6895901c3`, with nothing of the original tree edited):

> # Which export rule: the text's or the team note's (item 616, R-1098)
>
> ## The question
>
> The one library's api `Library/FortressLibrary.fsi` exports `print`, `println` and `errorPrintln` at `Number` and at `Boolean` (`:2735-2740`), beside the same names at `String` and `Any`. Its component `Library/FortressLibrary.fss` declares them only at `String` and `Any` (`:4810-4818`). Compiled against the one library, a call whose argument's static type is a number or a boolean names the api's narrow declaration, which the component's class does not have, and dies; walk chooses at run time and prints.
>
> Measured, compiled against the one library's jars:
>
> - `println(k)` for `k: ZZ32`: 'NoSuchMethodError: ... FVoid fortress.FortressLibrary.println(fortress.FortressLibrary$Number)'.
> - `println(b)` for `b: Boolean`: the same, at `println(com.sun.fortress.compiler.runtimeValues.FBoolean)`.
> - `println(3)`: the same `println(Number)` error.
> - `println(a)` for `a: Any = 7` prints `7`.
>
> The specification's text asks that a top-level function exported by an api be satisfied by component declarations "the union of whose parameter types is the parameter type of the exported declaration" (`Specification/basic/components/source-code.tex:356-361`). Victor Luchangco's note beside it lets "a declaration or set of declarations whose parameter type is a supertype of the exported declaration's parameter type" satisfy it, "provided that there is an overloaded exported declaration whose parameter type is a supertype of the satisfying declarations" (`:362-369`, unchanged since the frozen copy).
>
> ## 1. What relies on the wider form
>
> Exactly six exported functions of the one library are satisfied only by a wider declaration: `print`, `println` and `errorPrintln` at `Number` and `Boolean`, each met at `Any`. Counted by an instrumented copy of the compiled export check (`uncoveredDeclarations` and its `existsMatching`) over the fourteen compiled components, 380 api declarations; by an early run of the check on 26 more components, 129 declarations; and by a header script on the twelve components that earlier stages stop, 83 declarations. It may miss names that `isCheckedName` skips, api variables of arrow type, and trait and object members, which the check matches header for header.
>
> Of 64 compiler-test components with their own api, 60 were probed early, and none relies on the wider form.
>
> ## 2. What dies today
>
> About 220 test programs print a number or a boolean (163 found by a classifier: 101 in `compiler_tests`, 57 in `tests`, 5 in `one_library_tests`; the range 168 to 292, from read samples). Of the 101 compiler tests, a `.test` runs 29. Each would die compiled against the one library, so after the switch-over, until the rule is settled. A generic print at `T extends Number` dies too, by reading.
>
> ## 3. microGPT
>
> Not touched. Every print of its two programs, their quick checks and `MicroGptFlatCheck.fss` is `println` of a string juxtaposition, which calls `println(String)`, declared at its own header (`.fss:4811`). A copy of the three forms compiled and run against the one library printed them, and `javap` shows three calls of `println(LFortressLibrary$String;)`.
>
> ## 4. The team's dates
>
> - The text's sentence and the note both first appear on 2009-11-06 (`0f49d8698`, Sukyoung Ryu, the import of the specification's sources). The 1.0 release of 2008-03-31 has neither. The section's other note cites "Victor's email on March 7, 2009", near the check's change below. Git cannot order the sentence and the note.
> - The team's export check: a placeholder on 2009-02-04 (`185158650`); the api's side covered on 2009-03-07 (`6e5c69a07`); on 2009-03-14 (`f765207b0`, Sukyoung Ryu) `coveredBy` and `for (g <- overloadingInAPI) existsMatching(g, overloadingInComp)`, the note's rule; refined on 2012-02-22 by Guy Steele (`06b72ca72`): `coveredBy = lteq(f,g) && !lteq(g,f) && satisfiesReturnTypeRule`. The revival's `uncoveredDeclarations` keeps that meaning.
> - The code generator holds two empty stubs for the missing piece, both from 2009-10-27 (`b2563fe0e`, David Chase): `CodeGen.java:2294`, "Need wrappers for the API, too.", and `:8896-8904`, "…generate a forwarding wrapper from the ????".
> - The team's 2012 restart (`Documentation/Specification/Prose/Language/components.tick`) is a stub, and the papers state no export rule.
>
> ## 5. The two ways
>
> **(a) The text's rule.** Six declarations in `Library/FortressLibrary.fss`, as `println(a:Number):() = println("" a)`, at `Number` and `Boolean`; the export check compares every api declaration, not only the uncovered ones (`ExportChecker.scala:279`, `:282`); a compiler test that a wider-only component is refused. No change of the specification. Not run: whether `"" q` prints a `QQ` compiled.
>
> **(b) The note's rule.** For each exported declaration with no header-equal component declaration, six today, the exporting component's class gets a public static forwarder at the descriptor that callers name (`NamingCzar.apiAndMethodToMethod`, `jvmSignatureFor`), which calls the component's dispatcher for the name, or the covering declaration, here `println(LAnyType$Any;)`. It goes in `CodeGen.forComponent` (`:2282-2294`), at the team's stub, and reuses `forwardToPrincipal` (`:8818-8840`), `InstantiatingClassloader.forwardingMethod` (`:802-860`) or the unused `generateWrapperMethodCode` (`:3339-3361`), with `cw.startBridges()` and `endBridges()`. Generic and varargs declarations are its limits; none of the six is either. The specification states the note's rule in the revision form, with an Appendix I entry.
>
> **Shared.** The same forwarder serves R-834, a component's narrower return type, and R-769's set of declarations under the text's rule: the code generator's half is needed whichever rule holds.
>
> ## Defects met
>
> - R-1098, measured on new forms (above); no new row.
> - By reading only, no run shows it: `Library/IntMap.fsi:87`, `:89` declare `opr BIG CUP`, and `Library/IntMap.fss` declares none; IntMap stops earlier, at R-357.

## 3. The archaeology: `explorations/reviews/print-overloads-archaeology-2026-12-06.md`

The scout's note, quoted whole from its first heading to its end (its header comments say it was written by the coordinator from a Sonnet scout's report of 2026-12-06, reading git and the tree only, the clone not shallow):

> # Why the api declares prints at `Number` and `Boolean`
>
> ## 1. When each declaration entered
>
> - **The component's natives, the origin.** `4e0aa3604`, 2007-01-23, jm143038, "toString() methods!". In `ProjectFortress/FortressLibrary.fss` it replaced one untyped native, `print(a(*:Any*)):() = builtinPrimitive("...StringPrim$Print")`, with natives at `String`, `Number` and `Boolean`, all bound to the same `StringPrim$Print` and `$Println`, beside `print(a:Any):() = print(a.toString())`. The message gives no reason for the typed forms.
> - **`Any` by concatenation.** `3290c7fab`, 2007-03-28, jm143038: `print(a:Any)` becomes `print("" a)`.
> - **The comment.** `7200ffc1e`, 2008-08-28, black, "String comparison passes tests!", whose body says "Un-broke the printing of tuples, and added tests so that I'll notice next time that I break them": `print(a:Any):() = print("" a) (* These use concatenation rather than .toString because the formulation with concat also works for tuples *)`.
> - **The first api, a mirror.** `1c492019f`, 2007-12-13, jmaessen: "Built first cut at FortressLibrary.fsi. This is untested, but is something we can work against in revising the linking phase." It declared `print` and `println` at `String`, `Number`, `Boolean` and `Any`, as the component then had them.
> - **The component drops them; the api keeps them.** `bfe7a5ced`, 2008-06-03, jmaessen, "Grrr, the last commit happened from a subdirectory and omitted FortressLibrary. Quite an oversight, apologies." Its diff removes the component's natives at `Number`, `Boolean` and `Char`, keeps the `String` natives and `print(a:Any) = print("" a)`, and leaves the api's `Number` and `Boolean` lines. The message is only the apology; the intended change is its parent, `c07ae816b`, "Implemented opr ||, opr |||, opr //, opr ///, along with BIG ||...".
> - **"The new world of printing."** `9afe5fb39`, 2008-12-11, black: the component's `String` prints on `stdOut.write`, the `errorPrint` family added, and in the api `errorPrint` and `errorPrintln` at `String`, `Number`, `Boolean` and `Any`, the narrow ones in the api only. At `a874948ac` the api has `errorPrintln` at `Number` and `Boolean` but no `errorPrint` there; the commit that removed those two was not found.
>
> ## 2. Written reasons in the tree
>
> - None for the narrow api lines. The one comment explains why `Any` uses `"" a`.
> - The specification's library chapters (`basic-lib`, `advanced-lib`, in `Specification/` and `Specification-1.0-frozen/`) do not mention `print` or `println`. No circularity between the specification and the code: the lines are the library api's alone.
> - `ProjectFortress/tests/printTests.fss`: "we can test that there is an overloading for each formulation". It checks that each call resolves, not which overload runs.
>
> ## 3. The compiler's prelude, the team's later library
>
> - `Library/CompilerLibrary.fsi` declares no print. The prelude's prints are in `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (lines 54-76) and `.fss` (429-461): `print(x:Object)`, `println(x:Object)`, `errorPrintln(x:Object)`, with bodies such as `jPrint(x.asString.asJavaString)`, and `println` of two to four `Any` arguments through `str(a)`.
> - Its typed forms are all commented out: `String`, `JavaString`, `Character`, `ZZ32`, `ZZ64`, `RR32`, `RR64` (as `(*) println(x:ZZ32):() = jPrintln(x.asString)`), and tuples of five to seven. No `Number` or `Boolean` form, live or commented.
> - So a compiled test that prints a number today reaches `print(x:Object)` or `println(x:Object)`, by reading.
>
> ## 4. Callers that need the narrow overloads
>
> None found by reading. From 2008-06-03 the component has none, so under walk every `Number` or `Boolean` argument has run `print(a:Any)`, `print("" a)`, for four years of the team's tree.
>
> ## What the history does not show
>
> - Why `4e0aa3604` added the typed natives (a guess, unverified: to skip `toString` for primitive values).
> - Why `bfe7a5ced` removed them from the component but not the api: it reads as a side effect of an unrelated change.
> - Why `9afe5fb39` added the narrow `errorPrint` lines to the api only, and when `errorPrint` at `Number` and `Boolean` left it.
> - Whether walk checks that each api declaration has a component body, and whether any run-time path tells `Number` or `Boolean` from `Any` for these prints.

### 3.1 Checked again for this file

- The first api's lines, `git show 1c492019f | grep -n '^+print\|^+println'`: beside `print` and `println` at `String`, `Number`, `Boolean` and `Any`, it also declared `println(a:Char):()` (diff line 1575). Its message, whole: "Fiddled with reductions (particularly Sum reduction) in effort to get something we can desugar to (but this required a bit of kludging on the type side: the declarations are correct but don't yield as specific type information as one would like). / Built first cut at FortressLibrary.fsi.  This is untested, but is something we can work against in revising the linking phase." (`1c492019f`, 2007-12-13 13:19:37 +0000, jmaessen). The component at that commit also declared `println(a:Char)`, a native beside those at `Number` and `Boolean` (`git show 1c492019f:ProjectFortress/FortressLibrary.fss`, line 2645: `println(a:Char):() = builtinPrimitive("com.sun.fortress.interpreter.glue.prim.StringPrim$Println")`). `9afe5fb39` removed `println(a:Char):()` from the api (its diff of `Library/FortressLibrary.fsi`, `-println(a:Char):()`).
- The component's drop, `git show bfe7a5ced | grep -n '^[-+]\s*\(print\|println\)'`, removes these six lines of `Library/FortressLibrary.fss`, and the commit's stat shows `Library/FortressLibrary.fsi | 51 ++++++++---------------` changed too, without these api lines:

  ```
  -print(a:Number):() = builtinPrimitive("com.sun.fortress.interpreter.glue.prim.StringPrim$Print")
  -println(a:Number):() = builtinPrimitive("com.sun.fortress.interpreter.glue.prim.StringPrim$Println")
  -print(a:Boolean):() = builtinPrimitive("com.sun.fortress.interpreter.glue.prim.StringPrim$Print")
  -println(a:Boolean):() = builtinPrimitive("com.sun.fortress.interpreter.glue.prim.StringPrim$Println")
  -println(a:Char):() = builtinPrimitive("com.sun.fortress.interpreter.glue.prim.StringPrim$Println")
  -print(a:Char):() = builtinPrimitive("com.sun.fortress.interpreter.glue.prim.StringPrim$Print")
  ```

- The removal of `errorPrint` at `Number` and `Boolean`, which the archaeology did not find: `02c3ecc58` (2009-03-13 00:16:29 +0000, sukyoungryu, "[export checker] Provide source locations of missing top-level variable/function declarations.", the whole message). Its diff of `Library/FortressLibrary.fsi` removes `errorPrint(a:Number):()` and `errorPrint(a:Boolean):()` and leaves `print`, `println` and `errorPrintln` at `Number` and `Boolean`, the six of `main`. That day the export check compared one declaration of each side: `coverOverloading` was `set.iterator.next` (`git grep -n 'def coverOverloading' 02c3ecc58 -- ProjectFortress/src`: `OverloadingChecker.scala:62`), and `ExportChecker.scala` compared `(coverOverloading(fnsInAPI.matchFirst(f)), coverOverloading(fnsInComp.matchFirst(f)))` by `equalFnHeaders`. The message gives no reason for the two lines. The first cover that compares types came the next day (`f765207b0`, 5.2).
- Walk and the api, the archaeology's last open question ("Whether walk checks that each api declaration has a component body"): the record's answer is R-841, "walk compares no component with the apis it exports, ..." (`NEGATIVE-VERIFIED`). On `main`, walk's `BuildApiEnvironment.forFnDecl` binds an exported function by its name alone, `exporter.getEnvironment().getValueRaw(fname)`, and records a name that the component lacks in `api.unresolvedExports`, with `//exporter.missingExportedVars.put(fname);` commented out (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildApiEnvironment.java:28-55`, the line `:48`; its object twin `:136`). No header of an api function enters walk's binding. Walk run with the six struck: the probes of 2026-12-07 (7.7).
- The compiler's prelude: the print lines are at `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:451-494` on `main` (the archaeology cites `429-461`), and at `CompilerBuiltin.fsi:55-92`. `git diff a874948ac -- ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss | grep -E '^[-+].*(print|Print)'` prints nothing: the revival has not changed them.
- When the prelude's typed prints were commented out, which the archaeology does not date: at `d535963cb` (2011-10-12 16:09:02 -0400, Guy Steele, "Updates to ZZ32Vector and compiler libraries; supports knapsack code; may have a lurking Heisenbug in the typechecker wrt println, but it passed the tests, so ...") the prelude's api declares, live, `print` at `String`, `Character`, `ZZ32`, `ZZ64` and `RR64`, and `println(x:Object)` beside live `println` at `String`, `Character`, `ZZ32`, `ZZ64` and `RR64` (`git show d535963cb:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, lines 42-56). At `2eb54ef20` (2011-11-17 15:03:17 -0500, Guy Steele, "Committing Guy's changes so I can pull them") the live prints are `print(x:Object)`, `println(x:Object)`, `println` of two to four `Any`, and `errorPrintln(x:Object)`, the typed forms written `(*)`. `2eb54ef20` adds the whole tree (its stat lists 3815 lines, `CompilerBuiltin.fsi | 428 +++`): it starts a segment that the conversion cut from its parent, so the commit that commented the typed forms out, between these two dates, cannot be named from git. The window narrows: every commit that git holds before `2eb54ef20` has the typed forms live, up to `21c788b71` (2011-11-17 13:59:21 -0500, chmf, "Remove a debugging statement that snuck in."), and `738351078` (2011-11-02) among them; `2eb54ef20` (15:03:17 -0500 the same day) has no parent (`git log -1 --format=%p 2eb54ef20` prints nothing) and has them written `(*)`.
- The same autumn's export check and `println`. `d535963cb` (above) names "a lurking Heisenbug in the typechecker wrt println"; the export check's debugging block keyed on the text "println", commented out, first appears in that commit (`git log -S'getText.contains("println")' d535963cb -- .../ExportChecker.scala` ends at `d535963cb`), and stands on `main` at `ExportChecker.scala:283-288` (5.3). `738351078` (2011-11-02 19:21:31 -0400, David Chase, "Might have gotten rid of Heisenbug; clearly buggy code, is now fixed", the whole message) changed `coverOverloading`'s loop from `if !coveredBy(f, result)` to `if !coveredBy(f, set)`, with `f != g` in the set's test, and added to `ExportChecker.scala` the five repeated `coverOverloading(compFns)` calls under the comment "Since the bug is a Heisenbug, the offending code is repeated several times to give multiple shots at figuring it out when it finally goes wrong" (5.1, `:291-309` at `a874948ac`). The prelude's typed prints were still live at `738351078` and were written `(*)` by `2eb54ef20`, fifteen days later. No message or comment of git states why they were commented out.

## 4. The specification's text and the team's notes

### 4.1 "Export Statements", whole

`Specification/basic/components/source-code.tex:288-449`, the whole subsection, up to "Cross-Component Overloading" at `:450`. The text has six `\note{}` boxes, at `:290`, `:331`, `:362`, `:419`, `:429` and `:442` (the boot note and the brief count five); a draft build prints them and a release build hides them. Lines `:384-388` and the `\revision` at `:391-399` are the revival's (P-158, Appendix I `revival-export-abstract`, `Specification/appendices/changes.tex:4794-4795`).

```latex
  288  \subsection{Export Statements}
  289  \seclabel{export-statements}
  290  \note{
  291  Victor's email on March 7, 2009 1:28:48 AM EST
  292  titled "Re: Exposing a partial type hierarchy in an API"
  293  
  294  Because the extends clause of a trait declaration in a component must be
  295  the same as in an API exported by the component, the type hierarchy
  296  above any trait can be determined simply by looking at the API declaring
  297  that trait, and those APIs it imports. Fortress does not allow
  298  components to contain private supertypes for traits in an exported API.
  299  }
  300  
  301  Export statements specify the APIs that a component exports.
  302  One important restriction on components is that no \apiN\ may be both
  303  imported and exported by the same component. This restriction helps to
  304  avoid some (but not all) accidental cyclic dependencies.
  305  
  306  Every component implicitly imports the Fortress core APIs;
  307  every fortress has at least one component implementing all of these \apisN.
  308  A \emph{preferred} component exporting these \apisN\ (configurable by the user)
  309  is implicitly linked to
  310  every component installed in the fortress.
  311  
  312  
  313  A component must provide a declaration, or a set of declarations,
  314  that \emph{satisfies} every top-level declaration in any API
  315  that it exports, as described below.
  316  A component may include declarations
  317  that do not participate in satisfying any exported declaration
  318  (i.e., a declaration of any exported API), and in particular,
  319  no declaration modified by \KWD{private}
  320  participates in satisfying any exported declaration.
  321  Such declarations are not visible from outside the component.
  322  
  323  Type aliases and dimension, unit, test and property declarations
  324  are satisfied only by declarations that are the same.\footnote{The
  325  declarations are compared after ASCII conversion and scanning,
  326  and differences in the characters within whitespace elements
  327  is permitted
  328  provided they do not change whether the whitespace element
  329  is line-breaking.
  330  }
  331  \note{Victor: what about trait/object/etc declarations with test modifier?}
  332  
  333  A top-level variable declaration declaring a single variable
  334  is satisfied by any top-level variable declaration
  335  that declares the name with the same type
  336  (in the component,
  337  the type may be inferred).
  338  A top-level variable declaration declaring multiple variables
  339  is satisfied by a set of declarations (possibly just one)
  340  that declare all the names with their respective types
  341  (which again, may be inferred).
  342  In either case,
  343  the modifiers including the mutability of a variable must be the same in
  344  the exported and satisfying declarations.
  345  A top-level variable declaration
  346  declaring a single immutable variable
  347  with arrow type \EXP{P \rightarrow R}
  348  is also satisfied
  349  by a set of top-level function and functional method declarations
  350  if the union of their parameter types is \VAR{P}
  351  and each of their return types is a subtype of \VAR{R}.
  352  Thus, an abstract function declaration
  353  in the form of variable declarations in an API
  354  need not be replicated in a component exporting that API.
  355  
  356  A top-level function declaration is satisfied by
  357  a set of top-level function and functional method declarations
  358  the union of whose parameter types
  359  is the parameter type of the exported declaration,
  360  and each of whose return types
  361  is a subtype of the return type of the exported declaration.
  362  \note{Victor: also need type of thrown checked exceptions
  363  
  364  Victor: it may also be satisfied by a declaration
  365   or set of declarations whose parameter type is a supertype
  366   of the exported declaration's parameter type
  367   provided that there is an overloaded exported declaration
  368   whose parameter type is a supertype of the satisfying declarations.
  369   (This comment also applied to the method declarations below.
  370   We need a term for this concept.)
  371  }
  372  
  373  A trait or object declaration is satisfied by
  374  a declaration
  375  that has the same header,\footnote{The order of
  376  the modifiers,
  377  the clauses,
  378  and the types in the
  379  \KWD{extends}, \KWD{excludes} and \KWD{comprises} clauses
  380  may differ.}
  381  and contains,
  382  for each field declaration and non-abstract method declaration
  383  in the exported declaration,
  384  a satisfying declaration (or a set of declarations),
  385  and, for each abstract method declaration in the exported declaration,
  386  a method declaration with the same header,
  387  apart from the modifier \KWD{abstract},
  388  with a body or without one.
  389  When a trait has an abstract method declared,
  390  a satisfying trait declaration is allowed to provide a concrete declaration.
  391  \revision{revival-export-abstract}{The Working Draft of February 2011 asked a
  392  satisfying trait or object declaration to contain a satisfying declaration only
  393  for each field declaration and non-abstract method declaration of the exported
  394  declaration, and allowed a concrete declaration for an abstract method.
  395  The revival decided on 25~October 2026 that the satisfying declaration also
  396  declares each method that the exported declaration declares abstract, at its
  397  header, with a body or without one, as the compiler's own library and the
  398  type group's compiled type checker did: a compiled call of such a method names
  399  the satisfying trait's declaration of it.}
  400  If a trait declaration (in an API)
  401  has a \KWD{comprises} clause containing ``\EXP{\ldots}'',
  402  then the \KWD{comprises} clause of its satisfying declaration
  403  must contain all the types listed in the declaration in the API
  404  but it cannot contain ``\EXP{\ldots}'';
  405  instead, it may contain other types declared in the component
  406  provided that those types are not declared by the API.
  407  A field declaration is satisfied by
  408  a (possibly implicit) getter and/or setter declaration,
  409  depending on whether the field
  410  is declared to be \KWD{hidden} and/or \KWD{settable}
  411  by the exported declaration.
  412  
  413  A method declaration is satisfied
  414  by a set of method declarations
  415  the union of whose parameter types
  416  is the parameter type of the exported declaration,
  417  and each of whose return types
  418  is a subtype of the return type of the exported declaration.
  419  \note{
  420  Victor: need to be dotted iff exported decl is dotted.
  421  
  422  Victor: also need type of thrown checked exceptions}
  423  A satisfying trait or object declaration
  424  may contain method and field declarations not exported by the API
  425  but these might not be overloaded
  426  with method or field declarations provided by
  427  (contained in or inherited by)
  428  any declarations exported by the API.
  429  \note{
  430  Victor: is this true even for getters and setters?
  431  That is, can we not define both a getter and a setter
  432  with the same name and export only one of them?
  433  I think we should be allowed to do this.}
  434  
  435  For functional declarations,
  436  recall that several functional declarations
  437  may define the same entity (i.e., they may be overloaded).
  438  Given a set of overloaded declarations,
  439  it is not permitted to export some of them and not others.
  440  
  441  
  442  \note{
  443  2. A trait with a comprises clause is considered to have a concrete method declaration with a particular signature even if its declaration is actually abstract provided that all its listed types are considered to have concrete method declaration with that signature.  Thus, such a trait can have a method declaration that is abstract in the component, but not so declared in the API.  (And we might also allow the analogous thing for top-level functions.)
  444  
  445  3. A component may have a functional declaration that is not in the API provided that it is "covered" by some overloaded declaration.
  446  
  447  4. A component exporting an API with an "abstract function declaration" need not have that declaration (or any matching one).  It does, however, need matching declarations for the concrete functional declarations in that API.
  448  }
  449  
```

### 4.2 What git says of their dates

- **One commit brought the whole section, every note in it.** `git log -S'provided that there is an overloaded exported declaration'` and `git log -S'the union of whose parameter types'`, with no path filter, each end at the same oldest commit: `0f49d8698 2009-11-06 sukyoungryu [spec] Added the entire spec files.  The next task is to integrate the technical decisions since 1.0.` (19:31:17 +0000). Its stat holds `Specification/basic/components/source-code.tex | 496 +++++++`. So git cannot order the text's sentence and the note: both, and the other five notes, arrive in one import.
- **Unchanged by the team after the import.** The subsection at `0f49d8698` and on `main` differ only by the revival's three changes, by `diff` of the two subsections (`git show 0f49d8698:Specification/basic/components/source-code.tex`): the `\seclabel{export-statements}`, and the abstract-member clause with its `\revision` (both `cc47b637d`, 2026-10-30, P-158), and in the last note's item 2 "all its immediate subtraits" become "all its listed types" (`576b4c287`, 2026-09-30, the revival's overloading revision). The frozen copy, `Specification-1.0-frozen/basic/components/source-code.tex:288`, cloned on 2012-01-04 (`c02fa44d0`, Guy Steele, "Cloned Specification directory into Specification-1.0-frozen"), differs from `main` by the same three changes, so it equals the 2009 import.
- **`git log` of the path stops at the cut.** `git log -- Specification/basic/components/source-code.tex` lists `cc47b637d`, `576b4c287` and `5a68404fd` (2012-07-19) only, and `git blame -w -L 288,449` gives 146 lines to `^5a68404fd`, the boundary.
- **The 1.0 release.** `Specification-1.0-frozen/fortress.1.0.pdf` has `CreationDate: Mon Mar 31 18:09:59 2008 UTC` (`pdfinfo`). Its "20.2.2 Export Statements", by `pdftotext`, quoted whole below, has no sentence on a top-level function or a method declaration: neither the text's union sentence nor its method twin. A release build hides `\note{}` boxes, so the PDF cannot show whether the notes existed then.

  ```
  Export Statements
  Export statements specify the APIs that a component exports. One important restriction on components is that no
  API may be both imported and exported by the same component. This restriction helps to avoid some (but not all)
  accidental cyclic dependencies.
  A component must provide a declaration, or a set of declarations, that satisfies every top-level declaration in any API
  that it exports, as described below. A component may include declarations that do not participate in satisfying any
  exported declaration (i.e., a declaration of any exported API).
  A top-level variable declaration declaring a single variable is satisfied by any top-level variable declaration that declares
  the name with the same type (in the component, the type may be inferred). A top-level variable declaration declaring
  multiple variables is satisfied by a set of declarations (possibly just one) that declare all the names with their respective
  types (which again, may be inferred). In either case, the mutability of a variable must be the same in the exported and
  satisfying declarations.
  A trait or object declaration is satisfied by a declaration that has the same header,2 and contains, for each field declaration and non-abstract method declaration in the exported declaration, a satisfying declaration (or a set of declarations).
  When a trait has an abstract method declared, a satisfying trait declaration is allowed to provide a concrete declaration.
  A satisfying trait or object declaration may contain method and field declarations not exported by the API but these
  might not be overloaded with method or field declarations provided by (contained in or inherited by) any declarations
  exported by the API.
  For functional declarations, recall that several functional declarations may define the same entity (i.e., they may be
  overloaded). Given a set of overloaded declarations, it is not permitted to export some of them and not others.
  ```

- **The first note's date.** It cites "Victor's email on March 7, 2009 1:28:48 AM EST titled "Re: Exposing a partial type hierarchy in an API"", and its body is on a trait's `extends` clause, not on functions. The team's export-check commit `6e5c69a07` ("[export checker] Added checks for top-level operators.", sukyoungryu) is dated 2009-03-07 03:35:18 +0000. The other five notes carry no date.
- **What the text orders where git cannot.** The note's words "it may also be satisfied by a declaration ..." (`:364`) speak of the sentence beside it, `:356-361`, so by its text the note was not written before the sentence. The sentence is absent from the 1.0 PDF of 2008-03-31 and present in the import of 2009-11-06; so both were written between those dates. The section's one dated note cites an email of 2009-03-07, the week of the team's export-check commits `6e5c69a07` (2009-03-07), `02c3ecc58` (2009-03-13, 3.1) and `f765207b0` (2009-03-14, 5.2).

## 5. The team's export check, its covering rule, and the code generator's stubs

### 5.1 At the team's last commit, `a874948ac`

`git show a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala`, lines 266-312 and 431-437:

```scala
  266        /* From the spec:
  267         * "For functional declarations, recall that several functional
  268         *  declarations may define the same entity (i.e., they may be
  269         *  overloaded).  Given a set of overloaded declarations,
  270         *  it is not permitted to export some of them and not others."
  271         */
  272        val fnsInAPI  = api.functions
  273        val fnsInComp = component.functions
  274        for ( f <- toSet(fnsInAPI.firstSet) ;
  275              if overloadingChecker.isDeclaredName(f) ) {
  276          // f should be in this component
  277          if ( fnsInComp.firstSet.contains(f) ) {
  278            val overloadingInAPI =
  279              overloadingChecker.coverOverloading(toSet(fnsInAPI.matchFirst(f)))
  280            val compFns = toSet(fnsInComp.matchFirst(f))
  281            val overloadingInComp =
  282              overloadingChecker.coverOverloading(compFns)
  283  // 	  if (f.isInstanceOf[IdOrOp] && f.asInstanceOf[IdOrOp].getText.contains("println")) {
  284  // 	        System.out.println("API overloadingInAPI:\n" + overloadingInAPI)
  285  // 		System.out.println("Component overloading:\n" + overloadingInComp)
  286  // 		System.out.println(fnsInComp.firstSet)
  287  // 		System.out.println(fnsInComp)
  288  //           }     
  289            for ( g <- overloadingInAPI ) {
  290              if ( ! existsMatching(g, overloadingInComp) ) {
  291                // This junk is all here because Scala does not play nice with
  292                // the Eclipse debugger.  Since the bug is a Heisenbug, the
  293                // offending code is repeated several times to give multiple
  294                // shots at figuring it out when it finally goes wrong.
  295                val oicTest =
  296                     overloadingChecker.coverOverloading(compFns)
  297                TypeError.b5(overloadingInComp, oicTest, g, f, compFns);
  298                val oicTest2 =
  299                     overloadingChecker.coverOverloading(compFns)
  300                TypeError.b0();
  301                val oicTest3 =
  302                     overloadingChecker.coverOverloading(compFns)
  303                TypeError.b0();
  304                val oicTest4 =
  305                     overloadingChecker.coverOverloading(compFns)
  306                TypeError.b0();
  307                val oicTest5 =
  308                     overloadingChecker.coverOverloading(compFns)
  309                TypeError.b0();
  310                missingDecls = g :: missingDecls
  311              }
  312            }
  ...
  431    private def existsMatching(g: FnDecl, set: Set[FnDecl]): Boolean = {
  432      for ( f <- set ) {
  433        if ( equalFnHeaders(g.getHeader, f.getHeader, false) )
  434          return true
  435      }
  436      false
  437    }
```

`git show a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, lines 609-635:

```scala
  609      // The following is used by the ExportChecker.
  610  
  611      def coverOverloading(set: Set[JavaFunction]) = {
  612        var result = Set[JavaFunction]()
  613        for (f <- set ; if !coveredBy(f, set)) {
  614          result = result + f
  615        }
  616        result = result.filter {
  617          case SDeclaredFunction(_) => true
  618          case _ => false
  619        }
  620        result.map { case SDeclaredFunction(fd) => fd }
  621      }
  622  
  623      /*
  624       * Set may contain the object f; if so, ignore it.
  625       */
  626      private def coveredBy(f: JavaFunction, set: Set[JavaFunction]): Boolean = {
  627        var result = false
  628        for (g <- set ; if !result && f != g && coveredBy(f, g)) { result = true }
  629        result
  630      }
  631  
  632      /* Whether the signature of f is covered by the signature of g */
  633      /* (If signatures are identical, then NOT covered; this is necessary for error reporting of duplicate definitions. */
  634      private def coveredBy(f: JavaFunction, g: JavaFunction): Boolean =
  635        globalOracle.lteq(f, g) && !globalOracle.lteq(g, f) && globalOracle.satisfiesReturnTypeRule(f, g)
```

The oracle's `lteq`, the same at `a874948ac` (its lines 53-64) and on `main`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:54-72`:

```scala
   54    // Checks when f is more specific than g
   55    def lteq(f: Functional, g: Functional): Boolean = {
   56      (f, g) match {
   57        case (fm: FunctionalMethod, gm: FunctionalMethod) =>
   58          val fa = makeSpecialArrowFromFunctionalMethod(fm).get
   59          val ga = makeSpecialArrowFromFunctionalMethod(gm).get
   60          lteq(fa, ga)
   61        case (_,_) =>
   62          val fa = makeArrowFromFunctional(f, true).get
   63          val ga = makeArrowFromFunctional(g, true).get
   64          lteq(fa, ga)
   65      }
   66    }
   67  
   68    def lteq(fa: ArrowType, ga: ArrowType): Boolean = {
   69      val fd = sa.makeDomainWithSelfFromArrow(fa)
   70      val gd = sa.makeDomainWithSelfFromArrow(ga)
   71      sa.subtypeED(fd, gd)
   72    }
```

### 5.2 The covering form's history

- **2009-02-04, the placeholder.** `185158650` (20:20:37 +0000, sukyoungryu, "[Compiled0] 1. Fixed the static error message on Compiled0.v. 2. Fixed the compiler test files to export SimpleExecutable instead of Executable."), in `ExportChecker.scala`:

  ```scala
      /* Returns the function declaration covering the given set of
       * the overloaded declarations.
       * Invariant: set.size > 1
       * Nothing fancy here yet.  Returns the first element for now.
       */
      private def coverOverloading(set: JavaSet[JavaFunction]) = set.iterator.next
  ```

  and its use, which compares the api's first declaration with the component's cover: `(declsInAPI.iterator.next, coverOverloading(declsInComp)) match { ... if ( ! equalFnHeaders(l, r) ) ...`.
- **2009-03-07.** `6e5c69a07` (03:35:18 +0000, sukyoungryu, "[export checker] Added checks for top-level operators."): the use becomes `(coverOverloading(declsInAPI), coverOverloading(declsInComp)) match {`, the cover now taken on both sides; `coverOverloading` is still `set.iterator.next`.
- **2009-03-14, the first cover that compares types.** `f765207b0` (21:29:29 +0000, sukyoungryu; message, whole: "[static overloading check] Implemented a very simple overloading check: simple subtype checking. [tests] Added 2 Compiled1 family tests and 1 Compiled2 family test."), in `OverloadingChecker.scala`:

  ```scala
  +    def coverOverloading(set: Set[JavaFunction]) = {
  +        var result = Set[JavaFunction]()
  +        for ( f <- set ) {
  +            if ( ! coveredBy(f, result) ) result = result + f
  +        }
  +        result = result.filter(f => f match { case DeclaredFunction(_) => true
  +                                              case _ => false } )
  +        result.map(f => f match { case DeclaredFunction(fd) => fd })
  +    }
  +
  +    private def coveredBy(f: JavaFunction, set: Set[JavaFunction]): Boolean = {
  +        var result = false
  +        for ( g <- set ) {
  +            if ( coveredBy(f, g) ) result = true
  +        }
  +        result
  +    }
  +
  +    /* Whether the signature of f is covered by the signature of g */
  +    private def coveredBy(f: JavaFunction, g: JavaFunction): Boolean =
  +        subtype(paramsToType(g.parameters, g.getSpan),
  +                paramsToType(f.parameters, f.getSpan)) &&
  +        subtype(f.getReturnType, g.getReturnType)
  ```

  and in `ExportChecker.scala`: `for ( g <- overloadingInAPI ) { if ( ! existsMatching(g, overloadingInComp) ) missingDecls = g :: missingDecls }`, with `existsMatching` asking `equalFnHeaders(g.getHeader, f.getHeader, false)`.
- **2011-11-02, order-independent.** `738351078` (19:21:31 -0400, David Chase, "Might have gotten rid of Heisenbug; clearly buggy code, is now fixed") changed the loop of `coverOverloading` and kept the test's direction (`git show 738351078 -- .../OverloadingChecker.scala`):

  ```scala
  -      for (f <- set ; if !coveredBy(f, result)) {
  +      for (f <- set ; if !coveredBy(f, set)) {
  ...
  -      for (g <- set ; if !result && coveredBy(f, g)) { result = true }
  +      for (g <- set ; if !result && f != g && coveredBy(f, g)) { result = true }
  ```

  The pairwise `coveredBy(f, g)` at that commit still tests `subtype(paramsToType(g.parameters, ...), paramsToType(f.parameters, ...))` under the comment "Whether "g"'s parameter type is a subtype of "f"'s parameter type" (`git show 738351078:.../OverloadingChecker.scala`, lines 584-590).
- **The body that 2012 replaced.** `git show 06b72ca72 -- .../OverloadingChecker.scala` removes this `coveredBy(f, g)`, which had grown static parameters; its comment and test, verbatim:

  ```scala
  -        // Whether "g"'s parameter type is a subtype of "f"'s parameter type
  -        // and "f"'s return type is a subtype of "g"'s return type
  -        typeAnalyzer = typeAnalyzer.extend(toListFromImmutable(staticParameters), None)
  -        val result = subtype(paramsToType(g.parameters, g.getSpan),
  -                             paramsToType(f.parameters, f.getSpan)) &&
  -                     subtype(f.getReturnType.unwrap, g.getReturnType.unwrap)
  ```

- **2012-02-22, the form at `a874948ac`.** `06b72ca72` (14:04:35 -0500, Guy Steele, "Numerous typechecker fixes", the whole message) adds the form quoted in 5.1: `globalOracle.lteq(f, g) && !globalOracle.lteq(g, f) && globalOracle.satisfiesReturnTypeRule(f, g)`, with the comment "(If signatures are identical, then NOT covered; this is necessary for error reporting of duplicate definitions." The oracle's `lteq(f, g)` is commented "Checks when f is more specific than g".
- **On the order of the test.** The form of 2009-03-14 and the body that 2012 removed test `subtype(paramsToType(g...), paramsToType(f...))`, "g's parameter type is a subtype of f's"; the form of 2012-02-22 tests `lteq(f, g)`, "f is more specific than g". The two test the parameter types in opposite orders. In the forms of 2009-03-14 and 2011-11-02 a declaration is covered by a narrower one, so the cover keeps the narrowest declarations: by reading, for the api's `println` at `Number`, `Boolean`, `String` and `Any`, the `Number`, `Boolean` and `String` lines stay in every order of iteration (none is narrower than another), the component's cover holds `String` and perhaps `Any`, and `existsMatching` finds no component header at `Number` or `Boolean`. So the forms of 2009-03-14 and of 2011-11-02 refuse a component that declares a function only at a wider type than its api, and ask an equal header for each narrowest api declaration; before `738351078` the result depended on the order of iteration, as `6e5c69a07`'s first-element form did. In the 2012 form a declaration is covered by a wider one, so the cover keeps the widest, and the api's `Number` and `Boolean` lines are dropped as covered by `Any`, which the component declares; that is the form that first lets a wider declaration satisfy a narrower api declaration, the note's rule. The probe's note (section 2, "4. The team's dates") reads `f765207b0`'s form of 2009-03-14 as "the note's rule"; by this reading of the code it is not (no run of the 2009 checker shows it). At `06b72ca72` the prelude's live prints have the same headers in its api and its component: `print(x:Object)`, `println(x:Object)`, `println` of two to four `Any`, `errorPrintln(x:Object)` (`git show 06b72ca72:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, lines 41-63, and `.fss`, lines 364-390).

### 5.3 The revival's check on `main`

`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:272-290`, where the api's and the component's uncovered declarations are compared (`:279` and `:282` are the revival's, `bb3925156`, 2026-10-30, "The export check reads every top-level operator under its declared name, and the library's 9 operator headers match"; the rest is the team's):

```scala
  272        val fnsInAPI  = api.functions
  273        val fnsInComp = component.functions
  274        for ( f <- toSet(fnsInAPI.firstSet) ;
  275              if overloadingChecker.isCheckedName(f) && isDeclarationName(fnsInAPI, f) ) {
  276          // f should be in this component
  277          if ( fnsInComp.firstSet.contains(f) ) {
  278            val overloadingInAPI =
  279              uncoveredDeclarations(overloadingChecker, toSet(fnsInAPI.matchFirst(f)))
  280            val compFns = toSet(fnsInComp.matchFirst(f))
  281            val overloadingInComp =
  282              uncoveredDeclarations(overloadingChecker, compFns)
  283  // 	  if (f.isInstanceOf[IdOrOp] && f.asInstanceOf[IdOrOp].getText.contains("println")) {
  284  // 	        System.out.println("API overloadingInAPI:\n" + overloadingInAPI)
  285  // 		System.out.println("Component overloading:\n" + overloadingInComp)
  286  // 		System.out.println(fnsInComp.firstSet)
  287  // 		System.out.println(fnsInComp)
  288  //           }     
  289            for ( g <- overloadingInAPI ) {
  290              if ( ! existsMatching(g, overloadingInComp) ) {
```

`ExportChecker.scala:608-621`, the covering rule (all `bb3925156`):

```scala
  608    /* The declared functions of fns that no other function of fns covers, which
  609     * is the answer of OverloadingChecker.coverOverloading: its cover test is
  610     * made here only for the declared functions, the only ones that the answer
  611     * keeps, and not for the functional methods filed under the same name.
  612     */
  613    private def uncoveredDeclarations(checker: OverloadingChecker,
  614                                      fns: Set[JavaFunction]): Set[FnDecl] = {
  615      val oracle = checker.globalOracle
  616      def coveredBy(f: JavaFunction, g: JavaFunction) =
  617        oracle.lteq(f, g) && !oracle.lteq(g, f) && oracle.satisfiesReturnTypeRule(f, g)
  618      fns.collect {
  619        case f@SDeclaredFunction(fd) if !fns.exists(g => f != g && coveredBy(f, g)) => fd
  620      }
  621    }
```

`ExportChecker.scala:431-437`, the match, the team's text unchanged:

```scala
  431    private def existsMatching(g: FnDecl, set: Set[FnDecl]): Boolean = {
  432      for ( f <- set ) {
  433        if ( equalFnHeaders(g.getHeader, f.getHeader, false) )
  434          return true
  435      }
  436      false
  437    }
```

The team's `coverOverloading` still stands in `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:904-929`, with the 2012 `coveredBy`; `ExportChecker.scala` calls it for an api variable of arrow type (`:250-251`, "no overloading for abstract function declarations for now") and in the debugging lines `:295-308`.

### 5.4 The code generator's two comments on api wrappers

`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2282-2294`:

```java
 2282      public void forComponent(Component x) {
 2283          debug("forComponent ",x.getName(),NodeUtil.getSpan(x));
 2284  
 2285          for ( Import i : x.getImports() ) {
 2286              i.accept(this);
 2287          }
 2288  
 2289          // determineOverloadedNames(x.getDecls() );
 2290  
 2291          // Must do this first, to get local decls right.
 2292          topLevelOverloadedNamesAndSigs = generateTopLevelOverloads(thisApi(), topLevelOverloads, typeAnalyzer, cw, this, OverloadSet.localFactory);
 2293  
 2294          /* Need wrappers for the API, too. */
```

`CodeGen.java:8886-8907` (the brief's and the probe's `:8896-8904`; the comment itself is `:8900-8907` on `main`):

```java
 8886                  os.split(true);
 8887  
 8888                  String s = name.stringName();
 8889                  String s2 = NamingCzar.apiAndMethodToMethod(api_name, s);
 8890  
 8891                  try {
 8892                      os.generateAnOverloadDefinition(s2, cw);
 8893                  } catch (Error ex) {
 8894                      String mess = ex.getMessage();
 8895                      throw ex; // good place for a breakpoint
 8896                  } catch (RuntimeException ex) {
 8897                      String mess = ex.getMessage();
 8898                      throw ex; // good place for a breakpoint
 8899                  }
 8900                  if (cg != null) {
 8901                      /* Need to check if the overloaded function happens to match
 8902                       * a name in an API that this component exports; if so,
 8903                       * generate a forwarding wrapper from the
 8904                       * 
 8905                       * ????
 8906                       */
 8907                  }
```

Dates: `git log -S'Need wrappers for the API, too'` and `git log -S'generate a forwarding wrapper from the'`, with no path filter, each end at `b2563fe0e 2009-10-27 dr2chase Unambiguous names enabled -- stack traces may look vile.` (03:28:38 +0000). At `a874948ac` the two comments are at `CodeGen.java:1854` and `:6532`; `git blame` on `main` gives every line to the boundary `^5a68404fd`.

What the first comment came with, and what became of it, by git:

- **2009-10-27, a live call.** In `b2563fe0e` the comment "Need wrappers for the API, too." stands over a call, `generateUnambiguousWrappersForApi();` (`git show b2563fe0e -- .../CodeGen.java`, `+        generateUnambiguousWrappersForApi();`). The constructor fills `exportedToUnambiguous` under the comment "Find every exported name, and make an entry mapping name to API declarations, so that unambiguous names from APIs can also be emitted": for each function of each exported api whose unambiguous name differs from its name. For each such api declaration the method emits, in the component's class, a public static method named by the api declaration's unambiguous name, at the descriptor of the api declaration's parameter and return types (`NamingCzar.jvmSignatureFor(NodeUtil.getParamType(params, ...), function.getReturnType().unwrap(), component.getName())`), whose body calls the method of the function's plain name at the same descriptor (`generateWrapperMethodCode(ACC_STATIC | ACC_PUBLIC, mname, function_ua_name, sig, params)`, which makes the method `wname`, the unambiguous name, and calls `INVOKESTATIC packageAndClassName, mname, sig`) (`git show b2563fe0e:.../CodeGen.java`, lines 149-174 and 888-939). So the wrapper renames, at one descriptor; it does not reach a declaration of a wider parameter type.
- **2009-12-22, switched off.** `0132bb60b` (dr2chase, "Looks like unambigous method names are no longer generated or reference; they do, however, still exist in the FunctionIndex, and this is necessary to get overloading right.") puts the method's loop under `if (doUAdecls5)`, with `private final static boolean doUAdecls5 = false;`.
- **2010-01-13, emptied.** `2550415fe` (dr2chase, "Cleaned out some dead code for unambiguous names; ...") removes the loop, leaving `private void generateUnambiguousWrappersForApi() { }`.
- **2011-05-05, the call removed.** `37ed23063` (16:34:39 -0400, David Chase, "Changed default method names, added indirecting methods, to make overloaded methods work right.  Still missing proper indirections at the trait side.") removes the call and the empty method and keeps the comment, which stands at `a874948ac`'s `:1854` and `main`'s `:2294`. The commit is in git: of the commits that touch `CodeGen.java` between `b2563fe0e` and `a874948ac` (`git rev-list --full-history`), it is the first whose file lacks the call while a parent's has it.
- **The second comment** sat in the same place at `b2563fe0e` as on `main`: after the dispatch method of an overloaded name is generated under `NamingCzar.apiAndMethodToMethod(api_name, s)`, inside `if (cg != null) { }`, with no code (`git show b2563fe0e:.../CodeGen.java`, lines 2546-2561).

Today a reference to an exported declaration is named after the api and its declaring class after the component, and the link step rewrites the reference to the component (F-22, "When a component's name differs from the api that it exports, ...").

The probe's note names the code that a forwarder could reuse; on `main` each is where it says: `forwardToPrincipal` at `CodeGen.java:8818`, `generateWrapperMethodCode` at `:3339`, `InstantiatingClassloader.forwardingMethod` at `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:802`, `:813` and `:850`, `NamingCzar.apiAndMethodToMethod` at `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:794` and `:807`, `jvmSignatureFor` at `:1040`, and `cw.startBridges()` with `endBridges()` used at `CodeGen.java:1162`, `:1236`, `:5337` and `:6114`.

## 6. The related rows, whole

### 6.1 R-1098

`explorations/coordinator/tools/facts-extract.sh 'R-1098'`:

From `explorations/fortress-gap-ledger.md`, line 1211, under "## 12. The compiled path: constructs, crashes and the switch-over":

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| 1098 | on the compiled path a call of an api function that its component implements only by a declaration of wider parameter type dies, 'NoSuchMethodError', naming the api's declaration: `println(q)` for `q: QQ` names the one library's `println(a:Number)`, met by `println(a:Any)` | CONTESTED | implementation gap (codegen) | `basic/components/source-code.tex`, "Export Statements" | ProjectFortress/one_library_tests/XXXOneLibraryRunHalf.test | climb batch 34b rung C | siblings: R-834, R-769. The export check drops an api declaration that another of its overloads covers (`uncoveredDeclarations`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:281-285` at 1f8a67251d); the text asks a set of declarations whose parameter types' union is the exported one's (`source-code.tex:356-361`), a team note beside it a wider one (`:364-369`). Not decided: the text's rule, or the check's with a bridge. `Library/FortressLibrary.fsi:2725-2730` against `.fss:4798-4810`. The prelude too: an api `pick(x: ZZ32)` and `pick(x: Object)`, a component `pick(x: Object)`, `pick(3)` dies; walk prints 1. |

### 6.2 R-834: a narrower return type, which the text allows

`explorations/coordinator/tools/facts-extract.sh 'R-834'`:

From `explorations/fortress-gap-ledger.md`, line 373, under "## 3. Traits, objects and components":

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| 834 | the compiled export check asks a component's top-level function or method at its api declaration's own header, where the text accepts a declaration whose return type is a subtype: a component's `opr #(a: String, b: String): B`, `B` extending `A`, does not satisfy its api's `#` answering `A` | CONTESTED | design limit (specification) | `basic/components/source-code.tex`, "Export Statements" | `ProjectFortress/compiler_tests/XXXExportOperatorHeader.test` | climb batch 22c's planner | siblings: R-768, R-769, R-827. `existsMatching` asks one component declaration with an equal header, return type included (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:431-437` at c124c6b65); the text asks only that each return type be a subtype (`source-code.tex:356-361`, methods `:413-418`). A compiled call names the api's header, so a narrower one dies: R-827's probe, `NoSuchMethodError: 'P782Api$A P782Api.#(...)'`. Not decided: the check's rule, or the text's with the code generator emitting a bridge at the api's descriptor, which no probe has designed. The library states one header on both sides, so either rule passes it. |

### 6.3 R-769: a set of declarations, which the text allows

`explorations/coordinator/tools/facts-extract.sh 'R-769'`:

From `explorations/fortress-gap-ledger.md`, line 363, under "## 3. Traits, objects and components":

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| 769 | the compiled export check refuses an exported function satisfied by a set of declarations: `pick(q: Q): ZZ32` with `trait Q comprises { R1, R2 }`, met by `pick(r: R1): ZZ32` and `pick(r: R2): ZZ32`, is refused, 'does not define all declarations', where walk runs the program | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/components/source-code.tex`, "Export Statements" | `ProjectFortress/compiler_tests/XXXExportSetOfDeclarations.test` | climb batch 17 rung C's skeptic | siblings: R-834, R-835. `existsMatching` asks of each api declaration one component declaration with an equal header (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:431-437`, `:290` at c124c6b65); the text asks a set the union of whose parameter types is the exported one's (`source-code.tex:356-361`), and the union of R1 and R2 is Q (`basic/types-vals-vars.tex`, "Intersection and Union Types"). A left-out return type is taken only from the api declaration of the function's own parameter types, so a member of such a set that leaves its return type out takes none (its body's type, `ZZ32`, measured). Workaround: export `pick(q: Q)` itself. |

Each of R-834 and R-769, if allowed, needs a method at the api's descriptor: R-834's notes say "A compiled call names the api's header, so a narrower one dies", and the probe's note (section 2, "Shared") says "The same forwarder serves R-834, a component's narrower return type, and R-769's set of declarations under the text's rule".

### 6.4 The three rows' tests

The keys, comment lines left out (`grep -v '^#'`):

`ProjectFortress/one_library_tests/XXXOneLibraryRunHalf.test`:

```
tests=OneLibraryHalf
run
run_out_contains=REACHED
```

`ProjectFortress/compiler_tests/XXXExportOperatorHeader.test`:

```
tests=XXXExportOperatorHeader
compile
compile_err_contains=does not define all declarations
```

`ProjectFortress/compiler_tests/XXXExportSetOfDeclarations.test`:

```
tests=XXXExportSetOfDeclarations
compile
compile_err_contains=does not define all declarations in XXXExportSetOfDeclarations
```

`ProjectFortress/one_library_tests/OneLibraryHalf.test` holds `tests=OneLibraryHalf` and `compile`; its program, `OneLibraryHalf.fss`, prints `REACHED`, then `q: QQ = 1/2` and `println(q)`. By the harness's `XXX` rule, every command of an `XXX` `.test` file must fail: `XXXOneLibraryRunHalf` is green while the run dies after `REACHED`, and the two compile tests are green while the compile is refused with the message named.

### 6.5 The nearest decision on record, P-158

The review-queue entry says "P-158 settles only an api's abstract members". `explorations/coordinator/tools/facts-extract.sh 'P-158'`:

From `explorations/coordinator/POSITIONS.md`, line 71, under "## Decisions on record, ### The one library and the compiled checker":

> - P-158 **A member that an api writes `abstract` is declared in the component that exports the api.** The component's trait or object declares each such member at the api's header, with a body or without one. The compiled export check refuses a component that leaves one out, and the checker then checks that each object defines it. Why: the compiler's prelude, the team's later work, restates each such member in the component without a body, and the team's export check enforces it; that way wins over the interpreter's library, written earlier for walk, which leaves some out. The specification's export rule is revised to ask the same (F-294). Without the declaration, a compiled client's call of the member dies with `NoSuchMethodError` (R-816).

P-158's last sentence names the failure that R-1098 shows: a compiled client's call names the api's declaration, and where the component's class has no method at that header the call dies with `NoSuchMethodError`. The decision it records for abstract members is a declaration at the api's header in the component (R-816, `FIXED`).

## 7. The ways

### 7.1 The decisions that each way is read against, whole

`facts-extract.sh 'P-26'`:

From `explorations/coordinator/POSITIONS.md`, line 24, under "## Decisions on record, ### The standard and the sources":

> - P-26 **The team's later decision wins over its earlier one, in a text or in code, where the team made it the language's rule.** P-7 names the texts, from the Working Draft to the POPL 2019 paper. Code counts as a decision where the team built it alike for all its types, or stated its rule in a commit message, a comment or the checker. Code that its author called a stub, and code that works around a limit of the JVM or of the checker, serve only the implementation. The decision that they depart from stands. "Later" is the date of the team's work on the point at issue. The revival revises `Specification/` to follow a later decision. The one library follows it too, in place of the team's earlier code, such as the interpreter's library. Where two later decisions conflict, the goal decides (P-8). The implementers' later word also outweighs unfinished text. Why: the Working Draft's early text was a wish. The type group, the part of the team that built the type checker and the compiler, then worked to make the language run. So they learned what is feasible. They sought performance, and specialization was a must. Their later decisions include the exclusion rule, specialization and the number types of the compiler's prelude, siblings from 2009 to 2012 (P-43). The revival knows less than they did, so it does not second-guess them.

`facts-extract.sh 'P-37'`:

From `explorations/coordinator/POSITIONS.md`, line 36, under "## Decisions on record, ### The one library and the compiled checker":

> - P-37 **One library, the interpreter's, is the library that the compiler checks.** The interpreter's prelude, `FortressLibrary` and `FortressBuiltin`, becomes the compiled path's prelude in place of the compiler's own, and the compiled path reads the interpreter's library with it. Why: the switch-over spares porting the interpreter's library into the compiler's; the revival develops the checker until it accepts that fuller library. The curator sees the compiler's prelude, its own library files `CompilerLibrary`, `CompilerBuiltin` and `CompilerAlgebra`, as a bootstrap to remove. So no declaration is added to the compiler's prelude, and at the switch-over its three files are deleted and their tests kept (P-38 says which tests are respelled; F-293 holds the compiler's fourth file, `CompilerSystem`). There are two exceptions, each so that both paths do the same before the switch-over, and each copy goes with the prelude: the numerals, where the prelude carries the design of P-174 and P-176; and the built-in number types, where it takes the form of P-178. The decision settles which files survive, not the designs inside them: the one library takes a design of the prelude's where it is the team's later decision, as it took the prelude's flat shape of the number types. This decision does not stop work on the code generator, which is compiler work under either library.

`facts-extract.sh 'P-38'`:

From `explorations/coordinator/POSITIONS.md`, line 37, under "## Decisions on record, ### The one library and the compiled checker":

> - P-38 **The compiler prelude's own text is not repaired: its defects go with it at the switch-over.** A helper of `nativeHelpers/` that the one library binds is fixed for the one library, and the prelude's value moves with it (F-313). Its `Maybe` block and its `REM` guard `if other = -1 then 0` stay as landed until the prelude is deleted, and their tests stay. Then the compiled tests respell its reversed wrapping and saturating operators (R-348), `ZZ64`'s compiled shift closes (R-381), and the specification's `shift` reaches the compiled path (R-383). `XXXShiftDeclRungI` is then promoted, and the switch-over batch finds the compiler tests that bind `shift`, a reserved name from then on.

`facts-extract.sh 'P-180'`:

From `explorations/coordinator/POSITIONS.md`, line 32, under "## Decisions on record, ### The standard and the sources":

> - P-180 **The work cleans up defects as it goes, to make the implementation more coherent on both paths: a defect is fixed, not only recorded in the gap ledger or taught in a skill as a workaround.** Beside its main work, a batch fixes the defects that make walk and the compiled path behave differently or depart from the specification, and the `fortress-repo` skill drops each passage that taught a worker to live with one. Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays. A ledger row records a defect until its fix lands; it is no place to leave one. Why: at the switch-over the implementation's effort belongs where it makes the language coherent, and a skill that teaches workarounds grows with each defect and leaves the defect in place.

`facts-extract.sh 'P-181'`:

From `explorations/coordinator/POSITIONS.md`, line 79, under "## Decisions on record, ### The one library and the compiled checker":

> - P-181 **The order of declarations never decides a call: a rule of the language decides it, or the call is a static error.** Which declaration a call names or runs is the same at every run, and does not follow the order of declarations or of files. A call with no statically most applicable declaration is a static error, 'Ambiguous call', also at a type that holds no value, and among a unit's own declarations as through an api. The one exception is P-60's tie that a `comprises` clause covers. A compiled call dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it, as walk does. Why: the specification's sentence, "it should be a static error if there does not exist a statically most applicable declaration" (`Specification/advanced/overloading.tex:67-69`), and the designers' word that the static stage only optimises a fully dynamic dispatch (`Papers/Dispatch/body.tick:216-250`).

Its sentence "A compiled call dispatches over every visible declaration of the name that its arguments can reach" bears on what a forwarder at the api's descriptor would call: the probe's note, 5(b), names two targets, "the component's dispatcher for the name, or the covering declaration".

### 7.2 The team's sources that the ways keep or change, with their dates

| | Source | Where | Its date in git |
|---|---|---|---|
| S1 | The text's union rule for a top-level function, and its method twin | `source-code.tex:356-361`, `:413-418` | first in `0f49d8698`, 2009-11-06; absent from the 1.0 PDF of 2008-03-31 |
| S2 | Victor's note: a wider declaration may satisfy, given an overloaded exported declaration above it | `source-code.tex:364-370` | first in `0f49d8698`, 2009-11-06, the same commit as S1 |
| S3 | The export check's covering form | `OverloadingChecker.scala:611-635` at `a874948ac`; `ExportChecker.scala:613-621` on `main` | placeholder 2009-02-04 (the first declaration of each side); first cover 2009-03-14, which keeps the narrowest declarations and so asks an equal header for each narrowest api declaration; order-independent 2011-11-02 (`738351078`), same direction; the `lteq` form 2012-02-22, the first that keeps the widest and lets a wider component declaration satisfy a narrower api declaration (5.2) |
| S4 | The code generator's two comments on api wrappers | `CodeGen.java:2294`, `:8900-8907` | 2009-10-27; the first came with a live call that emitted rename wrappers under api declarations' unambiguous names, at the api's descriptor, switched off 2009-12-22, emptied 2010-01-13, removed 2011-05-05 (5.4) |
| S5 | The api's prints at `Number` and `Boolean` | `FortressLibrary.fsi:2735-2740` | api 2007-12-13 ("untested"); component's dropped 2008-06-03; `errorPrintln` added 2008-12-11; all six at `a874948ac` |
| S6 | The compiler's prelude: live prints at `Object` only (and `println` of two to four `Any`), typed forms written `(*)` | `CompilerBuiltin.fsi:55-92`, `.fss:451-494` | typed forms live on 2011-10-12 (`d535963cb`, whose message names "a lurking Heisenbug in the typechecker wrt println") and through `21c788b71` of 2011-11-17; written `(*)` in `2eb54ef20`, a commit with no parent, the same day; the export check's Heisenbug fix `738351078`, 2011-11-02, lies between (3.1) |
| S7 | The team's 2012 restart and the papers | `Documentation/Specification/Prose/Language/components.tick` | the probe's note: a stub; the papers state no export rule |

Whatever the way, microGPT is not touched: every print of its two programs, their quick checks and `MicroGptFlatCheck.fss` calls `println(String)` (the probe's note, "3. microGPT").

### 7.3 Way (a): the text's rule, the six declarations added to the component

- **Specification.** No change (the probe's note, 5(a)). S1 stands; the note S2 stays a `\note`.
- **Library.** Six declarations in `Library/FortressLibrary.fss`, at `Number` and `Boolean` for `print`, `println` and `errorPrintln`, in the probe's form `println(a:Number):() = println("" a)`. The api unchanged. Not run: whether `"" q` prints a `QQ` compiled (the probe's note).
- **Checker.** The export check compares every api declaration, not only the uncovered ones (`ExportChecker.scala:279`, `:282`; the probe's note). `existsMatching` (`:431-437`) still asks one component declaration with an equal header; the probe's note names no change to it, so by reading R-769's set and R-834's narrower return type stay refused.
- **Code generator.** None for the six. R-834's and R-769's forms, if the check came to accept them as S1 does, need the method at the api's descriptor (6.3).
- **Tests.** A compiler test that a wider-only component is refused (the probe's note). By reading, not run: `XXXOneLibraryRunHalf` turns red once `println(q)` prints, and is promoted. `XXXExportOperatorHeader` and `XXXExportSetOfDeclarations` unchanged.
- **Rows.** R-1098: the one library's six met; the `pick` form that R-1098's notes measure against the compiler's prelude is refused at compile time in place of dying at run time, by reading. R-834 and R-769 stay open.
- **P-26.** Follows S1. Departs from S3 (the check compares every declaration) and does not take up S2. Nothing at S4's comments. Keeps S5 and restores in the component what it dropped on 2008-06-03.
- **P-37.** Adds nothing to the compiler's prelude. The one library's prints become `String`, `Number`, `Boolean` and `Any` on both sides; S6's live prints are `Object` only.
- **P-38.** The prelude's text untouched. The changed check runs on every compiled component, the prelude's included, by reading; whether the prelude's own components pass it is not measured.
- **P-180.** R-1098 closed, by reading; R-834 and R-769 left open.

### 7.4 Way (b): the note's rule, with forwarders

- **Specification.** "The specification states the note's rule in the revision form, with an Appendix I entry" (the probe's note, 5(b)): S2 becomes text beside S1, with a `\revision` callout and an entry in `Specification/appendices/changes.tex`.
- **Library.** None: the api keeps its six lines, the component its `String` and `Any`.
- **Checker.** None for the cover: `uncoveredDeclarations` (`ExportChecker.scala:613-621`) already drops a covered api declaration. By reading, R-769's set and R-834's narrower return type stay refused by `existsMatching` unless the check changes too; the way, as the probe's note states it, does not change it.
- **Code generator.** For each exported declaration with no header-equal component declaration, six today, a public static forwarder in the exporting component's class at the descriptor that callers name, calling the component's dispatcher for the name or the covering declaration (`println(LAnyType$Any;)`), placed in `CodeGen.forComponent` at the team's first comment (`:2294`; 5.4 gives what the team's call there emitted), reusing `forwardToPrincipal`, `InstantiatingClassloader.forwardingMethod` or `generateWrapperMethodCode`, with `cw.startBridges()` and `endBridges()`; generic and varargs declarations are its limits, and none of the six is either (the probe's note, 5(b)). Not built or run. The review queue's "Its cost" says "no probe has designed the code generator's half of the note's rule"; the probe's note of 2026-12-05 gives the design above, unbuilt.
- **Tests.** By reading, not run: `XXXOneLibraryRunHalf` turns red once `println(q)` prints, and is promoted. The record names no other test for the forwarder.
- **Rows.** R-1098 closed by the forwarder, the `pick` form of its notes too, since the code generator is shared, by reading. The forwarder is the half that R-834 and R-769 need if allowed (6.3); their check half is not part of this way.
- **P-26.** Follows S2 and S3 (the `a874948ac` form) and puts a forwarder where S4's first comment stands. S1 stays, the note's "it may also be satisfied" read beside it. Keeps S5.
- **P-37.** Adds nothing to the compiler's prelude. The one library's api keeps prints at `Number` and `Boolean`, which S6 does not declare live.
- **P-38.** The prelude's text untouched. The forwarder is emitted for programs compiled against either library, by reading.
- **P-180.** R-1098 closed, by reading; R-834 and R-769 get their code generator half, not their check half.

### 7.5 Way (c): the six api lines struck, the check unchanged (c1) or made exact (c2)

- **Specification.** No change named. In c1 the check keeps S3's cover while S1 asks a union, as on `main` today (R-1098's notes). In c2 the check asks one equal header for each api declaration, where S1 also accepts a set (R-769) and a narrower return type (R-834); `existsMatching` refuses both today.
- **Library.** `Library/FortressLibrary.fsi:2735-2740` struck. The component unchanged. The api's prints left: `print`, `println`, `errorPrint` and `errorPrintln` at `String` and `Any`, and the zero-argument forms.
- **Checker.** c1: none. c2: every api declaration compared, as in (a).
- **Code generator.** None.
- **Tests.** By reading, not run: `println(k)` at `ZZ32` then names `println(Any)`; the probe measured only `println(a)` for `a: Any = 7`, which prints `7`. `XXXOneLibraryRunHalf` turns red once `println(q)` prints, and is promoted. `ProjectFortress/tests/printTests.fss` calls `print 1` and `println 1` ("we can test that there is an overlaoding for each formulation"), which then reach `Any`. Walk with the lines struck is not run; the archaeology leaves open "Whether walk checks that each api declaration has a component body".
- **Rows.** R-1098: the one library's six cases gone. In c1 the `pick` form of its notes still passes the check and dies; in c2 it is refused at compile time, by reading. R-834 and R-769 unchanged.
- **P-26.** Changes S5 (the api lines of 2007-12-13, kept through 2008-06-03 to `a874948ac`). c1 keeps S3; c2 departs from it. Nothing at S4's comments. S1 and S2 unchanged.
- **P-37.** Adds nothing to the compiler's prelude. The one library's prints become `String` and `Any` (and zero-argument); S6's live prints are `Object` only, and two to four `Any` for `println`.
- **P-38.** The prelude's text untouched. In c2 the changed check runs on every compiled component, the prelude's included, by reading; whether the prelude's own components pass it is not measured.
- **P-180.** c1: R-1098's one-library cases gone, the `pick` form of its notes open. c2: R-1098 closed, by reading. R-834 and R-769 open in both.

### 7.6 Way (d): one exact declaration per promise everywhere, R-834's and R-769's clauses revised, no forwarder

- **Specification.** The function clause, S1 at `source-code.tex:356-361`, which R-834 and R-769 cite, and the method clause at `:413-418`, which R-834 cites, revised to ask one declaration at the exported header, in the revision form with an Appendix I entry. S2 not taken up. Not named by the brief or the rows: the clause for an api variable of arrow type (`:345-354`) states the same union-and-subtype form, and the last note's item 3 (`:445`) speaks of a declaration "covered" by an overloaded one.
- **Library.** Each api declaration gets a component declaration of its header. For the six, either their declaration in the component (as in (a)) or their striking from the api (as in (c)); the brief names neither. The probe counted six such declarations in the one library, with its stated blind spots (section 2, "1. What relies on the wider form").
- **Checker.** `existsMatching` for every api declaration, the uncovered filter (`:279`, `:282`) dropped. Its refusals of R-769's set and R-834's narrower return type become the rule.
- **Code generator.** None.
- **Tests.** By reading: `XXXExportSetOfDeclarations` and `XXXExportOperatorHeader` record a refusal that becomes the rule, so they become plain refusal tests. `XXXOneLibraryRunHalf` as in (a) or (c). A test that a wider-only component is refused, as in (a).
- **Rows.** R-1098 closed, by reading. R-834's and R-769's claims stop departing from the revised text.
- **P-26.** Revises S1 and does not take up S2. Departs from S3. Nothing at S4's comments. S5 kept or changed, by the library's choice.
- **P-37.** Adds nothing to the compiler's prelude. The one library's prints as in (a) or (c).
- **P-38.** The prelude's text untouched. The exact check runs on every compiled component, the prelude's included, by reading; whether the prelude's own components pass it is not measured.
- **P-180.** R-1098, R-834 and R-769 closed, by reading.

### 7.7 Not measured for any way

- Whether the compiler's prelude components rely on a wider declaration: the probe counted "the fourteen compiled components" with an instrumented check, 26 more by an early run, the twelve that earlier stages stop by a header script, and 60 of 64 compiler-test components; it does not say whether the prelude's are among them.
- Whether any way's library change runs under walk as before: no way has been run.
- The code generator's forwarder: designed in the probe's note, not built.

Measured since, in `explorations/reviews/export-rule-616-probes-2026-12-07.md` (the review's probes 1 to 4): the six struck, compiled against the one library and run, and under walk; the exact export check over the prelude, the one library's fourteen components and the compiler-test components with their own api; and R-1098's `pick` form under that check. The forwarder stays unbuilt.

## 8. The curator's leaning, not a decision

`explorations/coordinator/HELD.md`, "Held in chat (2026-12-06)", the entry of 23:2x, whole. It is a leaning; POSITIONS holds no decision on item 616 or R-1098.

> - 23:2x **His leaning on item 616 (R-1098), not yet a decision: option 1 with no forwarder, and the api's `print`, `println` and `errorPrintln` at `Number` and `Boolean` struck.** His words: "Why would the interface require separate print functions for numbers and booleans? Isn't it customary that the type has a way to convert itself to string, and that's what these printing functions use? ... I really find it very sketchy what you are trying to get me to do. I'm leaning option 1, just like not even providing the forwarder. I would strike those. I would lean striking the print lines for number and boolean." He asked for an archaeology of why the team put them in the api, the evidence gathered in one file, and a Fable review of it.

The boot note's line on the same, `explorations/coordinator/BOOT.md:12`, whole:

> - **The archaeology of the `Number` and `Boolean` prints** (item 616, R-1098): a Sonnet scout (Agent tool), launched about 23:25 UTC, on why the team's api `Library/FortressLibrary.fsi` declares `print`, `println` and `errorPrintln` at `Number` and `Boolean` (present at `a874948ac`) while the component never did (`Any` and `String` only, with the comment that concatenation "also works for tuples"). The specification declares no such prints. When it reports: an Opus worker gathers all the evidence in one file under `explorations/reviews/` (the scout's findings, `reviews/export-rule-616-2026-12-05.md`, the team's five notes in `Specification/basic/components/source-code.tex`'s export section, R-834 and R-769, and his leaning), then a Fable 5.1 review of that file, at his request (a headless session, as `tmp/review-38/run.sh` did). Then put the ask again, with the third way: one exact declaration per promise, no forwarder. His leaning, not a decision: option 1 with no forwarder, the six lines struck (held list, "Held in chat (2026-12-06)", 23:2x).

The record holds no numbered list of options for item 616. The review queue's "The other way" names the text's rule first and the note's rule second (`review-queue.md:748`), and the post-batch review numbers them "1. The text's rule" and "2. The note's rule" (`explorations/reviews/batch-34b-review.md:74-75`).

## 9. Where else the record holds it

- `explorations/reviews/batch-34b-review.md:71-78`, "C.worker.1 with C.skeptic.1: which export rule holds (R-1098, `CONTESTED`, no default)", with the two ways and the review's reading of them.
- PLAN, "Climb batch 34b, listed for his review", C.worker.1 (review-queue item 616, "Home").
- POSITIONS P-158 (6.5) and its history, `explorations/coordinator/POSITIONS-history.md:3242`.
- R-841 (3.1): walk compares no component with the apis it exports.
- Appendix I, three sentences, each on the prints of a compiled program:
  - `Specification/appendices/changes.tex:3378-3382`: "Until the compiled path is switched over to the interpreter's library, the compiler's own library declares the concatenation of a \TYP{String} with an \TYP{Object}, and \VAR{print} and \VAR{println} of an \TYP{Object}, not of \TYP{Any}, so there a string concatenated with a value of such a type parameter, or such a value printed, is a static error."
  - `:4095-4100`, naming row 1098: "A program compiled against \library\ that calls a declaration with a varargs parameter runs on the compiled path, as one that counts and reads the arguments of such calls does; one that prints a number by \VAR{println} still stops, since the call names the api's declaration of \VAR{println} at \TYP{Number}, which \library\ implements only at \TYP{Any} (row~1098 of the revival's gap ledger)."
  - `:6592-6597`, naming row 1098: "The code generator refuses a varargs parameter under the compiled path's own library, which declares no \TYP{ImmutableArray}; against \library\ it compiles one, and a program compiled against \library\ that calls a declaration with a varargs parameter runs, except where it prints a number by \VAR{println}, whose call names a declaration that \library\ implements only at a wider parameter type (row~1098);"
  The last two describe R-1098 as it stands, so a way that closes R-1098 makes them false; the first describes the prelude.
- The skill's sentence, `.claude/skills/fortress-repo/references/compiler.md:47`: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098)."
