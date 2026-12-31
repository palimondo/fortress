<!-- Terms that a reader of the chunk "runtime" needs and that its entries do not define, with the entries that use them and where each belongs; and one sentence for the skill writer. -->

# Concepts

I searched the `fortress-repo` skill, its core and its parts, for each term but "variance". "One library" and the compiled path's dispatch method are defined in the core and in `compiler.md`; the terms below are not, or only in part.

| term | entries | what it is | where to define it |
|---|---|---|---|
| generic arm | F-585 | the branch of a dispatch method for a generic overload, which works out the overload's static arguments from the values' types when it runs | `compiler.md`, beside the dispatch method |
| descriptor of a type at run time | F-593 | object of a Java class below `RTTI` that stands for a Fortress type when a compiled program runs; another thing than the JVM's descriptor of a method, which `compiler.md` calls a descriptor too | `compiler.md`; its sentence on a size's descriptor could follow from it |
| stamping | F-584, F-585 | the class loader's writing of a class for one set of static arguments, from the class template of a generic | `compiler.md`, or the core where it says that these classes are never on disk |
| opening a value to its size, the opened size | F-585 (F-456 owns it) | the checker gives a fresh size to a value whose static type does not name one, and the compiled call reads that size off the value when it runs | `compiler.md`, beside the generic arm, since both load the callee's instance at run time; added by the judge from the second cold read, where the few words at F-456 carried the sense and the verb was new |
| variance, `covariant`, `contravariant` | F-593 | the team's two modifiers on a trait's static parameter | the orientation; P-62 has the substance |
| store of components | F-627 | the place that keeps components unchanged, in the specification's components chapter | nowhere for every worker; the chapter defines it, and few tasks meet it |

Two terms now stand in the entry that owns them: the general `=`, by its form, in F-622, and the compound component in F-627, with a few words in F-628.

## For the skill writer

- `explorations/coordinator/tools/orientation/regression/key.md:231`, "A program's own number type beside a library's number compares by `SEQV`, unless it declares an `=` (F-622)": too wide. A type with an `=` for two of its own values compares so only with a number whose type converts into it; for another number it needs an `=` declared for that number's type (F-622). The file belongs to the orientation workflow and is no skill.
- No rule of work stands in the ten entries.
