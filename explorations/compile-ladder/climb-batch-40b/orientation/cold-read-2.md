# Cold read 2 of the orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` (the core) and `explorations/compile-ladder/climb-batch-40b/orientation/orientation.md` (the orientation). Nothing else was opened. Line numbers are those of `orientation.md`.

## 1. What I would do differently, section by section

### Preamble (lines 1-11)

- I would read a sentence that names a P-N as a decision of the curator and carry it out, and a sentence with no P-N as a fact of the tree. To cite such a fact, I would cite the code or a test, never POSITIONS. Limit: the orientation names no test for its facts, and the core forbids `sources.md` in a task, so I would have to search for each one.
- I would take `Papers/` and `Specification/` over `Specification-1.0-frozen/` (the Working Draft), and I would not copy a frozen example that `Specification/` marks "Not allowed". A team note, a team test or my training is evidence only of the team's walk.
- I would treat every departure of a path from a rule here as a defect, and also every difference between walk and the compiled path (P-180). I would record it or fix it by `tests-writing.md`. When neither this file nor the record settles a case, I would explore.
- I would not count acceptance by one path as proof that a program is valid. When walk refuses a program at load, I would look it up in `interpreter.md`, "What walk checks", before changing the program or walk.
- When an F-N stands in for a ledger row, I would test it as I test a row and cite the F-N.
- The rules hold for the one library only. Compiled without `FORTRESS_LIBRARY=one`, a program meets the prelude, which has no `QQ`, no `Index`, no `=` over `Any`, and `/` only at `RR64`. I would not fix the prelude. I infer, but the file does not say, that I should compile with `FORTRESS_LIBRARY=one` when I test a rule of this file on the compiled path.

### Dispatch and overloading (lines 13-32)

- I would allow overloads that differ only in the bounds of their static parameters, and judge them by declared domains under the core's overloading rules. The most specific declaration runs, whatever the order of the declarations.
- For generic overloads, I would judge exclusion over the whole tuple of parameter types, using the fact that two instantiations of one generic type share no value.
- I would never declare a top-level function that is more specific than a functional method of the same name, even within one component. Instead I would move the body into the subtype as a functional method, or rename the function. Limit: against a method of `FortressLibrary`, such as `Vector`'s `+`, neither path stops me, and the two paths run different code (R-1425).
- I would not declare two functional methods with equivalent parameter types, nor one method both abstract and with a body in one trait. An object that inherits the abstract method from one trait and the body from another must declare the method itself. Scala's linearization accepts that case; Fortress does not.
- When a trait of mine declares its own `+`, `-`, `MIN` or `MAX`, I would give it `excludes { Number }`. If the trait extends `Number`, I would give it `excludes { HasRank }` instead, or I would put the operator in an object. Limits: walk refuses the clash only with an empty cache (R-342), and the checker does not catch it against the library (R-918). So passing on both paths proves nothing here.

### Traits and objects (lines 34-60)

- I would not rely on walk to refuse a type that extends two instantiations of one generic trait (R-416). Only the compiled checker refuses it.
- I would write `override` only where my parameter types are strictly wider than the inherited ones. To replace a method at the same parameter types, I would redeclare it without `override`. A Java-style `override` in the library stops every program under walk.
- I would let a `comprises` clause name covering types rather than each direct subtype. I would also let several bodies define one abstract method, provided their parameter types lie at or below its own and together cover them.
- In a self-typed trait, I would use `self` as the parameter type `X` without a cast. Every type that extends `T[\A\]` must itself be an `A`. Walk does not check this (R-893).
- I would bound every index parameter with `I extends Index`, and index with `ZZ32`, the only integer type that extends `Index`. `m[i, j]` passes one tuple index.
- Where a type declares no `=`, I would expect `=` to be `SEQV`. A value object compares field by field, strings and other reference objects by identity, and floats by their bits. Values of different types are never equal. So I would give a value object that holds strings its own `=`. I would not compare tuples longer than three by `=` when they hold computed strings (R-923). I would use `≡` only on booleans.
- I would compare pairs, triples and lists by order only where their element types are ordered (`library.md`).

### Static parameters, `where` clauses and sizes (lines 62-78)

- I would expect a type parameter that a call leaves open to be narrowed by the expected type. For `f(g(x))`, `g(x)` is retried against each declaration of `f` in turn (P-48, P-51).
- I would write products of size parameters in one order throughout. `s0 s1` and `s1 s0` are not equal, while numeral sizes fold.
- I would use only the three `where` forms that are built. Limits: the checker reads any other `where` on an `extends` entry as unconditional (F-255). Neither runtime enforces a conditional extension (R-774). Walk runs a dotted call that breaks its method's condition (R-777, R-1313). So no test may rely on a run-time refusal in any of these cases.

### Numbers (lines 80-112)

- I would write `ZZ32`, `ZZ64`, `RR64`, `ZZ` and `NN64`, never the team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong`. No type may extend the seven value-object number types. A number type of my own extends `Number`.
- In a `typecase`, I would write the catch-all arm as `x: Any =>` and bind every tuple element as `name: Type`. A bare name in a tuple arm crashes later (R-1418).
- I would write no exponent literals: `1.0E-9` does not parse.
- A numeral converts exactly at a typed place, with a single rounding into `RR32` or `RR64`, and it is refused when it is out of range. Anywhere else it takes its default: `ZZ32`, `ZZ64` or `ZZ` by size, and `RR64` with a radix point. That default is then the value's type: after `x = 0.1`, `q: QQ = x` is refused.
- For a number type of my own, I would declare a numeral coercion, generic over `NaturalNumeral[\n, r, v\]`. A coercion from `ZZ32` takes no numeral. A folded constant needs a coercion from its default type, and a negative numeral needs the type's prefix `-`.
- An expression of numerals alone folds exactly before the checker runs. So a test of run-time arithmetic needs a variable operand.
- Only an exact conversion is implicit. I would write `.asRR64` on a `ZZ64` operand. A generic call promotes its arguments to the narrowest type they all coerce into, not to their join. Overloads that each apply only by coercion stop the program with "Ambiguous coercion", unless one of them takes the call's numerals at their default type.
- A numeral may run a strictly more specific overload: `k(5)` runs `k(x: NN32)` beside `k(x: Any)`. It does not reach a sibling: `f(1.5)` runs the `RR64` overload, not `RR32`. Limit: a generic overload beats `NN32` today (R-1017).
- To change integer type, I would use the checked getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`, which raise on overflow, or the low-bits functions `narrow`, `widen`, `signed`, `unsigned` and `big`, which never raise. A `ZZ` narrows only through a getter.
- Generic code over `T extends Number` can call nothing on a `T`, so I would write one declaration for each number type. `=` across number types is true only where a coercion links the two types. A `ZZ64` against an equal `RR64` is silently `false`.
- In an integer power, a negative exponent raises except on the bases 1, -1 and 0, and 0 raises `DivisionByZero`. For a fractional result I would write a float or `QQ` base.
- `/` on two integers gives a `QQ`. I would truncate with `DIV`. For a float result I would make one operand a float, and convert each `ZZ64` operand with `.asRR64`.

### Reductions and comprehensions (lines 114-118)

- Where the place is a method's return, a field or an assignment, I would not let the two paths choose the summing type of a `SUM`, `PROD`, `BIG MAX` or `BIG MIN`. Walk ignores those places' declared types (R-1008). I would bind the result to a typed local, or (inferred) write the static argument.
- For a reduction of my own without an identity, I would extend `AssociativeReduction[\R\]` and declare `simpleJoin` at `R`, never at `Any`. I would not copy the team's tests that declare it at `Any`.

### Implementation limits (lines 120-124)

- I would write every parameter type, including those of object expressions and of the methods of traits. A function's return type may be left out.
- Under walk, I would not use an implicit strided subscript `[:b:c]`, which counts from the wrong end (R-609). I would write the lower bound, inferring that this avoids the defect.

## 2. Passages that would send a worker wrong, read two ways, or use a term the core does not give

Confidence is my estimate that a cold reader goes wrong or stops to ask.

1. **Lines 90, 94 and 112: the default type of a folded constant that is not a plain integer. Confidence 0.8.** Line 90 gives a radix-point numeral the default `RR64`. Line 94 says a folded "quotient that is not whole stays `n / d` and defaults to `QQ`", and that "any other result" takes "its default". Read literally, `x = 0.1 + 0.2` and `x = 1.0 / 8.0` are `QQ`, and `x = 1.5 + 1.5` is a `ZZ32`. Read as the radix point surviving the fold, they are `RR64`. The choice decides whether `x * w` against an `RR64` `w` compiles, since line 98 allows only exact implicit conversions. One sentence giving the default of a folded constant whose operands had a radix point would settle it.
2. **Line 84: the tuple arm of a `typecase` reads as a contradiction. Confidence 0.6.** "A tuple arm reads each bare name as a type", so `(first, ZZ32) =>` is refused. Yet "the checker and walk's load accept a bare name beside such an element", as in `(x, k: ZZ32) =>`. The difference between the two cases (whether any element is bound) is never stated. The action, bind every element, is clear. The rule behind it is not.
3. **Line 7 against lines 49 and 98: which differences between the paths are defects. Confidence 0.6.** Line 7 says that any difference between the paths is a defect (P-180). Other passages state differences as plain facts with no defect tag. Line 98: "Walk converts a value other than a numeral by its run-time type; the checker chooses statically". Line 49: walk "runs the code without the bound. The checker refuses it". Meanwhile R-416 and R-893, which are also refusals by the checker alone, are tagged as defects. A worker cannot tell whether a new refusal by the checker alone is a ledger row or the expected result of walk having no static types. The scope of P-180 needs one sentence.
4. **Line 3: fact or decision, and how to cite. Confidence 0.55.** Several sentences pair a P-N with a fact of the tree. Examples: "Both paths also refuse these (P-149)" at line 21, "Seven are value objects (P-178)" at line 82, and "Two string literals of one text are one object (P-171)" at line 58. Under line 3, such a sentence is a decision, so citing the P-N for the fact looks right, but "cite the code or a test, not a POSITIONS entry" says the opposite. Facts with no ID at all, such as "`/` on two integers answers a `QQ`" at line 112, name no test. The core bars `sources.md` from tasks, so each citation means a search.
5. **Line 11: the one library against the prelude when testing. Confidence 0.5.** The passage says the rules hold for the one library and that the prelude lacks `QQ`, `Index` and integer `/`. It never says "compile with `FORTRESS_LIBRARY=one` to test a rule here". It also does not say which library the suites and the gate compile against. A worker who writes a compiled test of `7 / 2` or of `I extends Index` without the variable would see a failure and could record a false defect.
6. **Line 49: where to write `I extends Index`. Confidence 0.5.** The passage says to write it "in a generic of your own that runs under walk or is checked against the one library", which reads as "only in those cases". The next sentence says walk runs the code without the bound. Code compiled against the prelude cannot write the bound at all (line 11, no `Index`). I would rewrite it as: "Always write it; walk ignores it; it fails against the prelude."
7. **Line 21: duplicates, "wherever `self` stands". Confidence 0.5.** One reading is two methods of one type with `self` at different positions, as in `f(self, x: T)` and `f(x: T, self)`. The other is two methods in different types whose parameter tuples match. The second reading clashes with line 38, which says to replace an inherited method at the same parameter types by redeclaring it without `override`. A worker could take that redeclaration to be a refused duplicate. The sentence also never says who refuses duplicates; only "also" in the next sentence implies it.
8. **Line 38: "An `override` in a trait also overrides in every type below it." Confidence 0.5.** I could not turn this sentence into an action. It reads either as "it is inherited like any method", which is trivial, or as "types below it see the widened declaration in place of the inherited one along every path", which is unclear. An example would settle it.
9. **Line 32: "only with an empty cache, and loads it with a filled one" (R-342). Confidence 0.5.** The passage does not say which cache (walk's `interpreter_cache/`? the program's entry or the library's?). It does not say what "filled" means, nor that the action is to run such a test with an empty, private caches folder. As written, a worker learns that walk's verdict here is unreliable but not how to get a reliable one.
10. **Line 17: the example of P-152 does not show the rule. Confidence 0.5.** The example's first parameters already exclude each other (`P[\T\] excludes { Q[\T\] }`), so it reads as ordinary exclusion. The role of the second parameter `Box[\T\]`, which forces one `T` because two instantiations share no value, has to be reconstructed. "Exclusion" here (an `excludes` clause) also sits next to the core's "exclusion rule" (two instantiations of one generic trait), which is a different thing.
11. **Line 116: R-1008 gives no remedy. Confidence 0.5.** The passage says that walk and the checker sum in different types. It does not say what to write so that they agree. A written static argument on `SUM` is the evident fix ("without a written static argument"), but its syntax is given neither here nor in the core, which shows only the clause form `SUM[j <- 0#n] f(j)`.
12. **Lines 94 and 96: "converts as a numeral does at a number type". Confidence 0.4.** Line 94 lets a folded constant convert like a numeral "at a number type". Line 96 says a program's own number type takes it only through a coercion from its default type. The two agree only if "number type" on line 94 means the library's eight, and that is not stated.
13. **Line 9: "write the test as for a row". Confidence 0.4.** Neither this file nor the core says what form a test of a row takes, for example an `XXX` expected failure that cites the row. The pointer is `tests-writing.md`, which is not named in this sentence.
14. **Line 66: "compared by their written form", but "`2 3` is `6`". Confidence 0.4.** Numeral products fold, so the comparison is not of the written form, and the passage does not say what form is compared. The action, keep one order of size parameters, is left for the reader to draw.
15. **Line 64: P-48 on walk. Confidence 0.4.** Line 3 says a rule holds on both paths unless it names one. The detail is in `compiler.md`'s "checker's gaps", and the core says that under walk an open parameter "takes its bound". Whether walk narrows by the expected type, so that `takesBox64(mk())` runs, is unclear. A worker could record a false defect, or miss a real one.
16. **Line 82 against lines 26-29: a program's own number type and the Meet Rule. Confidence 0.4.** Line 82 says to declare one's own number type below `Number`. Only the Dispatch section says that such a type with its own `+`, `-`, `MIN` or `MAX` must also exclude `HasRank`. A worker who reads Numbers to build a type will meet "fails the Meet Rule". A pointer from line 82 to line 29 would prevent it.
17. **Line 86: "`Numeral`, a sibling of the number types". Confidence 0.35.** The core calls the number types "siblings under `Number`", so this reads as `Numeral` extending `Number`. Line 90, where a numeral at `Number` takes its default, implies the opposite.
18. **Line 92: "valid only as the parameter type of a coercion or an operator". Confidence 0.35.** The file gives no example, and no reason, for an operator taking a numeral type. A worker may doubt whether a numeral-typed operator is meant to be written.
19. **Line 19: walk's behaviour for a top-level function beside a functional method of another component of the program. Confidence 0.3.** The passage covers the same component (walk refuses) and `FortressLibrary` (walk loads, R-1425), but says nothing about a third component. By line 7, if walk loads it there, that is an unrecorded defect.
20. **Line 5: "Do not copy its examples that the revised specification ... marks 'Not allowed'". Confidence 0.3.** This asks a worker to check each frozen example against `Specification/`. The simpler rule, "take examples from `Specification/`", is implied but not stated.
21. **Line 44: "lists only `...`". Confidence 0.3.** This is the literal `comprises { ... }` syntax, but it reads as an elision. The core does not give the syntax.
22. **Line 106: "`big` ... is the only low-bits function on `ZZ`". Confidence 0.25.** "On" can mean "taking a `ZZ`" or "yielding a `ZZ`". The "so" that follows implies the first.
23. **Terms the core does not give. Confidence 0.3 each.**
    - `typecase`, "arm" and "clause" of a typecase (line 84).
    - "meet": the core defines join but not meet (line 26).
    - `AssociativeReduction`, `simpleJoin`, `Maybe`, and "the string reduction `BIG //`" (line 118).
    - "implicit strided subscript" and the `[:b:c]` form (line 124): the core gives only `#` ranges.
    - "dotted call" (line 78): the core says "dotted method".
    - "place" (line 88): defined only by a list of examples, then used bare at line 116.
    - "load check" (line 7).
    - `Vector` (line 19).

## 3. Passages that hold repair history or detail that changes no action and prevents no misunderstanding

The file holds almost no repair history. The cuts below are detail.

1. **Line 94: the thresholds of the fold.** These are the 4096 and 65536 limits on a power, the 4096 and 64-bit limits on `CHOOSE`, and the full list of folded operators. The action is the passage's last sentence, that a test of run-time arithmetic needs a variable operand. Keep the operators that are left unfolded (wrapping, saturating, bitwise, shifts, division by zero, `-0.0`), because they explain a surprise. Cut the numeric thresholds. Confidence 0.6.
2. **Line 122: which path infers an untyped parameter from where.** This covers the api declaration, the one inherited abstract method, `Any`, and the abstract method's type for object expressions. After "Write every parameter type", only the two messages ("Missing parameter type for", "does not define an abstract method declared in type") and R-405 help a worker. "Inference of a declaration's parameter type is not built" repeats the heading. Confidence 0.55.
3. **Line 118: "The library lifts their elements to `Maybe[\R\]` inside the reduction".** This is how the library is built. The action is that `BIG MAX` answers `R` and that `simpleJoin` is declared at `R`. Confidence 0.4.
4. **Line 19: "unless another rule refuses the pair first".** This changes no action. Confidence 0.4.
5. **Line 116: "Under walk, a field and an assignment overflow in the same way, and a top-level variable stops the load".** This follows from the sentence before it, that walk takes only a local's or a function's declared type. It is useful only as a list of symptoms. Confidence 0.3.
6. **Line 108: "At a known number type, `x.asRR64` converts into `RR64`".** This repeats line 98 and sits oddly in a passage about `Number`. Confidence 0.3.
7. **Line 5: the chain "The team's later decision wins over its earlier one (P-26). The type papers ... therefore win ..., and the revival revises `Specification/` to follow them".** The action is only "`Papers/` and `Specification/` win over `Specification-1.0-frozen/`". The reasoning is history, but it is short and helps in a new conflict between sources, so it could stay. Confidence 0.25.

Kept on purpose, because each prevents a misunderstanding: the quoted error messages (lines 19, 26, 82, 84, 98, 122), "Scala's linearization accepts it" (line 24), "Unlike in the Working Draft" (line 49), "Two string literals of one text are one object" (line 58), and "Do not copy the team's tests" (line 118).
