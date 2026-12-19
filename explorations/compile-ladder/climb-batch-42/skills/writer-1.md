I brought the `fortress-repo` skill in line with climb batch 42's landing, in two commits. The lint finds nothing in the changed files, and nothing is pushed. Three items were left unchanged on purpose, and they need your judgement (see "For the coordinator").

## Commits
- `8cbe2ccd3d` installs the orientation's update in `revival-changes.md` and adds its two lines to `sources.md`.
- `ef5719f981` brings the other parts in line and adds their lines to `sources.md` under "Climb batch 42's landing, 2026-12-19".

## Changes, with their reasons

**`revival-changes.md`, "Static parameters, `where` clauses and sizes"** (C135, C136; P-151, F-547, F-433, F-446)
- The list said three `where` forms are built. A fourth one, the size condition, is now built. The list now opens "Four `where` forms are built (P-151):" and ends with "a size condition or equation, decided wherever its sizes are numerals."
- The text said walk runs a dotted call that breaks any condition of a method. Walk now refuses a call that breaks a size condition, so the line now names only "a method's `T extends SomeTrait` constraint".
- The judge installed the whole text and held no section. The part is word for word the judged `orientation.md`.

**`compiler.md`**
- **"What the code generator does"** (C134; F-521, into which F-554 merged; checked at `InstantiatingClassloader.java:78`). The text said class files are version 50 and that seven classes load only through a fallback to the JVM's older verifier. It also said when to raise the version. The new text:
  - Every class file is version 69.
  - ASM computes the frames from a registry of class headers, which loads no class. A refused frame is a `VerifyError` at load, with no fallback.
  - To compute frames, use a `ManglingClassWriter` or a `CodeGenClassWriter`. A plain ASM `ClassWriter` with `COMPUTE_FRAMES` loads classes.
  - A value that a method other than `<clinit>` fills goes in a field that is not `static final`.
  - The sentences on version 50 and the raise are cut. The P-200 and ASM-limit sentences stay.
- **"What the compiled path cannot compile yet", the `where` clause** (C137; F-181; `NamingCzar.addSizeConditions`). The text said the code generator emits nothing for a `where` clause. Now it says that it emits nothing but a trait's or object's size conditions, which it writes into the template for the class loader.
- **"The checker's gaps", "A `where` clause's constraint:"** (C138; F-547). The text said compiled code does not check a type's own constraint. Now: "Only the checker reads its trait constraints. The class loader also decides its size conditions where it makes the instance's class."
- **"The checker's gaps", "Sizes:"** (F-547; the judge's condition 2). New text gives:
  - the three places where the checker decides a size condition;
  - the rule for a condition on sizes that are not numerals;
  - the written static argument that the checker does not decide (R-1539);
  - the overloading check, which reads no size condition;
  - the ASCII `<=` and `>=`, and the exponent.
- **"The runtime"** (F-547; `readAndExpandGenericThing`, `throw new Error(refused)`). New sentence: the loader refuses, with a `java.lang.Error`, an instance whose size is outside its kind or whose type's size condition fails.
- **"Running"** (F-354; `ManglingClassWriter.visitSource`). The text said the `SourceFile` attribute holds the absolute path, so two trees' paths must be swapped before a comparison. It now says the attribute holds the base name, so two trees' classes compare byte by byte. The next bullet now opens "`jarcmp_norm.py` does the comparison."

**`interpreter.md`, "What walk checks"**
- The team's messages for a varargs pair lacked a third one, which is now added: "fails because of ambiguity in overlapping rest (...) parameters" (rung U; `OverloadedFunction.java:751`).
- The text said walk checks no pair of lists of different lengths except where one has a varargs parameter. It now says (C141; F-435; rung W1's tests):
  - Walk compares two varargs declarations at their expansions, and the message names the count.
  - It reads a generic of one parameter at its instance at a tuple. The example is `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32)`, which fails "the Return Type Rule".
- An object's dotted methods are now compared with their receivers, the types that declare them. The bullet gives the refused pair and the pair that loads (C142).
- A new item in the list of what walk refuses: a type with a functional and a dotted method of one name (C144; R-1517; `OverloadedFunction.java:2595-2598`).
- A new item in the list of library edits that stop every program at load: an object's own dotted method that is wider than an inherited one of its name, without `override` or a declaration at their meet (C145).
- The text said walk compares no component with its apis. It now adds "but for their type aliases. Both paths compare those before the checker." (C146; F-550).
- New paragraph: walk decides a size condition at each instance, and forms no member whose condition fails there (F-547; the judge's condition 2).

**The other parts**
- `SKILL.md`, "The phases" (C177; F-549): a new phase 5, "Expand each type alias into the type that it stands for (`compiler/TypeAliasExpander.java`)." The later phases are renumbered. No skill text cites a phase by its number.
- `library.md`, the export check's list (C178; F-550): a new item for a type alias, which is compared after expansion on both paths, before the checker.
- `build-and-caches.md`, "Symptoms of a skipped step" (C139; F-556): the example member `coerce_ZZ32` is now `coerce✎ZZ`. No jar holds a `coerce_` name any more.
- `tests-writing.md` (C143; F-559; `tests/NoDuplicatesShapesRefused.test:2`), two additions:
  - Walk stops at the first refused name, so give each refused pair a name of its own.
  - In a `.test` file, write a regular expression's backslash twice.

## Sentences that were already true, and lines not placed
- C179 (`compiler.md:158`, R-1071's trap) is still true. I did not change it.
- C158 and C164 are about how the coordinator and the batch script work, not about the skill. They are for the coordinator.
- I added no sentence for a trap or wall that has no passage in the skill.

## Decisions not taken
- **C156** (`tests-running.md:70`): the data calls it a new rule for the coordinator's judgement, so I did not change it. One option is to add the onelibrary track to "For the checker, run `ant testQuick`" and to name `ant testOneLibrary`. The other option keeps the text as it is, and run 2's briefs keep asking for that run (C180).
- **The getter**: rung W1's record says that a field's getter counts as a dotted method in the new functional-and-dotted check. I could not confirm this in `OverloadedFunction.java`, so I left it out. The options are to confirm it with a probe and add it, or to leave it out.
- **The coercion example**: the data does not agree on the name. F-556 gives `coerce✎ZZ`, rung L's record gives `coerce✎ZZ64`, and the owed item gives `coerce✎ZZ32`. I used F-556's name. I could not run `javap` on the prelude jar to check which names it holds.

## For the coordinator
- The judge's condition 5 lists two points that no owed item carries: the double-struck number aliases in `library.md` and in the prelude section of `compiler.md`. I added nothing for them.
- `jarcmp_norm.py` still requires the FROM and TO arguments, although the tree's path no longer needs to be replaced. The script's header is not a skill part.
- `regression/key.md` and `regression/questions.md` are modified in the working tree but not committed. They are not mine, so I left them.
- No sentence of another skill was made false. `git grep` finds no other skill that mentions version 50, the verifier fallback or P-199.
- The judge's last point: if the coordinator wants the orientation to say what happens to a size condition whose sizes are not numerals, `compiler.md` "Sizes:" now holds that detail for a pointer.
---
session b9f4739c-7c3e-4aef-be38-bf3bbd878bd3 turns 98 cache writes 153879 reads 7806784 output 32070 labels {'ephemeral_1h_input_tokens': 153749, 'ephemeral_5m_input_tokens': 0}
