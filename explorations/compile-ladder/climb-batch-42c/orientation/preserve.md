<!-- The orientation workflow's preservation check, update mode, for climb batch 42c's landing (run 3): the one rewritten paragraph, "Numbers", "The number types are flat siblings", against the skill's current part, the admission and the sources; no failure of the new text; three destinations outside the folder that do not yet hold their part. -->

# Preservation check: climb batch 42c (run 3), update mode

**Inputs.** The new text, `orientation.md` (123 lines, 21,446 bytes). The skill's current part, `.claude/skills/fortress-repo/references/revival-changes.md`, last changed at `0f19b4a33a` and unchanged on `main` at `9c5a6309c2` (123 lines, 21,463 bytes). `admission.md` and `sources-mapping.md` in this folder. The entries F-379, F-571, P-178, P-166, P-43 and P-160, read whole with `facts-extract.sh`. `sources.md:1388` and `:1456`.

## Failures of the new text

None. The rewrite keeps every rule, condition and path difference of the old paragraph. Neither new sentence says more than its sources.

## Destinations outside this folder that do not yet hold their part

These are not failures of `orientation.md`, and the fix round should not change `orientation.md` for them. The admission names each one as the skill writer's work ("Outside the orientation", items 1 to 3). The old part never held any of them, so nothing that it held is lost. Each is listed here because the brief asks me to open the destination that the table names, and these destinations do not hold their part yet.

1. **The core, `SKILL.md:135`, "Numbers are siblings, not a tower"** (F-571's row: "the core ... (the four's names)"). The list still reads "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` are siblings under `Number`". No part of the skill names `ZZ8`, `ZZ16`, `NN8` or `NN16` (`grep -E 'ZZ8|ZZ16|NN8|NN16'` over `SKILL.md` and `references/*.md`, apart from `sources.md`, finds nothing). Consequence for a worker: until the core is updated, "every built-in number type but `QQ`" plus the core's list gives the same seven types as the old text. The worker learns nothing from the skill about the four types, but loses nothing either.
2. **`library.md`, "The curator's decisions on the library" (`:22`)** (F-571's row: "their limits"). It does not have the four types' limits: no low-bits functions, no implicit coercion into `RR32` or `RR64` (R-1565, `CONTESTED`, `fortress-gap-ledger.md:333`, present), and a plain array from `array1` and `array2`. Consequence: a worker on the library meets these limits only in F-571 and in the library's declarations.
3. **`sources.md`, the source line of the rewritten sentences.** `:1388` (under "Climb batch 31b's update") and `:1456` (under "Climb batch 33b's update") both still give the old sentence's sources: "the seven value objects" and "both libraries declare the seven as value objects ... both paths refuse an object declaration below one of the seven". These are log entries of earlier updates. The new sentences' sources are in `sources-mapping.md` (F-379, F-571, P-178, `FortressBuiltin.fsi:197`, `:262`, `:330`, `:398`, `FortressLibrary.fsi:396`), and a section for this update is owed. The admission's item 3 names `:1388` only, but `:1456` says the same thing.

## What was checked and held

**The diff.** `diff revival-changes.md orientation.md` shows one changed line, `:83`. The other 122 lines are identical byte for byte. So each passage on the admission's list "Passages checked and kept" (`:11`, `:15`, `:19`, `:24`, `:26-32`, `:38`, `:40`, `:49`, `:51-58`, `:73`, `:79`, `:85`, `:87-101`, `:103-107`, `:109`, `:111`, `:113`, `:123`) stands exactly as before. The new paragraph matches the admission's "The paragraph as rewritten" word for word.

**Sentence 1.**
- Old: "Seven are value objects (P-178): `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64`."
- New: "Every built-in number type but `QQ` is a value object (P-178)."
- Is the rule there? Yes.
- Scope on each library: true on both.
  - Under the one library, every built-in number type except `QQ` is declared `value object`: `ZZ8`, `ZZ16`, `NN8` and `NN16` at `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:197`, `:262`, `:330` and `:398`; `NN32` at `:123`; `RR32` at `:41`; `RR64`, `NN64`, `ZZ32`, `ZZ64` and `ZZ` at `Library/FortressLibrary.fsi:294`, `:531`, `:605`, `:692` and `:780`. `QQ` is a trait (`:396`).
  - The compiler's prelude declares its seven types as value objects and declares no `QQ` (`CompilerBuiltin.fsi:103`, `:147`, `:210`, `:273`, `:332`, `:401` and `:444`; F-379: "the compiler's prelude declares its seven number types as value objects (F-388)").
  - `:11` scopes the rules to the one library in any case.
- Could "built-in number type" be read to include the library's other types below `Number`? Three such types are not value objects: `Number`, `AnyIntegral` (`FortressLibrary.fsi:476`, a trait) and `Numeral` (`:466`, a trait that extends `Number`). The orientation keeps all three outside the number types. `:87` calls `Numeral` "a sibling of the number types". `:111` calls `AnyIntegral` "the library's trait above every integer type". `:83` itself puts a program's own type "below `Number`".
- Sources: F-379, "eleven of the twelve number types are objects, `QQ` the trait"; P-178, "Each built-in number type is one `value object` under its own name". The sentence is narrower than P-178's title and equal to F-379's claim. It says no more than either.
- What left the paragraph: the names of the seven. The core's list holds them (`SKILL.md:135`, with `QQ`), so they have a destination that holds them.

**Sentence 2.**
- Old: "No type can extend one of the seven."
- New: "No type can extend one of these value objects."
- Is the rule there? Yes.
- What "these value objects" refers to: the set that sentence 1 names. The nearer plural, "the value object `Ratio`", is an object too, so every reading is true.
- Path difference: kept. Walk's message, 'Attempt to extend object type ZZ32', and the checker's, 'Invalid type in extends clause: ZZ32', are unchanged.
- Sources:
  - P-178: "An object is a leaf, so no type of a program extends a built-in number type".
  - Both refusals cover objects in general, read in the code: `interpreter/rewrite/DesugarerVisitor.java:1464-1465` (`th instanceof Object`), and `scala_src/typechecker/TypeHierarchyChecker.scala:351` (any extended type whose index is no `ProperTraitIndex`).
- Tests: the refusal is gated at `ZZ32` only. Walk's is `tests/NumberTypeExtendRefusedWalk.test`. The checker's is `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`, an `XXX` test that asserts a correct refusal, compiled against the prelude. For the four new types, the refusal is read in the code and not run. The sentence does not name them, so it claims no more than P-178.

**Readers of the paragraph.**
- Regression case 15 (`tools/orientation/regression/key.md:224-236`) quotes the title and the two refusals in its **Skill**. Both are kept. Its (d), "`ZZ32` is one value object in both libraries, the prelude included", follows from sentence 1 and the core's list.
- Two nearby sentences stay true with the four new types:
  - `:49`, "Of the integer types, only `ZZ32` extends `Index`": the four extend `{ AnyIntegral, Integral[\X\] }` only.
  - `compiler.md:37`, "its seven number types are each one `value object`": this sentence is about the prelude.

## Count

- 2 admitted findings checked: F-379 and F-571, the grounds of passage 1, as its 2 rewritten sentences.
- 3 destinations of F-571's row opened: the core, `library.md` and R-1565. One holds its part (R-1565); two do not yet (items 1 and 2 above).
- `sources.md`'s 2 source lines for the paragraph (item 3).
- The other 122 lines checked unchanged by diff.

0 failures of the new text.
