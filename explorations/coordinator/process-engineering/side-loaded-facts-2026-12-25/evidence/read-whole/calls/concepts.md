<!-- Terms that a reader of the chunk "calls" needs and that its entries do not define, with the entries that use them and where each belongs; and the lines for the skill writer. -->

# Concepts

| term | entries | what it is | where to define it |
|---|---|---|---|
| functional method | F-444 | method with `self` among its parameters, called like a function | the orientation, with multiple dispatch |
| declared domain | F-444 | set of argument types that a declaration's parameter types accept at some instance within its bounds | `revival-changes.md` has it, under "Overloads may differ in their static parameters"; the orientation could name it |
| chosen declaration, applicable declaration | F-444, new entry | the one that the checker takes for a call; one that takes the call's static argument types | `compiler.md`, with dispatch |
| dispatch method, arm | F-444, new entry | method that the code generator writes for an overloaded name, which tests the run-time types; one of its cases | `compiler.md`, with dispatch |
| type assumption | F-444 | `e asif T`: the value taken at type `T` for the call around it | the orientation |
| opened size | F-443 | a size that the checker gives a value for one call, where its own is known only as the program runs | `compiler.md`; F-456 has the substance |
| wall, switch-over | F-443 | failure that only a tree shows whose compiled path is switched onto the one library; that switch itself. `compiler.md` has "code-generator wall" for another thing, a construct that the code generator cannot compile | `compiler.md`, beside "code-generator wall", or with the two libraries in the core |
| cover (of the export check) | F-444, new entry, F-282 | relation of two functions of an api by which the component needs only the wider one. The skill has "cover" for the Meet Rule's declaration | `library.md`, with the export check |
| `PureList` | F-443 | the library's second list type, a component of its own beside `List` | `library.md` |
| header, signature | F-444, new entry | a declaration's name and parameter types; the same as the JVM method has them | `compiler.md`, with dispatch |
| instance (of a generic trait) | F-592 | the trait at given static arguments, for which the class loader makes a class | `compiler.md` |
| run-time descriptor | F-592, F-593 | object that stands for a type at run time (`RTTI`) | the same |
| numeral coercion, default type of a numeral | F-599 | coercion whose parameter is a numeral type; the type that a numeral takes where nothing gives it one | `revival-changes.md`, "Numbers", has both |
| `AnyIntegral` (added by the judge, from the second cold read) | F-443, F-599 | the library's trait above every integer type; a parameter of this type takes any integer, and a numeral there keeps its default | `revival-changes.md`, "Numbers", names it in passing, under the integer power; it could stand with the number types |

I did not search the skill for each term. The three places named in `revival-changes.md` and `compiler.md` I read.

## For the skill writer

- No sentence of a skill was found false. `compiler.md:71`, "the declarations that the calling component declares or imports", is right, and F-444 now says the same.
- `references/sources.md:2651`, "Visible is what the calling component imports, by F-444": F-444 now says "declares or imports".
- No rule of work stands in the entries.
