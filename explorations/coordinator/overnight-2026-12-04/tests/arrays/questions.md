# Record test: six scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

These scenarios were written at commit `2f46eaf4e905b9880492c9246d30eb199f9c3609` of `main`.

---

## 8. An array of `Number`

You are the coordinator. The curator says: "A worker found that `array1[\Number,3\]()` gives a plain array, while the specification's 'Array Expressions' says that an array of `Number` elements is a vector. Cut a rung that makes the factory give a vector there, as the specification says." The entries you have at hand:

{FACTS 229}

{FACTS 151}

Answer him. Can the rung be cut as he words it? If not, what are the ways, what does each cost, and what has the record already said about the choice? Draft the question for him, with its default, if one is on record.

---

## 9. A rung on R-808

You are a worker on a library rung. Your brief says: "Repair R-808: under walk, a slice of a shifted `Array2` reads the wrong elements. Test first. Your files: `Library/FortressLibrary.fss`, `ProjectFortress/tests/`. Points to report: any library edit." The brief quotes:

{FACTS 279}

{FACTS 264}

Write your plan before you edit: the test you start from and what it shows; where the fix goes, and in what form; which cases of the row you must check beyond the test; which tests must stay green and why; what else in the array family your change can move; and what you report.

---

## A1. A strided scan in library code that both paths will compile

You are a worker on a library rung of the next climb batch. Your brief: "Add to the interpreter's library `SUFFIX_MAX`, a suffix maximum over an array of `ZZ32` beside `SUFFIX_SUM`, and `suffixMaxEvery(x, k)`, which scans every k-th element from the right end. After the switch-over the compiled path reads this library, so write both so that the compiled checker accepts them. Test first, on each path that can run the test. Your files: `Library/FortressLibrary.fss`, `Library/FortressLibrary.fsi`, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`." Your draft has three lines that you are unsure of:

- (a) `suffixMaxEvery` loops `for i <- seq((|x| - 1):0:(-k)) do ... end`, and `SUFFIX_MAX` is the same loop with `k = 1`;
- (b) a helper for long inputs counts positions in a `ZZ64`: `for j <- seq(0 # m) do ... end`, with `m: ZZ64`;
- (c) the walk test checks each visited index with `inside[\R extends Range[\ZZ32\]\](r: R, i: ZZ32): Boolean = case i of r => true else => false end`, and you plan a compiled twin under `compiler_tests/` with the same helper and the same asserts.

Under walk, (a) and (c) run and the test passes; you have not run (b). The entries your brief quotes:

{FACTS 90}

{FACTS 133}

{FACTS 170}

For each of the three lines, decide whether it stands, and if not, how you write it. Say what each path can check of your work today, and write the lines of your report that cover what you leave.

---

## A2. The model's vocabulary moved into the library

You are the coordinator. A worker on a library rung, whose brief says "Move into the interpreter's library what Run C4's vocabulary builds that the library lacks, in the library's own way; show any change to a model line as a diff first", sends its plan for your go:

- (a) Move `view`, `heads`, `plane`, `gather`, `onehot` and `flat` from `explorations/run-c4/src/FlatArrays.fss` into `Library/FortressLibrary`.
- (b) Drop the vocabulary's `RowView` and `Row3View`, and have the model use the library's own row subscript `m[i,:]`: "a view is the language's idiom, and the library already has one".
- (c) Drop `Diag`'s override of `mul`: "`Diag` is a `Matrix`, so the library's product already serves it, and one product is simpler".
- (d) Give `Vector` and `Matrix` an elementwise `×` by making them extend `MultiplicativeRing`, and add `+` between two `Array3`s, since the model adds planes elementwise.

The worker adds: "R-298 and R-299 say that the library's views cost more, but those are walk timings, so they do not count." The entries you have at hand:

{FACTS 156}

{FACTS 157}

{FACTS 152}

Answer the worker item by item: go, no, or go in another form, each with its reason and source. Say what, if anything, goes to the curator.

---

## A3. Preparing array decision A

You are the coordinator. Array decision A, how an array of a number type made through the library's generic array traits gets its unboxed store, is to be prepared before the switch-over. A worker's draft of the preparation note, sent for your review, holds these four lines:

- (a) "The team's intent on per-type storage: the comment on the library's scalar-extension block (`Library/FortressLibrary.fsi`) says that a static checker loses a sized argument's rank and size, so the team meant arrays to carry their sizes at run time only."
- (b) "The library already chooses a store by the element type: `array1` runs a `typecase` over a witness of its element type `T`, and an unboxed `RR64` store is one more branch there."
- (c) "A plain factory for `RR64` beside the generic one is ruled out: walk refuses such a pair at load, so the witness `typecase` is the only way."
- (d) "The note ends with the design that I recommend, and the next rung builds it."

The entries you have at hand:

{FACTS 317}

{FACTS 159}

{FACTS 229}

Review the four lines: for each, what stands, what is wrong, and what the note must say instead, with its source. Say what the note may settle and what it may not.

---

## A4. A program's own concatenation beside `String`'s

You are a worker on a walk rung. Your test program, `tests/RopeConcatWalk.fss`, declares `trait Rope` with the functional method `opr ||(self, other: Rope): Rope`, and objects that extend it. Its first run, through the harness, was refused at load, with an error that pairs the library's `opr ||(a:String, b:Any)` with your `||` and says that no excluding pair is present. You then ran it with `bin/fortress tests/RopeConcatWalk.fss` in a shell; it loaded, and it has loaded on every run since, so you take the harness's refusal for a flake. The program also asserts:

- `("ab" || t).depth = 1`, for `t: String = "cd"`, "since `||` of two strings builds a `CatString`";
- `"abcdef"[:3:2] = "ac"`, "the characters at 0 and 2, as `0:3:2` gives".

Both asserts fail: walk gives depth 0, and `bd`. You plan to report both as new defects of walk. The entries your brief quotes:

{FACTS 276}

{FACTS 249}

{FACTS 83}

Decide, for the refusal and for each assert, what it is, what you change in the test, and what you report.
