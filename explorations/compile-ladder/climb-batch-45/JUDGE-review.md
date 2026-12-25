<!-- The judge's ruling on climb batch 45's merged tree, sent by the review: a compiled join of tuples dies where one result is a tuple's value of a narrower type, because the checker writes the join's type on the block around it and the code generator then sees nothing to cast; and one expected failure passes. Decision: repair. With the numbered repair, the cases of the test, and which steps of the gate run again. -->

# Climb batch 45: the judge's ruling for the review

Decision: **repair**, on tree `aa1662899e`. Both findings hold. The first needs one helper and two lines of `Functionals.joinInto`, one line more than the review found. The second is a renamed test and a closed row. I built nothing. I ran small programs of my own on this tree and on the base's code, in private caches folders.

## What is the case

**1. The join of tuples is a regression, and the fault is the checker's.** `joinInto` gives a join its type `d`, and writes `d` as the type of every block on the way to a result (`Functionals.scala:1617-1620`). A result that is already of a type below `d` stays as it is (`:1689`). So the block around `p: (Disc, ZZ32)` says `(Shape, ZZ32)`, and its value is a `ConcreteTuple[Disc, ZZ32]`, which implements the interface of its own type alone. Everywhere else a block has the type of its last expression, and rung U's `castResult` relies on that (`CodeGen.java:9690`). Here it compares `d` with `d`, and writes no cast.

Eighteen programs, each with one form of `if x = 1 then p else (s, 2) end`, for `p: (Disc, ZZ32)` and `s: Shape`:

| form | this tree | with `(p asif (Shape, ZZ32))` in `p`'s place |
|---|---|---|
| two names; an assignment to two variables; two names after a local declaration in the arm; an argument of `fst[\S, T\](q: (S, T))`, of `Cell[\T\](v: T)`, of `idt[\T\](q: T)`, of `two(q: (Shape, ZZ32))` and of `twoB(a: Shape, n: ZZ32)`; a `typecase`; a `try` whose `catch` gives `p`; an `atomic` around the `if`, and one around `p` | die, `IncompatibleClassChangeError` | right |
| one name; the second of two arguments at one type parameter; a `label` whose exit gives `p`; a pair in a pair; a `case`; a function's result without a declared type | right, since something after the join casts | right |

The right-hand column is one program with all eighteen. It gives walk's answers on the prelude and on the one library, and the same form does so in a generic function, in a generic object's method and in the arms of a tuple, at four threads.

**A second line has the same fault.** `joinInto` takes a value that an inner join coerced out of that coercion, and hands the bare value on (`:1687`, `numeralInto`, which returns a value of a type below `d` as it is). For `p: (Disc, ZZ32)`, `r: (Disc, ZZ64)` and `t: (Shape, Any)`:

    (a, n) = if x < 3 then (if x = 1 then p else r end) elif x = 3 then t else (s, 2) end
    this tree:  Class \=ConcreteTuple[Disc, FZZ32] does not implement the requested interface \=Tuple[Shape, ...]
    the base:   Class \=ConcreteTuple[Disc, FZZ64] does not implement ...
    walk:       disc ZZ32 7, disc ZZ64 11, sq ZZ32 13, sq ZZ32 2

The class that dies is `p`'s own here and the coerced one on the base, so the value went through `:1687`. A repair of `:1689` alone leaves it dying. With `asif (Shape, Any)` at `p` and at `r` the program gives walk's answers on both libraries.

**2. R-1084 is repaired.** The gate's `testFast` has the one red line `XXXArrowCoercionThunk ... Did not see expected failure`. The program asserts both values itself. Since `374bc8ac3d`, `addParams` binds a parameter of type `()` to a local (`CodeGen.java:4446-4452`), and the wrapper of the arrow coercion has one such parameter, which it reads.

## What each side had right

- **The review:** both findings, the cause, that the generic calls die on rung T's tree too, that taking back the gather's line mends nothing of them, and the way of the repair. It named one place; there are two.
- **Rung T and the gather:** the join has the type that holds the others. An `if` has the union of its blocks' types (`Specification/basic/expressions/if.tex:66`), and tuple types are covariant (`basic/types-vals-vars.tex:330-334`). `0918afe9d4` stays. Its reason, that rung U casts each arm, holds once the arms say what they hold.
- **Rung U:** `castResult` is right as it is. No line of `CodeGen.java` changes.
- **Not taken:** to give each block the type of its value, and leave the cast to `castResult`. It would mend an `if`, a `try`, a `label` and a body, and not a `typecase`, since `forTypecase` calls no `castResult`, and that function is another session's at this moment.
- **Not taken:** arrow types in the helper. `joinInto` is entered only where a result is a numeral or a tuple with one, and neither converts into an arrow type, so no arrow type comes there. A function inside a written tuple is cast where the tuple is made.

A type assumption is the value of its expression at the given type (`basic/expressions/type-annotation.tex`, "Type Assumption"). Its other rule, that it fixes the call whose argument it is, does not come in: `joinInto` puts it at the end of a block or as an exit's value, never as an argument.

## The repair

1. **Build only after the gate has ended,** its demos included (`batch-roles/main-tree.md`).
2. **The test first.** In `ProjectFortress/compiler_tests/TupleBranchesWiderBesideNumeral.fss` add the cases below, each a function and an `assert` with walk's value, and say in the program's first comment that a tuple's value may stand beside a written tuple. Run it under walk: it passes. See it fail compiled, 'IncompatibleClassChangeError', then mend.
   - `p: (Disc, ZZ32)` beside `(s, 2)`, with the value's branch and the written one: bound to two names; an assignment `(a, n) := ...`; two names, with `r = p; r` in the arm; `firstOf(...)`; an object `Cell[\T\](v: T)` and a function `idt[\T\](q: T): T`, each read back through a parameter of type `Any` by a `typecase` at `(Shape, ZZ32)`; at `(q: (Shape, ZZ32))` and at `(a: Shape, n: ZZ32)`; out of a `typecase`, of a `try` whose `catch` gives `p`, of a `label` whose `exit` gives `p`, of `atomic if ... end`, and with `atomic do p end` as the arm.
   - The program of the second line above, all four of its values.
   - In a generic function, `p: (T, ZZ32)` for `T extends Shape`; in a method of `Box[\T\](t: T)`, `p: (Disc, (T, ZZ32))` beside `(s, (t, 2))`.
3. **One helper beside `joinInto`** (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1607`):

       /**
        * A result of a join at the join's type d: itself, or, where d is a tuple type and
        * its own type is another, a type assumption. The block around it gets the type d,
        * and a tuple is of the class of its own type alone, so it is cast where it stands.
        */
       private def heldAt(x: Expr, d: Type): Expr = d match {
         case STupleType(_, _, None, Nil) if !getType(x).exists(sameType(_, d)) =>
           SAsIfExpr(SExprInfo(NU.getSpan(x), true, Some(d)), x, d)
         case _ => x
       }

   Use it at the two places, and nowhere else: `:1687`, `numeralInto(c.getArg, into).map(heldAt(_, into))`, and `:1689`, `Some(heldAt(x, d))`. Set the comments of the two cases and of `joinInto` right. `numeralInto` itself stays, so nothing changes for a numeral.
4. **Leave** `CodeGen.java`, `Functionals.oneType` and `meetingByPosition` as they are.
5. **Show that the libraries stay the same.** After `ant compileAll`, run `explorations/coordinator/tools/library-build.sh`, then:

       python3 -I explorations/coordinator/tools/library-same.py prelude=tmp/gate-batch-45/from-nothing/prelude,default_repository/caches one=tmp/gate-batch-45/from-nothing/one,default_repository/caches-one

   I expect no difference: where a join in the fourteen components has a written tuple with a numeral, as `simplest` and the sign of a numeral's text in `Library/FortressLibrary.fss:664-680` and `:5218-5243`, its other results are written tuples too. If a class differs, name the method and why the new code is right, and return `from-nothing`, `distance` and `microgpt-compiled` in your own `gateAgain`.
6. **Promote R-1084's test,** in a commit of its own. `git mv` `compiler_tests/XXXArrowCoercionThunk.fss` and `.test` to `ArrowCoercionThunk`; the component's name; in the `.test`, a comment that says what the program shows, `tests=ArrowCoercionThunk`, `link`, `run`, `run_out_contains=PASS`; `git rm` `ArrowCoercionThunkLink.test`. The number of tests stays: a link and a run before, a link and a run after. Then `explorations/coordinator/tools/ledger.py close 1084 --commit 374bc8ac3d --test compiler_tests/ArrowCoercionThunk.test`, after that commit, since the repair of the code is on `main` already.
7. **Run,** after the last edit of code:
   - `junit.sh` over the tests of `compiler_tests/` whose names hold `TupleBranches`, `NumeralTuple`, `NumeralJoin`, `TypecaseTuple`, `TypecaseClauseCoerced`, `TypecaseSelectorNumeral`, `LabelNumeral`, `ResultAtSubtype`, `ArrowCoercion` or `AsIf`, and over those of `one_library_tests/` that hold `Pair` or `Tuple`;
   - your program of step 2 once more linked and run with `FORTRESS_LIBRARY=one`;
   - of the gate's step 7 the one program that holds a written tuple with a numeral among a join's results: `explorations/coordinator/tools/suite-compiled/run.sh <a list of your own with the line of tests/NumeralJoinNarrowestWalk.fss> - tmp/repair-review/suite tmp/repair-review/suite-out`;
   - `explorations/coordinator/tools/after-repair/stages-fit.sh`, which says FITS for both stages today.

   The checker's time needs no measurement: the new question is one comparison of two types, at a tuple's value among the results of such a join.
8. **The record.** `REPAIR-review.md`. In `RECORD.md`, "The review's corrections", what each of the two became, with its commit; R-1715, R-1766 and T.point.1 then stand as they are written. F-380 stands too. F-640 says who casts: add that a tuple's value among the results that `Functionals.joinInto` converts is held at the join's type by a type assumption, `heldAt`, since `castResult` reads the block's type, which is the join's there. No sentence of the specification changes. PLAN stays with the coordinator, whom `RECORD.md:286` tells of R-1084's two lines.

No line of a test that the batch respelled (the review's `respelled`) is touched or restored.

## What runs again

`testFast` holds the compiled tests of both libraries and the red line, so it runs again. So does `count-run`, the check of the checker over the one library. The rest stands:

- `testSystem`, `testSpecData`, `demos`: walk runs no code of the static checker. Outside `scala_src/typechecker/`, only `compiler/StaticChecker.java` and `compiler/Desugarer.java` import it.
- `atomic`: none of its 24 programs has a written tuple with a numeral among the results of a join.
- `suite-compiled`: one program of its list has, `tests/NumeralJoinNarrowestWalk.fss`, and the repair runs it (step 7).
- `distance`: the checker accepts what it accepted, at the same types, since both lines still answer in the same cases; `count-run` checks the same components, and neither of the distance's shadow edits is in this file.
- `from-nothing`: the repair emptied the caches, so both of its builds would be from nothing, and the new code is a function of the tree alone, with no kept state and no order of a set. Step 5 compares the libraries.
- `microgpt-compiled`: none of the sources of the three programs has the form, and step 5 shows that their library stays the same.

How I looked: a scan of the programs' text for a tuple with a numeral that ends a branch, a clause or a block, over the list of step 7, the atomic programs, the sources of microGPT and both libraries.

## The programs

The forms stand in one program, `f` a function for each line of the table, called with `x` 1 and 2:

    trait Shape
        say(): String
    end
    object Disc extends Shape
        say(): String = "disc"
    end
    object Sq extends Shape
        say(): String = "sq"
    end
    names(x: ZZ32, p: (Disc, ZZ32), s: Shape): String = do
        (a, n) = if x = 1 then p else (s, 2) end
        a.say() || " " || n
    end

The runs: this tree's `bin/fortress link P.fss` and `run P`, with and without `FORTRESS_LIBRARY=one`, `bin/fortress P.fss` for walk, and `old-fortress.sh /home/user/fortress-base45 <a caches folder of my own>` for the base.
