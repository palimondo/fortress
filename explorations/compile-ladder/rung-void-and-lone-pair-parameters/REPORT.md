# Five valid programs that died at a parameter

Climb batch 45, rung V. Compiled programs died, or did not compile, at five places. Each now does what walk does. Two more
faults lay in the two methods that the steps change, and are mended too: a wrong value without a word, and a constructor that
died.

Line numbers are those of this branch. `CodeGen.java`, `FreeVarTypes.java` are under
`ProjectFortress/src/com/sun/fortress/compiler/codegen/`, `NodeComparator.java` under `.../nodes_util/`.

## 1. What was wrong, and what changed

| step | commit | what was wrong | the change |
|---|---|---|---|
| 3 | `5da1b5b7ff` | `Teller.name[\ZZ32\](())` for `name[\T\](v: ()): String` cast the method's closure to an arrow of the receiver alone (R-1710) | `genericMethodTakesOneParameter` (`CodeGen.java:9064`) no longer answers "no" for every domain `()`: it asks the declarations, as it does for a tuple. A declaration with one parameter takes `()` as one value; one without parameters keeps its road, since its number of parameters, none, is the number of `()`'s elements |
| 1 | `40ea1ef219` | the name of a parameter `x: ()` was bound to nothing, so a body that read it read a top-level variable's class (R-1706) | `addParams` (`CodeGen.java:4433`) makes a local variable of that name and puts the void value into it |
| 2 | `4d9295818d` | a constructor's descriptor has no JVM parameter for a lone `()` and one for each element of a lone tuple, but its body read one for each value parameter (R-1709, R-1055) | `initializeInitMethod` (`CodeGen.java:6769`) binds the value parameters by `addParams`, as a function's method does; the loop that bound them one by one is gone |
| found | `4f350db521` | `addParams` bound the elements of a lone tuple parameter `x` in the body's scope as `x1`, `x2`. So a body's own `x1`, a top-level variable, a field or a captured local, read the element | the elements' names stand in the class file only (its table of local variables), as before, and none is in the scope |
| found | `4f373251d8` | the constructor of an object without value parameters, a singleton's too, left slot 0 to the first local variable of a field's initialiser, `f: ZZ32 = do a = three(); a + 1 end`, and lost the object there, `VerifyError` | `initializeInitMethod` reserves slot 0 always. It binds no `self`, which is in no initialiser's scope: both paths refuse `g: ZZ32 = self.f + 1` as a field |
| 4 | `84f1db418b` | `NodeComparator` had no case for two `BottomType`s (R-1707) | they are equal. Two types of unlike classes were compared by their classes' names already, so `BottomType` had its order beside the others |
| 5 | `502ee2b235` | see section 2 (R-1720) | `FreeVarTypes` keeps its answers by the node itself, not by the equality of nodes |

The team's way that steps 1 and 2 follow is `addParams` itself: "Next construct a local var, a tuple, from the parameters.
Perhaps it will go unused, in which case dead code elimination in the JIT will clean it out for us." The void value does the
same.

**The specification.**

- Steps 1, 3 and 4, `Specification/basic/types-vals-vars.tex:548-560`, "Special Types": "The type () is the type of the
  value ()", and "`throw` and `exit` expressions have BottomType. BottomType is a subtype of every type".
- The found one of the constructor, `Specification/basic/objects.tex:266`, "Field Declarations": a field's initial value is any
  expression.
- Step 2, `Specification/basic/objects.tex:224-226`, "Object Declarations": "The type of an object constructor function is an
  arrow type consisting of the object's value parameter type followed by the token →, followed by the object trait type." So a
  constructor takes its value parameters as a function takes its own.
- The found one of the names, `Specification/basic/declarations.tex:408`, "Reach and Scope of Declarations": a name refers to the
  declaration in whose scope it stands. No declaration of the program declares an `x1` for the pair `x`.
- Step 5, `Specification/basic/expressions/function.tex:12`, "Function Expressions": a function expression denotes a function
  value; nothing there depends on another expression of the same text. No passage speaks of the implementation's classes.

## 2. Step 5: the row's cause was not the cause

The ledger and the batch's record say that `getFreeVars` adds a captured variable's type to the closure's template only where
that type is itself a type variable, so that the size `b0` of `self: ImmutableArray1[\T,b0,s0\]` stays out. They also say that a
program's own trait of the same shape ran. Both were looked at first:

- An own trait `Arr[\T, nat b0, nat s0\]` with the same `fill` runs. Its closure's class has the parameters `T`, `b0` and `s0`.
  The template's parameters come from `FreeVarTypes`, which reads the types that the checker wrote at each expression of the
  body, `self`'s among them. `getFreeVars` adds only what the tree cannot say: in a generic method's closure `self` has the
  code generator's own type variable.
- `FreeVarTypes` kept its answers in a `HashMap` by the equality of nodes. That equality leaves out an expression's type:
  `ExprInfo.equals` compares nothing (`ProjectFortress/src/com/sun/fortress/nodes/ExprInfo.java:52-61`).
- `Library/FortressLibrary.fss` holds the same text twice: `for i <- zeroIndices() do init0(i,v) end` in the `fill` of
  `ImmutableArray1[\T, nat b0, nat s0\]` (:2914) and in that of `Vector[\T, nat s0\]` (:3032). The two function expressions are
  equal nodes, the later answer replaced the earlier, and the first one's class got `Vector`'s parameters, `T` and `s0`.

`compiler_tests/EqualTextClosuresCompiled` shows it without the library: two functions with the closure `fn () => b.held()`,
one over a type with two sizes and one over a type with one. On the base the run died with the row's own `NoSuchMethodError`
(section 4), and a closure over one size had the other's size `m` among its parameters, where no `m` is in scope. A forked task
is made from the same map (`CodeGen.java:2808`), and the test holds that case too.

**The way not taken:** adding every static parameter of a captured variable's type in `getFreeVars`. It mends `fill`, but not a
closure that got a parameter too many, nor a task, whose class takes its parameters from the map alone; and it would leave the
wrong answers in the map.

`getFreeVars` is not changed. `FreeVariables`, the sibling of names, keeps its map by equality: equal nodes hold equal names.

## 3. Points to report

**A class file of the one library that changes, and by which step.** Three entries of one jar, by step 5 alone:
the function in `ImmutableArray1`'s `fill`, its translation data, and the class that makes it. Both libraries, built by
`library-build.sh` in this tree and in the base build, compared by `tools/byte-oracle/jarcmp.py`:

    DIFFER bytecode_cache/fortress.FortressLibrary.jar: 2636 entries (1638 classes), 3 differ, 0 in one only
       differs: FortressLibrary$\=fn@2914\!13-32⟦⟧.class
       differs: FortressLibrary$\=fn@2914\!13-32⟦⟧.xlation
       differs: fortress/FortressLibrary$ImmutableArray1⟦⟧$DefaultTraitMethods.class
    TOTAL jars 35, entries 3518, classes 2355, jars differing 1

No class file of the prelude differs: the other jars that the comparison names are programs that only this tree compiled. So
steps 1 to 4 and the two found ones change no class of either library, and the constructors' bytes stay as they were.
`tools/link-check/link-check.sh` over the one library's classes finds nothing new (`new: none`).

## 4. The tests, failing and passing

`J` is `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh`. The failing runs are on the base's classes:
the tree was seeded from the base build, and the first build of an edit came after them.

The first run, over the five promoted tests of `compiler_tests/`:

    Expected failure: VoidParameterReadCompiled's run dies with NoClassDefFoundError VoidParameterReadCompiled$x;
    ObjectVoidValueParameterCompiled's run with a VerifyError in Holder.<init>; ObjectTupleValueParameterCompiled's run with a
    ClassCastException in Holder's constructor; GenericMethodVoidParameterCompiled's run with a ClassCastException at the call;
    ThrowInTupleCompiled's link with 'subtypeCompareTo ... BottomType ... is not implemented!'

    subtypeCompareTo(class com.sun.fortress.nodes.BottomType class com.sun.fortress.nodes.BottomType) is not implemented!
    . run .../VoidParameterReadCompiled   Caused by: java.lang.NoClassDefFoundError: VoidParameterReadCompiled$x
    . run .../ObjectTupleValueParameterCompiled   ClassCastException: class fortress.CompilerBuiltin$ZZ32 cannot be cast to class AnyTuple⟦2⟧
    . run .../GenericMethodVoidParameterCompiled   ClassCastException: class ...Teller⟦name⟧... Arrow⟦Tuple⟦...
    Tests run: 10,  Failures: 6,  Errors: 0

`ObjectVoidValueParameterCompiled` failed otherwise than expected there, `ClassFormatError: Duplicate method name "v"`: the test
also held an object with `var v: ()`, which has a defect of its own (section 6). Without that object:

    Expected failure: ObjectVoidValueParameterCompiled's run dies with a VerifyError in Holder.<init>
    Caused by: java.lang.VerifyError: Bad local variable type ... ObjectVoidValueParameterCompiled$Holder.<init>()V @4: aload_1

    Expected failure: OneLibraryRunImmutableArrayFill's run dies with NoSuchMethodError at a closure's constructor
    Caused by: java.lang.NoSuchMethodError: 'void FortressLibrary$\=fn@2914\!13-32⟦...FZZ32,2⟧.<init>(...ImmutableArray1⟦...FZZ32,0,2⟧, ...

The two new tests:

    Expected failure: ... PairParameterElementNameCompiled's run fails its first assertion, 1 for 50. ...
    FAIL:  1 =/= 50; a top-level x1 in a function whose parameter is the pair x

    Expected failure: EqualTextClosuresCompiled's run dies at the closure of before, or of after, whose class lacks or adds the size m ...
    java.lang.NoSuchMethodError: 'void EqualTextClosuresCompiled$\=fn@23\!55-71⟦...FZZ32,4⟧.<init>(...Two⟦...FZZ32,3,4⟧)'

The field's local variable:

    Expected failure: FieldInitializerLocalCompiled's run dies with a VerifyError in Single.<init> or Empty.<init>, the local in the slot of this.
    Caused by: java.lang.VerifyError: Bad type on operand stack in putfield ...

A first form of `EqualTextClosuresCompiled` passed on the base: its two closures called a getter that each object declared
itself, so the checker wrote two unlike method types into them and the nodes were not equal. In the form that stands the method
comes from one trait, as `init0` does in the library.

`VoidParameterReadCompiled`'s closure was first `fn () => x` at the result type `() -> Any`. After the change it died at the
place of R-1719, a function returned at a strict subtype of the declared arrow, which rung U repairs; the test now writes the
closure's result type, `fn (): Any => x`.

**The passing runs,** on the change (`ant compileAll`, then `library-build.sh`), after its last edit of code:

- `J comp ProjectFortress/compiler_tests <73 .test files>`: `OK (126 tests)`. The list holds the eight tests of this rung, the
  two expected failures of section 6, and the tests of the constructs that the change touches: every test with a lone `()`
  parameter, with a name like `x1` beside a pair parameter `x`, or with a generic dotted method called without an argument; a
  throw or a `try` as an operand; tuple parameters and fields, `var` fields, closures, local functions and tasks in generic
  code, objects whose fields compute their initial values, and sizes at run time.
- `FORTRESS_LIBRARY=one J one ProjectFortress/one_library_tests <44 .test files>`: `OK (100 tests)`, chosen in the same way,
  `OneLibraryRunImmutableArrayFill` among them.
- `tools/suite-compiled/run.sh` over the 30 programs of the gate's list that hold these constructs:
  `LISTED 30 PASS 30 FAIL 0 LEAVES 0 GONE 0`. This run stood before `4f373251d8`, which changes the constructors of objects without
  value parameters alone; both libraries' class files, compared again after it, are as section 3 says.

Left to the gate: the rest of 138 programs of the compiled test folders with a function expression or a loop in generic code,
and of 92 with one tuple parameter. The change reaches the first only where one text stands twice at two types, and the second
only where the body names a variable like an element.

The eight tests also pass under walk (`bin/fortress compiler_tests/<name>.fss`: `PASS`). Programs of my own gave the same answers
on both paths: a pair, a nested pair, a pair with a
function, a value object at a pair and its `===`, a constructor passed as a function, fields initialised by calls that do work,
overloads at `()`, a number and a pair; `()` at a trait's method, at a functional method, through a type variable, captured
twice, in a task; generic methods `g[\T\]()` beside `g[\T\](x: ZZ32)`, and `g[\T\](x: ())` beside it; a throw in the arguments
of a call, in a pair argument, in a typed, an untyped and a tuple binding, and an `exit` in a tuple.

**Tests that moved.** Each lost its `XXX` and gained cases. The companion `...Link.test` went, since the plain test links its
program: `VoidParameterReadCompiledLink`, `ObjectVoidValueParameterCompiledLink`, `ObjectTupleValueParameterCompiledLink`,
`GenericMethodVoidParameterCompiledLink` (now in the test of the same name without `Link`), and
`OneLibraryRunImmutableArrayFillLink` (now in `one_library_tests/OneLibraryRunImmutableArrayFill.test`, which compiles).
`ThrowInTupleCompiled` had none.

**The gate's step 7.** Four programs join `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library:
`tests/singleArgInference.fss` (step 1), `tests/VectorMatrixCastsWalk.fss` (step 5), and `tests/ImmutableArrayRangeSubscript.fss`
and `tests/nativeImmutableArrayTest.fss`, which passed on the base already and stood on no list (`old-fortress.sh`, compile and
run: `PASS`, and its four lines). `VectorMatrixCastsWalk` is the longest: 54 s to compile and 27 s to run, on a machine that ran
the whole batch at a load of 11. Fifteen others that I tried are refused by the checker or stop the code generator for causes
of their own.

## 5. Decisions

- **The void value is made always, not where the name is read.** One local variable, as for the tuple. The other way needs a kind
  of variable of its own; it would save two instructions in a declaration that does not read its parameter, and none in either
  library. The section left the choice open; the team's words above settle it.
- **The constructor calls `addParams` in `initializeInitMethod`,** where its scope is made, rather than in the loop over the fields:
  one place binds parameters for functions, methods, closures and constructors.
- **The elements of a tuple parameter keep their names in the class file.** Dropping the names would change class files for nothing.
- **Step 5 at the map, not at the captured variable** (section 2). `FreeVarTypes.java` is not among the files that the section names;
  no other rung edits it.
- **A captured type that names an `opr` or a `bool` parameter is not mended.** The section asks for "each static parameter that the
  captured type names". The template's data give each parameter's kind, the class loader puts an `opr` argument in by its kind, and
  the code generator writes every kind as a type there (`CodeGen.java:5073`). So the free parameters would have to carry kinds: a
  piece of its own. A value whose type has a `bool` argument does not run at all yet (R-763). Recorded as NEW-V-2.

## 6. Defects found

- **A body's `x1` read the first element of its pair parameter `x`,** compiled, without a word: in a function, a method, a function
  expression. Mended, `compiler_tests/PairParameterElementNameCompiled`. The ledger held no row.
- **The constructor of an object without value parameters died where a field's initialiser binds a local variable,** compiled.
  Mended, `compiler_tests/FieldInitializerLocalCompiled`. The ledger held no row.
- **An object with a `var` field of type `()` does not load,** on both paths: its getter and its setter have the same parameters.
  `compiler_tests/XXXVoidVarFieldCompiled`, NEW-V-1. The getters and setters of `DesugaringVisitor` are not this batch's to
  change. The harness reports the expected failure, and red where the field is immutable for one run
  (`Failed to satisfy run_out_does_not_contain; expected REACHED`).
- **A closure over a value whose type names an `opr` parameter dies,** compiled: `compiler_tests/XXXOprParameterCapturedCompiled`,
  NEW-V-2.
- **Under walk, a call of a function generic in an `opr` parameter stops,** 'Unification error: ... param 1 (x:Tagged[\OPA\]) got arg
  Tagged[\+\]', also with the argument written: the cause that R-1367 names, whose claim speaks of a dispatched call only. A note.

## 7. For the landing

- No sentence of the specification became false: none names these gaps.
- `.claude/skills/fortress-repo/references/compiler.md`, "Traps of the compiled path", says that "an object whose one value parameter
  is a pair dies in its constructor with `ClassCastException` (ledger R-1055)". It runs now.
- F-378 names R-1055 as a limit. `record.md` has the entry's new sentence.
- **For the gather's program (V, U),** an object with one pair as its parameter, made from an `if` of two pairs: the object's side is
  `ObjectTupleValueParameterCompiled`.
