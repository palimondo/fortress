<!-- The rows that climb batch 40's planner asks the coordinator to file, each in the row template's form with `?` in its number cell, each with its reproducer's run on 5591d372a1; the record cites them as draft rows D-1 and D-2 until they have numbers. -->

# Rows to file for climb batch 40

Each row below was run on `5591d372a1` in the planner's probe tree (`plan-40/probes/recheck/notes.md`, section 1), with the `fortress-repo` skill's setup lines and `FORTRESS_THREADS=1`. File each with `ledger.py add FILE --section TITLE`, the section named under it, and put its number in `coordinator/CLIMB-BATCH-40.md` where the record writes "draft row D-n".

## D-1: a `while` clause that binds crashes the checker

Section: `12. The compiled path: constructs, crashes and the switch-over`.

    | ? | against the one library the compiled checker crashes on a `while` clause that binds, 'NoSuchElementException: last of empty list' (`Misc.scala:544`), as `while i <- w.indexOf(' ') do ... end`, since the desugaring writes `while __whileCond(...) do end` with a `do` of no block; walk runs it | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/while.tex`, "While Loops" | explorations/compile-ladder/plan-40/probes/recheck/WhileBindCompiled.fss | plan-40 planner's probe | siblings: R-463. `ExprFactory.makeWhile(Span, Expr)` (`nodes_util/ExprFactory.java:1573-1577` at 5591d372a1) builds `makeDo(sp, Collections.<Block>emptyList())`, beside the team's comment 'empty Do may be naughty'; its callers are `PreTypeCheckDesugaringVisitor.forWhile` (`:360`) and `PreDisambiguationDesugaringVisitor` (`:413`); the checker's `SDo` case reads `fs.last` (`scala_src/typechecker/impls/Misc.scala:533-546`). Walk prints 'k 2 w ef'. An `if` that binds compiles and runs. The Fable C5's `load` meets it. |

The run, in `plan-40/probes/recheck/` copied to the tree's `tmp/p/`:

    bin/fortress WhileBindCompiled.fss                                  # k 2 w ef, rc 0
    FORTRESS_LIBRARY=one bin/fortress compile WhileBindCompiled.fss
    Exception in thread "main" java.util.NoSuchElementException: last of empty list
        at scala.collection.immutable.Nil$.last(List.scala:655)
        at com.sun.fortress.scala_src.typechecker.impls.Misc.checkExprMisc(Misc.scala:544)

## D-2: a generic object's own generic functional method dies compiled

Section: `12. The compiled path: constructs, crashes and the switch-over`.

    | ? | compiled, a generic object's own generic functional method dies at its call: `glue(a, b)` for `glue[\nat e\](self, b: Bx[\r,e\]): Bx[\p,e\]` in `object Bx[\nat p, nat r\]` gives 'NoSuchFieldError', and the same as `opr juxtaposition[\nat e\]` 'NoSuchMethodError'; walk prints 3 | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/traits.tex`, "Method Declarations" | explorations/compile-ladder/plan-40/probes/recheck/GenObjGenFn.fss | plan-40 planner's probe | siblings: R-564, R-594, R-565. At 5591d372a1 with `FORTRESS_LIBRARY=one`: 'NoSuchFieldError: Class GenObjGenFn⟦$glue⟦4⟧⟧$…Bx⟦p,r⟧… does not have member field …Bx⟦2,3⟧…'; `GenObjGenOpr.fss` dies 'NoSuchMethodError … $juxtaposition⟦4⟧ … the_function(Bx⟦2,3⟧, Bx⟦3,4⟧)'. The closure's class keeps the object's `p` and `r` unfilled. The Fable C5's `Blocks⟦p,r,c⟧` product (`lib/ArrayAlgebra.fss:62`) meets it. Not traced; R-564 is a trait's form. |

The runs, in the same folder:

    bin/fortress GenObjGenFn.fss                                        # v 3, rc 0
    FORTRESS_LIBRARY=one bin/fortress compile GenObjGenFn.fss           # rc 0
    FORTRESS_LIBRARY=one bin/fortress run GenObjGenFn
    Caused by: java.lang.NoSuchFieldError: Class GenObjGenFn?$glue?4??$\=?Arrow?Tuple?GenObjGenFn\%Bx?p,r?,GenObjGenFn\%Bx?r,e??,GenObjGenFn\%Bx?p,e?? does not have member field '\=Arrow?Tuple?GenObjGenFn\%Bx?2,3?,GenObjGenFn\%Bx?3,4??,GenObjGenFn\%Bx?2,4?? ?'
    bin/fortress GenObjGenOpr.fss                                       # v 3, rc 0
    FORTRESS_LIBRARY=one bin/fortress run GenObjGenOpr                  # after its compile, rc 0
    Caused by: java.lang.NoSuchMethodError: 'GenObjGenOpr$Bx?2,4? GenObjGenOpr?$juxtaposition?4??$\=?Arrow?Tuple?GenObjGenOpr\%Bx?p,r?,GenObjGenOpr\%Bx?r,e??,GenObjGenOpr\%Bx?p,e??.the_function(GenObjGenOpr$Bx?2,3?, GenObjGenOpr$Bx?3,4?)'

## Notes, where they fit

`ledger.py note N TEXT --check` on the ledger of `e62bfbded2`: R-448 and R-1279 have 12 and 14 characters left in their notes, so neither takes one; the rungs that close them carry their new forms in their tests. Two fit:

- R-1352 (68 left): `Met by the Fable C5's lines() (plan-40 planner's probe).`
- R-564 (359 left): `Its object form is draft D-2 of climb batch 40's record: a generic object's own generic functional method dies alike (plan-40 planner's probe, GenObjGenFn.fss).` Write the row's number for D-2 once filed.

Probe A's draft D1 (a generic method redeclared under another name for its size) needs no row: it does not reproduce on `5591d372a1` (`plan-40/probes/recheck/notes.md`, section 3).
