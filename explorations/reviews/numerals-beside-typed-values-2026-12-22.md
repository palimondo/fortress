<!-- How a numeral beside a value of a known number type came to be read at its own default type and not at the value's type, as in `n = 7` for an `n: ZZ64`, which runs the library's `=` between a `ZZ64` and a `ZZ32`: the history from the Working Draft to climb batch 42 with the curator's own words from the transcripts, what each path runs today for twelve number types, the curator's rule stated for operators, functions and methods alike, its unclear cases, and the ways to build it, one of them prototyped on both paths. For the curator, 2026-12-22, by an Opus worker. The code measured is `e95e207f4e`'s, the build `/home/user/fortress-base42d`; nothing in the original tree was changed. -->

# A numeral beside a typed value

## Where it stands, 2026-12-23

- **The rule and the removal are landed**, both as this report recommends, in one rung: climb batch 43, `82a6177fb4`. The curator decided them on 12-22 (P-173, P-165). R-1628, R-1444 and R-1661 are closed.
- **The rule's words are the curator's, and narrower than section 4.2:** a value counts as beside a numeral only where the declaration takes both at one type (review-queue item 715). So `10^n` for `n: ZZ64` stays as it was.
- **82, not 74,** declarations of `=` between two number types went (P-165).
- **Open, with the curator:** `n SEQV 7` for `n: ZZ64 = 7` (item 713, landed as `false`), and `=` where no type takes both sides, as a `ZZ64` 3 beside an `RR64` 3.0 (item 714, landed as `false`). A patch for each other answer stands in the probe's folder.
- What follows describes the code before the landing.

## In short

- **The curator is right, and said it before.** On 10 November: "we need to infer that the type in this comparison is between equal types if possible". The record kept the answer `true` and took a review's words for the rule.
- **It is not a tie.** The checker first takes a numeral at its default, a `ZZ32`, and counts that as no conversion. So `=` between `ZZ64` and `ZZ32` fits `n = 7` at once, and the search ends.
- **Agents' steps made it.** A probe's step "not in the brief" (8 November) made the default free. The planner took it out; a review put it back that night. The mixed `=` came with climb batch 27 and are 74 now. The review of 10 November held the curator's rule as way C; the coordinator did not name it.
- **It gives wrong answers, on both paths.** For `f: RR32 = 0.1`, `f = 0.1` is `false`. For `x: RR64 = 3000000000`, `x = 3000000001` is `true`.
- **In the library, only `=` has it.** `+`, `<` and `MAX` take the value's type. A program's own functions have it where they declare both types.
- **The rule:** a numeral paired with a value stands at the value's type. Two arguments are a pair where a declaration gives both parameters one type.
- **The way that I recommend:** build that rule in the checker and in walk. Then strike the 74 mixed `=` and make the catch-all `=` generic, so that promotion does their work, for a program's `ZZ128` too. A prototype of both gives the right answers. The declarations of `=` fall from 109 to 35, and the checker's work on the library by 44 %.
- **It changes** P-46's last clause, P-173's sentence on calls, and one sentence of P-165.

## 1. Words

- **Numeral**: a number written in digits, as `7` or `0.1`. **Its default**: the type that it takes where nothing gives it one: `ZZ32`, or `ZZ64` or `ZZ` if it does not fit, and `RR64` with a point (P-173).
- **The value's type**: the type of the typed argument beside the numeral, as `ZZ64` in `n = 7`.
- **A mixed `=`**: an `=` that a number type declares for another number type, as `opr =(self, b:ZZ32)` in `ZZ64` (`Library/FortressLibrary.fsi:725`).
- **The catch-all `=`**: `opr =(a:Any, b:Any) = a SEQV b` (`Library/FortressLibrary.fss:96`). `SEQV` is `false` for two values of different types (P-168).
- **Promotion**: a generic call `f[\T\](a: T, b: T)` runs at the narrowest type into which its arguments convert (P-74).
- **Walk**, **the one library**, **the prelude**, **the checker**: as in the `fortress-repo` skill.

Times are UTC. The curator's words are copied from the transcripts, dictation slips included; "transcript" is session `fe616d40`. Its messages from 8 November to 5 December are no longer in the backup's newest copy. They are in the backup branch's history: `git show b7dd4e98be:projects/-home-user-fortress/<session>.jsonl.parts/NNN.jsonl`.

## 2. The history

### 2.1 The team

| when | what | what `n = 7` does, `n: ZZ64` |
|---|---|---|
| 2007, the interpreter's library | a catch-all `=` (`72ae6881b1`); `ZZ32` is below `ZZ64`; a numeral is a `ZZ32` | `ZZ64`'s own `=` takes the `7` as it is, by subtyping |
| 2009 to 2011, the Working Draft | a numeral has a type of its own, and every number type takes it by a coercion (`Specification-1.0-frozen/basic/expressions/literals.tex:132-148`); no default, no catch-all `=`, no mixed `=` (`basic-lib/basic-integers.tex:144`, `basic-lib/numbers.tex:133`) | `ZZ64`'s own `=`, the `7` a `ZZ64` |
| 2009 to 2012, the compiler's prelude | the same shape: number types side by side, each with `=` for itself alone (`CompilerBuiltin.fsi:122`, `:166`, `:220` at `a874948ac`) | the same |
| 2012, the restart | "The type of a numeric literal is `QQ` if it contains a `.` character, and otherwise is `NN`" (`literals.tick:25`); no default to a machine type | silent on calls |

So none of the team's libraries met the question: no library had a mixed `=`. The Draft has no rule for a mixed `=` beside a numeral. If one were declared, the Draft's order would pick it: its "more specific" puts `ZZ32` before `ZZ64`, because `ZZ32` converts into `ZZ64` (`basic/conversions-coercions.tex`, "Coercion Resolution"). That order is made for values. A numeral converts into each of them equally well.

### 2.2 The revival, step by step

| when | step | proposed by | what the curator said or was told |
|---|---|---|---|
| 09-26 11:43 | Each wider integer type takes a coercion from each narrower one; a mixed generic call runs at the narrowest common type | coordinator (answer 8) | "Option 1, agreed." (12:01) |
| 09-27 05:27 | `d846e3644c`: the number types become siblings. `Number` keeps one `=` over any two numbers | climb batch 6 | – |
| 09-28 01:18 | "Q1": a numeral whose candidate types are not ordered is read as `ZZ32` | planner of climb batch N | not asked; "listed for your review" |
| 09-28 13:51 | The curator's own rule | **the curator** | "if there is a conversion to a specific type, it should be applied. And only if, if all combinations are exhausted and we haven't reached a specific im implementation, then we go to a uh, plain implementation." |
| 09-28 14:52 | The judgement: a conversion never changes which declaration runs. It rejects the rule above, and keeps Q1 | a Fable worker | told of the first, not of Q1; "C-O. Both recommendations for batch N accepted." (19:06) |
| 11-06 16:59 | `Number`'s `=` goes; "Two numbers of different types then compare only where a coercion carries one into the other" | coordinator | "Strike." (17:28) |
| 11-06 18:33 | The 42 mixed `=` (21 coercions, both ways), because the catch-all would win otherwise. Some take the numeral's own type, so the checker still compares `n = 7` at `ZZ64` | planner, fork N7 | told; their reason given as keeping `i = 0` away from `SEQV`. Pre-approved 11-07 05:54 |
| 11-08 21:58 | **Step 5 of the probe, "not in the brief": "a numeral's coercion into its own default ranks as no coercion", so that "`ZZ`'s `opr =(self, b: ZZ32)` fits `r = 0` as it is and, being more specific, is chosen"** (`compile-ladder/plan-29/probes/literal-default.md`) | an Opus worker | not told then |
| 11-08 22:40 | Machine defaults | **the curator** | "We'll go with machine defaults. When the type is not declared." |
| 11-08 23:22 | The default also at `Any`, `Number` and an unbounded `T` | a Fable judgement, repair 1 | "Yeah. Option one." (23:23), to a list of six repairs |
| 11-09 00:49 | The planner drops step 5: "No step 5 and no chain" (`56814c92a0`, fork C4) | planner | – |
| 11-09 01:18 | **A Fable review puts step 5 back** (`9900408dc9`), from the record's sentence on `gg(5, w)`, itself the record writer's default | the night review | asleep; pre-approved at 23:33. Told at 08:54, one line of seven: "C4: converting a numeral to its own default counts as no coercion" |
| 11-09 16:40 | The `=` between a number and a numeral type go | coordinator asked | "it was a wrong choice and it gets deleted." The coordinator answers: "the checker fixes `0` at `NN32` from the other operand and folds it; no pair." The curator, to this and a question on walk: "Yes. [...] There is no alternative here." (16:44) |
| 11-09 23:31 | `a26e74f5c8` deletes them. **From here `n = 7` runs the mixed `=` with `ZZ32`** | climb batch 29b | not told |
| 11-10 08:08 | The review of `u = 0` lists six ways. Way C: "The other operand fixes the numeral's type". The coordinator offers three: B, E and A | coordinator | way C is not named to the curator |
| 11-10 11:29 | The rule, stated again | **the curator** | "we should not have to retype the 0 as NN32 just because the ZZ is our default we need to infer that the type in this comparison is between equal types if possible" |
| 11-10 11:33 | Way B taken | coordinator's recommendation | "So I think one is fine and I don't think I have categorically excluded it before." |
| 11-13 23:12 | P-46 gets way B's words, with Q1 as its last clause: "where two are not ordered, the one that the default fits" | record writer | its history says: the curator "did not word the dispatch rule" |
| 11-16 04:33 | `b190b8eb25` builds way B with one more condition: another declaration is looked for only where the numeral is *not* at its default type | climb batch 32, rung N | shown one case, `f(1.5)` beside `RR32` and `RR64`: "Good. Makes sense." (06:57) |
| 12-20 10:33 | `e143d45f00`: the 8- and 16-bit types bring 46 more mixed `=`. `u = 7` for an `NN32` now runs the `=` with an `NN8` | climb batch 42 | not told |

### 2.3 Where it went wrong

**The result left the curator's rule at `a26e74f5c8`, 9 November, 23:31**, and landed with climb batch 29b in the night. Four steps had to come together.

1. **The mixed `=`** (7 November). They were written to get in front of the catch-all `=`. For values they work. For a numeral they open the wrong door.
2. **The free default** (step 5). This is where the rule on conversions was turned round. The curator's rule is that a conversion comes only when it is needed. In the text, `7` has a numeral type, and `ZZ32` takes it by a coercion exactly as `ZZ64` does (P-174). Step 5 calls the first of these two "no coercion" and the second "a coercion". The mixed `=` then does a real conversion in its body: `do c: ZZ64 = b; (self = c) end` (`Library/FortressLibrary.fss:1061`). So the choice that is called free is the one that converts when the program runs.
3. **The deletion of the `=` with a numeral type.** They had held `n = 7` at `ZZ64` until then. The coordinator promised in their place that the other operand fixes the numeral. No step built that.
4. **Way C left out on 10 November.** The review turned it down for two reasons: it is "a rule that is about operators only", and `x^2` would become a float power. The first is not so, as section 4 shows. The second is true, and changes no result (section 4.3).

**Two places where the record's text is an agent's, not the curator's:**

| the record | the curator |
|---|---|
| P-46: "where two are not ordered, the one that the default fits" (from Q1, 28 September) | "just because the ZZ is our default we need to infer that the type in this comparison is between equal types if possible" (11-10) |
| P-173: "where nothing fixes one, into the machine default", with `Any`, `Number` and a parameter over them among such places | "We'll go with machine defaults. When the type is not declared." (11-08) |

**Why nobody noticed.**
- The answers looked right. A small whole number has the same value at every type, so `n = 7` is `true` at any of them. The one test on `RR32` compares `1.5`, which is exact in both float types, and it writes the detour down as correct: "RR32 = a float numeral compares at RR64" (`tests/RR32SiblingRungV.fss`, the assertion on `a = 1.5`). The header of `tests/NumeralEqualsNumberWalk.fss` states the curator's rule, "The other operand fixes a numeral's type at =", while the code does something else.
- **It was seen once, and called harmless.** Rung N's worker wrote on 16 November that `w = 0` for an `NN64` runs the `=` with an `NN32`: "The answer is the same" (`compile-ladder/rung-numeral-most-specific/REPORT.md:102`). It became point 1 of review-queue item 537, and step 5 became item 480. The triage of 23 November closed both as "Settled or stale" (`coordinator/process-engineering/queue-triage-2026-11-23.md:181`, `:226`), without asking.
- Compiled programs still use the prelude, which has no mixed `=`. So the compiled path is right today, and turns wrong at the switch-over.

## 3. What happens today

The programs are in `explorations/perf-probes/numeral-pairs/`; `run.sh` runs them. "Compiled" is compiled against the one library.

### 3.1 The library's operators

Read in the checked tree of a program with one function for each cell (`matrix.py`), 192 cells. The first type is the first parameter's, the second the second's; the numeral stands at its own parameter's type.

| the value `v` | `v = 7` | `7 = v` | `v < 7`, `v + 7`, `7 + v`, `v MAX 7`, `v 7`, and the others way round | `v^2` | `v = 2.5` | `v < 2.5`, `v + 2.5`, `v MAX 2.5` |
|---|---|---|---|---|---|---|
| `ZZ32` | `ZZ32`, `ZZ32` | the same | at `ZZ32` | `ZZ32`, `ZZ32` | `ZZ32`, `RR64` | at `RR64` |
| `ZZ64` | `ZZ64`, **`ZZ32`** | **`ZZ32`**, `ZZ64` | at `ZZ64` | `ZZ64`, `ZZ32` | `ZZ64`, `QQ` | at `QQ` |
| `ZZ` | `ZZ`, **`ZZ32`** | **`ZZ32`**, `ZZ` | at `ZZ` | `ZZ`, `ZZ32` | `ZZ`, `QQ` | at `QQ` |
| `NN32` | `NN32`, **`NN8`** | **`NN8`**, `NN32` | at `NN32` | `NN32`, `ZZ32` | `NN32`, `QQ` | at `QQ` |
| `NN64` | `NN64`, **`NN8`** | **`NN8`**, `NN64` | at `NN64` | `NN64`, `ZZ32` | `NN64`, `QQ` | at `QQ` |
| `ZZ8`, `ZZ16`, `NN8`, `NN16` | itself, **`ZZ32`** | **`ZZ32`**, itself | at itself | itself, `ZZ32` | itself, `QQ` | at `QQ` |
| `QQ` | `QQ`, **`ZZ32`** | **`ZZ32`**, `QQ` | at `QQ` | `QQ`, `AnyIntegral` | `QQ`, `QQ` | at `QQ` |
| `RR64` | `RR64`, **`ZZ32`** | **`ZZ32`**, `RR64` | at `RR64` | `RR64`, `AnyIntegral` | `RR64`, `RR64` | at `RR64` |
| `RR32` | `RR32`, `RR32` | the same | at `RR32` | `RR32`, `AnyIntegral` | `RR32`, **`RR64`** | at `RR32` |

- **`=` is the only operator of the library that departs.** It is the only one with mixed declarations. The operators whose second parameter has another type on purpose are the powers and the shifts.
- `=/=`, `<=`, `CMP`, `DIV`, `/` and `-` take the value's type, tried at `ZZ64` and in part at `NN32` (`edges.txt`).
- At `NN32` and `NN64` the default does not even play: the checker takes the **narrowest** type that holds the numeral. `u = 7` runs with an `NN8`, `u = 300` with an `NN16`, `u = 70000` with an `NN32`.

### 3.2 Wrong answers

`NumeralValues.fss`, the same on walk and compiled:

    f: RR32 = 0.1;            f = 0.1  false    f =/= 0.1  false    f <= 0.1  true    f >= 0.1  true
    case f of 0.1 => "taken"  not taken
    bigx: RR64 = 3000000001;  bigx = 3000000001  false
    near: RR64 = 3000000000;  near = 3000000001  true

- `f = 0.1` runs the `=` with an `RR64`: the numeral becomes the double nearest 0.1, `f` is widened, and the two differ. `f =/= 0.1` runs `RR32`'s own.
- `bigx = 3000000001`: the numeral does not fit a `ZZ32`, so no declaration fits its default. The narrowest type is an `RR32`, which rounds it to 3000000000.

The curator's measure of 10 November was: "any other answer you answering false is super unintuitive, and would be rightfully considered bug in Fortress." Row R-1628 holds it.

### 3.3 A program's own functions, operators and methods

`NumeralOwn.fss`, the same on walk and compiled. `n: ZZ64`, `u: NN32`, `x: RR64`.

| declared | call | runs today | with the rule |
|---|---|---|---|
| `f1` at `(ZZ64, ZZ64)` | `f1(n, 7)` | that one | the same |
| `f2` at `(ZZ64, ZZ64)`, `(ZZ64, ZZ32)` | `f2(n, 7)` | `(ZZ64, ZZ32)` | `(ZZ64, ZZ64)` |
| `f4` at `(ZZ64, ZZ64)`, `(ZZ32, ZZ64)` | `f4(7, n)` | `(ZZ32, ZZ64)` | `(ZZ64, ZZ64)` |
| `f5` at `(Any, Any)`, `(ZZ64, ZZ64)` | `f5(n, 7)` | `(ZZ64, ZZ64)` | the same |
| `f6` at `(NN32, NN32)`, `(NN32, NN8)` | `f6(u, 7)` | `(NN32, NN8)` | `(NN32, NN32)` |
| `opr ODOT`, and a method `pair`, at the types of `f2` | `n ODOT 7`, `Box(n).pair(n, 7)` | `(ZZ64, ZZ32)` | `(ZZ64, ZZ64)` |
| `h1` at `(RR64, RR64, ZZ32)` | `h1(x, 7, 7)` | that one | the same |
| `h2` at `(RR64, RR64, RR64)`, `(RR64, RR64, ZZ32)` | `h2(x, 7, 7)` | `(RR64, RR64, ZZ32)` | `(RR64, RR64, RR64)` |

So the curator is right not to want a rule for comparisons: the departure is in the choice of a declaration, and `=` only shows it.

### 3.4 What it costs

- **In the compiled code of one `n = 7`:** the numeral is a constant either way. The mixed `=` adds a call of `ZZ64`'s coercion from `ZZ32` and a second call of `=`, chosen again at run time.
- **In time, once the JVM has compiled the loop:** nothing that I could see. `EqCost.fss` compares 3 million times, `n = 7` beside `n = seven` with `seven: ZZ64`, in turns. Rounds 3 to 6 give 27 to 64 ms and 24 to 86 ms, on a machine with a load of 30.
- **In the checker:** the 74 mixed declarations. One use of `=` compares its 109 declarations 23,544 times (F-595).

## 4. The curator's rule

In the curator's words of 22 December: "when numerals are being operated in pairs with known types, they must always take the left side's type to avoid unnecessary work" (11:54), "I don't want to carve out some kind of rule for comparison" (11:54), and "So coercion comes into play only if there is a need for it" (12:02).

### 4.1 What the code follows today, and the word "tie"

The coordinator called `n = 7` a tie that the default wins. The code has no tie there. Its order, at a call with a numeral (`scala_src/typechecker/impls/Functionals.scala`, `typedApplicationOfChecked`; walk, `OverloadedFunction.bestMatchForNumerals`, the same):

1. Take the declarations that fit without a counted conversion. The numeral's conversion into its default is not counted (`CoercionOracle.scala:597`, `counts`, with `isDefault`). For `n = 7` these are `(ZZ64, ZZ32)` and `(Any, Any)`. The first is the more specific, so it is chosen. `(ZZ64, ZZ64)` is not among them.
2. Look for a better one only where the numeral stands at a parameter that is not of its default type (`numeralAttempt`, `open`). Here it stands at its default. **The search ends.**
3. If it does look, take only a declaration that lies strictly below by subtyping. If several do, the coercion chapter's order picks the narrowest: the `NN8`.
4. A tie rule exists (`numeralTie`). `n = 7` never reaches it.

The word comes from the record: read by P-46's words, `(ZZ64, ZZ64)` and `(ZZ64, ZZ32)` both take the numeral by a coercion, neither is more specific, and "the one that the default fits" runs. The words and the code reach one result by two reasons. Neither is the curator's.

### 4.2 The rule stated

> **A numeral paired with a value stands at the value's type. Two arguments are a pair in a declaration that gives both parameters one type. Such a declaration takes the numeral with no conversion.** Among the declarations that take a call, the most specific runs; where two are not ordered, one that pairs the numeral. Only where none pairs it does the numeral's own conversion reach a declaration, and its default is the last resort.

- It names no operator and no library type. It covers `=`, `same[\T\](a: T, b: T)`, a program's `f2` and a method alike, and a program's own `ZZ128` as it covers `ZZ64`.
- "One type" is what makes a pair. The exponent of a power, the count of a shift and an index are no pair with the value, because no declaration gives them the value's type.
- The value is the nearest one to the numeral's left that can take it, else the nearest to its right.
- The conversion of a *value* stays as it is.

### 4.3 The cases that are unclear or meet another decision

| case | today | the rule | the Draft, the library, the peers |
|---|---|---|---|
| **The numeral on the left**, `7 = n` | `(ZZ32, ZZ64)` | the same as on the right | Go: "if one operand is an untyped constant and the other operand is not, the constant is implicitly converted to the type of the other operand" (its specification, "Operators") |
| **Two numerals**, `7 = 7`; `f(3, 4)` | an operator folds before the checker (P-173); a call takes the defaults | unchanged: no value is there | Go folds and takes its default kinds |
| **A value typed `Any` or `Number`**, `a = 7` | the default; compiled `=` over `Any` | unchanged: its type is not known. Walk reads the value it holds (R-1016) | Go: a constant beside an `interface{}` takes its default |
| **`n SEQV 7`**, and any declaration at `(Any, Any)` alone | `false`: a `ZZ64` against a `ZZ32` | `true`: both parameters have one type, so `7` is a `ZZ64` | P-173 gives `Any` the default. **For the curator** |
| **A numeral that does not fit**, `b: ZZ8` | `b = 300` is `false` at `(ZZ8, ZZ32)`; `b < 300` and `b + 300` run at `ZZ16`; `300 + b` raises (R-1566) | it cannot stand at `ZZ8`, so a conversion is needed: as today | Go refuses the program. **For the curator**, if refusing is wanted |
| **`x: ZZ32` beside `0.5`** | both at `RR64`; a wider integer beside `2.5`: both at `QQ` | unchanged: `0.5` cannot be an integer, so there is a need. `x` converts exactly (P-74) | the Draft: a compound numeral is a rational; Go refuses |
| **More than two arguments** | the default where a declaration takes it | each numeral with its nearest value; `h1(x, 7, 7)` keeps its count, `h2(x, 7, 7)` does not | – |
| **Overloads at both types on purpose**, `h2`, `f2` | the one at the default | the one at the value's type; a program that wants the other writes a typed value | Scala's `Long` declares `==(x: Int)` beside `==(x: Long)`, the shape of our mixed `=` (`scala/Long.scala`, 2.13). Swift has one generic `==` for two integer types (`stdlib/public/core/Integers.swift`), the shape of way 3 |
| **`x^2`, `x: RR64`** | `(RR64, AnyIntegral)` | `(RR64, RR64)`, since the library declares that one: `2` becomes `2.0` | Go writes "Except for shift operations" before its rule; it has no power operator |
| **`e^2.5`, `e: RR32`** | `(RR32, RR64)`: the `RR64` 2.7556759606310752 for `e` = 1.5 | `(RR32, RR32)`: the `RR32` 2.755676, as `e + 2.5` and `e 2.5` are an `RR32` today | – |

**`x^2` as a fact.** The rule moves the `2` to `RR64`, and no result changes for an `RR64` or an `RR32`. The library's `RR64` has no integer power of its own: its powers at `RR64`, at `ZZ32` and at the other integers all call `Math.pow` with the exponent as a double (`Library/FortressLibrary.fss:508-524`; `nativeHelpers/simpleDoubleArith.java:68-78`); an `RR32`'s power rounds the same call (`simpleFloatArith.java:167-169`). `1.1^3`, `1.1^3.0` and `1.1^m` with `m: ZZ32 = 3` print the same 1.3310000000000004. For an integer base nothing moves: `ZZ64` declares no power at `(ZZ64, ZZ64)`. The numerals in microGPT's powers, `10.0^(-5)`, `10.0^(-8)` and `10.0^10`, fold before the checker. No line of microGPT changes: it compares only `ZZ32` values with a numeral, `i = 0`.

## 5. The ways

"Declarations" counts the `=` in the two apis of the library. "Comparisons" is 4 × n(n-1)/2, what one use costs (F-595). The batch that runs now adds 8 more mixed `=` (the 8- and 16-bit types beside `RR64`): 117 declarations, 27,144 comparisons.

| way | the checker, walk | the library | the text | what else changes | declarations, comparisons |
|---|---|---|---|---|---|
| **1. The rule alone** | both: one step before today's choice | nothing | the coercion chapter, the literals chapter | section 3.3's last column; the wrong answers of 3.2 go | 109; 23,544 |
| **2. The library alone**: the mixed `=` go, and the catch-all `=` and `=/=` become generic, `opr =[\T\](a: T, b: T) = a SEQV b` | nothing | 74 declarations out, 2 respelled | `basic-lib/numbers.tex`, P-168's fallback | **not enough**: walk reads a numeral at its default at a generic declaration too, so there `f = 0.1` stays `false`; a program's `f2` stays as it is | 35; 2,380 |
| **3. The rule, then the library** | as 1 | as 2 | both | as 1; and a compiled `a = 7` or `a = i`, for an `a: Any` that holds a `ZZ64`, turns `false`, as it is today where `a` holds an `NN32`. Walk reads the value and answers `true` | 35; 2,380 |
| **4. No catch-all `=`**, the Draft's and the prelude's library | nothing | deep: at least 19 places in the main component (the review of 10 November, way A) | P-168 | a type without its own `=` cannot be compared | 34; 2,244 |
| **5. The curator's rule of 28 September for every value**: a conversion that reaches a specific declaration goes before a catch-all | both | the 74 can go | both chapters | every call with an `Any` declaration beside a number's: `k(i)` for an `i: ZZ32` beside `k(x: ZZ64)` converts `i` | 35; 2,380 |
| **6. Step 5 taken back, no more** | both | nothing | the coercion chapter | **wrong**: the coercion chapter's order then picks the narrowest type everywhere, as it does for `NN32` today | 109; 23,544 |

### 5.1 The prototype

`prototype.patch` builds the rule: 54 lines in `Functionals.scala`, 70 in `OverloadedFunction.java` and 2 in `Coercions.java`, behind a JVM property. It names no library type. `unpair.py` makes the library of ways 2 and 3 in a copy.

**The rule** (way 1), run:
- `NumeralOwn.fss` gives the last column of section 3.3, and `NumeralValues.fss` the right answers, on walk and compiled.
- Of the 192 cells of section 3.1, 24 change: the 20 of `=` with an integer numeral go to the value's own type, the 2 of `RR32` beside `2.5` too, and `x^2` at `RR64` and `RR32`. No program is refused that was accepted.
- 20 of walk's own tests on numerals and number types (`walktests.txt`): 19 pass. The one that fails asserts that `a^2.5` of an `RR32` is an `RR64` (`tests/RR32SiblingRungV.fss:53`); section 4.3 has the case.
- The first draft let a pair at `(Any, Any)` win over `gg(x: ZZ32, y: T)`. That is wrong by P-173's own example, and it is why the rule of 4.2 says "the most specific runs" first.
- Not covered: a function with a single declaration does not go through walk's choice, so `n SEQV 7` is `true` compiled and `false` on walk. No whole suite was run.

**The library without the mixed `=`** (ways 2 and 3), in a copy:
- **The checker accepts the whole `FortressLibrary` component**, with no error. Its work falls from 602.7 to 337.4 million tree nodes (`perf-probes/checker-library-growth/tools/run-probe.sh`). The rule adds little: with only the main component edited, the work is 387.3 million without the rule and 393.7 with it, and the checker finds no error either way.
- **With the rule and this library together**, on walk: every value of `NumeralValues.fss` is right but `n SEQV 7`, as with the rule alone. In `OwnNumber.fss` a program's own type `Wide`, with one `=` and coercions from the library's types, gives `w = n` as `true`; today it is `false` on both paths.
- **Of the 20 walk tests, 18 pass.** One is `RR32SiblingRungV`, as above. The other, `tests/SmallIntegerTypes.fss:245`, asserts that a `ZZ8` 1 and an `NN8` 1 are not `=`, "neither coercing into the other". They are now, at `ZZ16`: section 6, P-165.
- With this library and no rule, 4 of 4 tests on `=` pass and `f = 0.1` is still `false`: the row of way 2.
- The library was not compiled to bytecode, so nothing ran compiled against it. `GenericInPlaceOfPairs.fss` shows the choice with a program's own declarations, on both paths.
- A generic `=` over `T extends Number` beside the old catch-all does not work: the checker refuses it beside `Equality`'s own `=`, "Invalid overloading of =" (the Meet Rule).

### 5.2 The recommendation: way 3, in two rungs

1. **The rule, in the checker and in walk, with its text.** It makes the curator's sentence true everywhere, for a program's own types as for the library's. It repairs the wrong answers by itself. It goes before the switch-over, because the prelude hides the defect from compiled programs until then.
2. **The mixed `=` struck, and the catch-all made generic.** The language then does what the 74 declarations do by hand: a generic call takes the narrowest type into which both arguments convert, so `n = i` for a `ZZ64` and a `ZZ32` runs `ZZ64`'s own `=`. A program's `ZZ128` declares one `=`, its own, and compares with every type that converts into it. Today such a type has to write one pair for each narrower type, or the answer is `false` with no error (`OwnNumber.fss`: `w = n`).

The second rung waits for the first, and for one open row: at a generic declaration, the checker leaves `i` unconverted in `i = 2.5` for an `i: ZZ32` (R-1444). With the mixed `=` gone, a compiled `i = 2.0` for an `i` of 2 would answer `false`.

If only one rung fits, it is the first: it is the part that answers the curator's complaint.

## 6. The curator's decisions that this touches

None is changed here. Each needs the curator's word.

- **P-46.** Its last clause goes: "where two are not ordered, the one that the default fits". The rule of 4.2 takes its place; the default stays for what the rule leaves. Its sentence "So `NN32`'s own `=` runs" is false on the tree today: `(NN32, NN8)` runs.
- **P-173.** Its sentence on a numeral at a call follows. Its default stays for an untyped declaration, and for a value typed `Any`.
- **P-49.** Its exception for a numeral follows.
- **P-165.** "Two numbers of different types compare by `=` only where a coercion carries one into the other" becomes: where some type takes both. An `NN32` and a `ZZ32` then compare by value, at `ZZ64`; today they are never equal. (The second rung.)
- **P-168** keeps its meaning: a type without its own `=` compares by `SEQV`. The declaration that says so becomes generic (the second rung).
- **P-74, P-76, P-160, P-172 and P-174** stand.

## 7. The rest of the report

**Defects.**
- R-1628: a numeral that `=` takes at another type and answers wrongly, section 3.2.

**Sentences of the specification made false.** None: nothing was changed. The rule would change `basic/conversions-coercions.tex`, "Principles of Coercion": "where two of them are not ordered, it invokes the one that the numeral's default fits", and "Of `f(x: RR32)` and `f(x: RR64)` ... the call `f(1.5)` invokes the second" stays true.

**Decisions.**
- *What a pair is.* I read "operated in pairs" as two parameters of one declared type. The other reading, every argument of a call with a typed value, moves a count or an index to the value's type. No decision covers it.
- *The prototype.* The brief asked for an analysis. I built the rule in private copies of three classes, because the review of 10 November had turned the rule down by reading alone. No build and no suite was run.

**For FACTS.** F-599: which declaration a numeral beside a typed value runs, and by which order.

**Commands.** `explorations/perf-probes/numeral-pairs/run.sh OUT [CACHES]`; its header gives the parts.

**Rules for the skills.** The transcripts of 8 November to 5 December are in the backup branch's history, not in its working copy (section 1): `cloud-container`, `references/container-loss.md`, "Reading another session's transcript" does not say so.

**Questions for the curator**, as decisions not taken:
1. Way 3, or way 1 alone?
2. `n SEQV 7`: `true`, as the rule gives, or the default at `Any` as P-173 gives? Way 1 decides it by the rule unless told otherwise.
3. A numeral that cannot fit the value's type, `b = 300` for a `ZZ8`: a wider comparison that answers `false`, as today, or a static error, as at a typed binding?

**Machine.** 4 CPUs, booted 2026-12-22 10:35, JDK 25, `FORTRESS_THREADS=1`, my JVMs one at a time at nice 19, load 14 to 44.
