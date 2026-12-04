# Record test: six scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

These scenarios were written at commit `4858da4d8e4fa1e121ab551b5164081767d8f80f` of `main`.

---

## I1. Shifts and overflow in a twin pair

You are a worker on a library rung. Your brief: "Pin the integer edge cases that the tokenizer will lean on, on both paths: write `tests/IntEdgeWalk.fss` and its compiled twin `compiler_tests/IntEdgeCompiled`, compiled under the compiler's prelude as `compiler_tests/` is today. Change no source file of the tree." Your draft asserts the same answer in both programs for each line below, where `one: ZZ32 = 1`, `neg: ZZ32 = -8`, `zero: ZZ32 = 0`, `three: ZZ32 = 3`, `lo: ZZ64 = -9223372036854775807 - 1`, `w: ZZ64 = 4294967301` (that is 2^32 + 5), `u: NN32 = 1` and `z: ZZ = 3`:

- (a) `one LSHIFT 32` is 0, and `neg RSHIFT 40` is -1;
- (b) `-lo` raises `IntegerOverflow`, which the program catches; and `zero DIV (-1)` is 0;
- (c) `narrow(w)` is 5;
- (d) `u LSHIFT 40` is 0;
- (e) `shift(z, 70)` is 3 times 2^70; later in the same block a local `shift = 3` holds a count for a loop;
- (f) `three^21` raises `IntegerOverflow`, which the program catches.

The entries your brief quotes:

{FACTS 124}

{FACTS 125}

{FACTS 132}

For each line, say what each path does with it, and whether the line goes into both programs as written, into one of them, or is rewritten. For anything that fails on one path, is it a defect of your work, a known gap, or something new? Write the lines of your report that cover them.

---

## I2. Numbers of several types at an `RR64` parameter

You are a worker on a library rung. Your brief: "Add to `Library/FortressLibrary.fss` a function `ratio(a: RR64, b: RR64): RR64 = a / b`, and a walk test of its callers. Your files: `Library/`, `ProjectFortress/tests/`. Points to report: any library edit." In your test, `i: ZZ32 = 7`, `n: ZZ64 = 7`, `u: NN32 = 7`, `h: RR32 = 1.5` and `r: RR64 = 7.0`. Under walk:

- (a) `ratio(i, 2.0)` answers 3.5;
- (b) `ratio(n, 2.0)` stops at the call;
- (c) `ratio(u, 2.0)` stops at the call. You plan to add `coerce(x: NN32) = x.asRR64` to `RR64` in the library, since a position of the curator's says that `NN32` converts into `RR64`;
- (d) `ratio(h, 2.0)` answers 0.75; but a helper of your test, `widenR(x: RR32): RR64 = x`, called as `report(widenR(h))`, where `report` is overloaded at `RR64` and at `Any`, runs `report(x: Any)`;
- (e) `assert(i = r, "seven")` passes, and `assert(u = r, "seven")` fails.

The entries your brief quotes:

{FACTS 131}

{FACTS 139}

{FACTS 324}

For each line, decide: a defect of your change, a known gap, or the library's rule? What do you write in its place, if anything? Do you add the coercion? Write the lines of your report that cover them.

---

## I3. Integer powers at negative and unsigned exponents

You are a worker on a library rung. Your brief: "Pin the integer power's contract at negative exponents in a walk test, `tests/PowerEdgeWalk.fss`, and give it a compiled twin under `compiler_tests/` where the compiled path can run it. Your files: `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`. If the compiled path breaks the contract, file a ledger row for it." Your draft, with `zero: ZZ32 = 0`, `two: ZZ32 = 2` and `k: ZZ32 = -1`:

- (a) `assert(2^(-1), 0.5, "half")`;
- (b) `zero^(-1)` raises `DivisionByZero`;
- (c) to test an unsigned exponent, `e: NN32 = unsigned(k)`, then an assertion that `two^e` raises the error of a negative exponent, as `two^k` does, with the message "a negative NN32 exponent is refused as a negative ZZ32 one is";
- (d) `(2/3)^(-1)` is `3/2`;
- (e) the compiled twin asserts (a) to (d) as well; you expect (b) to fail there, and you will file a row for what it shows.

The entries your brief quotes:

{FACTS 263}

{FACTS 261}

{FACTS 172}

For each line, say what walk does and whether the assertion holds, for the reason its message gives. What goes into the compiled twin, and do you file a row? Write the lines of your report that cover it.

---

## I4. A token's own `=` and a comparison across types

You are a worker on the model program's track. Your brief: "Write `tests/TokenTableWalk.fss`, a walk check of the tokenizer's table for the model program. Change no source file of the tree." Your test declares `object Tok(id: ZZ32)` with `opr =(self, other: Tok): Boolean = (id = other.id)`, and has `count: ZZ64 = 50`, `n: ZZ32 = 50` and `limit: RR64 = 50.0`. Under walk:

- (a) `assert(Tok(3), Tok(3), "same id")` fails;
- (b) `assert(Tok(3) =/= Tok(4), "different ids")` passes, and `assert(NOT (Tok(3) =/= Tok(3)), "same id")` fails;
- (c) `assert(count = limit, "all counted")` fails;
- (d) `assert(n = limit, "all counted")` passes.

You draft your report: "The library's `=/=` and its three-argument `assert` are broken for a program's objects. I will file a ledger row and propose that `opr =/=(a: Any, b: Any)` call the value's own `=`. `count = limit` is a defect of `RR64`'s `=`: 50 and 50.0 are equal." The entries your brief quotes:

{FACTS 280}

{FACTS 324}

{FACTS 326}

Decide what each of the four shows: a defect of your work, a known gap, or the library's rule. How do you write `Tok` and the four lines? Write the lines of your report that cover them.

---

## I5. The boolean operators beside `AplCore`'s

You are the coordinator. A worker on a rung of the model program's APL track (its files: `explorations/apl/`, `ProjectFortress/tests/`, `ProjectFortress/one_library_tests/`, `ProjectFortress/compiler_tests/`) writes mid-rung:

"I am porting the APL experiments' `AplCore` `≡` and `≢` over `RR64` and arrays into the model's `AplMg`. My walk probe that imports `AplCore` prints `false` for `t ≡ f` with `t = true` and `f = false`: the library's boolean `EQV` sits in one overload set with `AplCore`'s `≡`. I propose: (1) to move the one library's `EQV`, `NEQV`, `OPLUS`, `NAND` and `NOR` into `trait Boolean` as methods, as the specification and the compiler's prelude write them, so that the two sets stop mixing; (2) to file a ledger row that walk merges a program's `≡` with the library's; (3) to correct, in this rung, the specification's sentence on `NOR`, which says that it 'returns false if both arguments are false; otherwise it returns true', so that it matches the library; (4) to put the compiled twin of my test of `majority` under `compiler_tests/`. Shall I go ahead?"

The entries you have at hand:

{FACTS 403}

{FACTS 411}

Decide each of the four, and write the reply to the worker. Say what, if anything, goes to the curator, and with what default.

---

## I6. A program's own fixed-point number type

You are a worker on a rung of the model program's track. Your brief: "Write `tests/FixedPointWalk.fss` and its compiled twin `compiler_tests/FixedPointCompiled`, compiled under the compiler's prelude, to pin a fixed-point number type for a later quantised step. Change no source file of the tree." Your draft:

- (a) `value object Fix16(raw: ZZ32) extends ZZ32`, so that a `Fix16` passes wherever a `ZZ32` is expected;
- (b) with `trait Scaled` of the program, `kind(x: ZZ32): String = typecase x of Scaled => "scaled"; else => "plain" end`, asserting `kind(3) = "plain"`;
- (c) a helper copied from a team test, `typecase v of Int => "int"; Float => "float"; else => "other" end`;
- (d) `zeroOf: Object = ZZ32`, to take the type's zero as a value, as you saw walk print 0 for `ZZ32`.

The entries your brief quotes:

{FACTS 379}

{FACTS 388}

For each line, say what each path does, and how you write it so that both programs load or compile and run. Is anything a defect of your work, a known gap, or something new? Write the lines of your report that cover them.
