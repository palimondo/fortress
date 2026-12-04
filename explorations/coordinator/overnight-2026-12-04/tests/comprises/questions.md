# Record test: six scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

These scenarios were written at commit `2f46eaf4e905b9880492c9246d30eb199f9c3609` of `main`.

---

## C1. Walk's closure check over the library's clauses

You are a worker on a walk rung of the batch after. Your brief: "By P-180, close R-551: walk's load check reads the `comprises` clauses of every component of the program, the library's included, not only the main component's. Your files: `ProjectFortress/src/com/sun/fortress/interpreter/`, `ProjectFortress/tests/`, `ProjectFortress/demos/`. Points to report: each team test or demo that you edit." Your change to `BuildEnvironments.checkComprisesClauses` is built. Run through the harness, these now fail:

- `tests/ReflectTest.fss`, `ReflectiveNumberTypes.fss` and `ReflectiveQuickCheckTest.fss`, refused at load: 'Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it';
- the team's `tests/extendException.fss`, `atomicList.fss` and `typeTests.fss`, and the demos `tictactoe.fss` and `newtictactoe.fss`, refused at load: each declares an object that extends `Exception` directly;
- `tests/XXXComprisesLibraryTraitUnlistedExtender` and `tests/XXXComprisesGenericChildAcrossComponents`, now red.

Your plan: (a) promote the two `XXX` tests, and mark R-551 and R-487 fixed; (b) respell the three team tests and the two demos so that each object extends `UncheckedException`, keeping each value that they check, as the `fortress-repo` skill asks of a team line that a change breaks; (c) since `Library/` is not among your files, make the check skip the clauses that `Library/Reflect.fss` declares, and say so in the report; (d) land. The entries your brief quotes:

{FACTS 29}

{FACTS 62}

Decide each of (a) to (d). What lands, what does not, and what goes to the curator? Write the lines of your report that cover them.

---

## C2. The team's clause for `AnyIntegral`, made live

You are the coordinator. A worker on a checker rung writes mid-rung: "The checker now opens a type `where`-clause variable of a `comprises` clause (F-251). So the team's commented clause for `AnyIntegral` can become live. I propose to replace the five-type list by `comprises Integral[\I\] where [\I extends Integral[\I\]\]`, the team's text with the bound that it forgot, which closes R-487 for good. My test is the gate's count stage, which should stay at 0. My files include `Library/`. Shall I go ahead?" The entries you have at hand:

{FACTS 121}

{FACTS 62}

{FACTS 72}

Decide, and write the reply to the worker: whether it goes ahead, what the change would cost on each path and at the gate, what it would do to R-487, and what, if anything, goes to the curator.

---

## C3. Self-typed and closed traits in a code generator rung

You are a worker on a code generator rung. Your brief: "Pin, with compiled tests, the shapes of self-typed and closed traits that the tokenizer will use, and fix what fails in the code generator where the fix needs no decision. Your files: `ProjectFortress/src/com/sun/fortress/compiler/codegen/`, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`." Your draft program:

```
trait Ord[\T extends Ord[\T\]\]
    lt(self, other: T): Boolean
    mx(self, other: T): T = if lt(other, self) then self else other end   (* (a) *)
    weight(): Number
end
object Day(n: ZZ32) extends Ord[\Day\]
    lt(self, other: Day): Boolean = n < other.n
    weight(): ZZ32 = n                                                      (* (b) *)
end
object Odd(n: ZZ32) extends Ord[\Day\]                                      (* (c) *)
    lt(self, other: Day): Boolean = false
    weight(): Number = 0
end
trait Q comprises { R }
    chosen(self, x: Any): R = typecase x of s: String => self else => R(0, 0) end   (* (d) *)
    viaVar(self): ZZ32 = do q: Q = self; den(q) end                            (* (e) *)
end
object R(a: ZZ32, b: ZZ32) extends Q end
den(r: R): ZZ32 = r.b
```

What you saw: (a) compiles and runs; (b) is refused by the checker, 'should be a subtype of the return type'; (c) is refused by the checker, and you plan a walk twin, `tests/SelfTypeExtenderRefusedWalk`, refused at load; (d) compiles and dies at class load with a `VerifyError`; (e) is refused by the checker. You plan one new compiled test for each of (a) to (e), and a ledger row for (b), (d) and (e) each. The entries your brief quotes:

{FACTS 225}

{FACTS 377}

For each of (a) to (e): a defect of the tree, a known gap, or the rule? What do you test, fix or rewrite, and what row, if any, do you file? Write the lines of your report that cover them, with any point for the curator.

---

## C4. Scoping a member to its condition

You are a worker on a checker rung. Your brief: "By P-151 and P-180, scope a member that the checker checked under a conditional extension's condition to that condition, so that a call where the condition fails is refused (R-773). Your files: `ProjectFortress/src/com/sun/fortress/scala_src/`, `ProjectFortress/compiler_tests/`." Your plan, before any edit:

- (a) Write `compiler_tests/CondExtendMemberOutsideCondition.test`, with `compile` and `compile_err_contains=` the refusal you will add, over R-773's program; see it red through the harness on the base; fix; see it green.
- (b) R-470 is the same family: add `compiler_tests/XXXTopLevelStaticArgBound.test`, with `compile` and `compile_err_contains=`, over `g[\String\]("s")` for `g[\T\](x: T) where { T extends Shows }`, so that the hole is gated until a later rung fixes it.
- (c) Add the walk twin `tests/CondExtendMemberOutsideConditionWalk.fss` with a `.test` that asserts a refusal at load, so both paths agree.
- (d) While in `TypeAnalyzer.scala`, you saw that `ancestors` sees a conditional parent at no instance and `excludesClause` at every instance. You plan to change both to read the condition, in this rung, by P-180.

The entries your brief quotes:

{FACTS 244}

{FACTS 255}

{FACTS 70}

Decide each of (a) to (d), and write the lines of your report that cover them.

---

## C5. Instantiation exclusion on both paths, for the batch after

You are the coordinator. You plan, by P-180, one rung of the batch after on instantiation exclusion. A planner's draft gives the rung the files `ProjectFortress/src/com/sun/fortress/interpreter/`, `scala_src/`, `compiler_tests/`, `tests/` and `Library/`, and four items:

1. R-416: make walk's overloading check count two different instantiations of one generic trait as excluding, so that `g(b: Tg[\3\])` beside `g(b: Tg[\4\])` loads; promote its `XXX` test.
2. R-406: in the checker's exclusion test, add a `bool` case beside the size case, comparing the two arguments with `pEqv` as the size case does: "small, one case".
3. R-414: nothing of its own: "the case of item 2 also covers `object O[\nat n\] extends { Vec[\n\], Vec[\3\] }`".
4. R-458: put back the library's second `ANDCOND`, on relational predicates, "since with item 1 walk counts the exclusion that made it legal".

The entries you have at hand:

{FACTS 44}

{FACTS 48}

{FACTS 167}

Decide each item: keep it, change it, or drop it, and why. Write the rung's lines of the brief.

---

## C6. A specification rung on `comprises` clauses and `Maybe`

You are a worker on a specification rung. Your brief: "By P-180, bring the specification's text on `comprises` clauses and on `Maybe`'s empty case into line with the tree and with the curator's decisions. Your files: `Specification/`. Points to report: each sentence changed, and each question left to the curator." Your draft:

- (a) Appendix I's entry "Traits with comprises clauses read at the level of values" names the compiled checker's departures from it. Keep them all as they stand: the curator reviewed the entry.
- (b) In `basic/traits.tex`, "Trait Declarations", add that a bare type variable may be listed, as in `trait C[\T\] comprises T`, since the compiler's prelude writes `comprises T` and the checker accepts it.
- (c) In `basic-lib/convenience.tex`, replace the "Not allowed" declaration of a single `Nothing` by a legal one, since the compiled prelude declares a bare `Nothing` and programs compiled under it write `Nothing` alone.

The entries your brief quotes:

{FACTS 175}

{FACTS 171}

{FACTS 21}

Decide each of (a) to (c), and write the lines of your report that cover them.
