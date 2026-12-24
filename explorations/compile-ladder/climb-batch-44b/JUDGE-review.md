<!-- The judge's ruling on climb batch 44b's merged tree, sent by the review: rung G's calls on a value of a type variable refuse valid programs, because the code generator reads a type's members without the bounds that the type's own clauses give. Decision: repair. With the numbered repair, two test programs, and one older defect found beside it. -->

# Climb batch 44b: the judge's ruling for the review

Decision: **repair**, on tree `5bbb64c908`. Both findings of the review hold. They have one cause, and the repair is small. I built nothing. I ran the review's programs of both findings and a few of my own, on the base's code and on this tree's, in private caches folders.

## What is the case

**The refusals are a regression, and the code is wrong, not the test.** Since rung G's `211f87a304`, a dotted call on a value of a type variable goes to the variable's bound that has the method (`CodeGen.java:8893`, `typeVariableMethodOwner`, `:9191`). That is right: before, the code generator guessed. But it looks for the bound in an analyzer that does not hold every bound that the checker held. The checker checks each member of a trait or object with the type's `where` clause and with the conditions of its conditional `extends` entries (`Decls.scala:97`, `:144`, `KindEnv.withExtendsConditions`; F-255). The code generator loses bounds at two places:

1. **At the type.** It makes the analyzer for a type's members from the header's `where` clause alone: `CodeGen.java:3207` for an object, `:7376` for a trait's class, `:7359` for a trait's interface, `:578` for the functional methods that a type inherits. The conditions are missing. This is the gate's red line: the link and the run of `one_library_tests/CondExtendInheritedMember`.
2. **At a generic method's body.** `convertGenericMethodToClosureDecl` (`:4003-4005`) puts the type's static parameters beside the method's own, and `:3866` declares them all anew at the header's bounds. That hides the bounds that the analyzer around it held, also those of a plain `where` clause.

The program `TypeClauseBoundMemberCall` below holds the forms. Without its two calls of `more`, the base printed `PASS`. This tree refuses it: 'Can't find the owner of area among the conjuncts of AND(Object)'. Walk prints `PASS`, and so does this tree when the program writes the bound on the static parameter itself. So the bound is all that is missing.

**Both places were wrong before rung G, and the old code failed there too.** On the base's code:

- A call of a generic method of the bound was refused at both places, 'Can't find the owner of more among the conjuncts of AND(Object)': `x.more[\String\]("a")` in `ogen` below, in a type with a conditional parent, and `x.more[\U\](y)` in a generic method of a type with a `where` clause, as `tgen`. Those calls already went to the bound.
- An overload of a method of a conditional parent never ends. `CondParentOverload` below dies with `StackOverflowError` in `Seq`'s `low`, on the base and on this tree, under either library. With the bound written on the static parameter it prints `PASS`. The code generator writes the type's dispatch methods with the analyzer of place 1, in which the type does not lie below its conditional parent.

So the conditions belong in the analyzer of place 1 itself, and not only into the bodies: the same change mends the regression and the overflow.

## What each side had right

- **The review:** both findings, the cause, the four lines, and that the same analyzer decides the dispatch methods. For a generic method's body it asks to add the type's clauses once more. It is simpler not to declare the type's static parameters again: the analyzer around the body holds them with their bounds, as `whereClauseBodyCodeGen` (`:4353-4355`) uses it for a method without static parameters.
- **Rung G and its skeptic:** the rule that a call goes to the bound that has the method. It stays. No guess comes back where no bound is found: that refusal showed the missing bounds.
- **The gather,** in `f69391cc7b`: the bounds are those that the checker read. It mended one member, the lifted coercion.
- No finding asks to change a test. `CondExtendInheritedMember` stays as it is, and this ruling touches no line of the review's list `respelled`.

## The repair

1. **Build only after the gate has ended.** While it runs, nobody builds in this tree (`batch-roles/main-tree.md`).
2. **Tests first.** Put the two programs below into `ProjectFortress/compiler_tests/`, each with a `.test` of `link`, `run` and `run_out_contains=PASS`, as `one_library_tests/CondExtendInheritedMember.test` has it. See them fail on this tree: the first at the link, 'Can't find the owner of area', the second at the run, `StackOverflowError`. The one library's side is held by `CondExtendInheritedMember`.
3. **One analyzer for a type's members.** In `STypesUtil.scala`, beside `analyzerInside` (`:535`), add a function that takes a trait's or object's header and an analyzer, and gives the analyzer extended by the header's static parameters and by `KindEnv.withExtendsConditions(where clause, extends clause)`, as `OverloadingChecker.memberWhere` reads them (`OverloadingChecker.scala:708`). Use it at `CodeGen.java:578`, `:3207`, `:7359` and `:7376`. All four, since they answer one question: `:7359` declares in the interface what the class of `:7376` holds, and `:578` asks what `dumpOverloadedMethodChaining` asks at `:1965`.
4. **A generic method's body does not declare the type's static parameters again.** Where `GenericMethodBodyMakerFnDecl` makes the body of a method (`generateGenericMethod`, `:3969`, where `selfType` is given), extend `cg.typeAnalyzer` by the closure's added first parameter and the method's own static parameters alone, with the method's own `where` clause. For a function and a lifted coercion, `analyzerInside` at `:3866` stays. Leave the `FnDecl` of `convertGenericMethodToClosureDecl` as it is: the names of the closure's class and of its finder come from it (`:3967-3973`, `:4753`).
5. **No fallback** in `typeVariableMethodOwner` or `intersectionMethodOwner`.
6. **Show that the libraries stay the same.** After `ant compileAll`, run `explorations/coordinator/tools/library-build.sh`, then compare with what the gate made from nothing out of this tree's code, before a new gate writes over it:

        python3 -I explorations/coordinator/tools/library-same.py prelude=tmp/gate-batch-44b/from-nothing/prelude,default_repository/caches one=tmp/gate-batch-44b/from-nothing/one,default_repository/caches-one

   I expect no difference. Of the fourteen components only `List` has a conditional entry (`Library/List.fss:104-105`), and it declares its own `=`. If a class differs, name the method and show why the new one is right. If you cannot, commit nothing of steps 3 and 4, and report it.
7. **Run:** the two new tests; `CondExtendInheritedMember`; the tests of `compiler_tests/` whose names hold `CondExtend`, `ConditionalParent`, `ConditionalExtension` or `ComprisesWhere`, and `AccessorTypeWhereBound` and `TypeVariableReceiverGenericMethod`; `tests/WhereBoundCoercionWalk` compiled, as step 7 runs it. Then `explorations/coordinator/tools/after-repair/stages-fit.sh`. The whole gate runs after you.
8. **Record the neighbour that stays,** as `tests-writing.md`, "How a defect is recorded", says: an expected failure in `compiler_tests/` from the program `JLater` below, a row, and its number in PLAN, phase 4, on the code generator's line. Do not repair it here.
9. **The record.** `REPAIR-review.md`; `RECORD.md`, the repair's commits and the new row. F-255: 'the code generator's analyzer reads the parent at every instance' is what it does outside the type alone; inside, it now reads the members under the conditions, as the checker does. F-392: the bounds include those of the type's own clauses. Then the lines of `CodeGen.java` and `STypesUtil.scala` that FACTS cites, where they moved, through `record.py set`.

## Found beside it, older than the batch

**Settled fix, for the next batch: compiled, an object runs a method that its supertrait has replaced.** `JLater` prints `Par.same` twice, on the base and on this tree, under either library. Walk prints `Seq.same` twice. `Seq` declares `same` at the parameter type that its conditional parent's has, so it does not inherit the parent's (`Specification/basic/traits.tex:584-590`), and `One`, which extends `Seq`, has `Seq`'s alone. With another method, `same(o: Object)` in `Par`, the call never ends. The object names `Seq` as a later supertrait, and its class gets a forwarder to each declaration that no other replaces (`STypesUtil.allMethodsNotReplaced`). There `Seq[\E\]` does not lie below its conditional parent, since the object's `E` has no such bound. The repair above does not reach it: the object's header has no condition. The likely mend, read and not run: where the code generator lays out a class, it reads a conditional parent as a parent at every instance, since it builds the class so (R-774; `TypeAnalyzer.condition`, `TypeAnalyzer.scala:1053-1065`).

## The programs

`TypeClauseBoundMemberCall`:

    (* A member of a trait or an object calls a method of the bound that the type's where clause, or the condition of its conditional extends entry, gives a static parameter. *)
    component TypeClauseBoundMemberCall
    export Executable

    trait Shape
      getter side(): ZZ32
      area(): ZZ32
      more[\V\](v: V): ZZ32
    end
    object Sq(n: ZZ32) extends Shape
      getter side(): ZZ32 = n
      area(): ZZ32 = n n
      more[\V\](v: V): ZZ32 = n + 1
    end
    trait Named
      name(): String
    end
    object Tag(s: String) extends Named
      name(): String = s
    end
    trait Sized
      size(): ZZ32
    end

    object Hold[\T extends Object\](x: T) where { T extends Shape }
      dot[\U\](y: U): ZZ32 = x.area()
      fun[\U\](self, y: U): ZZ32 = x.area() + 1
      both[\U extends Object\](y: U): String where { U extends Named } = y.name() || " " || x.side
    end
    trait Held[\T extends Object\] where { T extends Shape }
      v(): T
      tdot[\U\](y: U): ZZ32 = v().area()
      tgen[\U\](y: U): ZZ32 = v().more[\U\](y)
      tfun[\U\](y: U, self): ZZ32 = v().area() + 1
    end
    object HeldO[\T extends Object\](x: T) extends Held[\T\] where { T extends Shape }
      v(): T = x
    end

    trait CondT[\T extends Object\] extends { Sized where { T extends Shape } }
      c(): T
      size(): ZZ32 = c().area()
      cdot[\U\](y: U): ZZ32 = c().area() + 1
      cfun[\U\](self, y: U): ZZ32 = c().area() + 2
    end
    object CondTO[\T extends Object\](x: T) extends CondT[\T\]
      c(): T = x
    end
    object CondO[\T extends Object\](x: T) extends { Sized where { T extends Shape } }
      kept: ZZ32 = x.side
      size(): ZZ32 = x.area()
      odot[\U\](y: U): ZZ32 = x.area() + 1
      ogen(): ZZ32 = x.more[\String\]("a")
      ofun[\U\](self, y: U): ZZ32 = x.area() + 2
      clo(): ZZ32 = do g = fn (k: ZZ32): ZZ32 => x.area() + k; g(3) end
    end

    run(): () = do
        h = Hold[\Sq\](Sq(3))
        assert(h.dot[\String\]("a") = 9, "an object's where clause, a generic method")
        assert(fun[\String\](h, "a") = 10, "an object's where clause, a generic functional method")
        assert(h.both[\Tag\](Tag("t")) = "t 3", "an object's where clause beside the method's own")
        t = HeldO[\Sq\](Sq(3))
        assert(t.tdot[\String\]("a") = 9, "a trait's where clause, a generic method")
        assert(t.tgen[\String\]("a") = 4, "a trait's where clause, a generic method that calls one")
        assert(tfun[\String\]("a", t) = 10, "a trait's where clause, a generic functional method")
        c = CondTO[\Sq\](Sq(3))
        assert(c.size() = 9, "a trait's conditional parent, a method")
        assert(c.cdot[\String\]("a") = 10, "a trait's conditional parent, a generic method")
        assert(cfun[\String\](c, "a") = 11, "a trait's conditional parent, a generic functional method")
        o = CondO[\Sq\](Sq(3))
        assert(o.kept = 3, "an object's conditional parent, a field")
        assert(o.size() = 9, "an object's conditional parent, a method")
        assert(o.odot[\String\]("a") = 10, "an object's conditional parent, a generic method")
        assert(o.ogen() = 4, "an object's conditional parent, a method that calls a generic one")
        assert(ofun[\String\](o, "a") = 11, "an object's conditional parent, a generic functional method")
        assert(o.clo() = 12, "an object's conditional parent, a closure")
        println("PASS")
      end

    end

`CondParentOverload`:

    (* A trait and an object overload a method of their conditional parent at a narrower type: a call runs the narrower declaration where its argument fits, else the parent's. *)
    component CondParentOverload
    export Executable

    trait Shape
      area(): ZZ32
    end
    object Sq(n: ZZ32) extends Shape
      area(): ZZ32 = n n
    end
    trait Par
      low(o: Object): String = "Par.low"
    end
    trait Seq[\E extends Object\] extends { Par where { E extends Shape } }
      low(o: String): String = "Seq.low"
    end
    object One[\E extends Object\](h: E) extends Seq[\E\]
    end
    object Box[\E extends Object\](h: E) extends { Par where { E extends Shape } }
      low(o: String): String = "Box.low"
    end

    viaPar(x: Par, o: Object): String = x.low(o)

    run(): () = do
        assert(viaPar(One[\Sq\](Sq(1)), "s") = "Seq.low", "the trait's own")
        assert(viaPar(One[\Sq\](Sq(1)), Sq(2)) = "Par.low", "the trait's inherited")
        assert(viaPar(Box[\Sq\](Sq(1)), "s") = "Box.low", "the object's own")
        assert(viaPar(Box[\Sq\](Sq(1)), Sq(2)) = "Par.low", "the object's inherited")
        println("PASS")
      end

    end

`JLater`:

    component JLater
    export Executable
    trait Shape
      area(): ZZ32
    end
    object Sq(n: ZZ32) extends Shape
      area(): ZZ32 = n n
    end
    trait Named
      name(): String = "named"
    end
    trait Par[\T\]
      same(o: T): String = "Par.same"
    end
    trait Seq[\E extends Object\] extends { Par[\Seq[\E\]\] where { E extends Shape } }
      hd(): E
      same(o: Seq[\E\]): String = "Seq.same"
    end
    object One[\E extends Object\](h: E) extends { Named, Seq[\E\] }
      hd(): E = h
    end
    viaPar[\T extends Par[\T\]\](x: T, y: T): () = do
      println(x.same(y))
    end
    run(): () = do
      viaPar[\Seq[\Sq\]\](One[\Sq\](Sq(1)), One[\Sq\](Sq(2)))
      println(One[\Sq\](Sq(1)).same(One[\Sq\](Sq(2))))
    end
    end

The runs: `old-fortress.sh /home/user/fortress-base44b <a caches folder of my own>` and this tree's `bin/fortress`, each `compile P.fss` then `run P`, with and without `FORTRESS_LIBRARY=one`, and `bin/fortress P.fss` for walk.
