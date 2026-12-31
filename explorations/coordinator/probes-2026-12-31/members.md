<!-- Brief of a probe for the probe session, 31 December 2026: which methods a value has, asked once in the checker, the root of 20 open rows, with object expressions, which the checker and the code generator treat apart from declared objects. Read README.md in this folder first. -->

# Which methods does a value have?

Branch `probe/members`. Root 6 in `../../reviews/roots-2026-12-31/REPORT.md`.

## What goes wrong

`Members47` in `../../reviews/roots-2026-12-31/evidence/programs/`. `Lemon` is a `Citrus`, and a `Citrus` is a `Fruit`.

    trait Wide
      kind(x: Citrus) = "a citrus, by the trait"
    end
    object Narrow extends Wide
      override kind(x: Object) = "an object"
      kind(x: Fruit) = "a fruit"
    end
    Narrow.kind(Lemon)       compiled: refused as ambiguous     interpreter: "a fruit"

`Narrow` has replaced the trait's `kind`, so it has two methods of that name and not three. The checker still sees the third.

`programs/ObjectExpressionCalls.fss`, which the interpreter runs:

    s: Speaker = object extends Speaker
      word() = "hello"
      say() = word()
    end                      compiled: refused, 'Can't compile ObjectExpr'

## Why it matters

In half of these rows the checker sees a method that is gone, in the others it misses one that is there. Nearly all refuse a good program, and the interpreter would refuse them too, once it runs this checker. The unboxing gives a method a second entry, and each type that inherits the method has to pass both on. Whoever writes them must know every method that the type has.

## Where it is decided today

- By file and line: `../../reviews/roots-2026-12-31/evidence/places.md`, "What a type gives its values".
- An earlier list and a proposed cure, read and not tried: `../../reviews/architecture-debt-2026-12-22/evidence/checker.md`, findings 4 and 10. It is older than climb batch 46, which gave the code generator its one plan of a class's methods, `compiler/codegen/ClassPlan.java`.

**The rows.** A method that the type has replaced: R-694, R-1407, R-1513, R-1583, R-1655, R-1760, R-1817. One that the checker misses: R-77, R-78, R-367, R-1071, R-1072, R-1093, R-1852. One that is there only under a condition: R-773. Object expressions: R-375, R-597, R-1303, R-1312, R-1846.

R-1695, R-1809 and R-1820 are not yours: what a method hidden by its api does is settled, and a worker repairs it (`../../compile-ladder/plan-46/ask-720.md`, its last section). But from your answer one must be able to read which component a method comes from.

## What the team meant

- `Specification/basic/traits.tex`, "Method Declarations": what a trait declares, inherits, provides and overrides, and their note that an overridden declaration is "not accessible".
- `Papers/Variance/resolve.tex`, the judgement "Visible", and `Papers/Welterweight/fig-miscjudgments.tick`, "All visible methods".
- `Specification/basic/expressions/object.tex`. Their plan for object expressions stands in `scala_src/typechecker/AbstractMethodChecker.scala` over `checkObjectExpression`: "lift all object expressions to become top-level objects with generated names". They had written such a converter, `ObjectExpressionVisitor.java`, and deleted it with the Java type checker in `9e6082f875`.

## What is decided

- F-88 and F-442: what a type provides today, by the specification.
- P-60: what a `comprises` clause says of a value, and what the checker may take from it. P-151: a conditional extension.
- An object may have a method `x()` where it inherits a getter `x`. It then has no getter `x` (`../../reviews/items-707-708-2026-12-20.md`, section 2).
- P-210: what the team planned and noted themselves is ordinary work.

## What the probe has to show

1. One answer to "which methods does this type have", each with the type and the component that declares it, the static arguments at which the type has it, what it replaces, and the condition under which it is there. It holds for a trait, an object, an object expression, a type variable with its bounds, a union, an intersection, and `self`.
2. The checks, the calls and the code generator read this answer. The binding of names comes before types are known: the report says what it can share, and what not. Each reader that still lists methods by itself is named, with its reason.
3. The rule by which a call throws out a replaced method after the choice (`DeclarationChoice.decideByOverride`) is no longer needed, or the report says for which call it still is.
4. An object expression is checked and compiled as a declared object is, with the variables and static parameters around it, a mutable one too.
5. For each row: ended, or what it still lacks, seen by its program on both paths.
6. No other verdict changes, shown as in `takes.md`, 5 and 6.

## What would make the rung short

The methods and the object expressions are two rungs or more, and either can land without the other. If you cannot finish both, finish the methods. What every probe hands over stands in the README.
