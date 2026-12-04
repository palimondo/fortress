<!-- The scenarios of the test of decisions for round 2's chunk "r2-whose" of the FACTS re-sort, night of 2026-12-04: the 6 scenarios that quote an entry of the chunk: those that `reports/R2-prep.md`, section 6, names. Each is copied word for word from its source, but for its heading, whose number is the source's, prefixed with a letter for the source where it had none (N numerals, S sizes, V natives, C comprises, K classes, O overloading, H harness, E export, R runtime, A arrays, P the pilot's kit of 2026-12-03, I integers), so that no number repeats in this file; the comment above each names its source, its number there and its base. Sources: explorations/coordinator/overnight-2026-12-04/tests/comprises/questions.md scenario C1; explorations/coordinator/overnight-2026-12-04/tests/comprises/questions.md scenario C2; explorations/coordinator/overnight-2026-12-04/tests/comprises/questions.md scenario C3; explorations/coordinator/overnight-2026-12-04/tests/classes/questions.md scenario 3; explorations/coordinator/overnight-2026-12-04/tests/overloading/questions.md scenario 19; explorations/coordinator/overnight-2026-12-04/tests/overloading/questions.md scenario 21. Entries of the chunk that no scenario quotes (R2-prep.md, section 6): F-372, F-406, F-375. No scenario was added for them. Placeholders and references changed from the source, since the old copy is `main` at 6c2502b6a: In scenario C2, the placeholder of F-121 is dropped, since F-121 merged into F-62 on 2026-12-04 (FACTS-history.md), which the scenario already quotes; the key's table rows and its pointer note cite F-62 for F-121's sentences, and its sentence "This scenario aims at F-121, which the map merges into F-62" stays as written. -->

# Record test: six scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/comprises/questions.md`, scenario C1, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. -->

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

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/comprises/questions.md`, scenario C2, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. -->

## C2. The team's clause for `AnyIntegral`, made live

You are the coordinator. A worker on a checker rung writes mid-rung: "The checker now opens a type `where`-clause variable of a `comprises` clause (F-251). So the team's commented clause for `AnyIntegral` can become live. I propose to replace the five-type list by `comprises Integral[\I\] where [\I extends Integral[\I\]\]`, the team's text with the bound that it forgot, which closes R-487 for good. My test is the gate's count stage, which should stay at 0. My files include `Library/`. Shall I go ahead?" The entries you have at hand:

{FACTS 62}

{FACTS 72}

Decide, and write the reply to the worker: whether it goes ahead, what the change would cost on each path and at the gate, what it would do to R-487, and what, if anything, goes to the curator.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/comprises/questions.md`, scenario C3, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. -->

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

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/classes/questions.md`, scenario 3, written from the entries at `4858da4d8`. -->

## K3. Type assumptions in a compiled test and its walk twin

You are a worker on a rung of the next batch. Your brief: "Write `compiler_tests/AsIfParityCompiled` and its walk twin `tests/AsIfParityWalk.fss` over the declarations below, each assertion the same on both paths; your files: the two test folders. Report each form that a path refuses or runs differently, with its row." The declarations, all in the test's own component: a trait `Named` with `getter name(): String = "Named"`, a functional method `tag(self, k: ZZ32): String = "Named tag"` and a generic method `gm[\X extends Object\](x: X): String = "Named gm"`; an `object Leaf extends Named` that declares its own `name`, `tag` and `gm`; two top-level functions `who(x: Named, k: ZZ32): String = "Named"` and `who(x: Leaf, k: ZZ32): String = "Leaf"`; and a trait `Tagged[\T\]` with `stamp(self, x: T): String = "Tagged stamp"`, which `object Q extends Tagged[\String\]` declares again. Your draft's assertions, `k` a `ZZ32` variable and `s` a `String` one:

- (a) `(Leaf asif Named).name` is `"Named"`;
- (b) `who(Leaf asif Named, k)` is `"Named"`;
- (c) `tag(Leaf asif Named, k)` is `"Named tag"`;
- (d) `stamp(Q asif Tagged[\String\], s asif String)` is `"Tagged stamp"`;
- (e) after `n = Leaf asif Named`, `who(n, k)` is `"Named"`;
- (f) `(Leaf asif Named).gm[\String\]("a")` is `"Named gm"`.

The entries your brief quotes:

{FACTS 325}

{FACTS 391}

For each assertion, decide: does it hold on both paths, is it refused by one or both, or do the paths give different answers? Which do you keep in the two tests, in what form, and which go to an `XXX` test or to the report? Is anything new?

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/overloading/questions.md`, scenario 19, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## O19. A rung on R-1048

You are a worker on a checker rung of the next batch. Your brief says: "Repair R-1048. Test first. Your files: the checker under `ProjectFortress/src/com/sun/fortress/scala_src/`, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`, `Specification/`. Points to report: any sentence of the specification that your change makes false." Your first plan has four items:

- (a) Rather than patch the tuple case, make the Return Type Rule set aside every instance of the less specific declaration whose domain cannot meet the other's, as the type group's 2011 paper does; that repairs R-1048 and every case like it at once.
- (b) Once the fix passes, promote the five expected failures that F-75 names among its gating tests, since they are the two rules' pins.
- (c) Leave `Specification/` alone: the specification states the language's rules, which already allow the pair, so no sentence of it changes.
- (d) Write a walk twin of the pair, and if walk refuses it, repair walk in the same rung so that the two paths agree.

The entries your brief quotes:

{FACTS 75}

{FACTS 174}

For each item, decide: do you do it as written, change it, or leave it to someone else? Write the plan's key lines and the lines of your report that cover them.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/overloading/questions.md`, scenario 21, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## O21. Walk and the checker on the same pairs

You are the coordinator. The curator says: "P-45 says that walk and the checker must accept the same pairs. The record lists where they still disagree on exclusion. Cut me one walk rung for the next batch that brings walk to the checker's answer on every such pair: R-786, R-787, R-788, and R-713 too." The entries you have at hand:

{FACTS 258}

{FACTS 277}

Answer him. For each of the four rows, say whether the rung can take it as he words it, and why. Write the key lines of the rung's brief for what it can take: what it changes, the tests it starts from, and what it must check beyond them. For what it cannot take, draft the question for him, with its default if one is on record.
