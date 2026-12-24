# Probe native-node: a native operation is a node of its own

Pieces 7 and 16 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (section 1), probe 5 of its section 4. Piece 7 is finished on this branch. Piece 16 is a design with its decisions (section 5).

Words used here. A *binding* is a declaration whose body is `builtinPrimitive("…")`. A *helper* is the static Java method that the string names, in the package `com.sun.fortress.nativeHelpers`. A *row* is a line of the table `NativeTypes`: a Java type and a Fortress type. A *wrapper* is the generated method in the class `native.<helper's class>`, which takes and gives boxed values and calls the helper. A *transfer* is one of the fourteen helpers `…WithSpecialCompilerHackFor…`, which carry a value between two Fortress types of one Java type.

## 1. What the branch brings

- **A node, `NativeOperation(text, args, helper)`**, and in it `NativeHelper(javaClass, method, descriptor, domain, range)`, the Java method and the Fortress types at which it is read (`astgen/Fortress.ast`). The body of a binding becomes this node before names are bound, on both paths, and stays it to the end.
- **One table, `compiler/NativeTypes.java`**, with one list of rows for each of the two libraries, and in the same class the one rule that sets a declaration against a helper, `NativeTypes.choose`. The checker, walk, `import java`, the writer of the wrappers, the code generator and the publisher of facts read it. The four tables and three chains of method names that held this before are gone.
- **A refusal at the declaration**, with the helper's own overloads: `Native helper …intOverflowingAdd has no overload that fits the declaration's types, (ZZ32, ZZ32)->Boolean: it has intOverflowingAdd(int, int): int.` No argument is converted for a helper any more.
- **Gone:** `BuiltinPrimitiveRewriter` (235 lines), its switch in `Shell`, the whole parse of a component for its imports, `NamingCzar`'s foreign tables and the place where it took a foreign name apart as text, `FortressMethodAdapter`'s conversion tables, walk's own tables `javaFor…` and its own search for the overload.
- **The class files are as before.** The prelude's five components, the one library's fourteen and all 40 wrapper classes are the same, byte for byte, as those of the base build.

