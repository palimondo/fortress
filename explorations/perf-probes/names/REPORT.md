<!-- Probe 3 of the clean-up batch, "the names" (pieces 11 and 17 of `reviews/cleanup-batch-candidates-2026-12-24.md`; P-194, F-538), 2026-12-24. It answers: what did the team build and mean with the names of the compiled classes; can one reader and one writer take the place of all that write such a name or take it apart, with no class file changed; which places are these, and what replaces each; which code table does the compact spelling take, does it need back-references, how is each case written, and how many bytes does it save. It found: the team already had two spellings with one border between them, so the compact spelling changes the border alone; a finished patch for piece 11 with its tests; a compact spelling of thirteen codes that brings the one library's class files to 72 % of their bytes and stamped classes to 57 %, tried on the whole tree with no other byte changed, and saves no time that a run shows; back-references save half a percent more and are not worth their price, which P-194 must decide; F-538's estimate rests on a compression that the JVM does not allow; and of the seven rows that piece 11 was to close by reading, two close and five lie elsewhere. -->

# The names: one reader, one writer, and a compact spelling

## 1. The answer in short

**Piece 11 is a finished patch.** `patches/1-one-reader-one-writer.patch` brings `runtimeSystem/CompiledName.java`: a name as a value, with its stem, its static arguments, its rest and its kind. `CompiledName.read` and `CompiledName.spell` take the place of every reader but one prefix test, and of all the code that joins brackets and commas. The patch adds 902 lines and deletes 1,391. No class file changes: the byte oracle finds every class the same, but for the classes that patch 3 renames (section 3).

**Three small patches go with it.** `2-codegen-lines.patch` changes the lines of `CodeGen.java` and `OverloadSet.java` that write or read a name. `3-rows.patch` closes R-1630 and R-1636, and a defect that this probe found, D-3, each with its test. `4-link-check.patch` lets the link check read names with the same reader. They apply after the first, in this order.

**Piece 17 needs less than the plan thought.** The team has two spellings already. The compiler and the class loader compute with one, `Maybe⟦T⟧`, and the class files hold the other, with escapes. Both meet in `Naming`'s mangling and demangling. So the compact spelling is one new class behind these few methods, and nothing else of the compiler sees it. `patches/5-compact-spelling-trial.patch` is that change, built and run on the whole tree: every program of the oracle passes, and each of the 35,687 class files and entries is today's with its names spelled anew, byte for byte.

**The compact spelling.** `⟦T,R⟧` becomes `{T,R}`, and 13 characters stand for the commonest types and beginnings of names. `cross☝✖Arrow⟦Tuple⟦fortress\|FortressLibrary\%Generator⟦G⟧,…⟧,…⟧` becomes `cross☝✖~{&{!Generator{G},…},…}`.

| | today | compact |
|---|---|---|
| The one library's 14 jars, class bytes | 6,186,633 | 4,475,952 (72.3 %) |
| their names | 4,338,781 | 2,628,100 (60.6 %) |
| 894 classes stamped by one program, class bytes | 3,177,185 | 1,802,354 (56.7 %) |
| their names | 2,583,736 | 1,208,905 (46.8 %) |
| the longest file name in a jar | 698 bytes | 288 |

**It saves bytes, not time.** Five runs each of `CC64MandelbrotStored` and `MicroGptQuick` take the same processor time with either spelling (section 4.5).

**Two parts of the plan do not hold.** Back-references, which P-194 names, save 0.4 to 0.6 points more. In exchange a type's spelling would depend on what stands before it. I recommend the table alone, and leave the choice open (section 6). F-538's estimate, names down to 12 %, cannot be reached (section 5.6).

**What stays open, and whose it is.** The back-references: the curator, since P-194 has them. When to land the rung of piece 17: the coordinator. R-339, R-408, R-995, R-376 and R-1212 do not close with the names (section 7).

## 2. What the team built, and what they meant

**The two spellings.** The compiler and the class loader compute with a readable text, in which a static argument stands between Oxford brackets: `fortress/FortressLibrary$Maybe⟦T⟧`. The JVM forbids or reserves some of its characters in a class file. So a second spelling, John Rose's "symbolic freedom in the VM", escapes them: `\|` is a slash, `\%` a dollar sign, `\,` a dot, and `\=` at the start says that escapes follow. The team's paper calls the two sides "pre-mangling" and "post-mangling" (`TypeMapping.tex:117`, `:121`), and a comment warns that a name is "on the dangerous side of the 'dangerous characters' transformation" (`InstantiatingClassloader.java:616-617`). The writers of class files translate on the way out, and the class loader and the descriptors translate on the way in.

**The history.** David Chase wrote these steps:

- `28edbf1610` (2009-10-11): one level of escaping for a whole name, in place of one more level for each nested bracket.
- `d12e36f5f4` (2009-12-16): the marks before each type, a snowman or an index before a name, go away. The commit calls the names "less martian now".
- `9e5a44584d` (2011-12-09): a comma parts the static arguments, in place of a semicolon. One of the paper's three reasons is "to reduce the need for dangerous-characters mangling" (`TypeMapping.tex:74`). `73fbc043eb` (2011-12-15) chose the pawn as a suffix because it "cuts down on dangerous-characters mangling".

So the team too moved towards names with less in them.

**The design is in the papers.** `Papers/Implementation/TypeMapping.tex` and `MethodMapping.tex` (checked in on 2012-05-21, `4a839480fc`, as "slightly obsolete versions of naming conventions, so they can be made non-obsolete") describe the scheme. Four points were not in the plan:

- A schema after ✖ or ✚ only tells declarations of one name apart. It "has no particular semantic meaning" and "could in principle be the source location" of the declaration (`MethodMapping.tex:146`). So nothing may read a type out of a schema, and the class loader stops its substitution there.
- In a schema, "mentions of static parameters are replaced with their upper bounds", so that two declarations that differ only in a bound get two names (`MethodMapping.tex:134`). "Ideally" the names of static parameters are normalized too (`:146`). The code generator does neither, and R-1212 is the first of these gaps.
- Union and intersection types "must be canonicalized"; the easiest way is "to simply sort by name" (`TypeMapping.tex:181`). `src/Union.java` asks "Is this where we canonicalize?" and does not.
- The compiler passes a generic function's name with the names of its static parameters in it. The class loader discards them, and they "could be removed as an optimization" (`MethodMapping.tex:245-248`).

## 3. Piece 11: one reader and one writer, with today's spelling

`CompiledName` is a value: stem, bracket, arguments, rest. A name reads into it once and comes back unchanged. `kind()` answers what the many string tests asked:

> `VOID`, `SIZE`, `OPEN_SIZE`, `WORD`, `CLASS`, `INSTANCE`, `TUPLE`, `ARROW`, `UNION`, `INTERSECTION`, `ANY_TUPLE`, `CONCRETE_TUPLE`, `ANY_CONCRETE_TUPLE`, `TUPLE_DESCRIPTOR`, `ABSTRACT_ARROW`, `WRAPPED_ARROW`, `ARROW_DESCRIPTOR`, `GENERIC_FUNCTION`, `CLOSURE`

**What each patch changes** (section 8 has every place):

| Patch | Files | Lines | What it does |
|---|---|---|---|
| 1 | 17 | +902 −1,391 | `CompiledName`, its test, one walker of descriptors, `InstantiationMap` from 519 lines to 110, the class loader's choice by kind |
| 2 | 2 | +15 −18 | ten places in `CodeGen` and `OverloadSet` |
| 3 | 13 | +67 −16 | R-1630, R-1636 and D-3, with three tests; one expected failure becomes a test that passes |
| 4 | 1 | +29 −54 | `explorations/coordinator/tools/link-check/LinkCheck.java` reads names through `CompiledName` |
| 5 | 12 | +488 −131 | the compact spelling, for the rung of piece 17 (section 4) |

Before the patches, 172 lines in 17 Java files named a bracket or the comma, tests and parsers left out. Now 43 lines in 7 files do: 33 in `Naming` and `CompiledName`, three for one prefix in `ManglingMethodVisitor`, one in the unused `Inlining`, and six that are commented out.

**One behaviour changes, on purpose.** The old reader took a comma outside the brackets for a separator, so it cut the name of an overloaded set. That is why the revival writes such a set with `·` and `✦`. The new reader takes such a comma as part of the name, and reads both spellings.

**What shows that nothing else changes:**

- **The byte oracle**, the base against the tree with patches 1, 2 and 3: 339 jars, 28,251 classes, 52 of 52 flips caught, and every program passes on both sides. It reports 23 jars that differ, for two reasons:
  - Patch 3 renames the class of each generic operator whose name holds a slash: 5 templates of `FortressLibrary`, 3 each of `FlatArrays` and `FlatArrays2`, 4 of `ArrayAlgebra`. With this one rule applied to the names of the base's jars (`tools/Respell.java -Dslash=true`), all 172 jars, with 35,687 entries, are the same byte for byte: `0 differ, 0 in one only`.
  - In 8 of the 23 it is one wrapper, that of the Java class `nativeHelpers/stringOps`, which patch 1 edits. The wrapper copies the class's list of inner classes, and `stringOps` now names `CompiledName.Kind`.
- **Every name of the jars**, through the old readers and writers and the new ones (`tools/DiffNames.java`, on both libraries and the 29 `expanded.jar` files of the oracle): 15,139 class names, 3,936 members' names, 14,803 descriptors, 1,337 strings; 662,174 comparisons, no difference. Five names of overloaded sets are counted apart: the old reader cut them at a comma.
- **Tests**: 41 test files of `compiler_tests/` on operator parameters, sizes, sets, self types, closures and type names, `OK (72 tests)`; 14 of `one_library_tests/`, `OK (46 tests)`; 15 unit-test classes, 50 tests, all `OK`, among them `CompiledNameJUTest` (7), `InstantiationMapJUTest` (3) and `NamingJUTest` (8). No whole suite ran.
- **The link check** with patch 4, `4-link-check.patch`: its own tests pass, and it writes the same report and the same cases as before for the prelude and for `MicroGptQuick` with the 2,826 classes that a run stamps.
- **Time**: `CC64MandelbrotStored`, which stamps 1,034 classes, three runs each in turn: 5.4, 4.9 and 4.9 s of processor time on the base, 5.5, 5.4 and 4.7 s with the patches. These runs show no difference.

The oracle ran twice: whole, before D-3's repair was in patch 3, and once more for the tree's side on the last state of the patches, against the same base. Both gave the same 23 jars. The other checks ran on the last state, but for the link check and the times.

**What run 2 moves.** I merged the four patches with each lane's branch as it stood at 10:02 UTC. One hunk needs fitting:

- `MethodInstantiater.java`, the lane `sizes-uncomputed-reference-coercion`. It takes away the test for an uncomputed size around `new BigInteger(s.substring(1, s.length() - 1))`. The merged line is `BigInteger bi = new BigInteger(onlyArgument(s).text());`.

The other lanes merge without a conflict, among them the ones that edit `InstantiatingClassloader.java`, `CodeGen.java`, `NamingCzar.java` and `Naming.java`. If a lane moves again, look at `InstantiatingClassloader.java:291-366`, `Naming.java:631-780`, `NamingCzar.java:1288-1560`, `VarCodeGen.java:271-275`, and all of patch 2.

## 4. The compact spelling

### 4.1 The grammar

What stands outside the static arguments and the schema keeps today's spelling, escapes included. So `fortress/FortressLibrary$Maybe`, `AbstractArrow`, `$RTTIc` and every mark (⚙ ✉ ✚ ✖ ☝ ☞ ♙ ❮ ❯) stay as they are. A static argument, and the type after ✖, after ✚ or after `✉$`, is written so:

```
type    = code | code '{' type,… '}' literal | literal | literal '{' type,… '}' literal
literal = the name, with \| \, \? \^ \_ \} \{ \! for / . ; < > ] [ :  and  \( \) for { }  and  \- for each \
          ($ stands as it is; a literal that begins with a character of the table has \= before it)
```

### 4.2 The table

| Code | Stands for | Used as |
|---|---|---|
| `!` | `fortress/FortressLibrary$` | a beginning: `!Generator` |
| `%` | `com/sun/fortress/compiler/runtimeValues/F` | a beginning: `%ZZ64` |
| `~` | `Arrow` | before `{` |
| `&` | `Tuple` | before `{` |
| `*` | `☃`, that is `()` | a whole type |
| `^` | `☝`, the self type | a whole type |
| `@` | `fortress/AnyType$Any` | a whole type |
| `?` | `java/lang/Object` | a whole type |
| `:` | `fortress/FortressBuiltin$Object` | a whole type |
| `#` | `…/FZZ32` | a whole type |
| `=` | `…/FBoolean` | a whole type |
| `+` | `…/FRR64` | a whole type |
| `\|` | `fortress/FortressLibrary$String` | a whole type |

A member's name may begin with `!` or `%` too, since a generic method's finder begins with its trait's name. `'` stays free. The JVM allows all of these characters in a class's, a field's and a method's name.

### 4.3 The choices

| Question | Choice | Why |
|---|---|---|
| Where does the spelling change? | In `Naming`'s mangle and demangle methods alone | The rest computes with the readable name. `Maybe⟦T⟧` stays in every message, test and debugger |
| Which characters? | Printable ASCII | One byte each in a class file; `⟦` and `⟧` take three |
| Back-references? | No; open (section 6) | 0.4 to 0.6 points, against one spelling for each type |
| The four whole types `#`, `=`, `+`, `\|`? | Yes | 1.2 points in the library, 2.3 in stamped classes |
| The beginning of a class's own name? | As it is | Java code names such classes by their text (section 4.6) |
| The prelude? | No rows | The switch-over deletes it. Its names get braces and the shared rows |
| Texts that a class file holds as strings? | Today's spelling | 1.2 % of the bytes; the class loader reads them as names in memory |
| The two spellings of a set? | One: `f{a,b}`, with a dot as a dot | The reader takes a comma now. `hasGenericMember` goes |
| A name in a stack trace? | Readable as it is; a filter gives the long form | `tools/ReadNames.java`; section 4.5 has an example |
| A Java class's `Signature`? | Not translated any more | It is Java's, not a compiled name (D-2) |
| What makes the old caches invalid? | Nothing new | A jar's fingerprint covers the build, so the build of the rung makes every jar again |

### 4.4 The numbers

`tools/Sizes.java` read every name of the jars with the old demangling, wrote it with the variant, read it back and counted the bytes. No name came back wrong, no two names got one spelling, and none holds a character that the JVM forbids. `sizes.txt` has the whole output; `tools/variants/CompactSpelling.java` is the measured code, with a switch for each variant.

| Variant | One library: names | class bytes | Stamped: names | class bytes |
|---|---|---|---|---|
| **The table (recommended)** | 60.6 % | **72.3 %** | 46.8 % | **56.7 %** |
| without `#`, `=`, `+`, `\|` | 62.3 % | 73.5 % | 49.5 % | 59.0 % |
| with back-references | 59.7 % | 71.7 % | 46.3 % | 56.3 % |
| with coded beginnings of class names | 51.3 % | 65.8 % | 38.7 % | 50.2 % |
| with both | 50.4 % | 65.2 % | 38.3 % | 49.8 % |

- The one library: the 14 jars of `caches-one` at `04d3f8648b`; 2,319 classes, 70,868 names, which are 70.1 % of the class bytes. By kind, class names go to 54.9 %, descriptors to 65.8 %, members' names to 51.0 %.
- Stamped: the 894 classes that `CC64MandelbrotStored` made in a run of 14 December; names are 81.3 % of their bytes.
- The names of the files in the jars: 181,501 to 120,089 bytes. Names over 255 bytes, which `unzip` cannot write: 42 to 3. In the stamped jar: 168 to none.
- Stamped by `MicroGptQuick`: 2,826 classes, 10,471,571 to 5,847,959 bytes (55.8 %), their names to 45.5 %. Names over 255 bytes: 720 to 2.
- A jar is compressed, so its file shrinks less: `fortress.FortressLibrary.jar` from 2,001,299 to 1,735,898 bytes (87 %), the `expanded.jar` of `MicroGptQuick` from 3,640,072 to 2,644,231 (73 %).
- What is left is mostly Java's: `com/sun/fortress/compiler/runtimeValues/…` in descriptors is 11 % of all class bytes. Only the unboxing takes it away.

### 4.5 The trial on the whole tree

`patches/5-compact-spelling-trial.patch` applies after the first four. It brings `CompactSpelling.java` with its test, changes `Naming`'s methods to call it, and writes a set's name in one way. The trial brought three places to light that went past the border:

- `ManglingMethodVisitor.visitLdcInsn` wrote a class constant without its escapes, and the class loader passed it on as it was. This is a defect with today's spelling too, so its repair is in patch 3 (D-3).
- `InstantiatingClassloader.closureClassPrefix` turned every dot of a closure's name into a slash, twice. The names in memory have no dots between packages any more, so the two calls go. Before, a dot in a set's name had to be a `✦` for their sake.
- Seven calls spelled a Java `Signature` as a compiled name (D-2).

What the trial ran, with the build of patches 1 to 3 and 5:

- the oracle's programs, once: both libraries, the two `CC64` programs, the three quick checks of microGPT (`ALL PASS`), the 24 atomic programs (`24 of 24`); no step failed;
- `tools/Respell.java` from the base's jars to these: `TOTAL 172 jars, 35687 entries, 0 differ, 0 in one only`. The stamped classes are among them;
- 40 test files of `compiler_tests/`, `OK (70 tests)`, and 14 of `one_library_tests/`, `OK (46 tests)`;
- before the repair of D-3 was in the build, the link check's own tests, with `{}` in the five names of `HandMade.java`, and its report on the prelude and on `MicroGptQuick`: the same as with today's spelling;
- the time, five runs each in turn with one thread, processor seconds, the mean and the range:

| | today | compact |
|---|---|---|
| `CC64MandelbrotStored` (1,034 stamped classes) | 5.2 (4.8 to 5.6) | 5.3 (5.1 to 5.6) |
| `MicroGptQuick` (2,826 stamped classes) | 11.2 (10.7 to 12.0) | 11.4 (10.7 to 12.2) |

An error of the JVM reads so, and through `tools/ReadNames.java` so:

```
UnionClosure$\=fn@13\!7-51.apply(Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)LUnion{UnionClosure$Hi,UnionClosure$Lo};
UnionClosure$fn@13:7-51.apply(Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)LUnion⟦UnionClosure$Hi,UnionClosure$Lo⟧;
```

### 4.6 A later step, not in this rung

Coding the beginning of a class's own name too (`!Maybe{T}` for `fortress/FortressLibrary$Maybe{T}`) saves 6.5 points more. But Java code names such classes by their text: `LibraryNames`, `nativeHelpers/Utility.java:37` and `:68`, and the stub classes `src-one/fortress/FortressLibrary.java`, `src/fortress/AnyType.java` and `CompilerBuiltin.java`. It would need a list of exceptions, and a class's package would change. No class of the libraries has a package-private member, so the JVM would accept that. I would look at it again after the switch-over, when the stubs are gone.

## 5. The evidence against the plan

**5.1 The border exists.** The plan wanted "one encoder and one decoder" before the scheme changes. That was right for the reading and writing of names in memory. For the class files, the one encoder and decoder existed: `Naming`.

**5.2 "Seven rows by reading" are two.** Section 7.

**5.3 No reset of the oracle.** P-194 resets the oracle's baselines once, that is, trusts the new bytes. `tools/Respell.java` avoids this: it takes today's jars, spells every name anew, and compares the result with the new build's class files, byte by byte. The trial passes it: no byte differs.

**5.4 Back-references save little.** After the table, the text that repeats inside one name is short. What repeats most is the same type in different names, and a back-reference within one name does not reach that.

**5.5 Their price.** A type's spelling would depend on what stands before it. So the name of `Maybe⟦X⟧` inside a longer name could no longer be found by its text, in a stack trace or by `grep` in a dump. The reader and the writer would both need a list of the types that they have seen.

**5.6 F-538's 12 % is out of reach.** It compressed each constant as a whole, with a dictionary of 32 KB. Half of the bytes of all names are descriptors, and the JVM reads the class names in a descriptor as they are: `Lfortress/FortressLibrary$Maybe{T};` must hold the class's full name. F-538 counted 48 % of the bytes for names that hold a `⟦` or `fortress/`. All names together are 70.1 %.

**5.7 It brings no speed.** Section 4.5 has the times. P-194 gives the waste itself as its reason, and that holds. But a shorter name does not make a program load faster, as far as these runs show.

## 6. The open choice: back-references (P-194)

P-194 decides "a fixed code table for the common types and back-references within one name". The evidence speaks against the second half, so this is the curator's.

- **A. The table alone (recommended).** The numbers of section 4.4, first row. A type is spelled the same everywhere.
- **B. The table and back-references.** 0.6 points less in the library, 0.4 in stamped classes. The scheme is ready too: `'n'` is the n-th type of the name whose spelling is longer than three characters, counted from 0 in base 36, a type counting when it ends. `tools/variants/CompactSpelling.java` builds it with `-Dnames.backrefs=true`.

A can become B later: `'` is free, and each change makes the jars again.

## 7. Rows, defects, decisions

**The rows that piece 11 was to close by reading.**

| Row | What it is | Closes here? |
|---|---|---|
| R-1636 | a call of a generic operator with a slash in its name: the class does not load | yes, patch 3 |
| R-1630 | a getter named as a static parameter of the calling function is renamed with it | yes, patch 3 |
| R-339 | an arrow's class and its caller disagree about the form of `apply` | no: the form, not the name; piece 20 |
| R-408 | a Java class names its descriptor `RTTIv` | no: one string in one Java class |
| R-995 | the names of tables that C1 makes | no: C1 |
| R-376 | the parser refuses a name | no: the parser |
| R-1212 | two declarations that differ in a bound get one name | no: the schema must hold the bounds, as the team's paper says. The repair is in the code generator's writing of the schema, after pieces 3 and 9 |

The tests of these two rows fail on the base as expected: `FieldNamedAsStaticParameter` with `NoSuchMethodError: … FieldNamedAsStaticParameter$Sized.3()`, `GenericOperatorSlash` with `ClassFormatError: Illegal class name`. Both pass with the patch. `GenericOperatorSlash` was the expected failure `XXXGenericOperatorSlash`.

**Defects.**

- **D-1, a second route of R-365.** A function expression whose two arms have unrelated types does not load either: `g = fn (n: ZZ32) => if flag(n) then Lo else Hi end`, called as `g(5)`, dies with `VerifyError: Bad return type` in `UnionClosure$fn@13:7-51.apply`. The code generator declares `apply` with the union in its descriptor, and the body leaves another class. Program: `programs/UnionClosure.fss`; run on the base. R-365 has the same for a declared function. One function that answers a method's name and descriptor for both sides would hold the repair.
- **D-2, a Java `Signature` is spelled as a compiled name.** Seven lines of the class writers put the generic signature of a Java class through `mangleFortressIdentifier`, which stops at the first `;`. So the wrapper of `stringOps` holds the text `Ljava/util/\=Map\^Ljava/lang/String;`, and `javap -v` refuses the file. Nothing reads it at run time, so no Fortress program shows it. It is the only `Signature` in both libraries' 2,835 classes. The trial of the compact spelling deletes the seven lines.
- **D-3, two instances of an object at different operators are one type to a generic declaration; patch 3 repairs it.** For `object Op[\opr ODOT\]() end`, `pick[\T\](b: Box[\T\], x: T)` beside `pick(b: Object, x: Object)`, called with a `Box[\Op[\+\]\]` and an `Op[\+\]`, dies compiled with `ClassCastException: … Box⟦Op⟦+⟧⟧ cannot be cast to … Box⟦Op⟦ODOT⟧⟧`. The type descriptor of an object that has opr parameters only holds a class constant (`CodeGen.java:7612`). The class loader copied it without putting in the operator, so every instance's descriptor named the class at the parameter, `Op⟦ODOT⟧`. Walk gives the right answers. Test: `compiler_tests/OprInstancesApart.test`, in patch 3; it fails on the base as described. No row holds it; R-1568 is a sibling, whose dispatch tests for `Op⟦ODOT⟧` too.
- **D-4, a set with a declaration whose parameter is bounded by a type at an operator stops the compile.** `pick[\T extends Op[\+\]\](b: Box[\T\])` beside `pick(b: Object)`: `CompilerError: Expecting a TypeArg when checking genericity`, from `OverloadSet.isGeneric` (`OverloadSet.java:2147`), which knows type and size arguments alone. Program: `programs/OprBoundInSet.fss`; run on the base, compiled. Walk answers `plus` and `other`. No row holds it; R-413 was the same for sizes.
- **D-5, a local variable's name is spelled twice in a stamped class.** `MethodInstantiater.visitLocalVariable` passes on the name from the class file, and the writer escapes it again: `\-=armInLine\-%saved`. Only a debugger reads it. No Fortress program shows it; the stamped class files do.

A draft row for D-4 (section 5 of the ledger). D-3 needs one only if patch 3 does not land.

```
| ? | the code generator stops, 'Expecting a TypeArg when checking genericity', at an overloaded set with a declaration whose static parameter is bounded by a type at an operator argument: `pick[\T extends Op[\+\]\](b: Box[\T\])` beside `pick(b: Object)` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/trait-parameters.tex`, "Operator Parameters"; `basic/overloading.tex`, "Overloading Resolution" | explorations/perf-probes/names/programs/OprBoundInSet.fss | names probe | siblings: 413, 1568. `OverloadSet.isGeneric` (`compiler/OverloadSet.java:2137-2147`, at 04d3f8648b) reads type and size arguments and throws a `CompilerError` at any other. Walk prints `plus` and `other`. |
```

**Sentences of the specification made false.** None.

**Decisions.**

- *The compact spelling lives in the border, not in `CompiledName`.* The alternative was a compact text in memory as well. Every message, every test of `Naming` and every string constant would then change, for no byte less. No decision of the curator covers it; P-194's "one name string that decodes uniquely" holds.
- *A comma outside the brackets belongs to the name.* The alternative was to refuse it. The paper has commas between static arguments only (`TypeMapping.tex:74`).
- *The reader gives an overloaded set's name whole.* The candidates' list asked for "a set's members" as a kind. No place reads them, so the kind would have no caller.
- *A broken name is an error that shows the name.* The old readers answered `null`, an empty list or a wrong piece.
- *The dead readers go* (`functionTemplateNameDetailed`, `stringListToGenericOfObjects`, `extractStringParameters`). Their idea, to take a generic function's name apart into function, arguments and schema, lives on in `CompiledName`.
- *`RTTI.className` reads the JVM's name by `getName`, not `getCanonicalName`.* The second answers a dot for the `$` of a nested Java class, and `null` for some classes.

**For FACTS.**

- **F-538 needs a correction.** *The fact:* the names of the compiled path's classes, members and descriptors are 70.1 % of the class bytes of the one library's 14 jars at `04d3f8648b` (4,338,781 of 6,186,633), and 81.3 % of the 894 classes that `CC64MandelbrotStored` stamps. A compact spelling can take them to 60.6 % and 46.8 % of their bytes, not to 12 %, since the JVM reads each class name in a descriptor as it stands. *Limits:* the count takes each constant once and leaves string constants out; the 48 % of F-538 counts only names that hold `⟦` or `fortress/`, in one jar. *Without it:* a worker plans for a saving that no spelling reaches. *Evidence:* `tools/Sizes.java`, `sizes.txt`. *Detail:* sections 4.4 and 5.6.
- **The compiled path has two spellings of a name, with one border.** *The fact:* the compiler and the class loader compute with `C$Box⟦T⟧`; a class file holds the escaped form; only `Naming`'s mangle and demangle methods go from one to the other. *Limits:* a name in a string constant stays in the first spelling. *Without it:* a worker changes both, or escapes a name twice. *Evidence:* read in the code; the trial changes the border alone (section 4.4). *Detail:* section 2.
- **A slash in a generic operator's name made a package of the name's first part.** *The fact:* before patch 3, the class of a generic division was `FlatArrays⚙$/⟦…⟧…`, which the JVM reads as a package `FlatArrays⚙$` and a class `⟦…⟧…`. It loads with one slash in the operator's name, and not with two together (R-1636); the library's own `BIG //` is such a name. *Limits:* the compiled path. *Without it:* none that I can name, once patch 3 has landed. *Evidence:* the oracle's 12 renamed templates.
- **Nothing in either library's class files has a package-private member**, so a class could move to another package without an `IllegalAccessError`. *Limits:* the 2,795 classes in the jars of both libraries at `04d3f8648b`; Java's own run-time classes are not counted. *Without it:* a worker who codes the beginnings of class names (section 4.6) looks for this again. *Evidence:* a scan of the access flags.
- **Two entries name code that the patches change.** F-385 names `xlationForGeneric`, which patch 1 makes `xlationFor`. F-603 says that a set with a generic member is named with a middle dot, by `setName` and `hasGenericMember`; the rung of piece 17 ends that.

**Commands.**

In each, a build is a class path: its `ProjectFortress/build`, the ASM jar and `plt.jar`. `Sizes`, `Respell` and `ReadNames` run with the new build on their own class path.

- `java DiffNames <old build> <new build> <jar>…`: compares the old and the new readers and writers over every name of the jars.
- `java Sizes <old build> <jar>…`: respells every name, reads it back, counts the bytes.
- `java [-Dslash=true] [-Dsets=true] Respell <old build> <folder of old jars> <folder of new jars>`: section 5.3.
- `java ReadNames < trace.txt`: writes a stack trace or a dump again with each compact name in the compiler's spelling.

**Rules for the skills.**

- To show that a change of a spelling changed nothing else, spell the old jars anew and compare the bytes. A changed baseline need not be trusted.
- `git apply --check` of a probe's patch against the base build shows that it applies, and writes nothing.

**Questions for the curator.** One, section 6: back-references or not. Recommended: not.

## 8. Every place that writes or reads a name

The lines are those of the base `04d3f8648b`. A place that says "stays" writes or reads a mark or a stem, and no list of static arguments. The compact spelling does not reach such a place either: they all work in memory, where the spelling stays as it is.

**The border, where the two spellings meet.** Only these places change with the compact spelling.

| Place | What it does | What replaces it |
|---|---|---|
| `Naming.java:398-506`, `:935-988` | the escapes: `mangleIdentifier`, `deMangle` | stays; the compact spelling adds `\(` and `\)` for braces |
| `Naming.java:631-780` | four walkers of a descriptor: mangle and demangle a signature, erase a union | patch 1: one walker, `DescriptorTranslation`; `mapDescriptor`, `descriptorTypes` |
| `Naming.java:751-760`, `:814-920` | `mangleFortressIdentifier`, `mangleMemberName`, `demangleFortressIdentifier` | patch 1: as they are; the rung of piece 17: `CompactSpelling.encodeClass`, `encodeMember`, `decode` |
| `ManglingClassWriter:321-386`, `ManglingMethodVisitor:80-130`, `CodeGenClassWriter:105-127` | call the border for each name and descriptor that is written | stay; the calls on a Java `Signature` go (section 7, D-2) |
| `ManglingMethodVisitor:149-158`, `MethodInstantiater:187`, `:195-201` | write a class constant without the border; pass on a class constant and a local variable's name from the class file as they are | patch 3 for the constant (section 7, D-3); the local variable's name stays spelled twice, in the debug table alone |
| loader `:590`, `:633` (`closureClassPrefix`) | turn the dots of a name in memory into slashes | patch 5: gone |
| `RTTI.java:56`, `stringOps.java:98`, `RTHelpers:119`, `:199`, loader `:257-300`, `:1991`, `:2049`, `:2055` | read a name that the JVM gives, or ask the JVM for one | `CompiledName.ofClass`, or `Naming.mangleFortressIdentifier` as before |

**Writers.**

| Place | What it writes | What replaces it |
|---|---|---|
| `Naming.java:1111-1137` | a type descriptor's class at its arguments, a union's name | patch 1: `CompiledName.spell`, `spellAtOperators` |
| `Naming.java:1226` | the static parameters of a template | patch 1: `CompiledName.spell`, `TEMPLATE_ARGUMENTS` |
| `Naming.java:1073` (`genericFunctionPkgClass`) | `C⚙$f⟦…⟧✉$✚schema` | stays, the one place of this form; patch 3 escapes a slash in the function's name |
| `NamingCzar:1019-1029`, `CodeGen:4033` | a generic method's finder: name, ☝, ✖ or ✚, schema | stay; one place each |
| `NamingCzar:1042`, `:1054` | the names of tasks and function expressions | stay: a stem |
| `NamingCzar:1282-1293`, `:1330-1345`, `:1366-1385`, `:1483-1500`, `:1548-1561` | tuple and arrow types, with four conventions for the comma | patch 1: lists of names, then `CompiledName.spell` |
| `NamingCzar:1689-1700`, `:2132-2193` | the static parameters and arguments of a declaration | patch 1: `CompiledName.spell`, `spellAtOperators` |
| loader `:1799`, `:2126`, `:2158-2159`, `:2447` | `AnyTuple⟦n⟧`, `AnyConcreteTuple⟦n⟧` | patch 1: `anyTupleName(n)` and `CompiledName.spell` |
| loader `:2392` (`stringListToGeneric`), `:2396` (dead) | a stem at a list of arguments | patch 1: `CompiledName.spell`; the dead one deleted |
| `RTHelpers:32-43`, `:82-119`, `:194-199` | a descriptor's or a method's class from the arguments' descriptors | patch 1: `atArguments`, `CompiledName.spell` |
| `ArrowRTTI:64-77`, `TupleRTTI:46-51`, `src/Union.java:48-56` | the name that a descriptor answers | patch 1: `CompiledName.spell` |
| `CodeGen:4987-4991` | a function expression at its free types | patch 2: `CompiledName.spell` |
| `CodeGen:8390`, `:10113`; `OverloadSet:1586`, `:1968`, `:2095`, `:2462` | brackets around one parameter, a template's empty brackets, `AnyTuple⟦n⟧` | patch 2: `spell`, `TEMPLATE_ARGUMENTS`, `anyTupleName` |
| `CodeGen:3884`, `OverloadSet:2860`, `:3004` | `T☝m`, the name of a trait's generic method | stay: a stem. Three copies of one line, for piece 9 |
| `CodeGen:4968` | `"Concrete" + tcn` for a tuple's value class | stays; `makeBoxedTupleName` with the head as an argument would replace it |
| `CodeGen:5513-5521` | `C$f✉$Arrow⟦…⟧` | stays: a stem and an arrow's name that is already spelled |
| `OverloadRewriteVisitor.setName:203` | a set's name: `f{a,b}`, or `f{a·b}` with `✦` for a dot where a member is generic | the reader now takes both; the rung of piece 17 writes the first alone |
| the suffixes `$DefaultTraitMethods`, `$RTTIc`, `$RTTIi` | concatenated at 40 places | stay: they part no arguments. Piece 5 owns them |

**Readers.**

| Place | What it reads | What replaces it |
|---|---|---|
| loader `:257-371` (`loadClassHoldingLock`) | nine string tests that decide what to make | patch 1: a switch on `CompiledName.kind()` |
| loader `:500-584` (`genericTemplateName`, `functionTemplateName`, a dead third) | the template's name and the arguments | patch 1: `templateName(CompiledName)`, `argumentTexts()` |
| loader `:651-672` (`closureClassPrefix`) | a closure's owner, function and arrow type | patch 1 for the arrow; the marks are still parted here, the one place |
| loader `:905`, `:1725`, `:2409-2477`; `CodeGen:1064`, `:4814`, `:8221` | "is this a tuple or an arrow", by a prefix | patch 1 and 2: `isTupleOrArrow` |
| loader `:2538-2575` (`isExpanded*`) | the same for six stems | patch 1: `kind()` |
| loader `:185-233` (`componentClasses`, `topLevelName`) | the component in a class file's name | stays: it ends at the first `$` or mark, in either spelling |
| loader `:1539`, `:1798` | `n` in `Arrow*n$RTTIc` | stay |
| `InstantiationMap` (519 lines) | replaces the static parameters in a name, a descriptor, a method's name; four walkers | patch 1: 110 lines over `CompiledName.textWith` and `Naming.mapDescriptor` |
| `MethodInstantiater:66-145` (`rttiReference`) | which descriptor's class a name asks for, over four copies of a bracket walk | patch 1: by `kind()` |
| `MethodInstantiater:231`, `:249`, `:254-268` | the one argument of `⟦T⟧`; which rewriting a method's name asks for | patch 1: `onlyArgument`, `kind()` |
| `RTHelpers:246-264` (`extractStringParameters`) | the arguments, again | deleted |
| `Flatten:61-125` | a tuple parameter's elements, a descriptor's parameters | patch 1: `CompiledName`, `Naming.descriptorTypes` |
| `SignatureParser:90-172` | a descriptor's parameters and result | patch 1: `Naming.descriptorTypes` |
| `NamingCzar.parseArgs`, `parseResult` `:1715-1782` | the same, once more | patch 1: `Naming.descriptorTypes` |
| `CodeGen:2466`, `:10496`, `:10541` | mangles a descriptor to count its parameters | `Flatten.parameterCount(desc)`; not in a patch, since run 2 moves these lines |
| `ManglingClassWriter:170-206` (`stampedHeader`) | the template and the arguments of a stamped class | patch 1: `CompiledName` |
| `ManglingMethodVisitor:52`, `:125` | a union, to test each member in turn | stays, with the prefix `Union⟦`; piece 24 takes the test out of the writer |
| `VarCodeGen:272` | the arguments of an object's class | patch 1: `CompiledName` |
| `stringOps:98-135` (`typeName`) | the name in Fortress's words, for `x.getClassName` | patch 1: over `CompiledName` |
| `Inlining.java:110` | whether an owner has brackets | stays; nothing calls the optimizer. With the compact spelling it reads the class file, so its `⟦` becomes `{` |
| `equalityRule.java:31`, `:69` | the prefix `AnyConcreteTuple` of a Java class | stays: the stem of a class keeps its spelling |
| `NamingCzar:1912-1926`, `FactsPublisher:303-333`, `ForeignJava:486`, `:514` | the tag of a native method's name | no compiled name; piece 7 |
| `explorations/coordinator/tools/link-check/LinkCheck.java:88-126`, `:227-262`, `:411-416`, `:499`, `:530` | its own reader of the arguments, its own rule of the templates, on the class file's spelling | patch 4: `CompiledName.ofClass`, `InstantiatingClassloader.templateName`, `kind()`. It works on either spelling. `HandMade.java`, which writes the classes of its test, holds five names with `⟦⟧` that become `{}` with the compact spelling |

## 9. What the two rungs' briefs need

**The rung of piece 11.** Apply patches 1 to 4 in this order, and fit the one hunk of section 3. Build. Then:

- the byte oracle against the batch's base. The jars that differ must be those of section 3, and `Respell -Dslash=true` must then find them the same;
- `DiffNames` over the jars of both libraries;
- the three tests of patch 3, seen to fail on the base first: `FieldNamedAsStaticParameter`, `GenericOperatorSlash`, `OprInstancesApart`;
- the link check on both libraries: the report must be the base's;
- close R-1630 and R-1636. Add the row of D-4.

One thing is left to do by hand, because run 2 moves its lines: `CodeGen.java:2466`, `:10496` and `:10541` count a descriptor's parameters by mangling it, and `Flatten.parameterCount` answers the same.

**The rung of piece 17**, once the choice of section 6 is made. Apply patch 5 after the four. Then:

- the unit tests, `CompactSpellingJUTest` among them;
- `Respell -Dslash=true -Dsets=true` from the base's jars to the new ones: no difference. If the rung of piece 11 is in the base already, leave `-Dslash` out;
- the suites, once, in the gate. A test that pins a name as a class file spells it would show there; I found none beside `NamingJUTest`, which the patch changes;
- F-538 and F-603 in the record, and P-194 if the curator changes it.

It can land in any order with the other rungs: `Respell` tells its change apart from theirs. The candidates' list put it last, since the oracle would have to start again from new bytes.
