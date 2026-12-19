# K1's record lines

## Findings

1. **Tuple spreading's form is computed by one run-time function, `runtimeSystem/Flatten`, which the
   code generator and the class loader both call, and each descriptor call of the code generator names
   the role that decides whether it applies.** It holds when the compiled path writes or stamps a
   method whose one parameter has a tuple type, on either library. Evidence:
   `ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:14` (`tupleElements`, `spread`,
   `tupleParameter`, `spreadParameter`, `parameterCount`), called by `NamingCzar.jvmTypeDesc`'s
   `forTupleType` (NamingCzar.java:1573) and its splice variant of `jvmSignatureFor` (:1153),
   `CodeGen.tupleElementsMethods` (CodeGen.java:1601, :1611), `CodeGen.pushTupleElements`
   (:1068), the factory's count, `OverloadSet.generateCall`'s count (OverloadSet.java:1538) and
   `Instantiater.visitMethod` (Instantiater.java:139-152); the loader's flag for flattening inside
   arrows, which overrides made dead, and the closure field's second form are deleted. Limits: three older kinds of site still decide by their own tests of the syntax tree that a declaration's lone tuple parameter travels as its elements, the rule that the PARAMETERS role applies, and ask `Flatten` nothing: the callee's binding of its parameters (`CodeGen.addParams`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4353`) and its count (`generateFunctionalBody`, `:4214-4219`); the dispatch method's arm conditions (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1557`, `:1569`); and the call's spread of a tuple-typed argument (`evalArg`, `CodeGen.java:9435`, which `forOpExpr` reaches by its own test at `:7065-7067`). Each waits for a later consolidation rung (SKEPTIC.md, "The drift check"). What it
   means: the representation rungs (C2a, C2b, C4, L3a) extend `Flatten`, and a new site that spreads
   a tuple, or chooses a value's representation outside the sites the design documents name, is a
   defect (the drift check).
2. **Each call of the code generator that chose a descriptor's form by flags names a role,
   `Flatten.Role`.** The 102 call lines of `jvmTypeDesc` in CodeGen, OverloadSet, VarCodeGen and
   FortressMethodAdapter name CAST_TARGET 28, CLASS 25, FIELD 13, RESULT 12, PARAMETERS 9,
   INTERFACE 5, METHOD 5, ELEMENT 4, LOCAL 1, where the base had 51 lines of `jvmTypeDesc` (40
   with a boolean flag), 23 of `jvmBoxedTypeDesc`, 22 of `jvmBoxedTypeName`, 5 of
   `jvmTypeDescAsTrait` and 5 of `jvmMethodDesc` (`grep -h '\bFN(' <the four files> | grep -v '^\s*//' | wc -l`
   in the base build and at dd28658a3a). The wrappers and every boolean form are deleted;
   `jvmMethodDesc` is folded into the METHOD role. Three lines whose position holds one value keep
   PARAMETERS, the answer they gave: `OverloadSet.getSignature`, twice (OverloadSet.java:687,
   :749), and `CodeGen.forVarRef`'s imported variable (CodeGen.java:8408); at a tuple type each
   would give two types at one position (read in the code; the skeptic's run shows it for the
   imported variable, NEW-K1-1).
3. **Two builds of different code compile the same class files, the stamped classes included,
   where the change is a consolidation.** Measured once: the base build of 2350a5d511 and K1's head
   dd28658a3a, every cache starting empty on each side, compiled the prelude's five components,
   the one library's fourteen, CC64Mandelbrot and CC64MandelbrotStored, and the three microGPT
   quick checks, and ran the five programs at one thread with the loader's `expanded.jar`; the
   review's `jarcmp.py` printed `TOTAL jars 243, entries 32835, classes 25548, jars differing 0`; the
   25,548 count the one library's 2,196 classes once in each of the six caches folders that hold them:
   3,472 classes compiled (the prelude's 476, the one library's 2,196, the programs' own 800), 10,972
   stamped by the five runs, and 124 native wrappers. The skeptic's run of the oracle on the same code
   printed the same line (SKEPTIC.md, "The byte oracle").
   No compared class holds a tree's path, so two trees at paths of different lengths compare
   without replacement. Both sides' verifier logs hold no "Fail over" line and the runs no
   VerifyError; CC64Mandelbrot stamps 314 classes, CC64MandelbrotStored 887, the quick checks
   3,380, 3,628 and 2,763. A one-bit flip in one class of a copy of a jar is caught (`jars
   differing 1`, exit 1). Detail: REPORT.md, section 3.

## For FACTS

**F-378, a sentence added** (nothing in it is made false): after "A dispatch method's arm for a
member at a tuple passes the tuple so too (F-453).", add: "Both layers compute the spread form
by one run-time function, `runtimeSystem/Flatten` (`spread`, `spreadParameter`, `tupleElements`),
and each descriptor call of the code generator names its position's role, `Flatten.Role`
(K1's REPORT, section 1)."

**F-354, sentences made false, with the words that make them true:**
- "Before these orders were fixed (R-996), the prelude's jars of two builds of different code
  differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the
  tests, not a comparison of jars, are the check that a change of the compiler left the compiled
  code as it was." Now true: "Before these orders were fixed (R-996), the prelude's jars of two
  builds of different code differed in 32 of 590 classes (probe Y); since the fix, two builds of
  different code, the base build of 2350a5d511 and rung K1's consolidation at dd28658a3a, each
  compiling cold its own tree's sources, gave the same class files, compared entry by entry in 243
  jars and wrapper classes: the prelude's 476 classes, the one library's 2,196, the CC64 programs' and
  the three quick checks' own 800, their native wrappers, and the 10,972 classes that the five
  programs' runs stamped (K1's REPORT, section 3, and its SKEPTIC.md); a consolidation is checked by
  that comparison."
- "the frames fix alone stamped 887, the probe's registry 918, and the landed registry's count is
  not measured" Now true: "the frames fix alone stamped 887, the probe's registry 918, and the
  landed registry, at version 69, stamps 887 (both builds of K1's oracle)".

**F-354, a limit narrowed** (from the skeptic's run): its "wherever the source sits" holds for a
program, not for a component of the library compiled from another tree than `FORTRESS_HOME`, whose
api the source path then finds in `FORTRESS_HOME`'s copy: the base build's code, compiling the K1
worktree's prelude and one library, byte-identical to its own, gave 31 of 243 jars otherwise than
compiling its own; the two classes read, `List$minSize` and `CompilerLibrary$NN32_MAX`, each write a
numeral at a built-in number type through a numeral coercion place (`getstatic
List."\=numeral\%coercion\%0"` in place of `ldc 44` and `FZZ32.make`); the cause was not looked
for, and no program of a user's compiles the library so. The choice a later
worker would get wrong: each side of a byte oracle compiles its own tree's library, `FORTRESS_HOME`
and the sources one tree (SKEPTIC.md, "The byte oracle").

**F-521, a limit narrowed:** "`testSystem`, `testSpecData` and the CC64 stress programs were not
run on it, so the stamped counts of F-354 and F-537 are not measured on this code." Now true:
"`testSystem` and `testSpecData` were not run on it; the CC64 stress programs and the three
quick checks were, at 2350a5d511 and at K1's dd28658a3a, with no "Fail over" line and no
VerifyError, CC64MandelbrotStored stamping 887 classes (K1's REPORT, section 3)."

**A new entry**, in the section of F-378 (Landed semantics) or of the compiled path's
architecture: **Tuple spreading is one run-time function, `runtimeSystem/Flatten`, and every
descriptor call of the code generator names its position's role.** The function reads internal
names and descriptors only and depends on no class of the checker or of `nodes`, so the class
loader runs it; the roles are `Flatten.Role`'s values, each a form (descriptor or class name, a
tuple spread or boxed, a special type as its interface): PARAMETERS spreads a declaration's one
tuple parameter; ELEMENT, RESULT, LOCAL and FIELD are descriptors with a tuple boxed; CAST_TARGET
and CLASS class names; INTERFACE an interface position; METHOD an arrow's method descriptor. The
choice a later worker would get wrong: a new position takes a role, never a flag or a second walk
over a tuple's elements; a representation rung extends `Flatten`. Limits: three lines keep
PARAMETERS at a one-value position (OverloadSet.java:687, :749; CodeGen.java:8408); the dispatch
method's parameters keep PARAMETERS per joined type (OverloadSet.java:957, :969); generateCall's arm
conditions read the member's parameter type (OverloadSet.java:1557, :1569), and the callee's
binding of a lone tuple parameter (`CodeGen.addParams`, CodeGen.java:4353; `generateFunctionalBody`'s
count, :4214-4219) and the call's spread of a tuple-typed argument (`evalArg`, CodeGen.java:9435,
reached from `forOpExpr`'s test at :7065-7067) decide by their own tests of the syntax tree as those
conditions do. Evidence: the byte oracle across the base build and dd28658a3a, 243 jars and wrapper
classes, 0 differing, and
`tests/DispatchArgumentShape.fss` (A13, A14, A15) under walk and compiled on the one library.
Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, sections 1 and 3.

## Ledger

No row closes and none is rewritten. One is new, from the skeptic's run, below. Rows that cite a
file K1 edited stay open, each
because K1 changes no behaviour: REPORT.md, section 7. A ledger row's reproducer that names
`tests/OverloadSingleParamUnbounded.fss`: none open (R-534 and R-1130, which cite it, are FIXED).

For section 12, "The compiled path: constructs, crashes and the switch-over":

| NEW-K1-1 | on the compiled path a component that reads a top-level variable of a tuple type that it imports dies as its class loads, `ClassFormatError`: `(a, b) = corner` for an api's `corner: (ZZ32, ZZ32)`; walk gives the pair | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/variables.tex`, "Top-Level Variable Declarations" | ProjectFortress/compiler_tests/XXXImportedTupleVariableCompiled.test | climb batch 42b rung K1 | siblings: R-1055. 'ClassFormatError: Field "ONLY" in class XXXImportedTupleVariableCompiled has illegal signature "L…FZZ32;L…FZZ32;"', under the prelude and the one library: the importer's binding of the variable takes its field's descriptor by the PARAMETERS role, which spreads a tuple (`CodeGen.forVarRef`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8408` at 07fcbfecd4; at 2350a5d511 `jvmTypeDesc(ty, thisApi())`, the same answer), where the declaring component's field holds the pair boxed. Alike on the base and at K1's head; walk prints `PASS` on both. No workaround tried. |

## Handover

K1 landed tuple spreading as one run-time function, `runtimeSystem/Flatten`, with `Flatten.Role`
named at every descriptor call of the code generator; the byte oracle across the base build and
dd28658a3a compares 25,548 classes with none differing; the guard `tests/DispatchArgumentShape.fss`
(commit 4937c1795f) holds A13, A14 and A15 and the team's pair `h`.

## Revival change

**The change.** The team's compiled path decided tuple spreading in several places of both layers:
`NamingCzar.jvmTypeDesc`'s `forTupleType` and its flag `boxed`, the clone `jvmMethodDesc`
("Clone of above, to clean things out, TYPE DESCRIPTORS != METHOD DESCRIPTORS"), the bridges of
`CodeGen` and `OverloadSet`, the loader's `Instantiater.visitMethod`, and a flag of
`InstantiationMap` overridden to false ("Quit flattening tuples!") with a second closure field
behind it ("This is a hack"), each call choosing a descriptor's form by flags
(`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1597-1641`,
`runtimeSystem/InstantiationMap.java:234`, `runtimeSystem/MethodInstantiater.java:81-84`, at
2350a5d511). The tree now decides it in one run-time class, `runtimeSystem/Flatten`
(`Flatten.java:14`), which both layers call, and each call of the code generator names the role of
its position, `Flatten.Role`; nothing a program does changes, as the byte oracle across two builds
shows (25,548 classes, 0 differing), and `tests/DispatchArgumentShape.fss` holds the argument's
shapes that spreading must keep. The reason: the representation program extends the spread to
value types, and on several copies chosen by flags each extension would add a copy; the curator's
words: "I fear we must perform some kind of refactoring of the existing code to simplify where
things sit before we go and make the architecture more complex, because it will collapse under its
own weight if we do not consolidate." For the skill's compiler part: tuple spreading is one
function, its class `runtimeSystem/Flatten`, its roles `Flatten.Role`; a new site where code
chooses a value's representation outside the sites the design documents name is a defect; three
older kinds of site, the callee's binding of a lone tuple parameter, the dispatch method's arm
conditions and the call's spread of a tuple-typed argument, still test the syntax tree, and wait for
a later consolidation.

**Provenance.** Rung K1 of climb batch 42, run 2 (42b): the compiler architecture review's
consolidation K1, at the curator's principle "consolidate before complicating" and his "Yes" to
dropping the test first for K1; fork X4's defaults (a string-level function in `runtimeSystem/`,
roles named in code, `jvmMethodDesc` folded); the proposal of 11:51 UTC on 2026-12-14 that the
skill's compiler section teach the landed architecture.
