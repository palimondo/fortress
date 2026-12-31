<!-- The chunk "dispatch": the terms that a reader of its ten entries lacks, each with the entries that use it and the place where the skill should define it; and the sentences of the skill that these entries make false, and the rules of work that no skill has yet. -->

# Terms, for the orientation workflow

All belong into `fortress-repo`, `references/compiler.md`, unless another place is given.

- **slot**: name and descriptor of a JVM method that a class has to answer. F-455, F-667.
- **plan of a class**: list of the slots of a trait's or an object's class, and of what stands in each. F-455, F-667.
- **bridge**: method that only calls another method of the same value, at another name or descriptor. F-455, F-640, F-667.
- **forwarding method**: method that only calls the static method that holds a trait's code, or another component's function. F-455, F-640, F-667.
- **finder**: method that stands in a class for a generic dotted method, and answers the closure of its body at the static arguments of the call. F-455, F-667.
- **dispatch method, arm**: method that chooses among the declarations of a name by its arguments; one of the declarations in it. `SKILL.md` has the first, and not the second. F-455, F-473, F-640, F-667.
- **template, stamping**: class file of a generic declaration; the making of an instance's class from it. `SKILL.md` describes both, and does not name the second. The skill has "stamp" for the hash of the build (`implementation.stamp`), so the definition has to tell the two apart. F-385, F-667, F-672.
- **schema**: arrow type of a declaration with its static parameters still in it. The entries say it in words since the second round; the code has the name (`Overloading`, `CodeGen.takenBy`). F-664, F-669.
- **static brackets**: brackets `⟦ ⟧` in a class's name, which hold the static arguments. F-672.
- **trait's class**: JVM class beside a trait's interface, which holds the code of the trait's methods as static methods (`$DefaultTraitMethods`). F-385, F-455, F-668.
- **run-time type, descriptor**: object of the run time that stands for a Fortress type (`RTTI`). It is not a JVM descriptor, which is the text of a method's parameter and result types. F-385, F-473, F-668, F-672.
- **wanted, left**: type at which whoever compiles an expression needs its value; type at which the expression's code left it on the stack. F-377, F-473, F-640.
- **opened size, opened variable**: fresh name that the checker gives a size or a type that a value of a closed trait hides. F-377, F-640, F-667.
- **payload class**: class of the run time, written by hand, that carries a number's value, as `FRR64`. F-455 says "a class written by hand". F-455, F-640.
- **self-typed trait**: trait `C[\X\]` whose parameter `X` extends `C[\X\]`. F-225 defines it. F-377, F-385.
- **covering function**: wider function of an api that covers a narrower one in the export check. F-677 defines it. F-640, F-667.
- **`Wanted.ANY`, `Wanted.NOTHING`** (added by the judge, from the second cold read): any type will do, so the value stays as the expression makes it; no value is wanted, so it is dropped. `ANY` is not the Fortress type `Any`. F-640.
- **caller's set** (added by the judge): overload set of the component in which a call or a reference stands. F-444 defines it. F-473.
- **methods that meet** (added by the judge): two methods of a generic type that get one name and descriptor at an instance. F-409 has it. It is another thing than the meet of two parameter types in the Meet Rule. F-455.

## For the skill writer

Sentences that are false now, at `3d82b9173c`:

- `.claude/skills/fortress-repo/references/compiler.md:72` to `:75`: "But a call can run the less specific body, with no error, where an inherited overload of the name is one of these (ledger R-1464)", with its three points. False by F-455: the plan answers each, and R-1464 is closed. The line before cites F-490, which is merged into F-455.
- `.claude/skills/fortress-repo/references/compiler.md:119`: "But there it stops with `OptionUnwrapException` on a varargs method, or a generic varargs function, where another declaration of its name has the same number of parameters". False by F-455 and the rows: a varargs method is refused with a message, and only where some arguments can fit both (R-1086); a generic varargs function is refused with a message (R-1228).
- `.claude/skills/fortress-repo/references/compiler.md:122`: the whole point on an `override` with static parameters (R-1106). False by F-455: what is refused is an override between a varargs method and one without the same varargs parameter (R-1725).
- `.claude/skills/fortress-repo/references/compiler.md:159`: the whole point on a generic operator applied to a pair (R-1056). False by F-669: `compiler_tests/GenericOperatorTupleOperandCompiled` runs it.

Rules of work that the entries touch and no skill has yet. `explorations/compile-ladder/climb-batch-46/RECORD.md`, "Rules from the rungs, for the skills", M and C, hands them over too:

- For `compiler.md`, "Testing an edit here": before and after a change of what a class holds, run `explorations/perf-probes/class-plan/compare.sh WORK libraries`, and then `suites`. It names each method that a class lacks or that runs another declaration, whether a program calls it or not. F-455 keeps the fact of the tool.
- For `compiler.md`, "Before an edit": the code generator compiles an expression by `compile(e, Wanted...)`, never by `accept`. F-640 keeps it as what a change must keep, until the skill has it.
