# Cold read 2 of the orientation

I read three files and nothing else: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core) and `explorations/compile-ladder/climb-batch-41/orientation/orientation.md`. Line numbers below are the orientation's.

## 1. What I would do differently, section by section

### Opening (lines 1-11, no heading)

- When the frozen Working Draft (`Specification-1.0-frozen/`), a team note, a team test or my own training disagrees with `Papers/` or the revised `Specification/`, follow the papers and the revised specification (P-26). Do not copy an example that the revised specification marks "Not allowed". Limit: this ranks the team's later sources above its earlier ones. It does not settle a conflict between the library and the specification, which still means switching to exploring.
- Treat any departure from a stated rule as a defect, and any difference between the two paths as a defect, not a rule (P-180). Record it or fix it as `tests-writing.md` says. Limit: this does not tell me whether walk's missing static checks count as such a difference (item 2a).
- One path accepting a program does not show the program is valid. When walk refuses a program, look the case up in `interpreter.md`, "What walk checks", before changing the program or walk.
- Cite a sentence that names a P-N as a curator's decision. Cite every other claim from the code or a test, never from POSITIONS.
- Test these rules on the compiled path with `FORTRESS_LIBRARY=one`. Without the variable, the compile checks against the prelude, which has no `QQ`, no `Index`, no `=` over `Any`, and `/` only at `RR64`. Do not fix the prelude.
- Read "Silent defect" as "no error on at least one path". Treat an F-N cited in place of a row as a known defect, and test it the way I would test a row.

### Dispatch and overloading

- Expect the most specific declaration to run, whatever order the declarations are written in. Overloads may differ only in their static parameters. Compare their declared domains. The more specific declaration's return type must be a subtype of the other's at every instantiation.
- Where overloads have static parameters, judge exclusion over the whole tuple of parameter types. A shared `T`, as in `Box[\T\]`, can make overloads disjoint.
- Never declare a top-level function that is more specific than a functional method of the same name. Move its body into a functional method of the subtype, or give the function its own name. If the method is in `FortressLibrary`, neither path catches the mistake, and the two paths run different code (R-1425).
- Never declare a method both abstract and with a body at the same parameter types in one trait. When an object gets an abstract functional method from one trait and its body from another, declare the method in the object itself (P-149).
- If a program's trait declares its own functional `+`, `-`, `MIN` or `MAX`, do one of three things: declare it `excludes { Number }`, declare it `excludes { HasRank }` if it extends `Number`, or put the operator in an object. Test walk's "fails the Meet Rule" refusal with an empty cache (R-342). The checker does not catch the clash with `FortressLibrary` (R-918).

### Traits and objects

- Do not count on walk to refuse a type that extends two instantiations of one generic trait. Only the checker refuses it (R-416).
- Write `override` only to widen parameter types. To replace an inherited declaration at the same parameter types, declare it again without `override`. A Java-style `override` is refused on both paths, and one in the library stops every program under walk.
- A `comprises` clause need not list each direct subtype. Several bodies can together define one inherited abstract method if they lie at or below it and cover it.
- In a self-typed trait, `self` is `T[\X\]` met with `X`, so no cast is needed. The checker refuses a type that extends `T[\A\]` and is not an `A`, but walk runs it (R-893).
- Bound every index parameter by `Index`. Index with `ZZ32` or with tuples of `Index` types. `ZZ64` is not an `Index`.
- Do not compare value objects that hold strings with the default `=`. Without its own `=`, a value object compares its fields by `SEQV`, and a string compares by identity. Give the value object an `=`, or compare the parts. A test built from string literals hides the problem, because equal literals are one object. `≡` applies only to booleans. Tuples longer than three compare strings by identity (R-923).
- Order pairs, triples and lists only where their element types are ordered.

### Static parameters, `where` clauses and sizes

- Expect a type parameter that a call does not fix to take its bound, narrowed by the call's expected type. When no declaration applies as written, the argument tries each declaration's parameter type in turn (P-48, P-51).
- Write size products in the same order everywhere: `s0 s1` is not `s1 s0` (P-55).
- Use only the three `where` forms that are built. Do not rely on a conditional extension being conditional at run time: walk and the compiled runtime apply it at every instantiation (R-774). The checker reads any other `where` form as unconditional (F-255), and walk does not check a method's condition on a dotted call (R-777, R-1313).

### Numbers

- When porting team code, replace `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` with `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`. In `typecase`, write `x: Any =>`, and give every element of a tuple arm a name and a type. A bare name in a tuple arm passes the checker and walk's load check, then fails later (R-1418).
- A numeral takes its type from the place where it stands. Elsewhere it takes its default (`ZZ32`, widened as needed; `RR64` with a radix point), and the default stays: `q: QQ = x` is refused for `x = 0.1`. A numeral has no exponent form, so write `0.000000001`.
- A program's own number type needs a numeral coercion generic over `NaturalNumeral`, and a coercion from the default type for folded constants. Coercions do not chain.
- Expressions made only of numerals fold exactly before the checker runs. A test of run-time arithmetic therefore needs a variable operand. `2147483647 + 1` is a `ZZ64`, and `0.1 + 0.2 = 0.3` is `true`.
- Write every lossy conversion out, as `x.asRR64` for a `ZZ64`. A generic call promotes to the narrowest type that all its arguments coerce into.
- Convert between integer types with the checked getters (`asZZ32` and the others), or with the low-bits functions `narrow`, `widen`, `signed`, `unsigned` and `big`.
- `Number` declares nothing, so write one function for each number type rather than one generic over `Number`. `=` across number types holds only where a coercion links the two types. Otherwise it is silently `false`.
- An integer raised to a negative power raises an exception, except for bases 1 and -1. Use a float or `QQ` base instead.
- `/` on two integers gives a `QQ`. Truncate with `DIV`. For float division, use `1.0 s` or `asRR64`.

### Reductions and comprehensions

- Expect `SUM`, `PROD`, `BIG MAX` and `BIG MIN` without a written static argument to sum in different types on the two paths, at a method's return, a field or an assignment (R-1008). From "without a written static argument" I infer that writing the static argument avoids the difference, but the passage does not say so.
- Declare `simpleJoin` at `R`, never at `Any`, and do not copy the team's tests that declare it at `Any`.

### Implementation limits

- Write every parameter type everywhere, including in methods that implement an abstract method and in object expressions. When walk refuses objects under a trait with "does not define an abstract method declared in type", check that trait for untyped parameters (R-405). A function with no return type takes it from the single matching api declaration, otherwise from its body.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

a. **Line 7 against lines 49 and 98, and core lines 72-76. Confidence 0.75.** Line 7 says any difference between the two paths is a defect (P-180). The core says walk checks no static types until the switch-over, so programs that run under walk can be ill-typed. The orientation is inconsistent about which walk-runs/checker-refuses differences are defects:
   - it labels R-416, R-893 and R-777 as defects;
   - it states as plain fact "Walk checks no static types, so it runs the code without the bound. The checker refuses it." (line 49);
   - it states as plain fact "Walk converts a value other than a numeral by its run-time type; the checker chooses statically" (line 98).

   A worker cannot tell whether to record a new walk-accepts/checker-refuses case. One reading that fits every example: walk's checks of declarations at load are expected to match the checker, and walk's lack of expression type checking is not a defect. The passage does not state it.

b. **Line 3, "A sentence without one states a fact of the tree". Confidence 0.5.** Several paragraphs name a P-N only in their first sentence (lines 88-90 and 94-96). It is unclear whether the later sentences are part of the decision or facts that must be cited from the code or a test. The orientation also gives no code or test location for any fact, and the core forbids loading `sources.md` for a task. So "cite the code or a test that shows it" means a search for every fact cited.

c. **Line 17, "exclusion". Confidence 0.55.** Core line 132 and orientation lines 5 and 36 use "the exclusion rule" for "no type extends two instantiations of one generic trait". Line 17 uses "exclusion" for overload parameter types that share no value. The example `P[\T\] excludes { Q[\T\] }` reads as if the first parameter alone made the overloads disjoint. The reasoning that depends on the tuple is left to the reader: `Box[\T1\]` and `Box[\T2\]` share no value unless T1 = T2, so `excludes` is needed only at one shared T.

d. **Core phase 4 against lines 92-96. Confidence 0.6.** The core says the fold turns an expression into "a numeral, a quotient of two numerals or a boolean". Line 96 then says a folded `2 + 3` does not reach a program's type through a numeral coercion, and needs a coercion from `ZZ32`. Three questions follow:
   - Is a folded result a numeral or not?
   - Is a lone `5` an "expression of numerals alone"?
   - Does a folded constant get P-46's more specific dispatch? Line 100 speaks only of "a numeral".

   Line 96's last sentence makes `-3` an exception: prefix `-` applied to the coercion of `3`, although the fold covers "the arithmetic operators". The passage does not say it is an exception.

e. **Line 38, "inherited parameter types are strictly narrower than its own". Confidence 0.5.** It does not say whether the `self` position counts. An override in a subtype always has a narrower `self` than the inherited declaration. "Java-style `override`" is also not defined; I take it to mean an override at the same parameter types.

f. **Line 40 (P-147) against line 24 (P-149). Confidence 0.4.** Read alone, "Bodies define an inherited abstract method where their parameter types lie at or below the method's" suggests that a body inherited from a sibling trait counts. Line 24 says the object must declare the method itself. The two passages do not refer to each other.

g. **Line 64, P-48 narrowing. Confidence 0.5.** Line 3 says a rule holds on both paths unless it names one. But core line 133 says that under walk an unfixed type parameter takes its bound, with listed exceptions, and line 64 sends the reader only to `compiler.md`. It is unclear whether walk narrows by the expected type, or whether a walk that does not narrow has a defect.

h. **Line 84, `typecase` inside "Numbers". Confidence 0.45.** The `typecase` rules sit in a paragraph about the team's number type names, so a worker looking for `typecase` will not find them. "A tuple arm reads each bare name as a type" is followed by "The checker and walk's load accept a bare name beside such an element". These read as contradictory until the reader works out that the second describes the R-1418 defect.

i. **Line 11, the prelude. Confidence 0.4.** The passage does not say whether the harness's compiled runs use `FORTRESS_LIBRARY=one`. A worker writing a compiled-path test of these rules cannot tell whether the test exercises the one library or the prelude.

j. **Line 49, "in a generic of your own that runs under walk". Confidence 0.35.** The very next sentence says walk runs the code without the bound. A reader can take this to mean the bound is pointless under walk. The reason to write it (the checker, and walk after the switch-over) is left implicit.

k. **Line 100, generic declarations. Confidence 0.35.** "Strict subtypes of those of the declaration that fits its default type" does not say which type to compare for `g[\T\](x: T)`: the bound `Any`, or the instantiation at `ZZ32`. Only the R-1017 defect label shows that `NN32` is meant to win.

l. **Line 19, components. Confidence 0.35.** The passage covers a trait in the same component (walk refuses) and `FortressLibrary` (silent). It does not say what happens beside a functional method of another component of the program or of the library.

m. **Line 116, R-1008. Confidence 0.4.** The passage gives no action for model code or tests that sum at a method's return or a field: whether to write the static argument, or to sum into a typed local first.

n. **Line 26, "meet". Confidence 0.3.** The core says "a third covers their meet" without defining meet. The orientation names the Meet Rule without defining it either. Most readers will guess "intersection".

o. **Lines 68-72, "an `extends` entry under a `where` clause". Confidence 0.3.** No syntax is shown, and the core gives neither "extends entry" nor any `where` syntax. A worker new to Fortress cannot write or recognise a conditional extension from this passage.

p. **Line 51, "Where a type declares no `=`". Confidence 0.3.** It does not say whether an `=` inherited from a trait counts as declared.

q. **Line 15, "The overloading rules of `SKILL.md`". Confidence 0.25.** If this file becomes part of the skill's orientation, the name refers to the core by file name. It still works, but "the core" or "above" would read better.

r. **Line 98 against line 88. Confidence 0.25.** "A type converts implicitly only where the conversion is exact" seems to conflict with numerals rounding into `RR64` and `RR32`. Numerals are an exception under their own rule, but line 98 does not say so.

## 3. Repair history, and detail that changes no action

I found no explicit repair history: nothing records when or how something was fixed. The candidates are detail:

- **Line 94, the fold's thresholds.** The limits are: exponent at most 4096, exponent times base bits at most 65536, and for `CHOOSE`, `min(k, n - k)` at most 4096 and `n` at most 64 bits. They matter only to a worker testing the fold itself. Everyone else needs only "a test of run-time arithmetic needs a variable operand". These numbers belong in a reference part.
- **Line 122, per-path handling of untyped parameters.** The passage details where the checker takes a parameter type from an api or an inherited abstract method, that object expressions are refused, and that walk uses `Any` or the abstract method's type. Under the rule "write every parameter type", only two things change an action: the walk message 'does not define an abstract method declared in type' and the return-type sentence. The rest can move to `compiler.md` and `interpreter.md`.
- **Line 19, "If another rule also refuses the function, walk gives that rule's message."** This matters only when diagnosing an unexpected message. It is marginal.
- **Line 38, "so under walk a Java-style `override` in the library stops every program".** This reads like an incident report. The rule itself (an `override` that overrides nothing is refused on both paths) already gives the action. It is marginal; keep it only to warn library editors how much breaks.
