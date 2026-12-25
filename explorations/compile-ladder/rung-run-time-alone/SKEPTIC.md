<!-- Rung R of climb batch 46, the run time without the compiler and a result whose type is a union or an intersection: what the skeptic attacked, two faults mended, two rows added, and what the merged tree shows. -->

# The skeptic's report on rung R

Judged: `59982a9824`. Verdict: **approved**, with the repairs below. No judge is needed.

| Commit | What |
|---|---|
| `01b7a61a64` | mend: at run time a union lies below each type that its types lie below |
| `3127634e5c` | mend: the type of a chosen declaration keeps an intersection with `Any` |
| `74f62640a9` | two rows with their expected failures, and the record after the mends |

## What I attacked

Some 60 programs of my own, on the rung's build, on the base build (`old-fortress.sh`), and under walk; most of them against both libraries, at one thread and at four. Each asks for a union or an intersection that names a static parameter, at an instance that keeps it and at one that makes it smaller:

- as the result of a function, a method, a method inherited by two ways or narrowed by an override, a getter, a subscript, an operator, a functional method, an overloaded declaration, a function expression, a local variable, a field;
- from an `if` of two and of three arms, a `case`, a `typecase`, a `try` with a `catch`, a `label` with an `exit`, an `atomic` block, `self` in a self-typed trait and in one with a `comprises` clause;
- as a parameter's type: a generic function and a generic object at a union, with inherited, functional and overridden methods, a mutable variable and field with `atomic`, a pair, an arrow and a composition of arrows;
- where the static parameter is a tuple, `()`, an arrow, an operator, a size;
- in a closure in such a method, and in a `typecase` on such a value, also at a clause of the static parameter itself;
- against the one library in a list comprehension, a `SUM`, a varargs call and ranges.

What stops at a known row: three types in a union (R-1472), a call of a method on a union (R-367), a method of a parameter's bound on a clause's name (R-1072), an arrow at an intersection (R-559).

**The run time.** I logged the classes that four runs load, a program that ends in an uncaught exception among them, against both libraries: none of `nodes`, `scala_src`, `compiler` (but `runtimeValues`), `nodes_util`, `interpreter` or Scala. A missing program is reported as before. `asExprString`, whose quoting moved to `Useful`, prints the same text under walk on the old code and the new, and compiled.

## Findings

**1. A call asked by a union's descriptor ran the wrong declaration, in silence.** Mended. `to(f: ZZ32 -> Shape)` beside `to(f: Any)`, called with `fn (n: ZZ32) => if b then Circle else Square end` held as an `Any`:

    the base:     java.lang.VerifyError: Bad return type ... UnionBelow$\=fn@19...apply
    the worker's: FAIL:  Any =/= Shape; a function's result
    walk, and now: PASS

`Shape$RTTIc.runtimeSupertypeOf` asked whether the Java class of a union's descriptor is a `Shape`. So a union was below no type, nor below itself: `alike[\X\](a: Cell[\X\], b: Cell[\X\])` did not take two cells of one union. Where the result has a declared type, as in `fn (n: ZZ32): Y => y` at a union, the base answers wrong in silence too. The rule is "The union of a set of types $S$ is a supertype of every type $T \in S$", and the converse for a type above them all (`Specification/basic/types-vals-vars.tex`, "Intersection and Union Types"). `RTTI.runtimeSupertypeOf` asks each of `unionMembers()`, which `src/Union.java` answers. The row R-1472 needs the same method for a union of three. Test: `compiler_tests/UnionBelow`; the worker's code fails its first assertion.

**2. A method whose undeclared result is a clause's name was not found at `Any`, and a generic one at no type.** Mended; it was the worker's NEW-R-4, for an inherited method alone. The pass over the checked tree, `TypeNormalizer`, makes `AND(Shape,Any)` a `Shape`, also in the type of the chosen declaration, by which the code generator names the JVM's method:

    java.lang.NoSuchMethodError: 'IntersectionResultAtAny$Shape IntersectionResultAtAny$AtAny.shape(fortress.AnyType$Any)'
    java.lang.NoSuchMethodError: '... SkAnyGenM2$Ob.either☝✖Arrow⟦Any,Shape⟧(long, java.lang.String)'     (either[\Y\](y: Y), at Square)

A generic method's finder is named with its own parameters at their bounds, so without a bound it was found at no type. The types in an `Overloading`, and a reference's own, keep the intersection now. A static argument within them is still reduced. The generic method finds its finder, and then dies as each generic function with such a result does, since an arrow at an intersection has no descriptor: that is R-559, and `XXXIntersectionResultGeneric` records it. Test: `compiler_tests/IntersectionResultAtAny`, promoted from the worker's expected failure and widened by an object's own method, a function and an operator of an `Any`.

**3. An object of a generic type at such a union is of another JVM class than one at the type that the union is equal to.** Not mended: R-1831, `XXXUnionStaticArgument`. `Cell(if b then x else "none" end)` for `x: T`, at `String`, is a `Cell⟦Union⟦String,String⟧⟧`, so `kind(c: Cell[\String\])` does not take it and `kind(c: Any)` runs. **Here a loud failure has become a quiet value**: the base dies, `NoSuchMethodError: ... Cell⟦Union⟦String,String⟧⟧ ... apply`. The specification gives one answer: there is "a type denoting a unique union of those types", equal to `String` here. The fault is older than the rung in one form, which the base runs with the same wrong answer: two cells made outside a generic, one of `if yes() then one() else str() end` and one of its arms exchanged, are of two classes. What it needs is one spelling for each union within a static argument: reduced by what lies below what, where stamping puts the arguments in, and in the order that the code generator uses. That decides the names of classes in the loader, the generator, the class check and piece F's headers, and is larger than a mend here. The team's own comment stands at the place, in `Union.RTTIc.factory`: "Is this where we canonicalize?". It belongs to the small rung that follows for R-559 and R-1472.

**4. A `case` whose arms are of a type parameter and of another type crashes the checker,** 'T is not in the kind env', in a generic function. Not of this rung, and so on the base: R-1480, `XXXCaseArmTypes`. The desugarer has the `if` that it makes checked again by a checker that knows none of the function's static parameters.

## The questions

- **Is the patch as it is?** `git diff 595ec192c3 937cdfc6fe` over `ProjectFortress`, `Library`, the configuration and the tools prints nothing.
- **Did the test come first?** Yes, for the patch (the base's `VerifyError` and 'Unable to read serialized data') and for the mend (`UnionAtInstance` stops in the tree's check), each after a line `Expected failure:`.
- **Do the tests say what the specification says?** Each case of `UnionAtInstance` and `UnionTypeValue` follows from the union of the arms' types and from the equality of a union with a named type; walk agrees on each.
- **Is it complete?** After the two mends, but for R-1830, R-1831 and the two rows that the section leaves. The report names them.
- **Is it the smallest change?** Yes. The two walks over a result's type are linear in the type and are made once for each candidate or call (P-212 is not reached).
- **Is the record true?** The three citations of the specification and the history of `SignatureParser.java` are as cited. Corrected: the row NEW-R-4, the limits of F-672, R-559's fourth route. New: the sentence on a union's descriptor in F-672.
- **The checker's count and time.** Nobody times in this batch. `OneLibraryComponents` passes after my last edit, so the checker still accepts the fourteen components.

## The runs, on the code of `3127634e5c`

    near tests, both prelude and one library: OK (457, 9, 9, 33 and 216 tests)
    my programs at four threads: prelude OK (64 tests); one library 66 of 68, the other two one program that stops at R-367
    RunTimeAloneJUTest 3, StampingJUTest 6, CompiledNameJUTest 7, TreeCheckJUTest 20, RTTIsizeJUTest 6, StackMapJoinJUTest 2, KeptChoiceJUTest 7: no failure
    test_link_check.py: OK; the class check on both libraries' caches: new: none
    both libraries compiled with the worker's TypeNormalizer and with mine (jarcmp.py): 24 and 35 jars and class files, none differs

The 457 are the worker's 163 files of `compiler_tests` and 122 more, whose names speak of an arrow, a dispatch, a closure, a `typecase`, a union or an intersection.

## For the gather

I built the merged tree: `3442966af2` with the branch's changes after `937cdfc6fe`. One file has a conflict, `CodeGen.java`, at the three calls of `castAnswer`: C's text stands whole, and `castAnswer` goes, as the worker says. My two mends apply without one. On that tree: the rung's tests, the expected failures among them, `OK (25 tests)` and `OK (2 tests)`; my programs, `OK (64 tests)`; `TreeCheckJUTest` 20 and `RunTimeAloneJUTest` 3.
