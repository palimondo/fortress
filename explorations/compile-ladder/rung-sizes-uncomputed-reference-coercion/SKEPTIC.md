# Rung Z of climb batch 44, run 2: the skeptic

Head judged: 0457dd2ba2. Paths of the code are under `ProjectFortress/src/com/sun/fortress/`. "Old" is the base build at 04d3f8648b, "new" this branch.

**Verdict: approved, with two repairs.** The three steps do what the section asks, each at the place that decides it. The second had lost a refusal's reason in one form of call, now given back. Nothing is contested.

## 1. What I attacked, and with what

About thirty programs of my own, each compiled and run on the new code, most on the old and under walk too.

**The loader (R-1631).** Where the instance at the uncomputed size is never made, a valid program must go on running, and does, old and new and under walk alike:

| program | what it holds | old, new |
|---|---|---|
| a branch not taken | `if e < 0 then Plain(1) else IBox[\2^e\](0) end`, and a `typecase` behind such a branch, at `e = -1` | 0, 7 |
| a member that does not exist | `half(): W[\2^(b - 1)\] where { b > 0 }` of `W[\nat b\]`, at `W[\0\]`, as `trait-parameters.tex`, "Where Clauses", has it for `W[\b-1\]` | 3, 3, 4, 4 |
| merges and typed locals | two objects at `2^e` below one trait, in `if` and in declared locals, in a branch not taken | 104, 11, -1, -1 |
| functions not called | `g[\2^e\]()` and the value `g[\2^e\]` in a branch not taken; an object below `Tr[\2^e\]` not made | 4, 5, 4, 5, 4, 1 |

Where it is made, old ran on and new stops, as walk does: `Cell[\IBox[\2^e\]\]` (inside another type's static argument), `IBox[\2^5000\]` ('the static argument 2^5000 is out of range for an int parameter'), and a `nat` size `0 (2^e) + 1` ('(0 (2^-2)) + 1'). A size out of range inside another type's argument stopped before the rung too, so the two kinds of bad size are now treated alike.

**The reference (R-1632).** `pick[\1\]`, whose declaration of no parameter fails, at every place that takes a value: a typed local, a `var`, an assignment, a field, a result, an element of a tuple, a top-level variable, a parameter whose arrow type names a type parameter, and with `pick` imported from an api. All run and give the second declaration's value; old died at the first. The bad forms are static errors: `atS(s[\1\])` for `s[\nat n\](x: String) where { n > 1 }` beside `s[\nat n\](x: ZZ32)`, the same imported, and `ap0(pick[\0\])` for `ap0[\R\](f: () -> R)`. An open condition: `gen[\nat m\](): ZZ32 -> ZZ32 = pick[\m\]` takes the other declaration, as it must where nothing states `m > 1`.

**The coercion (R-1633).** Run on the new code: a parameter's type that needs the bound (`coerce(y: Need[\T\])`), a local function and a typed local that write the object's type, a size condition beside the trait constraint, a coercion with a static parameter and a clause of its own, a trait's coercion, and a use in a generic function under the bound: 9, 10, 25, 20 and 9, 16, right each time. Refused still: a body that asks a bound the clause does not give, `BoxS[\X\]` for an unbounded `X`, `BoxS[\NoShape\]`, and a plain function that writes `BoxS[\T\]`. Walk stops at the coercion with its own static parameter (R-513).

## 2. The questions

- **Did the test come first?** Yes. The worker's calls esuVKN and the rerun after a name clash echo `Expected failure:` and show the reds on the base's code, before the first build of the edit (CmpvJ2, 04:51). The passing runs follow the last build (05:19 against runs from 05:28).
- **Does each test say what the specification says?** Yes. `IntPowerUncomputedInstanceRun` asserts by `run_out_does_not_contain=PASS` that the next line is not reached. `WhereBoundCoercionWalk` runs under walk as it stands.
- **The place, and the smallest change?** The loader decides in the one function that decides sizes, by the one reader of a size's spelling. The coercion's clause has one reader for two checks, and the old one is gone. I trimmed nothing.
- **Speed.** The count stage, base and then 0457dd2ba2: 2m36.3s and 2m31.8s of user time, `#total 0` on both, the tables and the two `run.txt` equal once each tree's path is replaced. I ran it before my repair and not after: the tables are those of the worker's commit.
- **The other path.** Only the compiled checker and the loader changed. Walk stops at a written reference where one of several declarations fails (R-1588), which the worker's note says.
- **Has a loud failure become a quiet value?** Yes, one: `via(pk[\3\], 0)` died and now prints 1, where `trait-parameters.tex`, "Where Clauses", leaves only the declaration that gives 2. It is R-1587: `pk[\3\](0)` printed 1 before the rung. The repair is a parked step of a design, so I gave the row a gated test (section 3).
- **Is the record true?** The cited lines are there. I corrected what section 3 names.

## 3. Findings

1. **A loose juxtaposition lost the reason of its refusal. Mended, 52d5517752.** The rung has an applicand keep the declarations whose conditions fail, so that a refusal says why. `Operators.scala` checked the elements of a loose juxtaposition as values. At 0457dd2ba2, `s[\1\] ("a")` was refused with 'ZZ32->ZZ32 is not applicable to an argument of type String.' alone; the base also said 'String->ZZ32 is not applicable: its where clause requires 1 > 1.' Each function before the last element is applied to what follows it, so it is now checked as an applicand. The test is a seventh case of `compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled`, `Tag[\7\] ()`.
2. **A written reference to a name of several generic declarations dies as a value also with no size condition. Recorded, 478b921ff0.** `at5(pick[\2\])` compiles and dies, 'Unable to read serialized data for ... Intersection', old and new; walk gives 7. So the step mends the form where one declaration stays, and the report did not say so. The fault is the code generator's (`CodeGen.forFnRef`), apart from the section's. It has a gated pair, `compiler_tests/XXXWrittenReferenceOverloadedGeneric`, and the row NEW-Z-2 in record.md.
3. **R-1587 had no test, and the rung gives it a silent form. Recorded, 478b921ff0:** `compiler_tests/XXXSizeConditionDispatchCompiled`, whose first assertion is that form. The row's new line names it.
4. **Left as it is:** `app(Tag[\6\])` is refused, 'Ill-formed type: Tag[\6\]', where the object `Tag` fails its clause at 6 and a function `Tag` meets its own, though `Tag[\6\]()` compiles. The landed rule has a constructor's reference be a use of its object's type (F-547), the same holds for a trait constraint of the object's clause, walk refuses both forms, and no text gives another answer. The refusal is loud and as old as the base.

## 4. The runs behind the repairs

The failing run, on the worker's build, `junit.sh sk-1` over the changed test and the two new pairs:

    Expected failure: XXXSizeConditionWrittenCallRefusedCompiled red on the worker's code: Tag[\7\] () is refused without 'its where clause requires 7 < 5', so the new part of its key is unmet; the two link tests green, the two XXX run tests expected failures
        Could not check call to function Tag
        - [\7\]ZZ32->Tag[\7\] is not applicable to an argument of type ().
     Saw failure, but did not satisfy compile_err_WImatches; expected
    Tests run: 5,  Failures: 1,  Errors: 0

After the repair, one build and both libraries:

- `ONE_JVM=1 junit.sh sk-2 ProjectFortress/compiler_tests` over 48 `.test` files, those of the size conditions, the size powers, the juxtapositions, the overloaded function values and the `where` bounds, and the programs with a written reference in a loose juxtaposition: 'OK (67 tests)'. The seventh refusal reads '()->ZZ32 is not applicable: its where clause requires 7 < 5.'
- `harness-one.sh` on `WhereBoundCoercionWalk`: 'OK (1 test)'.
- `XXXWrittenReferenceOverloadedGeneric` with its two references written as function expressions: 'Failed to satisfy run_out_does_not_contain; expected PASS', red as it must be, then restored.
- Eight loose juxtapositions of written references, applied, nested and in generic functions, old and new: 5, 102, 6, 12, 20, 4, 4, 102.
- `SizeConditionWrittenCallRefusedCompiled` and `SizeConditionsCompiled` compiled with `-Dfortress.analyzer.answers.cache=true` and `=false`: the same messages.

## 5. For the gather

Rung G edits `CodeGen.forAssignment`. On the merged tree this program, compiled, prints 1 and then 2, as here:

    pick[\nat n\](): ZZ32 where { n > 1 } = n
    pick[\nat n\](x: ZZ32): ZZ32 = x + n
    run(): () = do
      var k: ZZ32 -> ZZ32 := pick[\0\]
      println(k(1))
      k := pick[\1\]
      println(k(1))
    end

## 6. Points to report

- A size of the library's that the loader now refuses: none. `grep -rnE '\[\\[^]]*\^' Library ProjectFortress/LibraryBuiltin` prints nothing, and `library-build.sh` makes both libraries on this branch.
- My first repair edits `scala_src/typechecker/impls/Operators.scala`, a file that the section does not name.
