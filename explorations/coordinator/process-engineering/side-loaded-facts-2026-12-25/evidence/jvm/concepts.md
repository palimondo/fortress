<!-- The terms that a reader of the chunk "jvm" needs and that no skill defines, and where each should be defined, for the orientation workflow. -->

# Concepts of the chunk "jvm"

| Term | Entries | Where to define it |
|---|---|---|
| C2, HotSpot's optimising compiler | F-531; F-11 and F-302 outside the chunk | `fortress-repo`, `SKILL.md`, where it names HotSpot. The skill uses `C4` and `C5` for versions of the model program, so a reader can take C2 for a third |
| payload class, such as `FRR64` | F-531, F-533 | `fortress-repo`, `SKILL.md`, beside its sentence on `FRR64` |
| the representation design: the documents 00 to 05 of `explorations/representation-design/`, its store and its layouts, planned and not yet built | F-530, F-544, F-543 | `fortress-repo`, `references/compiler.md`, at its bullet on the array of `RR64`, which names the decisions and not the folder |
| a path in a record entry starts from `explorations/` where it names no other root | all five | `fortress-repo`, the core, where it says how to read the record |
| stamped class, stamping: a class that the class loader makes from a generic template for given type arguments | F-531, in the title of the section that it cites; F-521, F-532 outside the chunk | `fortress-repo`, `references/compiler.md`, where it says how the loader makes a generic instance's class (added by the judge, from the second cold read) |
| kind, slot and layout of the representation table | the design documents that the entries name; the entries now say "primitive type" and "field" | `representation-design/01-table-and-codegen.md` defines them; `fortress-repo`, `references/compiler.md`, should name that document for them |

"Null-restricted" and the null marker belong to F-530 alone, which says what they are.

## For the skill writer

No sentence of a skill was found false.
