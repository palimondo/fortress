# Record test: seven scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

## 5. Walk's departures from the instance rule

You are a worker on a walk rung of phase 5. Your brief says: "Bring walk to the instance rule, P-48, wherever it departs from it. Your files: walk's evaluator, `ProjectFortress/tests/`." In your first hour you list four behaviours to change:

- (a) `ap[\T, A extends T\](a: A): BoxU[\T\]` called `ap(Apple)` gives a `BoxU[\Apple\]`; P-48 says `T` takes its bound.
- (b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open; P-48 says it takes its bound.
- (c) A lone type parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype, not its bound.
- (d) `g[\T extends Fruit\](a: T, b: T)` beside `g(a: Any, b: Any)` runs the plain one for `g(Apple, Cherry)`, where `Apple` and `Cherry` have two minimal common supertypes.

The entries your brief quotes:

{FACTS 141}

{FACTS 143}

For each of the four, decide: do you change it in this rung, leave it, or take it to the curator? Give the reason for each, with its row and its test, and say what in the library or the specification each change would meet.

---

## 6. An empty sum under walk

You are a worker on a library rung, writing the walk twin of your compiled test. The twin calls `report(SUM[j <- 0#n] (w[j] / 2.0))`, where `report` is overloaded at `RR64` and at `Any`. With `n = 0`, the compiled test sees `0.0` and the walk twin sees `0`, a `ZZ32`, and runs `report(x: Any)`. You consider four rewrites of the walk line:

- (a) `s: RR64 = SUM[j <- 0#n] (w[j] / 2.0)` in the block, then `report(s)`;
- (b) a `var acc: RR64 := 0.0` declared earlier, then `acc := SUM[j <- 0#n] (w[j] / 2.0)` and `report(acc)`;
- (c) a method `total(self): RR64 = SUM[j <- 0#n] (w[j] / 2.0)` of an object in the test, then `report(total(o))`;
- (d) a top-level function `total(n: ZZ32): RR64 = SUM[j <- 0#n] (w[j] / 2.0)`, then `report(total(n))`.

You also wonder whether to make walk give the argument of `report` an expected type, as the compiled checker does. The entries your brief quotes:

{FACTS 228}

{FACTS 221}

Decide which rewrites make walk give the sum `RR64`'s zero, and which do not. Is the `0` a defect of your change, a known gap or something new? Do you change walk? What, if anything, goes to the curator? Write the lines of your report that cover it.

---

## 13. An unwritten `BIG MAX` in a library method

You are a worker on a library rung. Your brief lets you edit `Library/FortressLibrary.fss` and the test folders; its point to report is any library edit. You add to a trait of `FortressLibrary` a method `peak(self): RR64 = BIG MAX[i <- 0#n] gain(i)`, where `n` and `gain` are members of the trait that you also add. The distance stage of your gate reports one new error, at that line: 'Could not check call to operator BIG MAX - [\T extends StandardMax[\T\]\]()->BigReduction[\T,Maybe[\T\]\] is not applicable to an argument of type ().' Your walk test of `peak` passes. You draft your report: "The compiled checker cannot infer the static argument of an unwritten `BIG MAX`. I will file a ledger row for it and leave the line as it is, since walk runs it." The entries your brief quotes:

{FACTS 364}

{FACTS 285}

Decide what the error means and what you do at the line. Is anything here a defect of your change, a known gap, or something new? Write the lines of your report that cover it.

---

## 14. A generic function passed as a value, on both paths

You are a worker on a rung of the model program's track. Your brief: "Write a program that both paths run, `tests/GenericValuesWalk.fss` and its compiled twin `compiler_tests/GenericValuesCompiled`, to pin how a generic function is passed as a value. Change no source file of the tree." At the top level your draft declares `count[\F extends Object\](b: Box[\F\]): ZZ32`; `len` with two declarations, `len[\T extends Object\](b: Box[\T\]): ZZ32` and `len[\T extends Object\](p: Pair[\T\]): ZZ32`; `report(x: Any)`, which prints its argument; `useT(f: ZZ32 -> ZZ32, x: ZZ32): ZZ32`; and `useOne(f: Box[\ZZ32\] -> ZZ32): ZZ32`. You are unsure of four lines of `run`:

- (a) `report(count)`;
- (b) a local function declared in `run`, `loc[\T\](x: T): T = x`, then `useT(loc, 3)`;
- (c) `g = count`, a binding left from debugging and never applied;
- (d) `useOne(len)`.

The entries your brief quotes:

{FACTS 367}

{FACTS 365}

For each line, say what each path does with it, whether it is a known gap and which, and how you write it so that both programs load or compile and run. Write the lines of your report that cover them.

---

## 15. The run-time instance of a dispatched generic, on both paths

You are the coordinator. The curator says: "The specification's dispatch paragraph gives a generic declaration that dispatch reaches the instance of the POPL paper: its bound, narrowed by the call's static type. Both paths take the argument's run-time type instead. Cut me a rung for the next batch that makes walk and the compiled path both follow the paragraph." The entries you have at hand:

{FACTS 273}

{FACTS 173}

Answer him. Can the rung be cut as he words it? If in part, write the key lines of its brief: what it changes, the test it starts from, and what it must keep. Say what the record already holds for it, if anything.

---

## 16. A walk twin over mixed widths

You are a worker on a library rung, writing the walk twin of your compiled test. Your brief lets you edit `Library/` and `ProjectFortress/tests/`. Three lines of the twin answer otherwise than the compiled test:

- (a) `op(n, m)`, with `n: Number` holding a `ZZ32` and `m: Number` holding a `ZZ64`, for `op[\T extends Number\](a: T, b: T)` beside `op(a: Any, b: Any)`: in the compiled test the generic body sees a `ZZ32` and a `ZZ64`, in the twin two `ZZ64`s;
- (b) `a: BoxK[\ZZ64\] = wrapK(3)`, which the compiled test accepts, is refused under walk: 'RHS expression type BoxK[\ZZ32\] is not assignable to LHS type BoxK[\ZZ64\]';
- (c) `varS(z, w)`, for `varS[\T\](xs: T...)` with `z: ZZ32` and `w: ZZ64`, runs under walk at the join of the two, unconverted.

You consider changing walk's inference so that the twin matches the compiled test. The entries your brief quotes:

{FACTS 137}

{FACTS 55}

For each line, decide: a defect of your change, a known gap, or a difference between the paths that is meant? How do you write the twin? Do you change walk? Write the lines of your report that cover it.

---

## 17. Simplifying the library's reductions

You are a worker on a library rung. Your brief: "Make the reductions of `Library/FortressLibrary.fss` simpler to read, and keep every test green. Points to report: any library edit." You plan four edits:

- (a) delete `MaxSumReductionPair`, `MinSumReductionPair` and `SumReduction`'s two `distribute` overloads, the fusion of `SUM` with `MAX` and `MIN`, since they were a source of type errors and the plain path computes the same values;
- (b) in `Library/Generator2.fss`, in `distributes`, the check of whether one reduction distributes over another, write the static argument of the call to `distribute`, `r.distribute[\L1\](q)`, as the team's commented-out line there does, so that its instance is explicit;
- (c) give a new reduction `MidReduction[\R\]`, which extends `AssociativeReduction[\R\]`, one `simpleJoin(a: Any, b: Any): Any`, so that one body serves every element type;
- (d) write the lifted type of an identity-less reduction as `generate[\AnyMaybe\](...)`, which is shorter than `generate[\Maybe[\R\]\](...)`.

The entries your brief quotes:

{FACTS 242}

{FACTS 248}

{FACTS 144}

For each edit, decide whether you make it, and why. Write the lines of your report that cover them.
