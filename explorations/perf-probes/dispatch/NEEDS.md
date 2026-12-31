<!-- What the probe dispatch needs of the one place that the probe takes makes, which says how a declaration reads: for which declarations, in which form, in which phase, and which places each of the two changes. For the worker of takes, 31 December 2026, before either design. -->

# What the dispatch asks of `takes`

The dispatch method asks of each declaration: does it take these values, and at which static arguments? The first half is a reading of the header, and that is yours. The tests at run time, the choice of the static arguments and the order of two declarations are mine, and they read nothing of a header but through you.

**For which declarations.** Top-level functions; functional methods, with their trait's static parameters; dotted methods, getters and setters; each also from an api, and each also at given static arguments (an inherited method at its trait's, a call's written ones). No coercions and no constructors: no dispatch chooses among them.

**What I ask, for one declaration `d`:**

1. **The domain as one type**, with the varargs kept: `(A, B...)` as a `TupleType` with its `varargs`, `()` for no parameter, and the bare type for one. A value that is held as one (`t: Any = (3, 4)`) is tested against this, at whatever length it has.
2. **The reading at n values**, or "takes no n values": the type for each of the n places, **and where each value goes**: to a parameter of its own; to an element of a lone tuple parameter; into the array of a varargs parameter; or all n together as one tuple into one parameter, as `x: Any` or `x: T` takes two values. I need the second half to write the call. n = 0 and n = 1 are readings like the others.
3. **The static parameters** that these types can name, in the declaration's order: the kind of each (type, `nat`, `int`, `bool`, `opr`), whose it is (its own, its trait's, a variable of the `where` clause), and all its bounds in one list, those of the header and the `T extends U` of the `where` clause, a bound that names another parameter too.
4. **What is left of the condition**: each constraint that is no bound of an own parameter. That is each comparison of sizes and each equation, `T extends U` on a trait's parameter, and a `bool` condition. **One that you can't read is given as unread, never left out.** Then I refuse to compile it, and no wrong function runs.
5. **The result type**, over the same names.
6. **All of this at static arguments** put in for some or all of the parameters. The parameters that are left stay in 3, and the condition holds the arguments.

**The form.** Syntax-tree types (`Type`, `StaticParam`, `StaticArg`), aliases expanded, `self` as its trait's type with that trait's static parameters. Nothing of the JVM: no descriptor, no class name. In which JVM method a declaration stands, `Entry` answers. An immutable value that Java can read, with no error thrown.

**The phase.** After OVERLOADREWRITE, in the code generator (`OverloadSet`, `ClassPlan`, `CodeGen`), from a `Functional` of the index. And at the end of a call's check, in `STypesUtil.reachedOverloadings`, from an `Overloading`'s arrow type. Both must give one reading.

**Not needed:** a list of the readings at all n. I ask for one n when a call or a class needs it. Keyword parameters: room beside the varargs is enough.

**Who changes what,** so that we don't both do it. In the list of `places.md`: 9, `reachedOverloadings`, and 11 to 16 are mine. 1 to 8, and 10, `providedAndOverridden` (the checker's half of R-1724), are yours. The order of two declarations at n values (`OverloadingOracle`, `atOneParameter`) stays in the checker's rules: you give it the reading at n, and I ask it in place of what `ClassPlan` and `OverloadSet` compare by themselves.
