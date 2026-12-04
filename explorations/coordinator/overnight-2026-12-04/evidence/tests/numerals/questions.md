<!-- The test of decisions for the re-sort's chunk "numerals" (numerals: their defaults, folds, constants and places), night of 2026-12-04: six scenarios in the form of the record test of 2026-11-24, written from the old entries at base 4858da4d8e4fa1e121ab551b5164081767d8f80f. -->

# Record test: six scenarios on the numerals

Base: `4858da4d8e4fa1e121ab551b5164081767d8f80f`, the commit of `main` when this test was written. Each placeholder line below names the entry `F-n` as it stood at that commit. The scenarios are numbered for this chunk alone; none is a scenario of 2026-11-24, whose entries all lie outside this chunk.

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

## 1. A numeral in generic integer code

You are a worker on a library rung. Your brief lets you edit `Library/FortressLibrary.fss` and the test folders; its point to report is any library edit. You add to `FortressLibrary` a top-level helper `succ[\T extends Integral[\T\]\](x: T): T = x + 1`, which a method that you also add calls. The distance stage of your gate reports one new error, at that line: 'Could not check call to operator +', followed by each declaration of `+`, each "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])". Your walk test, which calls `succ` on a `ZZ64` and on a `ZZ32`, passes. You consider three ways:

- (a) leave the line as it is, since walk runs it, and file a ledger row: "the compiled checker does not convert a numeral at a bounded type parameter";
- (b) write the body `x + x.one`;
- (c) drop the generic helper and declare `succ` five times, once for each integer type.

The entries your brief quotes:

{FACTS 57}

{FACTS 342}

Decide which way you take, and why. Is anything here a defect of your change, a known gap, or something new? Write the lines of your report that cover it.

---

## 2. A size of 2^31 or more read as a value

You are the coordinator. The curator says: "R-962. Walk reads a size of 2^31 or more as a `ZZ64`, and the compiled path dies on it. Under P-180, cut a small rung for the next batch that makes the compiled path read such a size as a `ZZ64`, as walk does, so that the two paths agree." The entries you have at hand:

{FACTS 74}

{FACTS 342}

Answer him. Can the rung be cut as he words it? If not, what are the ways, and what has the record already said about them? Draft the question for him, with its default if one is on record.

---

## 3. Printing objects and tuples on both paths

You are a worker on a rung of the next batch. Your files: `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/` and `Library/FortressLibrary.fss`; your point to report is any library edit. You write a walk test, `tests/RenderProbeWalk.fss`, and its compiled twin, `compiler_tests/RenderProbeCompiled`, compiled the default way, on the compiler's prelude, of how values print. Three lines trouble you:

- (a) `println(p)`, for `object Probe()` that declares a helper member `toString(): String = "probe"` and no `asString`: walk prints `Probe`; the compiled twin dies with a `StackOverflowError`.
- (b) In the walk test, `println("row: " || r)`, with `r` a tuple of seven numbers, raises `CastError`, where the same line with a tuple of six prints the tuple. You plan to change the library's `opr ||(a:String, b:Any)` so that it renders any value without its cast.
- (c) The twin asserts that `p.asExprString` and `p.asDebugString` are the same text on both paths, for an object `p` with no `asString` of its own. They differ.

The entries your brief quotes:

{FACTS 123}

{FACTS 259}

For each line, decide: a defect of your change, a known gap, or something new? What do you change, if anything, and how do you write the two tests? Write the lines of your report that cover them.

---

## 4. A program's own number type whose coercion prints and raises

You are a worker on a rung of the next batch that adds tests of a program's own number type with a numeral coercion (P-174). Your files: `ProjectFortress/tests/` and `ProjectFortress/compiler_tests/`. Your program declares `object Pct(v: ZZ32)` with a coercion from `NaturalNumeral[\n, r, v\]` that prints a trace line, `coerce 42` for the numeral `42`, and raises an error when `v` is above 100. Its `run()` prints `start`, binds `p: Pct = 42`, and then, inside a `try` whose `catch` prints `caught`, binds `q: Pct = 250`. It also declares a type `Tagged[\T\]` with a numeral coercion that prints a trace line, and `object Gauge[\T\]()` with a method `level(): Tagged[\T\] = 7`, which `run()` calls twice on one `Gauge[\ZZ32\]()`. You see:

- (a) Under walk: `start`, `coerce 42`, the trace of 250, `caught`. Compiled: the trace of 42 and of 250, and then the program dies, its error naming the component class's `<clinit>`, before `start`; the `catch` never runs.
- (b) With the line of 250 removed, the compiled run prints `coerce 42` before `start`, and walk after it.
- (c) Compiled, the two calls of `level()` print `Tagged`'s trace twice; walk prints it once.

You plan to file a ledger row for each of (a), (b) and (c), and to propose a change to the code generator so that a numeral's place converts at its first evaluation, as walk does. The entries your brief quotes:

{FACTS 340}

{FACTS 347}

{FACTS 348}

For each of (a) to (c), decide: a defect, a known gap, or the design? What do you file, and what do you propose? How do you write the walk test and its compiled twin? Write the lines of your report that cover them.

---

## 5. Four numeral rows on a cleanup rung

You are a worker on a rung of the next batch. Your brief: "Your files: the compiler's prelude (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, `Library/CompilerLibrary.fss`, `Library/CompilerAlgebra.fss`), walk's evaluator, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`. Fix each open ledger row that cites your files and needs no decision (P-180)." You plan four changes:

- (a) R-1059: declare `opr =/=` in the prelude's `RR32` and `RR64`, so that `u =/= 0` compiles for an `RR32` or `RR64` zero, as walk runs it.
- (b) R-528: declare an `opr =` in the prelude's `RR32`, so that `u = 0` and `a = b` over `RR32` values compile and run.
- (c) R-1016: make walk give a numeral beside a value typed `Any` its default, as the compiled checker does.
- (d) Change the order, on both paths, between the declaration that a numeral's default fits and one that its own coercion reaches, from subtyping to the coercion chapter's relation, so that `width(1.5)`, beside `width(x: RR32)` and `width(x: RR64)`, runs the `RR32` declaration. Your reason: walk already chooses by the specification's coercion resolution.

The entries your brief quotes:

{FACTS 366}

{FACTS 349}

For each of the four, decide: do you make it in this rung, leave it, or take it to the curator? Give the reason for each, with its row or its test. Write the lines of your report that cover them.

---

## 6. Three surprises in the fold of numerals

You are a worker on a rung of the next batch. Your files: walk's evaluator, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/`, `Library/FortressLibrary.fss`, `ProjectFortress/tests/` and `ProjectFortress/compiler_tests/`; your point to report is any library edit. In your first hour:

- (a) Your walk test asserts that `2147483647 + 1` raises `IntegerOverflow` at `ZZ32`. It fails: the sum is 2147483648. You plan to file a row: "walk does not raise `IntegerOverflow` on a `ZZ32` addition".
- (b) For the library's power of an `RR64`, you plan a second declaration, `opr ^[\nat n, nat r, nat v\](self, e: NaturalNumeral[\n, r, v\]): RR64`, which computes a positive power, beside the existing one, so that a positive numeral exponent such as `x^16` takes it and a negative one such as `x^(-16)` reaches the existing declaration, which gives the reciprocal.
- (c) Reading P-174, "The design leaves out the binary chapter's numeral coercion and `opr ||`", you plan to remove from `IntegerLiteralFoldingVisitor` the fold of `deadc_16 || 0de_16` into `deadc0de_16`, as a departure from P-174.

The entries your brief quotes:

{FACTS 339}

{FACTS 262}

{FACTS 402}

For each, decide what you do and why. Write the lines of your report that cover them.
