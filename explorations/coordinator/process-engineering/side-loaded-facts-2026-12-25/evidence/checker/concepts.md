<!-- Terms that a reader of the chunk "checker" needs and that its entries do not define, with the entries that use them and where each belongs; and two sentences for the skill writer. -->

# Concepts

I searched the `fortress-repo` skill for "trait table", "type analyzer", "loose juxtaposition", "oracle", "opened", "phase list", "checked tree", "kept answer" and "publishes". It defines none of them. I did not search for the rest.

| term | entries | what it is | where to define it |
|---|---|---|---|
| loose and tight juxtaposition | F-587 | two expressions side by side with a space, `a b`, or without one, `a(b)`: the grammar's two kinds | the orientation, beside juxtaposition as an operator |
| trait table | F-596, F-621 | the checker's object that finds a type by its name, and that holds the answers which read no static parameter in scope | `compiler.md`, with the checker |
| type analyzer | F-596, F-621 | the checker's object that answers questions on types in one scope of static parameters | the same |
| memo | F-596, F-621 | map from a question on types to its answer, kept so that the question is worked out once | the same, with the rule of F-235 |
| overloading oracle | F-621 | the class that says which of two declarations is more specific, for the overloading check and for the call's set | the same |
| opened type, opened size | F-590 | a fresh type or size that the checker gives a value for one call, where the value's own is known only as the program runs | the same; F-251 has the substance for a type, F-270 and F-456 for a size |
| class header | F-588 | a class's superclass and interfaces, which the code generator reads of another component's classes for a stack-map frame; no method signatures | the same, with the fact of a component |
| fact of a component | F-588, F-596, F-619 | what a component publishes of its bodies, for the code of other components | the same; F-630 has the substance |
| store, kept tree | F-590, F-596 | the entries of the caches that never change, and the checked tree among them | `build-and-caches.md`; F-589 has the substance |
| normal form of a type, formula and its reduction | F-596 | the one form to which the checker brings a type before it compares it; what must hold of inference variables for a subtype or exclusion question to be true, and that condition simplified (added by the judge: the second cold reader lacked both) | the same; F-235 has the rule |

## For the skill writer

- `.claude/skills/fortress-repo/references/build-and-caches.md:82`, "`environment_cache/`: another cache of walk's.": false. Nothing fills it and nothing reads it (F-591).
- `.claude/skills/fortress-repo/references/compiler.md:29`, "The phases' names in the code are parse, ... DESUGAR, OVERLOADREWRITE and CODEGEN.": incomplete. `compiler/phases/PhaseOrder.java` has PUBLISH between OVERLOADREWRITE and CODEGEN (F-619).
- No rule of work stands in the eight entries.
