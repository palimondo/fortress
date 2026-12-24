# Rung N of climb batch 45: the lines for the record

## FACTS

**A new entry**, in "Execution model", beside F-538:

- **A compiled name has one reader and one writer, `runtimeSystem/CompiledName.java`, and two spellings with one border between them.** `CompiledName.read` takes a name of the code generator or the class loader apart into its stem, static arguments and rest, each argument a name again; `ofClass` reads the name that a class file or the JVM gives; `kind()` says what a name names, a tuple, an arrow, a size, a stamped class, a generic function's class; `text`, `spell` and `spellAtOperators` write one. A descriptor is read by `Naming.descriptorTypes` and translated by `Naming.mapDescriptor`. The two spellings are the team's (`Papers/Implementation/TypeMapping.tex`): the code generator and the class loader compute with the readable one, `C$Box⟦T⟧`, and a class file holds the escaped one; only `Naming`'s methods of mangle and demangle go from one to the other. A schema, the arrow after ✖ or ✚, only tells declarations of one name apart, so nothing in it is replaced where the class loader stamps a class. Of a template's names, a static parameter replaces a type, a size or an operator wherever a class or a descriptor names one, and in a method's name an `opr` parameter alone. Limits: a name in a string constant stays in the readable spelling; `ManglingMethodVisitor` tests the prefix `Union⟦` by itself; three methods of `CodeGen` count a descriptor's parameters by mangling it (`coveredApiCallTarget`, `forwardToMember`, `forwardToPrincipal`), where `Flatten.parameterCount` answers the same; a component whose name is a static parameter's (NEW-N-2) and two slashes in an operator argument (NEW-N-3) are read wrongly. Without it, a worker writes the next loop over brackets and commas, or escapes a name twice. Test: `runtimeSystem/CompiledNameJUTest`; `compiler_tests/FieldNamedAsStaticParameter`, `GenericOperatorSlash`, `OprInstancesApart`. Detail: `compile-ladder/rung-one-reader-of-names/REPORT.md`; every place that reads or writes a name: `perf-probes/names/REPORT.md`, section 8.

**F-385:** the method `xlationForGeneric` is now `xlationFor`. The fact stands.

**F-603:** two phrases change.
- "so that the class loader can read the name and the members of apis `A.B` and `A_B` stay apart" is now "so that the members of apis `A.B` and `A_B` stay apart; the class loader reads a set's name in either form, since a comma outside the brackets belongs to the name (`CompiledName.read`)".
- Among the limits, "a generic operator whose name holds a slash kills its caller's class load (R-1636);" goes.

**F-538 needs a correction, by the probe's measurement** (`explorations/perf-probes/names/REPORT.md`, sections 4.4 and 5.6, `sizes.txt`, `tools/Sizes.java`, at 04d3f8648b): the names of the compiled path's classes, members and descriptors are 70.1 % of the class bytes of the one library's 14 jars (4,338,781 of 6,186,633), and 81.3 % of the 894 classes that `CC64MandelbrotStored` stamps; a compact spelling can take them to 60.6 % and 46.8 % of their bytes, not to 12 %, since the JVM reads each class name in a descriptor as it stands. Limits: the count takes each constant once and leaves string constants out; the entry's 48 % counts only names that hold `⟦` or `fortress/`, in one jar. Without it, a worker plans for a saving that no spelling reaches.

**From the probe, for the rung of the compact spelling:** nothing in either library's class files has a package-private member, so a class could move to another package without an `IllegalAccessError`: a scan of the access flags of the 2,795 classes in the jars of both libraries at 04d3f8648b; Java's own run-time classes are not counted. No run of this rung repeats it.

## The gap ledger

**R-1630 closes:** commit `9a79ebe08e`, test `FieldNamedAsStaticParameter`.

**R-1636 closes:** commit `9a79ebe08e`, test `GenericOperatorSlash`, which was `XXXGenericOperatorSlash`.

**Three new rows.** NEW-N-1 in section 5, "Overloading on the compiled path: checker and dispatch"; NEW-N-2 and NEW-N-3 in section 12, "The compiled path: constructs, crashes and the switch-over". No test names a row's number.

| NEW-N-1 | the code generator stops, 'Expecting a TypeArg when checking genericity', at an overloaded set with a declaration whose static parameter is bounded by a type at an operator argument: `pick[\T extends Op[\+\]\](b: Box[\T\])` beside `pick(b: Object)` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/trait-parameters.tex`, "Operator Parameters"; `basic/overloading.tex`, "Overloading Resolution" | ProjectFortress/compiler_tests/XXXOprBoundInSet.test | names probe; climb batch 45 rung N | siblings: 413, 1568. `OverloadSet.isGeneric` (`compiler/OverloadSet.java:2137-2149`, at 0ab40040f1) reads type and size arguments and throws a `CompilerError` at any other. Walk runs the program. |

| NEW-N-2 | compiled, a call in a generic function whose static parameter has the name of its component goes to a class named after the static argument: in `component N`, `f[\nat N\](): ZZ32 = five() + N` dies at `f[\3\]()`, 'NoClassDefFoundError: 3' | NEGATIVE-VERIFIED | implementation gap (runtime) | `basic/declarations.tex`, "Namespaces" | ProjectFortress/compiler_tests/XXXComponentNamedAsStaticParameter.test | climb batch 45 rung N | sibling: 1630, the same of a method's name. The class of `five` is the component's, `N`, and the loader's stamp puts the static argument in the place of each name without package, component or static arguments that a static parameter has (`runtimeSystem/InstantiationMap.java:36-41`, through `MethodInstantiater.java:251`, at 0ab40040f1). So on the base 4b11603bae too. Walk runs the program. Workaround: name the static parameter apart from the component. |

| NEW-N-3 | compiled, an object at an operator argument whose name holds two slashes together does not load: `Op[\///\](5)` for `object Op[\opr ODOT\](v: ZZ32)` dies, 'ClassFormatError: Illegal class name "...$Op❮///❯$RTTIc"' | NEGATIVE-VERIFIED | implementation gap (runtime) | `basic/trait-parameters.tex`, "Operator Parameters"; `basic/operators/operator-app.tex`, "Operator Names" | ProjectFortress/compiler_tests/XXXSlashesInOprArgument.test | climb batch 45 rung N | sibling: 1636, the same in a generic operator's own name. The class of the type descriptor holds the operator between heavy angles (`Naming.oprArgAnnotatedRTTI`, `runtimeSystem/Naming.java:1047`, at 0ab40040f1), and the escaping takes a slash there for a package's end: it counts the Oxford brackets alone as nesting (`:816-840`). At one slash, `Op[\/\](4)`, the name is legal and the program runs. A trait at `///` dies so too. On the base 4b11603bae too. Walk runs the program. |

**R-365, its whole new line,** with the second route that the probe found (its D-1). The row had no room for a note:

| 365 | a function with no declared return type whose body is an `if` of two object types fails at class load on the compiled path: `pick(b: Boolean) = if b then Box(1) else Pt(2) end` compiles and dies with `VerifyError: Bad return type` | NEGATIVE-VERIFIED | implementation gap (codegen) | `Specification/basic/functions.tex`, "Function Declarations"; `Specification-1.0-frozen/basic/expressions/if.tex:66-67`, "If Expressions" | `ProjectFortress/compiler_tests/XXXUnionReturnRungS.test` | climb batch 3 rung S's skeptic | siblings: R-367, R-695. The method descriptor returns the union class `Union⟦Pt,Box⟧` (`NamingCzar.jvmTypeDesc`'s `forUnionType`), while `areturn` has `java/lang/Object` on the stack. A function expression dies so too, in its class's `apply`: `g = fn (n: ZZ32) => if flag(n) then Lo else Hi end`, called as `g(5)` (`explorations/perf-probes/names/programs/UnionClosure.fss`, run at 0ab40040f1); one method that answers a name and a descriptor for both sides would hold the repair. Workaround: declare `: Object`; the program then prints `Box`, `Pt`. Walk runs both. full text: history, R-365 |

The probe's D-3, two instances of an object at different operators, needs no row: it is repaired in `9a79ebe08e`, test `OprInstancesApart`. R-1568, its sibling, stands: `XXXOprArmDispatch` still fails.

## The specification

No sentence is made false.

## PLAN

- The line of the code generator that lists R-1636 among climb batch 42d's settled fixes: done.
- P-194's first half is done, the one encoder and decoder. Its second, the compact spelling, is the probe's fifth patch (`explorations/perf-probes/names/patches/5-compact-spelling-trial.patch`) and waits for the curator's word on the probe's question, section 6 of its report. `Respell -Dsets=true`, without `-Dslash`, shows then that nothing else changes.

## Revival change

Revival change: none. The names keep the team's spelling, and the three repairs bring the tree to what the team's specification says of a dotted call, of an operator's name and of overloading. In the class of a generic operator whose name holds a slash, the slash is now escaped, which the team's papers on the names do not speak of.
