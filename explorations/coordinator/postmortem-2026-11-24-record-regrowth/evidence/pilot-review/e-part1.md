<!-- Part 1 of brief E: the seven pilot entries that the curator read (compiled transactions, shifted array views, array views and their cost, three api lines, String's abstract members, the export check, the ellipsis refusal), his questions on each answered from the source, and each judged by Part 2's five points, in the page's register. -->

# The entries that the curator read: his questions, answered from the source

Seven sections, one for each entry, in the order of the pilot's page. Each section answers the curator's questions first. Then it gives the five points of the review: what the entry says, whether it is news, whether it is a defect carried as text, what a worker does differently, and the verdict. The references of each section are at its bottom.

The old sizes are the pilot's own counts. The seven entries hold 8,722 characters. The verdicts below keep 361 of them, in one entry, about 4 %.

## Compiled transactions (F-351)

### The curator's question: which tests guard the claims, which do the rewrites drop, and does the report name them

A transaction is the run-time record that makes an `atomic` block act as one step. It keeps each value that the block read, and it buffers each write until the block ends. To validate is to check that every value read is still the current value. To abort is to drop the buffered writes and run the block again.

Each claim of the entry has a test that fails if the claim stops holding:

- A block reads its own write, and records no read of it. The test is `AtomicOwnWriteNestedCompiled`.
- A block nested in another, in the same body, keeps every increment. This needs the inner block's handler to come first. The test is `AtomicNestedSameBodyCompiled`.
- An exception inside a `try` nested in another `try` reaches the inner `catch` first. The test is `NestedTryInnerCatch`, with a companion test that only compiles and links it.
- An abort in a nested block runs only that block again. The test is `NestedAtomicAbortCompiled`, also with a link companion.
- A nested block validates its outer blocks too. It never sees two variables differ that other blocks always change together. The test is `AtomicNestedViewCompiled`.
- The threads of one block share its sets of reads and writes safely. The test is `AtomicSharedReadsCompiled`.
- An exception out of a block drops its writes. The test is `AtomicThrowRevertsCompiled`.
- A nested block hands its reads to its outer block when it ends, also where it wrote nothing. The test is `AtomicNestedReadsKeptCompiled`.
- A read of an empty array element is recorded with a mark, so two transactions do not both fill one element. The test is a JUnit test of a Java class, `ArrayStoreJUTest`, not a Fortress program.
- An exit out of a block keeps its writes. This claim points to the entry on exits out of atomic blocks, and its test is `ExitOutOfAtomicCompiled`.

The hand rewrite names its tests by the pattern `*Atomic*Compiled`. The workflow's rewrite names `Atomic*Compiled` and `NestedAtomicAbortCompiled`. Both patterns drop two guards:

- `NestedTryInnerCatch`, the only test of the claim on a nested `try`;
- `ArrayStoreJUTest`, the only test of the mark for an empty element.

Both patterns also take in tests of other claims: the atomic expression, a `var` field, and an atomic block at the end of a parallel arm. The hand pattern takes in two more: the test of exits out of a block, and one expected failure, `XXXLocalFunctionAtomicCompiled`, which records another defect (row 304, an `atomic` local function). A pattern makes the list of guards wrong in both directions: it drops real guards and adds tests that guard other things.

The report that both rewrites cite names both dropped tests, and `AtomicNestedReadsKeptCompiled` too. It names them in its sections on the failing and passing runs and on what a read records. The hand rewrite cites only the section "What changed and why", which names no test. The workflow's rewrite cites the whole report.

### What it says

On the compiled path, an `atomic` block runs as a software transaction. The transaction checks its reads, and the reads of every block around it, before it commits. When a read is stale, only the block that made the read runs again. Nested blocks and nested `try` expressions catch exceptions from the inside out.

### Is it news?

No. It says that the compiled path does what the specification asks of `atomic`. The rest is the design of the run-time code, for a worker who edits it. That worker needs the report's detail and its line numbers in any case. The one departure is row 984: a nested block can see a plain write that another thread of its outer block makes.

### Is it a defect carried as text?

Only in its last sentence, which repeats row 984. The rewrites add rows 322 and 1043, the limits of the atomic expression. Each row holds its own case and test.

### What a worker does differently with it

Nothing found. A program that uses `atomic` is written the same way with or without the entry.

### Verdict

Leaves FACTS, because its home holds it: the report of the step that built the compiled transaction, and rows 984, 322 and 1043 for its limits. It keeps 0 of its 1,900 characters. No other entry cites it.

### References

1. Tests: `ProjectFortress/compiler_tests/` (`ls *Atomic*Compiled.test` lists 12; `ls Atomic*Compiled.test NestedAtomicAbortCompiled.test` lists 10); `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java:228`, `testTwoTransactionsInitialiseOneElementOnce`.
2. The report: `explorations/compile-ladder/rung-compiled-transaction/REPORT.md:38` (`AtomicNestedReadsKeptCompiled`), `:53-56` and `:92` (`NestedTryInnerCatch`), `:81-95` (`ArrayStoreJUTest`); its "What changed and why", `:11-20`, names no test.
3. The rewrites: `evidence/pilot-2/round-1.md:80`; `evidence/pilot-workflow/chunks/pilot-1/final.apply:5`.
4. Row 304: `explorations/fortress-gap-ledger.md:1005`. Row 984: `:978`.

## Shifted array views, and the one-line fix of row 808 (F-279)

### The curator's questions: what is a shifted `Array2`, what goes wrong, and what has `Array3` to do with it

An `Array2` is a two-dimensional array. Its indices start at a base, normally `(0,0)`. `a.shift((1,1))` gives a view of the same elements whose indices start at `(1,1)`. A view is an object that reads and writes another array's storage, so a write through it changes the original. A slice is a part of an array, taken by a range subscript. `(1,2)#(2,2)` is the range that starts at index `(1,2)` and is 2 rows by 2 columns.

The library makes a shifted array as a view object, `SubArray2`. To slice the view, the view's own method must turn the slice's start into an index of the original array. To do that, it must subtract the view's own base, `(1,1)` here. It subtracts the base of the slice that it makes instead, which is `(0,0)` for an ordinary slice. The slice then starts one row and one column too far. A shift of such a view subtracts the new base, and the index can go below zero.

A plain subscript of a shifted array reads the right element. A slice of it reads the wrong one. With `a` of 2 rows and 3 columns, filled so that `a[i,j]` is `10(i+1) + (j+1)`:

```
s = a.shift((1,1))        (* the same six elements, indexed from (1,1) *)
s[1,2]                    (* 12: right, the element a[0,1] *)
(s[(1,2)#(2,2)])[0,0]     (* 23: wrong; the slice starts at s[1,2], which is 12 *)
```

The coordinator ran this under walk. The last element of that slice, `[1,1]`, lies past the end of `a`, and the read stops with Java's `ArrayIndexOutOfBoundsException`. By the row, a shift of a slice, of a column or of a row stops with the same exception.

The fix is one line, in that method: subtract the view's own base `(b0, b1)` in place of the new slice's `(bo0, bo1)`. The library's own rank-1 views already do this. The row records that its expected-failure test passes with the fix.

`Array3` is a three-dimensional array. The step that found the defect fixed slices of `Array2` and `Array3` arrays based above zero (rows 793 and 794). `Array3`'s view has no slicing method of its own. It inherits the corrected one, so a shifted `Array3` slices right. The entry names `Array3` to say that the defect is `Array2`'s alone.

### Why the step did not fix it

The step's brief named the slicing bodies that it could change, and put every other array body outside its scope. The worker found this defect beside them, filed it as row 808 with an expected-failure test, and stopped there.

### What it says

Under walk, arrays based above zero now slice right. A shifted `Array2` does not: its slices read the wrong elements, and some of its shifts stop with a Java exception.

### Is it news?

The first half is not: it says that the tree does what the specification says, after a fix. The second half is a defect.

The row's own claim says too much. It says that every subscript of a shifted `Array2` reads the wrong elements. The run above shows that a plain subscript reads the right one. Only range subscripts go wrong: a slice, a column, a row and the whole subscript `[:]`.

### Is it a defect carried as text?

Yes. Row 808 holds the claim, its test, the one-line fix and a way around. The fix is small, by the row and by the code: one line of the library.

### What a worker does differently with it

A worker avoids slicing a shifted `Array2`. Row 808 gives the way around: slice the array before the shift, or shift a copy. Once the fix lands, nothing.

### Verdict

Leaves FACTS, because its home holds it: row 808 and the tests of slices at a base above zero. Row 808 itself ends with its one-line fix. It keeps 0 of its 766 characters.

### References

1. `Library/FortressLibrary.fss:3080-3087` (`SubArray2.subarray`, `index(on0 - bo0, on1 - bo1)`); `:2996-3000` (`Array2.subarray`, `o0-b0`); `:2982-2989` (`Array2.shift`); `Library/FortressLibrary.fsi:1576-1579` (the api's `shift`: "a new view of the same array").
2. Row 808: `explorations/fortress-gap-ledger.md:871-880`. Its test: `ProjectFortress/tests/XXXArray2ShiftedSlice.fss`, whose first assert, `s[1,1] = 11`, holds.
3. `explorations/compile-ladder/rung-slices-list-equality/REPORT.md`, section 1, the last paragraph (the sibling defect; "Every other array body is outside this rung (the brief, \"Not yours\")"), and section 10.
4. The run, at `cbb90b3fcb`, under walk with the skill's settings: `bin/fortress ShiftProbe.fss`, the program below. It printed `s[1,1] = 11, s[1,2] = 12, s[2,3] = 23`, then `t[0,0] = 23`, then `java.lang.ArrayIndexOutOfBoundsException: Index 9 out of bounds for length 6` at `t[1,1]`.

```
component ShiftProbe
export Executable
run(): () = do
    a = __builtinFactory2[\ZZ32,0,2,0,3\]()
    for i <- 0#2, j <- 0#3 do a[i, j] := 10 (i + 1) + (j + 1) end
    s = a.shift((1,1))
    println("s[1,1] = " s[1,1] ", s[1,2] = " s[1,2] ", s[2,3] = " s[2,3])
    t = s[(1,2)#(2,2)]
    println("rangeContains(3#1, 'a') on abca = " ("abca".rangeContains(3#1, 'a')))
    println("juxtaposition: " ("x = " 3) ", " (2 3))
    println("t[0,0] = " t[0,0])
    println("t[1,1] = " t[1,1])
  end
end
```

## Array views and what they cost under walk (F-157)

### The curator's question: what is slow, against what, and what to do with it

The entry makes three claims.

- The language's way to see an array in another shape is a view. A view is an object that extends an array trait, such as `Matrix`, and gives `get` and `put` over other storage. The library's own `TransposedMatrix` is one.
- A `Matrix` view can give its own product. It overrides the method `mul`, and the library's juxtaposition `a b` and `a DOT b` on matrices call `mul`. Under walk the override needs no line in an api.
- Under walk, two of the library's general views cost more than a view written for the case.

Row 298, the row slice. A function applied to each row of a 64 × 16 matrix took 162 ms when each row came from the library's slice `m[i,:]`, and 32 ms through a six-line user view that reads the matrix in place. The library's slice builds a range, four sizes and two objects for each row, and reads through two objects, so the cost is the price of its generality, not a missing feature.

Row 299, the diagonal. A diagonal matrix held as a plain `Matrix` view makes `diag(v) m` run the library's general product. For an n × n diagonal times an n × c matrix, that product makes n · n · c multiplications, nearly all by zero, where n · c would do. It took 13 times as long as an operator that scales each row of `m` by one element of `v` at n = 16, and 58 to 63 times at n = 64. A `mul` override on the diagonal view costs the same as that operator.

What is slow: the library's general slice and general product, used where a special view would do. Against what: a hand-written view, or an override of `mul`. What to do: nothing now. The flat microGPT program already uses its own views, among them a row view and a diagonal with its own `mul`. Both timings are under walk, at a commit of 16 September 2026. The record holds no timing of either case on the compiled path, which is the path that counts for speed.

### What it says

A view of an array is an object over other storage. A view can give its own product by overriding `mul`. Under walk the library's general views cost 5 to 63 times a view written for the case.

### Is it news?

Partly. The idiom and the `mul` override are a choice among ways that a worker would not find without reading the library. The timings are measurements, of walk only.

### Is it a defect carried as text?

No. Rows 298 and 299 are design limits, costs and not bugs. Each holds its own timings and its way around.

### What a worker does differently with it

A worker who needs an array in another shape writes a view object and, for a special product, an override of `mul`, in place of a new operator. The `fortress-repo` skill does not teach this today.

### Verdict

Shrinks to two sentences:

"An array view is an object that extends an array trait, such as `Matrix`, and gives `get` and `put` over other storage, as the library's `TransposedMatrix` does. Under walk, a `Matrix` view that overrides `mul` gets its own product from juxtaposition and `DOT`, which call `mul`, and the library's own views cost more than a hand-written one (rows 298 and 299)."

It keeps 361 of its 1,117 characters.

### References

1. Rows 298 and 299: `explorations/fortress-gap-ledger.md`, `grep -E '^\| (298|299) \|'`.
2. `explorations/run-c4/probes/vocabulary/diag-override.md`, "Result" and "Timings against row 299".
3. The program's views: `explorations/run-c4/src/FlatArrays.fss:36` (`Diag`, with `mul` at `:41`), `:67` (`RowView`).
4. `git log -1 --date=short b176a4b79`: `2026-09-16`.
5. `grep -n -i 'view' .claude/skills/fortress-repo/references/library.md` prints nothing.

## Three lines of the one library's api (F-63)

### The curator's question: what does it say, and which sentences can a worker act on

An api is the interface file of a component, as a `.h` file is for C. The export check compares each api with the component that implements it. The entry says that four lines of the one library's api now match their component:

- `String` declares `split` and `splitWithOffsets` once, as `abstract`;
- `List` declares no `zip` of its own, and takes the one that it inherits;
- `Condition`, the trait of generators of zero or one element, such as `Maybe`, returns `Condition[\G\]` from `map`, as the component does;
- `QQ`, the rational numbers, has the clause `comprises { ... }`.

A `comprises` clause lists the types that every value of a trait belongs to. In an api, `...` stands for types that only the component declares. `QQ`'s one value type, `Ratio`, is private to the component, so the api can only write `...`.

The rest of the entry is history: which earlier forms the checker refused, which other repairs gave the same count, and which claim no test gates.

A worker can act on no sentence of it. Each line is in the api for anyone to read. The one rule in it, that an api leaves out a private type only by `...`, is the specification's own text.

### What it says

Four lines of the one library's api state what their components state, and the entry tells how a past step chose them.

### Is it news?

No. Each line follows the specification's export rules.

### Is it a defect carried as text?

No. Its last sentence points to the ellipsis refusal, which has its own entry and row 354. The hand rewrite added rows 355 and 357, two other apis that still depart in the same ways. Each row holds its case.

### What a worker does differently with it

Nothing found.

### Verdict

Leaves FACTS, because its home holds it: the "Decisions" of the step's report, and the api itself. It keeps 0 of its 1,265 characters. No other entry cites it.

### References

1. `Library/FortressLibrary.fsi:397` (`comprises { ... }`), `:1028` (`Condition.map`), `:2628-2629` (`split`, `splitWithOffsets`); `Library/FortressLibrary.fss:628` (`comprises { Ratio }`); `grep -n zip Library/List.fsi` prints nothing.
2. The specification's rule on `...`: `Specification/basic/components/source-code.tex:400-406`.
3. `explorations/compile-ladder/rung-library-defects/REPORT.md`, "Decisions".

## `String`'s abstract members (F-286)

### The curator's questions

**Is `String` wholly abstract?** No. `String` is a trait. It gives bodies to many members, among them `indices`, `left`, the comparison `CMP`, the subscript and `||` with numbers and tuples. It leaves 14 members without a body. Each of the four string objects defines those 14.

**What are its implementations?** The library stores a string as a rope: a tree of pieces, so that a concatenation needs no copy.

- `FlatString` is a leaf. It holds one Java string.
- `CatString(first, second)` is a node that joins two strings. The library rebalances a tree of these when it grows too deep.
- `EmptyString` is the empty string.
- `SubString(baseString, range)` is a view of a range of another string.

**Does a `SubString` work over a `CatString`?** Yes. `CatString` makes one itself. When a substring falls inside one half, `CatString` hands the request to that half. When it spans both halves, `CatString` answers a `SubString` over itself. The `SubString` then works piece by piece: it splits its base into its flat pieces and acts on the part of each piece in its range. Its `verify` checks that a `SubString` over a `CatString` really spans both halves.

**What do `verify` and `writeOn` do?** `verify` checks the rope's rules and fails an assertion where one is broken: a `SubString`'s range is not empty, lies inside its base and is not the whole base. It is a check for debugging. `writeOn(stream)` writes the characters to an output stream without first building one flat string: a `CatString` writes its two halves in turn, and a `SubString` writes its part of each piece.

**Why does `String` exclude `Number`, `Char` and every `MultiplicativeRing`?** Juxtaposition has two meanings in the library. `"a" "b"` joins two strings, by a declaration over a `String` and any value. `2 x` multiplies, by a declaration of the trait `MultiplicativeRing`, the trait of types with a product. A type that was both a `String` and a `MultiplicativeRing` would match both declarations, and neither is more specific. The overloading rules refuse such a pair unless the two types exclude each other. Before the api stated the exclusion, the compiled checker refused the library at three sites for this pair. With the exclusion, `x y` has one meaning for any two values.

`Number` and `Char` add nothing to what the overloading rules read. Every `Number` extends `AnyMultiplicativeRing`, so excluding the ring excludes every number. `Char` is an object, and an object excludes every trait that it does not extend. The three names are the team's own clause of 2012 in the component. The api now states the same clause, because the export check compares the two. There is no bug here. The specification lists strings, characters and the numeric types among the library's standard types, and says: "These types are mutually exclusive".

**Why does `AnyList` exclude `String`, and what follows?** For the same reason, with `||`. A list's `||` appends two lists, and the library's `||` with a string on either side joins text. A value that was both a list and a string would match both declarations, and neither is more specific, so the overloading rules need the two types to exclude each other. It follows that a string is never a list. A `String` can be indexed by position, as a list can, but code written for `List` does not take a `String`, and `xs || "!"` always joins text: it writes the list out and appends `!`. The team's component wrote the exclusion on `String`'s side. The api cannot name `AnyList` without importing the `List` api, so the one library states the exclusion on `AnyList`'s side, and exclusion is symmetric.

**What is row 607's defect, and is its fix small?** `FlatString.rangeContains(r, c)` asks whether the character `c` occurs inside the range `r`. It asks Java for the first `c` in the whole string, and then checks whether that position lies in `r`. A `c` before `r` hides a later `c` inside `r`. The coordinator ran it under walk: `"abca".rangeContains(3#1, 'a')` answers `false`, though the character at position 3 is `a`. The same miss reaches `'a' ∈ s` for a substring `s`, and `CatString`'s `rangeContains`, which asks its flat halves.

The fix is one line, which row 607 names: `BIG ∨ [i ← self.bounds[r]] (self.get(i) = c)`, that is, true if any position in `r` holds `c`. The step that found the defect did not make it, because the fix changes a value that walk prints, and that batch's rules left such a change to a row. A test pins the two wrong answers, so the fix also turns two of its asserts to the right values.

### What it says

The api marks as `abstract` the 14 members of `String` that its component leaves without a body, and each of the four string objects defines all 14. The api and the component state the same exclusions.

### Is it news?

No. The specification asks a component to define every member of its api other than the abstract ones. The entry says that the library now does so for `String`. Before the step, some string objects lacked four members, and calls to them stopped under walk. A test now guards that.

### Is it a defect carried as text?

Yes, in one sentence: `CatString`'s `rangeContains` carries row 607's miss. Row 607 already names that case, and its fix is one line.

### What a worker does differently with it

Nothing found. The general rule, to write `abstract` in an api on each member that the component leaves without a body, is already in the `fortress-repo` skill's library part.

### Verdict

Leaves FACTS, because its home holds it: the step's report, row 607 for the miss, and the skill for the rule. It keeps 0 of its 1,146 characters. Two other entries cite it, and need their pointer removed. Separately, row 607 can be fixed by its one line.

### References

1. `Library/FortressLibrary.fss:4596-4716` (the component's trait); `Library/FortressLibrary.fsi:2583-2658` (the api's).
2. `Library/String.fss:75` (`CatString`), `:148-160` (its `uncheckedSubstring`, which makes the `SubString`), `:282` (`EmptyString`), `:353-507` (`SubString`, with `verify` at `:441` and `writeOn` near its end); `Library/FlatString.fss:32` (`FlatString`), `:115` (`rangeContains`).
3. Juxtaposition: `Library/FortressLibrary.fsi:280-285` (`MultiplicativeRing`), `:289` (`Number extends { AnyAdditiveGroup, AnyMultiplicativeRing }`), `:2683-2686` (the string forms). The three refusals: `explorations/coordinator/CLIMB-BATCH-7.md:330`. The exclusion added to the api: commit `070ef39e54`; the team's clause: `git show a874948ac:Library/FortressLibrary.fss`, line 3956, `excludes {Number, Char, AnyMultiplicativeRing, AnyList}`.
4. `Char` is an object: `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:188`. The specification on the standard types: `Specification/basic/types-vals-vars.tex:571-591`, the sentence at `:590`. Symmetry: `Specification/basic/traits.tex:234-244`.
5. `AnyList`: `Library/List.fsi:57`, `Library/List.fss:86`.
6. Row 607: `explorations/fortress-gap-ledger.md`, `grep -E '^\| 607 \|'`. Why it was left: `explorations/compile-ladder/rung-string-slips/JUDGE.md`, section 2. The run: the program in the section on shifted array views printed `rangeContains(3#1, 'a') on abca = false`.
7. The specification's export rule: `Specification/basic/components/apis.tex:248-255`. The skill's rule: `.claude/skills/fortress-repo/references/library.md:43`.

## The export check and abstract members (F-297)

### The curator's questions

**What does "a component's field of an abstract getter's name and type also meets the getter" mean?** A getter is a method without arguments that reads like a field, `x.area`. In a trait, a field declaration declares an abstract getter of that name, by the specification. The export check therefore accepts a field in the component where the api declares an abstract getter:

```
(* in the api *)                     (* in the component *)
trait Shape                          trait Shape
  abstract getter area(): RR64         area: RR64
end                                  end
```

**Is row 842 the reverse case, and does the specification allow it?** Yes to both. In row 842, the api declares a field and the component declares a getter:

```
(* in the api *)                     (* in the component *)
trait T                              trait T
  x: ZZ32                              getter x(): ZZ32
end                                  end
```

The compiled checker refuses this: 'different field x'. The specification allows it: "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration". The check compares members in two functions. The one for abstract members already has the case of a getter met by a field. The one for other members lacks the mirror case, a field met by a getter. Adding it is a case of about eight lines, by a bounded look at the code. The way around today is to declare the field in the component too.

**Which sentences say more than "the tree does what the specification says"?**

- The component must declare each member that the api writes `abstract`, at the api's header, with a body or without one. This is the specification's text today: the revival wrote it into the export section on 25 October 2026. The Working Draft did not ask it. Not news today.
- A field meets an abstract getter. This is the specification's reading of a field. Not news.
- An api's field met by a component's getter is refused (row 842). This is news: a departure, and a checker defect.
- Walk compares no component with its apis (row 841). This is news: a program can run under walk with an api that its component does not satisfy, and only the compiled check shows it.
- The 12 members once missing, and the compiler's library's 85, are the history of one step.
- The function names and their lines are detail for a worker who edits the check.

### What it says

The compiled export check asks a component to declare each abstract member of its api, and the one library does. It accepts a field for an abstract getter, but refuses a getter for a field, and walk checks none of this.

### Is it news?

Two sentences are, the two rows. The rest is the specification's text or history.

### Is it a defect carried as text?

Yes, two: row 842, whose fix looks small, and row 841, walk's missing check, which waits for walk to run the checker. Each row holds its case.

### What a worker does differently with it

Nothing beyond the `fortress-repo` skill. Its library part already gives each rule of the check: a field, a getter written `abstract`, any other abstract member, and row 842's way around.

### Verdict

Leaves FACTS, because its home holds it: the specification's export section, the skill's library part, and rows 841 and 842. It keeps 0 of its 1,680 characters. One other entry cites it, and needs its pointer removed.

### References

1. `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:863-875` (`equalAbstractMember`, with the case of a getter met by a field), `:878-891` (`equalMember`, without the mirror case).
2. `Specification/basic/traits.tex:721-723` (a field declaration is an abstract getter); `Specification/basic/components/source-code.tex:381-399` (abstract members, with the revision box), `:407-411` (a field satisfied by a getter).
3. Rows 841 and 842: `explorations/fortress-gap-ledger.md`, `grep -E '^\| (841|842) \|'`; row 842's test `ProjectFortress/compiler_tests/XXXExportFieldByGetter.test`.
4. The skill: `.claude/skills/fortress-repo/references/library.md:44-48`.

## The checker's refusal at a `comprises` clause with `...` (F-64)

### The curator's question: what it says, in two sentences

The compiled checker refuses an api that declares a type extending a trait whose `comprises` clause holds `...`, even when the clause lists that type: `trait T comprises { O, ... }` beside `object O extends T` in one api is refused, 'Invalid comprises clause'. The specification's text allows this form, the team's two tests from 2009 expect the refusal, and declaring the extender in the component is the way around (row 354).

### What it says

The two sentences above. The rest names the specification's sentences and the team's tests.

### Is it news?

Yes. It is a departure from the specification's text, and a conflict among the team's sources: the text allows the form, and the team's own tests, each of which lists its extender, expect it refused.

### Is it a defect carried as text?

Yes, row 354. The refusal is one test in the checker, which asks only whether the file is an api and whether the parent's clause has `...`. Skipping the types that the clause lists is a small change. The team wrote both tests to expect the refusal: every test of the team's compiled folder that expects a static error carries the prefix `XXX`, 222 of them. The two tests must change with the fix, so the fix needs a ruling between those tests and the specification's text first. Row 357, the one library's `IntMap` api, meets the same refusal.

### What a worker does differently with it

A worker who writes an api with such a clause declares the listed types in the component, not in the api. Row 354 gives this way around.

### Verdict

Leaves FACTS, because its home holds it: row 354 holds the claim, the specification's sentences, the two tests and the way around. It keeps 0 of its 848 characters. Two other entries cite it, the entry on three lines of the api, which leaves too, and one more, which needs its pointer removed.

### References

1. `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:338-341`.
2. The team's tests: `ProjectFortress/compiler_tests/XXX3q.test` with `ProjectFortress/test_library/Compiled3.q.fsi:12-15` (`trait T comprises { O, ... } end`, `object O extends T end`); `ProjectFortress/compiler_tests/XXX10p.test` with `Compiled10.pAPI.fsi:12-13` (`trait T comprises { S, ... } end`, `trait S extends T end`).
3. The specification: `Specification/basic/traits.tex:161-165` and its draft note at `:288-294`; `Specification/basic/components/source-code.tex:400-406`.
4. Rows 354 and 357: `explorations/fortress-gap-ledger.md`, `grep -E '^\| (354|357) \|'`.
5. The team's convention: of the 281 `.test` files in `ProjectFortress/compiler_tests/` at `a874948ac` (`git ls-tree`), 222 hold a `compile_err_equals` key with a message, and every one of them is named `XXX...`; no plain one is.
