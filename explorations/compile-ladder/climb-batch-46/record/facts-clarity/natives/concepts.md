<!-- Terms that a reader of the chunk "natives" needs from the skill, and the sentences of the skill that the chunk finds false. -->

# Concepts

| Term | Entries | Where it should be defined |
|---|---|---|
| native binding (a declaration whose body is `builtinPrimitive("…")`) | F-666, F-298, F-299, F-322 | `fortress-repo`, `references/compiler.md`, the terms at its head, beside "helper", which stands there |
| glue class | F-298, F-299 | the same place; `references/interpreter.md`, "Natives", has it |
| wrapper class (the generated class `native.…` that calls a helper) | F-666, F-298, F-308 | `references/compiler.md`, "Natives" |
| template, instance, stamping | F-671 | `references/compiler.md`, the terms at its head |
| descriptor, in its two senses: the JVM's text of a type or a method, as in F-298's `NativeHelper`; and the run-time object of a type, whose class ends in `$RTTIi` or `$RTTIc`, as in F-671 | F-298, F-671 | `references/compiler.md`, the terms at its head |
| plain function (one without static parameters; the class of its closure has no template) | F-671 | `references/compiler.md`, the terms at its head |
| the class of a union type | F-671, F-675 | `references/compiler.md`, "The runtime" |
| the Java interface of `Any`, which every compiled Fortress value has | F-666, F-299 | `references/compiler.md`, "Natives" |
| `Entry` (the JVM method in which a declaration's code stands; not the entry of a cache) | F-675 | `references/compiler.md`, the terms at its head; F-667 has it |
| finder (the method by which a generic method's instance is found) | F-675 | `references/compiler.md`, the terms at its head |
| dispatch method, arm | F-675 | `references/compiler.md`, the terms at its head |

## For the skill writer

Paths under `.claude/skills/fortress-repo/references/`.

- `compiler.md:257`: "at the parse, the compiled path, and not walk, rewrites the body as a call of the method through a generated `import java`, with `self` first in a trait or object (`compiler/BuiltinPrimitiveRewriter.java`)" and "(`NamingCzar.fortressTypeForForeignJavaType`)". F-298: a node, made in the first desugaring on both paths; F-666: the table.
- `compiler.md:257`: "It reads the Java type `String` as `JavaString` against the prelude, and as `String` against the one library." F-322: at a parameter, `FlatString` alone.
- `compiler.md:260`: "If the string names a glue class or anything else outside that package: 'Variable builtinPrimitive is not defined.'" F-298: against the prelude alone. Against the one library the program compiles and stops when it runs (R-?1).
- `compiler.md:261`: "If the declaration has a varargs parameter: the same message (ledger R-849)." F-666: 'no Java type carries the declared type of parameter …'.
- `compiler.md:262`: "If the declaration is a local function or a method of an object expression: the same message. The rewrite reaches only a component's declarations and the members of its traits and objects (ledger R-865)." F-298: both get the node; an object expression does not compile (R-375).
- `compiler.md:264`: "`compile`, `disambiguate`, `grammar`, `desugar` and `typecheck` rewrite the body. `parse` and `api` do not, so they accept a misspelt helper." F-298: `disambiguate` and `grammar` accept it too.
- `compiler.md:268`: "The count stage and the distance stage check the interpreter's library with the same rewrite." F-298: no rewrite.
- `compiler.md:270`: "or a declaration with a varargs parameter, does not stop the check" (ledger R-849). F-666: it is refused.
- `compiler.md:271`: "A component that imports a DSL grammar is parsed by other code (`GraphRepository.syntaxExpand`), which does not rewrite its bindings. So, as for a glue class, no Java signature checks them." F-298: its bindings are nodes like any others.
- `compiler.md:276`: "The helpers have fixed names (`NamingCzar.java:390-401`, `:507-521`)", "The rewrite then passes that value through the matching transfer helper" and "The transfer helpers return their argument unchanged." F-308: the row of `NativeTypes` names them, the code generator calls them, and the one into `Char` checks the range.
- `compiler.md:278`: "If the class has more than one method of the helper's name and number of parameters, the rewrite adds no transfer helper. The checker then reports …" F-308: an overloaded helper gets them; test `compiler_tests/NativeHelperOverloadedNN32Compiled`.
- `compiler.md:280`: "It skips a method declared `private`, … and a method with a `byte`, `short` or array type at a parameter or at its result." `compile-ladder/rung-native-operation-node/REPORT.md`, section 9: an array type that has a row gets its wrapper; a `byte`, a `short` or an array without a row stops the import.
- `compiler.md:285`: "so the message is 'FortressBuiltin.StringVector is undefined.' (F-321)". F-321 is gone; the message is 'No Fortress type (yet) for foreign Java type descriptor …' (R-368).
- `compiler.md:162`: "An `atomic` block or expression, a `try` or a `label` block can fail with a `VerifyError` at class load in two places: …" F-674: they begin with an empty stack wherever they stand.
- `interpreter.md:206`: the row of `JavaString`. F-666: the one library has no such row.
- `interpreter.md:207`: "`String` | `String` | as `self` or as the result, and with the trap below". F-322: as the result alone.
- `interpreter.md:213`: "But walk carries a parameter declared at such a type in `String`, by the type's name alone, and does not refuse the binding." F-666: it is refused.
- `interpreter.md:217`: "'not found' or 'names no static method of'". The message is 'builtinPrimitive names no static helper: …', as on the compiled path.
- `interpreter.md:222`: "The check has two gaps", with R-864 and R-928. F-299 has two more: a binding with a contract (R-1806) and a wider result, or none (R-1807).
- `interpreter.md:227`: "and a helper bound in a method of `String` as `self`, receive the wrong text for a `CatString`". F-322: such a binding is refused at load. The sentence stays true for a glue class (R-846).
- `interpreter.md:231`: "The compiled path's generated `import java` (`compiler.md`, "Natives") is not this one." F-298: none is generated.
