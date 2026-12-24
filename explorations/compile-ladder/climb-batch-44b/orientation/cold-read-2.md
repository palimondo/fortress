<!-- Second cold read of climb-batch-44b's orientation.md: what each section changes in a worker's action, the passages that mislead, and the detail that changes nothing. -->

# Cold read 2 of the orientation

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` ("the core"), and `orientation.md`. Nothing else was opened, so each finding rests on these three texts alone. "L" gives a line of `orientation.md`.

## 1. What I would do differently, section by section

**Preamble (L3-11).** I would stop taking a run as proof: a program that one path accepts may be invalid, and walk also refuses some valid ones. When the two paths differ, I would record a defect, not a rule. When walk refuses a program, I would look the case up in `interpreter.md` before I change the program or walk. I would trust the papers over the Working Draft, and copy no example that the revised specification marks "Not allowed". I would cite a P-entry only for what the curator set, and code or a test for the rest. Limit: the rules hold for the one library. A compile without `FORTRESS_LIBRARY=one` checks against the prelude, which lacks `QQ`, `Index` and `=` over `Any`, and whose gaps I leave alone.

**Dispatch and overloading (L13-32).** I would:
- overload on the bounds of static parameters, and compare declarations by the arguments that they accept at some instantiation;
- judge exclusion on the parameters together, not position by position, because two instantiations of one generic type share no value;
- never write a top-level function more specific than a functional method of its name, but declare a functional method of the subtype or choose another name. Beside a method of `FortressLibrary` nothing warns me, and the two paths run different code;
- in an object, declare the functional method myself where one parent has it abstract and a sibling parent has the body;
- give a trait of mine with its own `+`, `-`, `MIN` or `MAX` an `excludes { Number }`, or `excludes { HasRank }` if it extends `Number`, or put the operator in an object;
- not trust a clean load as proof of the Meet Rule or the Return Type Rule: walk checks them only when it analyses the component, and the checker does not check a pair with one side in `FortressLibrary`.

**Traits and objects (L34-60).** I would:
- write `override` only where my parameter types are strictly wider than the inherited ones, and replace a method at the same types with no `override`;
- not rely on walk to find a type that extends two instantiations of one generic trait, or a type that extends `T[\A\]` and is not an `A`;
- use `self` as an `X` without a cast in a self-typed trait that has no closed `comprises`;
- bound an index parameter by `Index`, and index with `ZZ32` or a tuple of `Index` types only;
- give a value object with a string or another reference in it its own `=`, since the default is `SEQV`, field by field, with references by identity;
- not compare tuples of four or more elements with `=`; use `EQV` for booleans only.

**Static parameters, `where` clauses and sizes (L62-79).** I would leave out a static argument that the expected type fixes, also in an argument position. I would write equal sizes in the same order, since only numerals are computed. I would use only four `where` forms: conditional extension with `T extends SomeTrait` constraints and no bound variable; a condition of a function or method; a `where` variable in `comprises`; a size condition. I would not trust a conditional extension at run time, because walk and the compiled runtime apply it at every instantiation, and I would not trust another form over `extends`, because the checker reads it as unconditional.

**Numbers (L81-133).** I would:
- write `ZZ32`, `ZZ64`, `RR64`, `ZZ`, `NN64` for the team's names, and `x: Any =>` for a catch-all arm;
- work out a numeral's type from the value beside it (nearest on the left first), then the declared type, then the default; then check the exceptions: it does not fit, no declaration takes it at that type, or the declaration takes the two at different types. So I would bind the base of `10^n` as a `ZZ64` first;
- write no exponent in a numeral; write out the digits, or a constant expression;
- give a number type of mine a generic coercion from `NaturalNumeral` or `RadixPointNumeral`, plus one from `ZZ32` or `QQ` if it is to take folded constants;
- write a lossy conversion out (`x.asRR64`); use `x.asZZ32` to check and `narrow(x)` for low bits;
- expect no operator from `T extends Number`; declare no `=` between two number types;
- expect `/` on integers to give a `QQ`, and write `DIV`, or make an operand a float;
- expect an integer power at a negative exponent to raise.

**Reductions and comprehensions (L135-139).** I would write the static argument of `SUM`, `PROD`, `BIG MAX` and `BIG MIN` wherever the value goes to a method's return, a field, an assignment or a top-level variable. Under walk only a local variable's type and a top-level or local function's return type reach the reduction. I would declare `simpleJoin` at `R`, not at `Any` as the team's tests do, and leave `Maybe` to the library.

**Implementation limits (L141-143).** I would write a type on every parameter of every declaration. The rest of the paragraph changes nothing in what I write.

## 2. Passages that would send a worker wrong, or read two ways

Ordered by the harm that I expect.

1. **L93, `x = 0.1` "is `true` for `x: RR32 = 0.1`" against the core.** The core says of the same expression: "must be `true` ... but both paths answer `false` (R-1628)". L3 says that a sentence without a P-entry is a fact of the tree to build on, and L93 marks no defect. One of the two texts is wrong about today's tree. A worker cannot tell whether rule 1 is built at all for this case. Confidence that the texts conflict: high.

2. **L127, "Declare such a function once for each number type."** The core says that the algebra is self-typed traits, such as `AdditiveGroup[\T\]` with `+`. A worker would ask whether `T extends AdditiveGroup[\T\]` gives generic code its operators, and this sentence tells them to write a copy for each type instead. Name the algebraic bound here if it works, or say that it does not. Confidence that it misleads: medium to high.

3. **L100 against L103.** "No declaration takes the numeral at the value's type, or *only one over a supertype*" says that rule 1 fails. Three lines on, "If the declaration over the supertype is *the only one*, rule 1 holds". The difference is between the only one that takes the value's type, while others take other types, and the only declaration of the name. I needed three readings. Suggested: "A declaration over a supertype, such as `Any`, yields to a declaration that takes the numeral at another type." Then L103 follows as the case with no other declaration. Confidence: high that it reads two ways.

4. **L95, L111: a numeral beside a value typed by a type parameter.** L95 names only `Any` and `Number` as types that are "no known type", and L111 names an *unbounded* type parameter as a place. Neither says what `x + 1` does for `x: T` with `T extends AdditiveGroup[\T\]` or `T extends Number`. This is the usual case in library code. It could be a refusal, the default, or `T`'s instantiation under walk. Confidence that it is open: high; that a worker meets it: high.

5. **L7, "Where the two paths differ, the difference is a defect, not a rule".** The core and L49 say that walk checks no static types and so runs ill-typed programs. By L7's letter, each such program is a defect to record (L49's missing `Index` bound, L131's `AnyIntegral` body). Neither passage calls it one. Say whether walk's lack of a static check is outside the sentence. Confidence: medium to high.

6. **L119, "Walk converts a value other than a numeral by its run-time type; the checker chooses statically."** A difference between the paths, with no defect mark, no row and no example. By L7 it is a defect; by L3 it is a fact to build on. The consequence is not given: a `ZZ32` in a variable typed `Any` or `Number` passed to an `RR64` parameter. Confidence: medium to high.

7. **L15, the Return Type Rule "at every instantiation that the argument types allow".** In the passage's own example, a `Round` argument type allows several instantiations of each declaration. The more specific one at `T = Round` answers `Round`, which is no subtype of the other's return at a narrower `T`. Read as "every pair of instantiations", the rule refuses the example that it follows. It must be "for each instantiation of the other, some instantiation of the more specific one". The example also never says that `Round` extends `Shape`. Confidence: medium.

8. **L24 against L40.** L40 says that bodies which cover an inherited abstract method define it. L24 says that a body inherited from a sibling trait does not, for a *functional* method. L40 does not limit itself to the type's own bodies or to dotted methods, and L24 does not say what holds for a dotted method. A worker with a dotted method from a sibling trait cannot decide. Confidence: medium.

9. **L40, "lie at or below the method's".** L38 has just said that a declaration may widen. By L40's letter, a body with *wider* parameter types than the abstract method does not define it. Is it refused, or does it define the method with `override`? Confidence: medium.

10. **L32 and L26, the cached check.** The passage says that a clean load proves nothing on a cached component, and gives no action. The worker needs "analyse it in an empty private caches folder before you take a load as a pass", or whatever the practice is. The core's rule against a step that "passes only ... in an emptied folder" makes a worker hesitate over exactly that step. L32 also says "two operators", while the Meet Rule covers every overloaded name. It does not say whether walk checks two ordinary functions. Confidence: medium.

11. **L3, fact or rule.** Only sentences with a P-entry are rules, by the letter. Many sentences that follow a bold lead with a P-entry plainly belong to it (L119's promotion, L51-56's list). Many bold leads have none ("`override` widens", "`/` on two integers answers a `QQ`"). L7 then says that a path that departs from "a rule here" has a defect. Is a path that departs from "`/` answers a `QQ`" defective? Say that a lead's P-entry covers its passage, and that a departure from any unmarked sentence is a defect. Confidence: medium.

12. **L64 and L66, which path.** By L3 both hold on both paths, but each points only to "The checker's gaps". Walk has no static types, and the core gives walk its own rule for a type parameter that a call does not fix. Does `takesBox64(mk())` make a `BoxT[\ZZ64\]` under walk? Under walk, sizes are numbers, so are `s0 s1` and `s1 s0` still unequal? Confidence: medium.

13. **L73, a size condition "checked wherever its sizes are numerals once the static arguments are known".** It does not say what happens elsewhere: accepted unchecked, or refused. If accepted, that belongs under "Silent defects" or needs the words "not checked elsewhere". Confidence: medium.

14. **L115, a folded constant beside a value.** The constant "converts as a numeral does at a number type of the library, or takes its default". It is not said that rule 1 applies to it, as for `(1/2) x` with `x: RR64` or `n + 2 3` with `n: ZZ64`. I would guess that it does. Also, `MINMAX` answers two values, not "one exact constant". Confidence: medium for the first, low for the second.

15. **L26, `h(self): ZZ32` in `S` beside `h(x: String): ZZ32`.** Why do `S` and `String` not exclude each other? The core says that an object is a leaf, so a reader who takes `String` for an object expects exclusion. Say that `String` is a trait, if it is. The sentence names the checker only; what walk does is not said. Confidence: medium that it puzzles, low that it harms.

16. **L38, `override` on a functional method.** `self` is narrower in a subtype. If it counts among the "parameter types", no functional method in a subtype could ever override. Say that `self` does not count, if so. It is also not said what a wider declaration *without* `override` does. Confidence: medium to low.

17. **L19, a top-level function with the *same* parameter types as a functional method.** The passage forbids "more specific"; L21 forbids two functional methods with equivalent types. The mixed case is in neither. Also, walk refuses "beside a trait of the same component" and loads beside `FortressLibrary`; a trait of another imported component is not covered. Confidence: medium to low.

18. **L5, papers against the revised specification.** The papers win over the Working Draft, and `Specification/` is being revised to follow them. If a paper and the revised `Specification/` differ, is the specification not yet revised there, or did the revision decide? Confidence: medium to low.

19. **L85, the catch-all arm.** "Write an arm over every value as `x: Any =>`" does not say whether `else =>` works. A worker could take it as gone. The whole passage on `typecase` arms stands under "Numbers", where nobody looks for it; it needs its own lead. Confidence: medium on the place, low on `else`.

20. **L143, "every parameter type" and `fn`.** The sentence says "a declaration's parameter". It leaves open whether a function expression's parameter needs a type. Confidence: medium to low.

21. **L9, "Silent defect ... gives no error on at least one path".** A defect that stops walk and leaves the compiled path right also meets this. R-1008 (L137) is shown only by loud failures of walk. Better: "gives no error where it should, or a wrong value". Confidence: low that it harms.

22. **Small gaps.** L95 does not say that the nearest value on the right comes first. L123 does not say how to reach the 8-bit and 16-bit types. L129 gives `=` between a `ZZ64` and an `RR64`, but not `<`. L139 does not say what `BIG MAX` does over an empty generator. L117's "`-3` is the type's prefix `-`" must be read as a program's own type only; at `ZZ32` it would make `-2147483648` overflow. L89's "This holds in every call" is followed by three exceptions. Confidence: low each.

Terms that neither text defines: "meet" (used by both as known), walk's "load", `AnyList`, `BoxT`, "the arithmetic operators" (does the fold include juxtaposition and prefix `-`?). "The checker" and "the compiled checker" name one thing; use one name.

## 3. Repair history, and detail that changes no action

No passage tells repair history as such. These hold detail that I would cut or move:

- **L143, everything between "gives it" and "These differences between the paths are defects (R-405)".** The action is one line: write every parameter type. The seven sentences on what each path does with an untyped parameter of a function, a trait's method, an object's method and an object expression describe a defect that the action avoids. Keep the rule, the message, the api exception, R-405 and the sentence on return types. Confidence: high.
- **L115, the limits of the fold** (4096, 65536, `min(k, n - k)`, 64 bits). No worker writes differently for them, except one who edits the fold, and that worker reads its code. "Within size limits" suffices. The list of operators can shrink to those left alone. Confidence: medium to high.
- **L131, from "In a number type that a program declares" to the end.** It serves only the author of a `^` on a new number type, and names a helper of the library. Move it to `library.md`, beside the form of a number type. Confidence: medium.
- **L19, "If another rule also refuses the function, walk gives that rule's message."** It changes no action. Confidence: medium.
- **L85, the last two sentences (R-1418).** The action, "Bind each element as `name: Type`", is already given. Keep the row number only. Confidence: medium to low, since a worker can be misled by the checker's acceptance.
- **L133, `nanoTime()`.** A single function's type, in a list of rules. It prevents one real mistake, so move it to `library.md` rather than cut it. Confidence: low.
- **L113, "Elsewhere it is a `ZZ`, not a numeral's default" and the sentence before it.** Needed only by the author of a numeral coercion, whom the passage already sends to `library.md`. Confidence: low to medium.

All other passages either changed my action in part 1 or stopped a guess from Java, Scala or Haskell.
