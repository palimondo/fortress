# Rung N of climb batch 45: the skeptic

Judged: `fb06523aca`, on the base `4b11603bae`. Verdict: **approved**, with three repairs. Each is a sibling case of a fault that the rung repairs, or came with it; a source settles each, so none is contested.

## What was attacked

**The patches.** `git patch-id --stable` gives the same identity for each of the four patch files and its commit (`990e7bce45`, `7a253923e7`, `9a79ebe08e`, `cfda1b526a`). The other two commits hold what the report says of them.

**The programs**, all mine, linked and run on the rung's build, and under walk; those that died or differed also on the old code (`old-fortress.sh`):

| Program | What it asks | Rung as it stood | Base |
|---|---|---|---|
| `SkOprMix` | `pick[\T\](b: Box[\T\], x: T)` beside `pick(b: Object, x: Object)`, and a `typecase`, at objects over `<`, `<=`, two oprs, an opr and a size, an opr and a type, and at a trait over an opr | `ClassCastException` at the object over an opr and a size | the same, at the first object; `SkSz`, the opr and the size alone, dies too |
| `SkTypeName` | the printed names of `Op[\/\]`, `Two[\/,+\]`, `Two[\+,/\]`, `Box[\Op[\<\]\]`, `Box[\Sz[\3\]\]` | `Op[\\]`, `Two[\+\]`, `Two[\+,\]` | `Op[\\]`, `Two[\,+\]`, `Two[\+,\]` |
| component `T` | `f[\T extends Object\](x: T)` that calls the component's `helper()`, reads a top-level variable, and holds a function expression | `IncompatibleClassChangeError`, 'String.helper()' | the same |
| component `T`, second | an overloaded call, `grab[\T, U\](e: Tag[\T\], x: Box[\U\])` beside `grab[\T\](e: Tag[\T\], x: Object)` | `NoSuchFieldError`, 'Class fortress.CompilerBuiltin$String does not have member field ... T.fss:6:1-84✖table' | the same |
| component `N` | a size `N` beside a generic function, a generic method, a function value and a call | `NoClassDefFoundError: 3` at the call alone | not run |
| `SkSlash`, with an api `SkSlashLib` | generic `///` and `//` imported from an api, overloaded with the component's own generic and plain ones, dispatched, and through generic functions of both components | right | the class does not load |
| `SkSlashGM` | `///` and `//` as generic functional methods of a trait, of a generic trait and of an object that overrides one | right | not run |
| `SkEnclose`, `SkBack` | generic enclosing operators whose names hold slashes and backslashes, `[/ x /]`, `</ x, y \>`, `\|\ x /\|`, `\|/ x \\|` | right | right |
| `SkFld2` | fields and local variables captured beside sizes and types; a size beside an object's field | right | not run |
| `SkOprT` | a type over seven static parameters, two of them oprs, so that the factory takes them in an array; a self-typed trait over a type and an opr | not run | not run |
| `SkTask` | forty tasks that stamp a class whose name holds a tuple and a size, call a generic `///` over it, and match a type at `/` and a size; at one thread and at four | right | not run |

On the last code all of them answer as walk does, at one thread; `SkOprMix`, `N`, `T`, `SkOprT` and `SkTask` at four threads too. One assertion of `SkBack` does not hold compiled: the prelude's juxtaposition of strings puts a space between them, on the base too, and has its expected failure already (`XXXJuxtConcatRungS`).

**The instructions of the templates.** A scan with ASM of the 2,932 classes, 1,352 of them templates, of both libraries' jars and of a few programs: no static call and no static field has a static parameter for its class, but the one of component `T`, which is the fault. The static members of a class whose name is one word are all a component's (`CovariantCollection`, `List`, `NatReflect`, `OneShotFlag`, `RangeInternals`).

## The questions

- **Is it right?** For the three programs of the section, yes. Three siblings were wrong: the findings below.
- **Did the test come first?** Yes. Call `LZfbsH`, 19:52:10, puts patch 3's test files alone on the base's build, echoes 'Expected failure:' and runs them; `Fanh2u` shows the three failures; the first patch is applied after it. The passing run on the last code is `mD5bev`, 21:04.
- **Does each test say what the specification says?** Yes: `declarations.tex:418-425`, `operator-app.tex:19-24`, `operators.tex:184`, `overloading.tex:25-28`. `FieldNamedAsStaticParameter` runs under walk.
- **Is it where it belongs, and complete?** The translation is in `InstantiationMap` and `MethodInstantiater`, beside the class loader's other names. What was left: D-3 at an object with a type or a size beside its operator, and R-1630's fault at a component's name. Both are repaired. `NEW-N-1` has the row that the section asks for. `NEW-N-3` cannot be repaired without a change of spelling, which the section forbids.
- **Is it the smallest change, and does it slow anything?** It is the finished patches. A name is read once for each question; the probe timed 1,034 stamped classes with no difference. My first form of the second repair read a static member's class twice; the trim reads it once.
- **Has a loud failure become a quiet value?** One quiet value changed to a worse one: `Ops[\/,+\]` lost its comma (finding 3).
- **Is the record true?** Yes, with one gap: the report did not list the lines of the team's `InstantiationMapJUTest` that change. It does now, in section 6.
- **The checker count.** The change does not touch the checker, and none was run.

## The findings and the repairs

**1. Two instances of an object at different operators were still one type where the object has a type or a size beside the operator** (`runtimeSystem/InstantiatingClassloader.java:2745`, `if (true || xldata == null)`). `c65e790d0d`; test `OprInstancesApart`, two objects more.

    Expected failure: OprInstancesApart's run prints REACHED and dies with ClassCastException Box[OpSize[+,3]] to Box[OpSize[ODOT,3]], the link passes
    REACHED
    java.lang.ClassCastException: class OprInstancesApart$\=Box?OprInstancesApart\%OpSize?+,3?? cannot be cast to class OprInstancesApart$\=Box?OprInstancesApart\%OpSize?ODOT,3??
    Tests run: 2,  Failures: 1,  Errors: 0

The rung repaired the descriptor that holds a class constant. A descriptor with a factory asks for the class by a string, `C$OpSize❮ODOT❯`, which the loader left as it was. The team had written the other branch, the symbolic constant that the loader translates, behind `if (true ||`, with the note that it is "a problem if we pretend that it is" symbolic. The note is right for the descriptors of tuples and arrows, which are no templates, so there the string stays as it was. Settled by `basic/overloading.tex`, "Overloading Resolution", and `basic/trait-parameters.tex`, "Operator Parameters".

**2. A component with the name of a static parameter lost its class** (`runtimeSystem/MethodInstantiater.java:75` and `:251`, at `fb06523aca`). The worker had recorded the call as `NEW-N-2`, with an expected failure, since the section does not ask for it. It is R-1630's fault, a name that is no type replaced by the static argument, at the class of a static member in place of a method's name. A component `T` with one function over `T` is enough. `362ea7939a`, and the trim `47d12ecd73`; `XXXComponentNamedAsStaticParameter` is promoted to `ComponentNamedAsStaticParameter`, with an overloaded call that reads the component's table of instances. Its plain test links and runs, so `ComponentNamedAsStaticParameterLink.test` goes.

    Expected failure: on the worker's code, ComponentNamedAsStaticParameter's run dies with NoClassDefFoundError: 3 [...]; the links pass
    java.lang.NoClassDefFoundError: 3
    Failed to satisfy run_out_contains; expected PASS

Settled by `basic/declarations.tex`, "Namespaces": "names in one namespace do not conflict with names in another."

**3. A type at the operator `/` printed without it** (`nativeHelpers/stringOps.java:130`, at `fb06523aca`). A static argument's name was cut at its last slash. On the base `Ops[\/,+\]` printed as `Ops[\,+\]`; since patch 1, which joins the names by whether something was written before, as `Ops[\+\]`. `e7165045bc`; test `OprParamOnlyObjectCompiled`, two assertions.

    Expected failure: [...] OprParamOnlyObjectCompiled's with 'FAIL: Op[\\] =/= Op[\/\]'; the links pass
    FAIL:  Op[\\] =/= Op[\/\]; trait-parameters.tex, section "Operator Parameters": Op[\/\]

Settled by walk, which prints `Op[\/\]` and `Two[\/,+\]`, and by the test's own case for `+`.

**4. The report** lists the changed lines of the team's unit test, and the report and `record.md` hold the repairs. There is no row `NEW-N-2` any more. `26b2edc892`.

## The runs on the last code, `47d12ecd73`

- `junit.sh` over the 20 test files of `compiler_tests/` whose programs have an opr parameter or a generic operator with a slash, with `DefaultRenderRungS`, `FieldNamedAsStaticParameter` and `ComponentNamedAsStaticParameter`: `OK (27 tests)`, the expected failures among them still failing. The six files of `one_library_tests/` with an opr parameter or a type's name, with `FORTRESS_LIBRARY=one`: `OK (10 tests)`.
- `CompiledNameJUTest` 7, `InstantiationMapJUTest` 4, `NamingJUTest` 8, `ClassLoadFailureJUTest` 3, all `OK`.
- The eight programs of the gate's last step with an opr parameter, compiled against the one library: each as the worker's run had it.
- `Respell -Dslash=true` from the base's caches to this tree's, on `e7165045bc`: 'TOTAL 5 jars, 583 entries, 0 differ, 0 in one only' and 'TOTAL 14 jars, 3497 entries, 0 differ, 0 in one only'. So the repairs change no class file of a library. No type of the model programs has an opr parameter beside another static parameter, so the worker's run of the byte oracle stands; I did not run it again.
- The link check over the caches and a run of `SkOprMix`: 'new: none'.

## For the gather

The class that the record asks to stamp in a task (N, B). It prints PASS here at one thread and at four:

    component SkTask
    export Executable
    object Cell[\T extends Any, nat n\](v: T) end
    object Op[\opr ODOT, nat n\]() end
    opr ///[\T extends Any, nat n\](a: Cell[\T, n\], b: Cell[\T, n\]): ZZ32 = n
    is(x: Object): ZZ32 = typecase x of
        Op[\/, 3\] => 1
        else => 0
      end
    run(): () = do
      var t: ZZ32 = 0
      for i <- 0#40 do
        x = Cell[\(ZZ32, String), 3\]((i, "a")) /// Cell[\(ZZ32, String), 3\]((i, "b"))
        y = is(Op[\/, 3\]())
        atomic do t := t + x + y end
      end
      assert(t, 160, "forty tasks")
      println("PASS")
    end
    end
