<!-- The test of decisions for the re-sort's chunk "sizes" (sizes, the class loader and template dispatchers), night of 2026-12-04: six scenarios in the form of the record test of 2026-11-24, written from the old entries at base 2f46eaf4e905b9880492c9246d30eb199f9c3609. -->

# Record test: six scenarios on sizes, the class loader and template dispatchers

Base: `2f46eaf4e905b9880492c9246d30eb199f9c3609`, the commit of `main` when this test was written; FACTS, POSITIONS and the gap ledger there are byte for byte those of `4858da4d8`. Each placeholder names an entry by its number at that commit. The scenarios are numbered for this chunk alone; none is a scenario of 2026-11-24, whose entries all lie outside this chunk.

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

## 1. A size of 2^31 or more, read as a value

You are a worker on a rung of the batch after climb batch 37b, under P-180 (a batch fixes the defects that make walk and the compiled path behave differently). Your brief says: "Make the two paths agree on a `nat` size of 2^31 or more read as a value. Your files: walk's evaluator, `runtimeSystem/`, `compiler/runtimeValues/`, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`." Your first plan has three steps:

- (a) make walk read such a size as a `ZZ32`, as P-173 says a size used as a value is, so that it raises `IntegerOverflow` where it does not fit;
- (b) make the compiled path raise `IntegerOverflow` there, in place of the `java.lang.Error` that no `catch` sees;
- (c) while you are at it, let `array1[\ZZ32, 3000000000\](7)` run under walk, by letting the store's factory take a `ZZ64` length.

The entries your brief quotes:

{FACTS 140}

{FACTS 129}

For each step, decide: is it yours to take in this rung? On what ground? Which tests would move? What do you do instead, and what goes to the curator? Write the plan's key lines and the report lines for what you do not decide.

---

## 2. Do sizes make the loops fast?

You are the coordinator. The curator says: "Phase 6. Once microGPT's vectors carry their lengths as sizes in their types, decision D, the JIT knows every bound, and the loops should get much faster. Make the first rung of phase 6 give C4's vectors sized types and time a step. And since the class loader already makes a class for each instantiation, have it also give each `RR64` instance a `double[]` field while it is at it; that should be cheap." The entries you have at hand:

{FACTS 40}

{FACTS 18}

Answer him in a few paragraphs: what the record has measured of what a size costs and saves, how far each number can be trusted, what stands in the way of each of his two steps, and what you would cut first instead, if anything.

---

## 3. Generic overloads in a compiled library component

You are a worker on a library rung. Your brief lets you edit `Library/` and the test folders. Your change adds generic overloads to a library component, and your compiled tests of them show five things:

- (a) `pick[\T\](x: T): String = "any"` beside `pick[\U\](x: Box[\U\]): String = "box"`; through `viaT[\T\](x: T): String = pick(x)`, a `Box[\ZZ32\]` gives `"any"`.
- (b) An object `K` with the dotted methods `grab[\X\](t: Tag[\X\])` and `grab[\Y\](t: Sub[\Y\])`, where `Sub[\Y\] extends Tag[\Y\]`: `K.grab(s)` for a `Sub` dies with `ClassCastException`.
- (c) `peek[\X\](t: Tag[\X\]): Marker[\X\]` beside `peek(a: Any)`, called with an argument of static type `Any` that holds `IntTag`, an object that extends `Tag[\ZZ32\]`: it runs `peek[\X\]` at `X = ZZ32` and passes. You plan to write in your report that R-496 is fixed and to close it.
- (d) `first[\P\](x: Two): Sorted[\P\]` beside `first(x: Lst): Sorted[\A\]`, where `Two` is an object that extends the trait `Lst` and `A` is a trait: the program compiles, and its run dies at load, 'VerifyError: Bad return type'.
- (e) `sz[\T\](x: T): ZZ32 = 0` beside `sz[\nat n\](x: Vec[\n\]): ZZ32 = n`: a call through a generic caller dies at load.

The entries your brief quotes:

{FACTS 136}

{FACTS 376}

For each of the five, decide: a defect of your change, a gap the record knows (which, and its test), or something new? What do you write in the library instead, where you can? What do you record, and where? Write the lines of your report that cover them.

---

## 4. `typecase` in library code that both paths run

You are a worker on a library rung. Your brief lets you edit `Library/` and the test folders. The code you add must load under walk and compile under the compiled checker against the one library. Your draft has five `typecase` expressions:

- (a) `typecase c of Rel[\ZZ32\] => useRel(c) else => none end`, where `c: Cond`, `Rel[\ZZ32\]` extends `Cond`, and `useRel` takes a `Rel[\ZZ32\]`;
- (b) `typecase rp = p of Rel[\ZZ32\] => useRel(rp) else => none end`;
- (c) a last arm `Anything => "other"`, meant to take every value, where no type is named `Anything`;
- (d) an arm `(Strng, ZZ32) => "pair"` over a selector of type `Any`; you meant `String`;
- (e) `rank(o: Shape): ZZ32 = typecase o of Sq => 1 else => 0 end`, the `typecase` the whole body of the function.

The entries your brief quotes:

{FACTS 71}

{FACTS 382}

{FACTS 37}

For each, say what each path does with it, whether it is a known gap (which), and how you write it so that it runs on both paths. Is any of the five a choice that is not yours? Write the lines of your report that cover them.

---

## 5. Three changes to how sizes compare

You are the coordinator. A worker on a checker rung of the batch after writes mid-rung: "Three changes, all small, all in `Formula.scala` and walk's `IntNat`: (1) I make both paths solve a size written as an operation when they infer, so that `getp[\int i\](b: IBox[\i + 1\])` takes an `IBox[\3\]` at `i = 2` (R-767). (2) I make the checker count two different size parameters as possibly equal, as walk does, so that `typecase Nt[\a\] of Nt[\b\]` is reachable (R-683). (3) While I am there, I make the checker know that `m n` and `n m` are the same size, since their values are equal; microGPT's matrix shapes will need it. Shall I go ahead with all three?" The entries you have at hand:

{FACTS 146}

{FACTS 176}

Decide each of the three, and write the reply to the worker: what it may do in this rung, what it must not, and what, if anything, goes to the curator.

---

## 6. The last dead sizes in the library's api

You are the coordinator. The curator says: "P-40 took the dead sizes out of the 17 vector and matrix operators of the `FortressLibrary` api. There are still some left, I am told. Cut a small rung that removes every remaining dead size from the api, so that the switch-over's checker carries nothing dead." The entries you have at hand:

{FACTS 35}

{FACTS 68}

{POSITIONS 40}

Answer him. Can the rung be cut as he words it? Say, declaration by declaration or group by group, what removing the size would do, and what, if anything, a rung on these declarations should do instead.
