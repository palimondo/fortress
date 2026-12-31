<!-- The re-sort, chunk "classes": the terms that a reader of its entries may lack, with where each should be defined, and what the skill writer has to mend. -->

# Concepts of the chunk "classes"

| Term | Entries | Where it should be defined |
|---|---|---|
| stack-map frame, and a join in one: the common supertype of two types that reach one place by two control paths | F-536 (frame), F-537 (both); F-521 defines the join | `fortress-repo`, `references/compiler.md`, at its bullet on class-file version 69, which names the frames |
| header of a class: its access, superclass and interfaces | F-537; F-536 says it | the same bullet |
| the type-checking verifier, the old verifier, the fall-back at version 50 | F-536 | the same bullet |
| stamped class, to stamp: a class that the class loader makes from a generic template at given static arguments | F-537 (says it once), F-538 | the same part, where it says that the class loader rewrites a template |
| schema: the arrow type after ✖ or ✚ in a compiled name, which tells declarations of one name apart; nothing in it is rewritten when a class is stamped. ✖ stands before the schema of a generic method's name, ✚ before that of a closure's class (`runtimeSystem/Naming.java`, `HEAVY_X` and `HEAVY_CROSS`) | F-646's new entry; F-36, F-354, F-372, F-474, F-490 and F-603 outside the chunk | `fortress-repo`, `references/compiler.md` |
| payload class: the Java class that holds a number's value, as `FZZ32` | F-536 | `fortress-repo`, `SKILL.md`, beside its sentence on `FRR64` |
| class writer: `ManglingClassWriter`, by which the code generator and the class loader write each class | F-536, F-537 | `fortress-repo`, `references/compiler.md` |
| descriptor, for a JVM descriptor and for a type's run-time descriptor (`RTTI`) | F-538, F-646 mean the JVM's | `fortress-repo`, `references/compiler.md`: one word for two things |
| root api | F-589 | `fortress-repo`, `references/build-and-caches.md` |
| the two stress programs `CC64Mandelbrot` and `CC64MandelbrotStored`, in `explorations/cc64-stress/` | F-536, F-537, F-538 | `fortress-repo`, `references/compiler.md` |
| the registry: the table of class headers from which the class writer answers the common supertype of two types; F-536 and F-537 name it by a pointer to F-521 | F-536, F-537 | `fortress-repo`, `references/compiler.md`, at its bullet on class-file version 69 (added by the judge, from the second cold read) |
| a union at the JVM: a class with a name such as `Union⟦A,B⟧`, which the class loader writes itself, from no template (`InstantiatingClassloader.instantiateUnion`); a method's and a field's descriptor has `Object` in its place | F-537, F-646 | `fortress-repo`, `references/compiler.md` (added by the judge) |
| the name of an overloaded set, which is made of its members' names | F-646; F-603 owns it | `fortress-repo`, `references/compiler.md` (added by the judge) |
| a fact that a component publishes, and that another component's code takes: not an entry of FACTS | F-589; F-630 owns it | `fortress-repo`, `SKILL.md`, "The caches", where it says "what the code took from another component" (added by the judge) |

## For the skill writer

No sentence of a skill was found false at the base, `6f6a87fc66`. Since climb batch 46's code, `references/compiler.md`, lines 241 and 242, name `compiler/codegen/ManglingClassWriter.java`, and the class lies in `runtimeSystem/`. That batch's record corrects it.

No rule of work is left in an entry without a home: the two that left F-589 stand in `references/build-and-caches.md`, line 57.
