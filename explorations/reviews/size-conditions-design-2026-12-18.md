<!-- The design of size conditions and equations in the compiled checker and walk, the `where` clauses on `nat` and `int` static parameters that the specification's binary words declare (`where { b > 0 }` on `lowHalf` and `highHalf`, the word's bound by `maxBinaryWordBitLog`, the sequence coercions' `2^b = n DOT 2^b'`): what the team's texts specify of them, what the tree checks today, what each step buys over a check in the body and what it costs, and when each step is needed and where it goes in PLAN. Written 2026-12-18 by an Opus worker, design only (nothing built, nothing run), from `main` at `c6e82c28a2`, at the curator's question of about 04:0x UTC whether building the binary words forces the checker to check such conditions (PLAN, "Work that can start now", the binary words). Grounds: `reviews/binary-word-link-design-2026-12-18.md`; the fourth Fable 5 reading, `reviews/small-integer-conversions-2026-12-18/evidence/fable5-fourth-answer.md`, "The machinery"; P-40, P-55, P-151, P-196, P-198; F-146, F-67; R-767. Every claim about the code is read in the code, at `c6e82c28a2`; no run shows any of it. -->

# Size conditions and equations in the checker and walk: a design

Every choice that is this design's own, and not the team's text or a decision of the curator, is marked **(design's own)**. Section 8 lists the choices that are the curator's, each with its default.

## Summary

- **Yes, in part.** Building the words forces one step, **Step 1: each size condition is computed exactly wherever its sizes are numerals, on both paths, and a member whose condition fails at an instance is not formed there.** It needs no solver of sizes. It is evaluation, which both paths already do for one case, a numeral coercion's `where { v < 256 }` (`CoercionOracle.scala:259-297`; `Numerals.java:708-745`). Two small pieces go with it, because the word's own declarations need them: the exponent of a size may be a bracketed size (`v < 2^(2^b)` does not parse today), and `maxBinaryWordBitLog` is written as its numeral.
- **Why it is forced.** Without Step 1 the words break the rules that already hold. A numeral out of a word's range is not refused, against P-174. `BinaryWord[\9\]` is a type with no row (the link design's section 5). And the result type of `lowHalf` on a 1-bit word is `BinaryWord[\0 - 1\]`, a size below its kind (F-140). Walk refuses that size when it binds it, the compiled class loader makes it silently (R-675), and walk may stop already when it makes any `BinaryWord[\0\]` (section 7, question 1). A check written in each body cannot reach the last two, because the paths form a member's declared types whatever its body does.
- **Not forced:** reasoning about a condition whose size is still a parameter (Step 2, bounds and intervals); sizes equal by arithmetic, `b - 1 + 1` and `b` (Step 3, which revises P-55 and would solve R-767's linear case); and conditions in overloading, exclusion and dispatch (Step 4). The words' first form needs none of them. Each waits for its trigger (section 6).
- **The equations.** At numerals, `2^b = n DOT 2^b'` is one more condition, and Step 1 decides it. It decides whether a coercion exists for a pair of types, which no check in a body can express. With a size that is still a parameter, it needs an algebra of powers that no step here builds. No plan holds the sequences that carry it.
- **When and where.** Step 1 is one rung of the checker and walk, in the batch after 42 (batch B1 of the representation program, PLAN phase 6). It sits beside the word rung and the small types' rung, and shares no file with either. One part of it, part (e) below (member types not formed at a failing instance), moves before the word rung if the link probe shows walk or the loader stopping on a `BinaryWord[\0\]`. Steps 2 to 4 go under "Off the path, parked", each with its trigger.

## 1. What the team's texts specify

### 1.1 The specification

- **The `where` clause has arithmetic and boolean constraints.** Its grammar lists `NatConstraint`, `IntConstraint` and `BoolConstraint` beside the trait constraints (`Specification/basic/trait-parameters.tex:336-345`). Its list of forms names "an arithmetic constraint" and "a boolean constraint" (`:365-378`). The section warns: "The where clause syntax in this section is out of date." (`:334`).
- **The appendix grammar** (`Specification/appendices/grammars/concrete-syntax.tex:510-560`). An `IntConstraint` is one comparison, `<=`, `<`, `>=`, `>` or `=`, of two `IntExpr`. An `IntExpr` is a numeral, a name, a sum, a difference, a product (`DOT` or juxtaposition), a bracketed `IntExpr`, or `IntExpr ^ IntVal` (`:546`): the exponent is only a numeral or a name. A `BoolConstraint` is built with `NOT`, `OR`, `AND`, `IMPLIES` and `=`.
- **What a condition means.** Static expressions "denote static values. Conceptually, a static expression is not evaluated while a program is running, and thus its evaluation cannot complete abruptly. Given instantiations of all static parameters ... in scope of a static expression, the value of the static expression can be determined statically. Static expressions ... can occur as static arguments ... and where-clause constraints" (`Specification/basic/expressions/constant.tex:23-31`). Numeric static expressions compared with `<`, `≤`, `≥`, `>`, `=` and `≠` give boolean static expressions (`:183-187`). So a size condition is a boolean static expression, and it is decidable at each instance.
- **What it does not say.** It gives no way to decide a condition where a size is still a parameter: no entailment from other conditions, no solver, no rule for a condition that cannot be computed. Its identity of sizes is by written form, once operations on numerals are computed (`Specification/basic/types-vals-vars.tex:53-62`). That sentence is the revival's, P-55, read from the team's Q&A.
- **The team's Q&A** (`Specification/appendices/internal-document.tex:167-198`) on overloads in `trait Foo[\nat n\]`. For `f(x: T[\n+1\], ...)` beside `f(x: T[\0\], ...)`, it asks "now that n+1 is necessarily nonzero, so maybe it's okay???" and answers "Not allowed." For `T[\1\]` beside `T[\0\]` it answers "Allowed." The team declined to reason arithmetically about sizes in overloading. The same appendix writes conditions on methods: `LinearSequence`'s `where { k <= n }` (`:431-439`), and `IntegerValue`'s `where { mag =/= 0 }` and `where { NOT negative }` (`:455-470`).
- **The binary chapter's conditions** (`Specification/advanced-lib/binary.tex`):
  - on the word: `trait BinaryWord[\nat b\] ... where { b <= maxBinaryWordBitLog }` (`:590-592`, `:615`); `lowHalf`, `highHalf` and `bitUnshuffle` under `where { b > 0 }` (`:604-605`, `:610`, `:707-710`, `:760-761`); `||` and `bitShuffle` under `where { b < maxBinaryWordBitLog }` (`:606-609`, `:725-744`);
  - the static coercion: `coerce[\int r\](x: IntegerStatic[\r\]) where { -2^(b-1) <= r < 2^b }` (`:593`, `:638`);
  - the sequence coercions: `where { 2^b = n DOT 2^b' }` (`:598`, `:602`, `:660`, `:677`);
  - the linear sequences: `where { k < n }`, `where { m <= n }`, `where { 0 <= a < n, 0 <= a + m DOT c < n }` (`:115-135`, `:235-334`);
  - the endian words: `where { k < 2^b }`, `where { ..., radix = 2^q, q DOT m = k DOT 2^b }`, and the boolean equation `bigEndianSequence = bigEndianBytes` (`:801-854`);
  - `maxBinaryWordBitLog = 30`, a top-level value of an api of machine parameters, `fortress.machineDependentParameters` (`:3136-3142`).
- **Boolean conditions on `bool` parameters,** in the same grammar: the quantity traits of `Specification/advanced-lib/numbers-advanced.tex:95-116` and `:254-257`.
- **The team built none of it.** "Where clauses are not yet supported." (`Specification/appendices/calculi/where/calculus.tex:16`), and "Widening and where clauses are not yet supported." (`Specification/basic/conversions-coercions.tex:15`). The where calculus has trait constraints only: a grep of `appendices/calculi/where/` for `nat`, `int`, arithmetic or constraint finds nothing.

### 1.2 The team's library

One comment states the wish: "Really we just want to say that `Rank[\n\] excludes Rank[\m\] where { m =/= n }`, but we cannot yet." (`Library/FortressLibrary.fsi:1362-1363`; `.fss:2166-2167`). It wants a size condition in an `excludes` clause, which is Step 4's ground. The one library declares no size condition: every `where` clause under `Library/` and `ProjectFortress/LibraryBuiltin/` holds trait constraints only (by grep).

### 1.3 The 2012 restart

`Documentation/Specification/Prose/Language/types.tick` says that a trait or object declaration "may impose conditions on the arguments with which its static parameters may be instantiated" (`:256-258`). It says that each static parameter binding specifies a constraint, an upper bound for a type parameter, and asks "Do we allow other kinds of static parameters?" (`:771-777`). It names `BinaryWord` among the library's low-level types (`:1002-1005`). It has no grammar of size constraints and no rule for them.

### 1.4 The papers

The papers treat type parameters only. Welterweight's dispatch answers "a set of type bindings for the static type parameters of that entrypoint" (`Papers/Welterweight/dispatch.tick:20`). A grep of `Papers/` for `nat` parameters, sizes or arithmetic constraints finds one hit, "natural numbers" in a list encoding (`Papers/RuntimeInstantiation/2012-7-3 implementation of return type rule instantiation restrictions.txt:14`).

### 1.5 What follows

The team fixed what a condition is: a static boolean over sizes, decidable at each instance. It fixed where one is written: a trait's, a functional's or a coercion's `where` clause. It left no way to decide a condition whose size is still open, and its Q&A declined arithmetic reasoning. P-151 builds a `where` form "where the team left enough design intent for it, or where it is on the critical path to running fast compiled". The intent covers evaluation at an instance, which is Step 1, and the words need it now. It does not cover a solver: Steps 2 to 4 would be the revival's own design, and so the curator's to take.

## 2. What the tree checks today

| what | checker | walk | ground |
|---|---|---|---|
| a numeral coercion's clause over its own four numbers, as `v < 256` | computed exactly; 'The numeral 300 does not meet the where clause of the coercion to Byte.' (`CoercionOracle.scala:237-255`, `whereHolds` `:263-297`) | computed when the place runs (`Numerals.java:671-686`, `whereHolds` `:725-745`) | P-174, P-176; `compiler_tests/XXXNumeralWhereRefusedCompiled.test`, `tests/NumeralWhereRefusedWalk.test` |
| a clause that names any other size, such as the word's `b` in `v < 2^(2^b)` | skipped: `values` binds only the coercion's own parameters (`:265-269`), and a name it does not bind makes the constraint hold (`:287-297`) | skipped: `vals` holds only the four numbers (`:687-706`), and an unknown name is passed over (`:732`) | read in the code |
| a power in such a clause | `BigInteger.pow` with no cap (`:278`) | the same (`Numerals.java:718`) | `Naming.sizeOp` caps the exponent at 4096 (`Naming.java:1243-1253`) |
| a size's kind range | a written size, literal or folded from literals (F-140) | where it binds a size: 'Negative nats are unNATural' (`EvalType.java:252-260`) | the class loader checks none (R-675) |
| arithmetic in sizes, and their identity | computed on numerals through `Naming.sizeOp`; otherwise compared by written form (`Formula.scala:98-141`) | computed exactly | P-55, F-146, F-176 |
| inference of a size | bare parameters only (`TypeAnalyzer.pEqv`) | bare parameters only (`IntNat.unifyStaticArg`) | R-767 |
| trait constraints `T extends S` in a `where` clause | as bounds (`KindEnv.scala:149-163`); at a call (`STypesUtil.scala:203-233`); a method's condition on its trait's parameters at a dotted call (`Functionals.scala:2005-2060`); a type's own clause at a use (`TypeWellFormedChecker.scala:377-396`) | at a generic function's instance (`FGenericFunction.java:121-150`); not at a generic method's (R-1313), nor at a dotted call that breaks its object's (R-777) | P-151 |
| any size or boolean constraint outside a numeral coercion | parsed, kept in the tree, read by no stage | `checkWhere` passes over every constraint but `WhereExtends` (`FGenericFunction.java:137`) | read in the code |

Three further readings of the parser:

- **The exponent of a size is a numeral or a name only:** `MulExpr ::= IntBase (^ IntVal)?` (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:236-239`, `:284-290`). So `2^(2^b)` (the link design's clause, its section 3.1) and the chapter's own `2^(b-1)` (`binary.tex:593`) are outside the grammar.
- **An `IntConstraint` is one comparison** (`MayNewlineHeader.rats:197-208`). The chapter's chained `0 <= a < n` (`binary.tex:119`) is written as two constraints.
- **`=/=` is not one of its operators,** though the team's Q&A and its library comment use it.

So today a size condition is checked at exactly one place: a numeral coercion's clause, and only where the clause names nothing but the four numbers.

## 3. The design, in four steps

### 3.1 Step 1: compute each condition where its sizes are numerals

**(a) One evaluator on each path (design's own).**

- In the checker, a function beside `Formula.foldSize`, `decide(clause, bindings): Option[Boolean]`. It computes each operation through `Naming.sizeOp`, as sizes and the class loader already do, and each comparison, `NOT`, `AND`, `OR`, `IMPLIES` and `=`.
  - It answers `Some(true)` or `Some(false)` where every name of the clause is bound to a numeral, and `None` otherwise.
  - The two numeral evaluators become calls of it.
  - `bool` parameters enter it where they are bound. Today the checker compares no boolean static arguments (R-406), so their conditions wait for that repair.
- In walk, the same function in Java beside `Numerals.evalSize`. It reads an instance's sizes from the environment, where `EvalType` binds them (`guardedPutNat`).
- **The arithmetic is exact, not `ZZ32`.** A condition is a static expression, as a numeral coercion's are (P-174), so `2^(2^6)` is 2^64 exactly. P-40's `ZZ32` reading is for a size used as a value in a body.
- A power that `sizeOp` does not compute, an exponent above 4096, leaves the condition undecided. At numerals the checker refuses it, as it refuses a size power that it does not compute (`constant.tex:15-21`).
- A type's own condition is decided before its members' and its coercions' conditions, so the bound `b <= 6` keeps `2^(2^b)` small.

**(b) Where the checker decides a condition: wherever it is closed, every size a numeral once the static arguments in hand are substituted.**

1. **A numeral coercion's clause, with the target type's static arguments bound beside the four numbers.** `w: BinaryWord[\3\] = 256` is refused with today's message, as `y: Byte = 300` is. This is P-174's rule ("refused statically where it does not fit") applied to a type with a size.
2. **A function's or a method's own condition, and a method's condition on its trait's or object's sizes, at a call.** The checker decides it after the call's static arguments are inferred and the receiver's are substituted.
   - A false condition makes the declaration not applicable, as P-151's trait constraints do: 'Method BinaryWord[\0\].lowHalf is not applicable: its where clause requires 0 > 0.' This is the size twin of `Functionals.unmetWhere` and of the arrow's bounds.
   - In an overload set, a declaration whose condition is false is not applicable. The overloading check itself reads no condition until Step 4.
   - Inherited members are decided at the instance that the subtype extends. In the fourth reading's form, `ZZ64 extends BinaryWord[\6\]` inherits `||` under `b < 6`, so `x || y` on two `ZZ64` is refused. A 128-bit word has no type until the 128-bit types exist.
3. **A trait's or object's own condition at each use of its type at numerals:** a declared type, a constructor call, or an entry of an `extends` clause. It goes beside the trait constraints in `TypeWellFormedChecker`: 'BinaryWord[\9\] does not meet the where clause of BinaryWord: 9 <= 6.'
4. **Every coercion's clause in its applicability.** Today `getCoercionsTo` filters numeral coercions alone by `whereHolds` (`CoercionOracle.scala:369`). At numerals, a sequence coercion's equation `2^b = n DOT 2^b'` then decides whether the coercion exists for the pair of types.

**(c) A condition that is still open where the checker meets it (design's own; the curator's decision 2, section 8).** Some name of the condition is a static parameter of the code around it.

- **At a call or a coercion,** the checker accepts the condition only where a hypothesis states the same condition, written alike once operations on numerals are computed. The hypotheses are the declaration's own `where` clause and its trait's or object's. Otherwise the call is refused: '... its where clause requires b - 1 < 6, which nothing here states.' This is P-55's identity applied to conditions, and P-151's check at the call. Step 2 later accepts more of these calls and never refuses one that Step 1 accepted.
- **At a use of a type,** an open condition is checked where the type is made: by walk where it binds the sizes, and by the class loader where it makes the class (part (e)). This is the split that F-140 already makes for a size's kind range. A type's own condition narrows its parameter's range, so it is checked where the range is checked. The word's own bodies, which form `BinaryWord[\b-1\]` and `BinaryWord[\b+1\]`, pass the checker for this reason.

**(d) Walk decides every condition at its instance, as it decides a size's range (F-140).** Walk runs programs that the checker has not checked (P-12), and it has numerals at every instance. It decides at these places:

- at a generic function's instance: `FGenericFunction.checkWhere`, `FGenericFunction.java:121-150`, which reads trait constraints only today;
- at a generic method's instance: `GenericMethod.Factory.make`, `GenericMethod.java:67-80`, which reads no `where` clause (R-1313);
- at a dotted call of a method whose condition names its object's sizes (R-777's site);
- where it binds a generic type's sizes, beside the kind check of `EvalType.java:252-260`;
- in a numeral coercion, with the target's sizes (as in (b) 1).

On every program that the checker accepts, walk's verdict is the checker's: a closed condition is the same computation, and an open one held a hypothesis that was itself checked at the outer call. So Step 1 adds no difference between the paths (P-180).

**(e) A member whose condition fails at an instance is not formed there (design's own reading of P-151's method condition: the size twin of R-773, where a member checked under a condition stays reachable where the condition fails).**

- Walk forms no type of `lowHalf` on a `BinaryWord[\0\]`.
- The class loader makes a class at a size only when that class is first used. It checks there the size's kind (R-675's repair) and the class's own condition. It never checks them while it spells a name inside another class's code. So stamping `BinaryWord[\0\]`, whose `lowHalf` descriptor names `BinaryWord[\0 - 1\]`, does not fail. A run that reaches `BinaryWord[\-1\]` stops with a defined error, which only a program refused by the checker can reach.
- Whether walk forms a member's declared types when it makes the object is the probe's question 1. R-1337 shows that it once evaluated a generic method's return type early.

**(f) Two pieces that the word's declarations need.**

- **The exponent of a size takes a bracketed size (design's own):** `MulExpr ::= IntBase (^ IntBase)?`, and the specification's grammar line `IntExpr ^ IntVal` (`concrete-syntax.tex:546`) revised to match.
  - Then `where { v < 2^(2^b) }` parses. That is the clause of the link design's numeral coercion, the unsigned half of the chapter's own coercion under P-174.
  - Sizes in types gain the same, as `Box[\2^(k+1)\]`, computed like any power by `Naming.sizeOp` on both paths.
  - Ways not taken: a `where`-clause variable defined by an equation, `where [\nat w\] { w = 2^b, v < 2^w }`, which needs the evaluator to solve definitional equations; or no static bound on the word's numerals, which departs from P-174.
- **`maxBinaryWordBitLog` is written as its numeral (design's own),** `b <= 6` on the trait and `b < 6` on `||`, as the link design writes them.
  - A top-level value is not a static expression: static expressions are built from literals, operators and static parameters (`constant.tex:67-70`).
  - The chapter declares the constant as a value of an api (`binary.tex:3136-3142`), and type aliases (P-197) alias types, not sizes.
  - Way not taken: a static constant of kind `nat`, which no text of the team defines.

**(g) The specification's text, in the revision form** (an Appendix I entry, say `revival-size-conditions`):

- a paragraph in "Where Clauses" (`trait-parameters.tex`): an arithmetic or boolean constraint is a boolean static expression, decided at each instance; the checker refuses a call, a coercion or a type whose condition it computes false, or at a call cannot show from the declaration's own clauses; a member under a condition that fails at an instance does not exist there;
- the grammar's exponent;
- the chapter's `maxBinaryWordBitLog` and its `-2^(b-1)` half (the link design's section 4, point 3).

### 3.2 Step 2: open conditions shown from the hypotheses (not forced)

**What it decides.** At a call or a coercion, a condition with open sizes, from the hypotheses:

- the declaration's own `where` clause and its trait's or object's;
- the conditions implied by its parameter types: inside `f[\nat b\](w: BinaryWord[\b\])`, `b <= 6` holds, since `w`'s type is well formed;
- every `nat` at least 0.

**The procedure (design's own),** with no outside solver:

1. Give each open size an interval from the hypotheses of the form `x op c`.
2. Close the bounds of the form `x - y <= c` (difference constraints, Floyd-Warshall over the few sizes that the context names).
3. Evaluate the goal's two sides by interval arithmetic, which is monotone for `+`, `·` and `^` on naturals.

A goal is shown when its intervals decide it. Anything else is shown only when a hypothesis states it alike.

**Its limits.**

- No flow facts. Inside a `typecase` arm after `BinaryWord[\0\]`, `b > 0` is not known unless the step learns the arms' facts.
- Nothing nonlinear between two open sizes.
- Type uses stay with their kinds (Step 1 (c)) unless the kind check moves to the checker too.

**Trigger:** generic code over an open width calls a conditioned member under a condition that it does not restate. Examples: the chapter's `BasicBinaryOperations` written once over `b`, or a program's generic word code whose refusal names a condition that the context implies.

### 3.3 Step 3: sizes equal by arithmetic (not forced; revises P-55)

**What it does.** It compares sizes by a normal form, a polynomial with integer coefficients over the size parameters, with a power at an open exponent kept as an atom. So `b - 1 + 1` is `b`, and `s0 s1` is `s1 s0`. The same normal form inverts a linear size of one parameter at a call: `IBox[\i + 1\]` given an `IBox[\3\]` binds `i` to 2. That is R-767's linear case, which F-146 records as "no solver of sizes is built, a worker's choice".

**What it revises.** It revises P-55 and the specification's sentence on identical sizes (`types-vals-vars.tex:53-62`). It changes every comparison of sizes:

- the identity of types;
- the exclusion of two instantiations (P-40);
- the distinctness of overloads;
- `typecase` reachability (R-683).

It does not change the loader's class names, which are spelled at numerals.

**Trigger:** code over an open width that splits and joins, as `w.lowHalf || w.highHalf` at `BinaryWord[\b\]`, whose type is `BinaryWord[\b - 1 + 1\]`; or R-767 taken up.

### 3.4 Step 4: conditions in overloading, exclusion and dispatch (not forced)

**What it does.** A declaration's condition joins its domain:

- the overloading check knows that `BinaryWord[\0\]` excludes `BinaryWord[\b\] where { b > 0 }`;
- dispatch on both paths evaluates the condition at run time on the sizes that the arguments carry (P-41's descriptors on the compiled path);
- an `excludes` clause may carry a condition, the team's `Rank` comment.

**How it fits the team's text.** The Q&A's "Not allowed" is about a condition that the checker would have to infer from `n+1`. A written condition does not contradict it, but the team never wrote the rule.

**Trigger:** recursion over widths written as overloads, a base case at width 0 beside a conditioned general case.

### 3.5 The equations

**At numerals, Step 1 decides each equation**, as any condition: `2^6 = 8 DOT 2^3` holds, and `2^5 = 8 DOT 2^3` does not. The boolean equation `bigEndianSequence = bigEndianBytes` waits only on R-406.

**At open sizes,** `2^b = 2 DOT 2^(b - 1)` needs a normal form for powers at linear exponents, which is beyond Step 3. No planned rung declares the memory sequences, which are the only users. So the equations are forced only as far as Step 1 goes.

## 4. What each step buys over a check in the body

Each example is a Fortress program's lines. They are written in the link design's spelling (`y.bits`), and the fourth reading's form behaves the same.

**A numeral out of a word's range.**

    w: BinaryWord[\3\] = 300

With Step 1, the checker refuses it: 'The numeral 300 does not meet the where clause of the coercion to BinaryWord.' Walk refuses it when the binding runs, as `y: Byte = 300` is refused today.

With only a check in the coercion's body, the checker accepts it. On the compiled path the numeral's value is made once for its place, when the compiler folds the coercion or when the class loads (P-176). So the body's raise stops the compile or the loading of the whole class, not this line, and it does so even if the line never runs (read from P-176; no run shows it). Under walk the body raises when the place runs.

**A member at a width where it does not exist.**

    b0: BinaryWord[\0\] = 1
    h = b0.lowHalf

With Step 1: 'Method BinaryWord[\0\].lowHalf is not applicable: its where clause requires 0 > 0.'

With only a check in the body, the result type is `BinaryWord[\0 - 1\]` whatever the body does:

- walk refuses that size when it binds it, 'Negative nats are unNATural: -1';
- the class loader makes a class at -1 (R-675);
- whether the checker's range check reaches a size that it computes in a member's result type is the probe's question 3.

A body check cannot keep the paths from forming the type.

**The word's bound.**

    x: BinaryWord[\9\] = 0

With Step 1 the type is refused where it is written, once, by the trait's own clause. With only body checks, every maker of a word repeats the test: the numeral coercion, `bits`, the halves and `||`. And the type itself, which has no row in the representation table (the link design's section 5), stays nameable in every signature.

**What a width's interface is.**

    y: ZZ64 = 5
    z = y.bits || y.bits

With Step 1 this is refused, `6 < 6` (in the fourth reading's form, `y || y`). The conditions decide statically which of the word's members each width has. In the picture of a number built on its word that the curator holds for his rested review (`coordinator/HELD.md`, 03:4x on 12-18), this is how the sizes in the types shape each layer.

**An equation that decides a coercion.**

    s: BinaryLinearEndianSequence[\3, 8, true\] = ...
    w6: BinaryWord[\6\] = s
    w5: BinaryWord[\5\] = s

With Step 1, `w6` coerces (`2^6 = 8 DOT 2^3`), and `w5` finds no coercion and is a type mismatch.

The checker chooses a coercion statically (P-59, P-74). Without the equation, the coercion applies to every pair of sizes: it may tie with another coercion, and at `w5` it must raise where the answer is that no conversion exists. A body cannot say "this coercion does not apply".

**Generic code (Steps 2 and 3).**

    lowOf[\nat b\](w: BinaryWord[\b\]): BinaryWord[\b-1\] where { b > 0 } = w.lowHalf
    swapHalves[\nat b\](w: BinaryWord[\b\]): BinaryWord[\b\] where { b > 0 } = w.lowHalf || w.highHalf
    popCount[\nat b\](w: BinaryWord[\b\]): ZZ32 =
      typecase w of
        BinaryWord[\0\] => w.unsignedIndex()
        else => popCount(w.lowHalf) + popCount(w.highHalf)
      end

- **`lowOf`** passes Step 1: its clause states `b > 0` alike. `lowOf(b0)` is refused at the call.
- **`swapHalves`** needs `b - 1 < 6` for `||`. Step 2 shows it from `b > 0` and the `b <= 6` that `w`'s type implies. Its result type `BinaryWord[\b - 1 + 1\]` is still not `BinaryWord[\b\]` under P-55, so it also needs Step 3.
- **`popCount`** needs `b > 0` in the `else` arm. Step 2 shows it only with the arms' facts; Step 4 lets it be written as two overloads instead.

Until then, such code is written per width.

What Steps 2 to 4 buy is that errors in generic code are found at compile time, and that generic code over widths can be written at all. None of the word's first form needs either.

## 5. What it costs

**Step 1. No solver.** It is evaluation on numerals with the existing `Naming.sizeOp`. By estimate, one worker in one rung:

- **checker:** about 200 lines of Scala: the evaluator, the four places of (b), the identity test of (c), and messages;
- **walk:** about 150 lines of Java: the evaluator and the places of (d) and (e);
- **class loader:** about 50 lines: the kind and the class's condition where it makes a class, R-675;
- **parser:** one rule, and the specification's grammar line;
- **tests:** each place of (b) and (d), on both paths, on a program's own sized type, such as `object Halves[\nat b\](p: NN64) where { b <= 6 }` with `lowHalf(): Halves[\b-1\] where { b > 0 }` and a numeral coercion. They share no declaration with the word rung.

None of the existing numeral tests changes: their clauses name only the four numbers (`compiler_tests/NumeralStaticDesignCompiled.fss:78`, `NumeralTypeParameterRefused.fss:6`, `NumeralCoercionBodyCompiled.fss:6`, `tests/NumeralMostSpecificWalk.fss:18`, `NumeralStaticDesignWalk.fss:40`, `NumeralCoercionBodyWalk.fss:6`).

**The checker's time, Step 1.** The evaluator runs only for a `where` clause that holds a size or boolean constraint. The one library holds none today, so the count stage and the checker's time on `FortressLibrary` cannot move until the word lands. With the word, there are six to eight conditioned members and one numeral coercion, and each conditioned call costs one evaluation of a few nodes. This is not measured; the rung measures it as `fortress-repo`'s `compiler.md`, "The checker's time", says.

**Step 2.** About 300 lines of Scala, and nothing on walk. It needs no SMT solver and no quantifier elimination: interval bounds and difference constraints over the few sizes of one context, cubic in their number (at most about 6) at each conditioned call. Learning a `typecase` arm's facts is its own piece.

**Step 3.** Small code, the normal form and its comparison, with a large reach. It revises a decision of the curator (P-55) and the specification's sentence, and it moves every comparison of sizes. It also needs a design note of its own before a rung.

**Step 4.** The largest. It touches the overloading check's exclusion and dispatch on both paths. On the compiled path the dispatch method tests the arguments' run-time types and would test a condition on their size descriptors too.

**The equations at open sizes:** an algebra of powers, out of proportion to anything here; nothing asks for it.

## 6. When, and where in PLAN

**Since this note (2026-12-18, his words of 04:59 UTC):** Step 1 is a rung of climb batch 42: "I guess we should build this. If it needs to be split, then let the preparatory work be done here and the remaining in the next climb batch. If the Fable planner decides to split the climb batch 42 into several runs with dependent steps separated, the dependent rungs separated in different runs, we'll shove it in." The word rung goes in the next climb batch, or in a later run of batch 42. The table's "PLAN's home" for Step 1 below is the note's default as written before that word; PLAN holds the place.

| step | needed | PLAN's home |
|---|---|---|
| Step 1, (a) to (d), (f), (g) | for the words' first form: their numerals (P-174), their bound, and which members each width has | phase 6: one rung of the checker and walk in the batch after 42, batch B1, beside the word rung and the small types' rung. It shares no file with them, since the word rung edits the library and Step 1 edits the checker, walk, the loader and the parser |
| Step 1 (e) | before the word rung if the link probe shows walk or the loader stopping on a `BinaryWord[\0\]` (section 7, questions 1 and 2); else beside it, as the rest of Step 1 | the same rung; if it must come first, the word rung moves one batch, or (e) goes into batch 42 at the curator's word, since adding to that batch changes what he approved |
| Step 2 | at its trigger (section 3.2) | "Off the path, parked" |
| Step 3 | at its trigger (section 3.3); with R-767 | "Off the path, parked"; the curator's decision on P-55 first |
| Step 4 | at its trigger (section 3.4) | "Off the path, parked" |
| the equations at open sizes | when the memory sequences are planned | none now |

**Why beside the word rung, not before it or inside it (design's own).** A rung cannot build on another rung of its own batch (PLAN, "The principle for the batches"). The word rung and Step 1 change no common declaration, and the word rung's tests at valid widths pass with or without Step 1.

- The word rung writes its refusal tests as `XXX` tests: `w: BinaryWord[\3\] = 256`, `b0.lowHalf`, `BinaryWord[\9\]` and `||` at width 6. They turn red at the merged gate, which promotes them, as `fortress-repo`'s `tests-writing.md` describes for a deferred defect that a rule settles.
- Before the word rung: costs a batch of delay, or a change to batch 42, the curator's.
- Inside the word rung: puts the library, the checker, walk and the loader in one worker's rung for no gain.

**Why phase 6.** P-196 weighs the representation table against `BinaryWord`, and the word's row family needs rung C1 of batch B1 (the link design's section 5). P-198 counts "the checker's rules" among the general structures that are designed against the team's whole design before they are built. This note designs Step 1 against all the condition forms that the team wrote (section 1), though it builds only evaluation.

## 7. Questions for the link probe

The link probe of the reset check-in (the link design's section 7) already asks whether a member's `where` clause on a `nat` is checked (its question 2). These questions sharpen it. Each answer is recorded, not asserted, since Step 1 is not built.

1. **Under walk, can a `BinaryWord[\0\]` be made when `lowHalf` declares `BinaryWord[\b-1\]`?** If walk forms the member's types when it makes the object, it binds -1 and stops, 'Negative nats are unNATural' (`EvalType.java:256`). Then Step 1 (e) goes before the word rung.
2. **On the compiled path,** does stamping `BinaryWord[\0\]` spell a name at -1, and when is the class at -1 made (R-675)?
3. **Does the checker refuse `b0.lowHalf` today** by the range check on the result type `BinaryWord[\0 - 1\]` (F-140), and with which message?
4. **Does `where { v < 2^(2^b) }` parse?** By reading `MayNewlineHeader.rats:284-290`, no; the probe's numeral coercion then states no static bound.
5. **Does `w: BinaryWord[\3\] = 256` pass on both paths?** By reading, it does: neither evaluator binds `b`. The link design's section 7.2 expects a refusal; the probe records the outcome instead.

## 8. Decisions not taken (for the curator)

1. **When Step 1 is built.** Default: beside the word rung in batch B1, with part (e) before it if the probe shows the stop of questions 1 or 2. Other ways: all of Step 1 before the word rung; Step 1 inside the word rung. **Answered** by his words of 04:59 UTC on 2026-12-18 (section 6): Step 1 is a rung of batch 42, before the word rung.
2. **An open condition at a call or a coercion.** Default: accepted only where the declaration's own clauses state it alike, and otherwise refused; open conditions at a type's use are left to where the type is made, as kinds are. Other way: every open condition left to the instance on both paths. That way accepts generic code such as `popCount` at once, but it needs the compiled path to check conditions at run time (for example a condition that the loader computes when it stamps, tested at the member's entry), or it adds a difference between the paths. And Step 2 would later refuse programs that it had accepted.
3. **The exponent of a size.** Default: any bracketed size, in the parser and the specification's grammar. Other ways: a `where`-clause variable defined by an equation; no static bound on the word's numerals.
4. **`maxBinaryWordBitLog`.** Default: its numeral, 6 until the 128-bit types. Other way: a static constant of kind `nat`, which no text defines.
5. **Steps 2, 3 and 4.** Default: parked, each at its trigger. Step 3 revises P-55, the curator's decision on the identity of sizes, and would close R-767's linear case.

## 9. For the record

Defects read in the code (no run shows any of them; each needs a test before a ledger row):

- The size grammar's exponent is a numeral or a name only (`MayNewlineHeader.rats:284-290`; `concrete-syntax.tex:546`). So the binary chapter's own `2^(b-1)` (`binary.tex:593`, `:638`) is outside its grammar, and so is the link design's `2^(2^b)`.
- A numeral coercion's clause that names a size other than its four numbers, such as its type's static parameter, is passed over on both paths (`CoercionOracle.scala:265-269`, `:287-297`; `Numerals.java:732`). So such a bound is never checked.
- Both numeral-clause evaluators compute `^` by `BigInteger.pow` without the cap of 4096 that `Naming.sizeOp` keeps (`CoercionOracle.scala:278`; `Numerals.java:718`).
- Every size or boolean constraint outside a numeral coercion is parsed and read by neither path (`KindEnv.scala:149-163`, `TypeWellFormedChecker.scala:377-396` and `Functionals.scala:2005-2060` read `WhereExtends` only; `FGenericFunction.java:137`).

For FACTS, read in the code, not run: "Of the `where` clause's constraints on sizes, both paths check only a numeral coercion's comparisons over its own four numbers; every other size or boolean constraint is accepted unread." Its evidence is the table of section 2. The choice that it saves a later worker from getting wrong: a size condition written in the library today documents and does not check.

## Sources

- The question's grounds: `explorations/reviews/binary-word-link-design-2026-12-18.md`, sections 3.1, 4, 5, 7 and 9; `explorations/reviews/small-integer-conversions-2026-12-18/evidence/fable5-fourth-answer.md`, "The machinery"; `explorations/reviews/small-integer-conversions-2026-12-18.md`, "The account across the family".
- The curator's decisions, by `explorations/coordinator/tools/facts-extract.sh`: P-40, P-41, P-55, P-151, P-174, P-176, P-196, P-197, P-198. Facts: F-67, F-140, F-146, F-176, F-181. Ledger rows: R-406, R-675, R-683, R-767, R-773, R-777, R-1313, R-1337.
- The specification: `Specification/basic/trait-parameters.tex:331-560`; `Specification/basic/expressions/constant.tex:13-200`; `Specification/basic/types-vals-vars.tex:45-71`; `Specification/appendices/grammars/concrete-syntax.tex:500-560`; `Specification/appendices/internal-document.tex:140-210`, `:420-470`; `Specification/advanced-lib/binary.tex:12-41`, `:100-140`, `:580-770`, `:790-940`, `:3120-3150`; `Specification/advanced-lib/numbers-advanced.tex:95-116`, `:254-257`; `Specification/basic/conversions-coercions.tex:10-16`, `:263-283`; `Specification/appendices/calculi/where/calculus.tex:12-30`.
- The 2012 restart: `Documentation/Specification/Prose/Language/types.tick:235-330`, `:740-790`, `:975-1006`.
- The papers: `Papers/Welterweight/dispatch.tick:20`; a grep of `Papers/` for `nat` parameters, sizes and arithmetic constraints.
- The library: `Library/FortressLibrary.fsi:1355-1370`; `Library/FortressLibrary.fss:2160-2170`; a grep of `where {` under `Library/` and `ProjectFortress/LibraryBuiltin/`.
- The code, at `c6e82c28a2`: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:230-300`, `:360-370`; `.../scala_src/typechecker/Formula.scala:98-160`; `.../scala_src/typechecker/staticenv/KindEnv.scala:140-235`; `.../scala_src/useful/STypesUtil.scala:190-240`; `.../scala_src/typechecker/impls/Functionals.scala:2000-2060`; `.../scala_src/typechecker/TypeWellFormedChecker.scala:370-400`; `.../interpreter/evaluator/values/Numerals.java:640-760`; `.../interpreter/evaluator/values/FGenericFunction.java:95-150`; `.../interpreter/evaluator/values/GenericMethod.java:60-85`; `.../interpreter/evaluator/EvalType.java:240-265`; `.../runtimeSystem/Naming.java:1240-1290`; `.../parser/MayNewlineHeader.rats:140-300`.
- The tests: `ProjectFortress/compiler_tests/XXXNumeralWhereRefusedCompiled.test` and `NumeralWhereRefusedCompiled.fss`; `ProjectFortress/tests/NumeralWhereRefusedWalk.test`; `ProjectFortress/compiler_tests/XXXNatArithRangeChecker.test`.
