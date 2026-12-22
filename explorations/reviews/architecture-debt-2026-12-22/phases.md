<!-- The technical debt of what stands before, between and around the compiled path's checker and code generator (the phases, name binding, the index of declarations, the desugarers, the syntax tree and its helpers, the caches and the repository, the compile's static state, the driver): eight design faults that make changes hard, slow or unsafe, apart from the duplicated decisions that the architecture review of 2026-12-14 named, ranked by worth, each with its cost, the design proposed, its steps, its size and whether the unboxing work needs it first; then what is sound, what is dead, and small defects found on the way. Written on 2026-12-22 by an Opus worker at the curator's word, from `main` at `70ca26b27f`. The code was read; four small compiles and one existing profile were measured (section 1); nothing was built and no source was changed. Java and Scala paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# Technical debt between the phases

## 0. In short

The phases themselves are few, simple and in a sound order. The debt is in what passes between them, and it has one shape: **a phase works out a fact, does not write it down, and a later phase recovers it by a side road.** The side roads are a file on the disk, a static map in the JVM, a marker in a name, and a second reading of the source form.

| | finding | the unboxing work | size, rungs | risk |
|---|---|---|---|---|
| 1 | A compiled component publishes nothing beyond its api, so the code generator reads other components' trees out of the cache folder, unrecorded | **needs it first** | 1.5 to 2 | medium |
| 2 | A native binding has no form of its own in the tree | **needs it first** (before the native template) | 1.5 to 2 | medium |
| 3 | The tree that the checker hands on has no stated contract, and nothing checks it | **needs step 1 first** | 0.5, then 1 | low |
| 4 | A constant that the fold computed is written back as operators, and recognised again | gains | 1.5 | medium |
| 5 | A compile's settings and registries are statics of the JVM | gains; one rule for it now | 1.5, half of it after the switch-over | low |
| 6 | A cache entry does not say what it is an entry of | can do without | 0.5 | low |
| 7 | What an import brings into scope is decided in seven places | can do without | 1.5 | medium |
| 8 | A declaration's header is rebuilt field by field, by hand, at about 160 places | can do without | 0.5 | low |

Before the unboxing work: findings 1 and 2, and step 1 of finding 3, about 4 rungs. Sizes are my judgement.

## 1. What was measured

Everything else in this report is read in the code, or is my judgement where it says so.

**Machine.** 4 CPUs; Intel(R) Xeon(R) Processor @ 2.10GHz, family 6, model 207, 2100.000 MHz; booted 2026-12-22 06:20:50; JDK 25; `FORTRESS_THREADS=1`; load 3.6 to 4.1 from other workers; my runs at `nice 19`. So the seconds are rough, and M2's clock time says little: its processor time is 4.9 s against M1's 6.6 s. The bytes are exact.

**The program**, nine lines: a top-level `var total: ZZ32 := 0`, a local `k: ZZ64 = 7`, `total := total + 5` and two `println`s. It was compiled by the base build at `e95e207f4e`, through `old-fortress.sh`, into private copies of the caches, with `-Dfortress.astio.logfile=F`. That property logs each read and write of a cache entry with its nanoseconds (`nodes_util/ASTIO.java:46-88`).

| run | whole compile | reading apis | reading the library component's tree |
|---|---|---|---|
| M1, prelude, the caches as built | 4.2 s | 0.44 s | 0.96 s (`CompilerBuiltin.tfs`, 8.3 MB) |
| M2, prelude, less two files: `CompilerBuiltin-*.tfs` and `CompilerLibrary-*.tfs` in `analyzed_cache` | 4.6 s | 0.69 s | none |
| M3, one library, the caches as built | 7.2 s | 1.16 s | 2.23 s (`FortressLibrary.tfs`, 30.6 MB) |

**M1 against M2: the same source and the same build give different class files.** Both classes of the program differ (`jarcmp.py`). `NumPlace$total.<clinit>` holds, in M1 and then in M2:

    iconst_0 ; invokestatic FZZ32.make:(I)LFZZ32;
    getstatic NumPlace."\=numeral\%coercion\%0" ; dup ; ifnonnull ; pop ; invokestatic NumPlace."\=numeral\%init\%0"

**M4, the library itself.** I counted the numeral places kept as static fields in the fourteen jars that `OneLibraryComponents.test` writes, in a base-side folder of the byte oracle. `FortressBuiltin`, which is compiled before `FortressLibrary`, has 34 of them at `ZZ32` (27), `ZZ64` (5) and `RR64` (2), types whose numerals are JVM constants elsewhere. No component compiled after `FortressLibrary` has one. `FortressLibrary` itself has 41 at `ZZ` and one at `QQ`, which no JVM constant can hold.

**M5, where the check's time goes.** An existing JFR recording of the count stage, made in climb batch 42's run 4: 13,348 samples. `IndexBuilder` is on the stack in 9 of them, all of name binding in 272, the parser in 117 and the cache's reader and writer in 75. Most stacks are cut at the recording's depth, deep in the checker's recursion, so these counts cover the shallow phases well and say nothing finer about the checker.

## 2. The findings

### 1. A compiled component publishes nothing beyond its api, so the code generator reads other components' trees out of the cache folder

**What is wrong.** The repository knows one relation between compiled units: a unit depends on apis (`repository/GraphRepository.java:255-262`, `:314-317`). But the code generator already needs more than another component's api. To turn the numeral `5` into a constant at `ZZ32`, it evaluates the body of `ZZ32`'s numeral coercion, which stands in a component. It gets the body like this (`compiler/codegen/NumeralCoercionFold.java:115-131`):

    String entry = NamingCzar.cachedPathNameForCompAst(ProjectProperties.ANALYZED_CACHE_DIR, sourcePath, api);
    File f = new File(entry);
    if (!f.exists() || f.lastModified() < source.lastModified()) return null;

It goes around the repository. A missing or stale file is a silent `null`, and then the code generator emits a static field, a null test and a call in place of the constant. No dependency is recorded, so a program keeps the constant of a coercion body that has changed since.

**What it has cost.**

- One source has two sets of class files, by what happens to lie in a cache folder. M1 and M2 show this, and it is the cause of R-1576, which the row says was not looked for. The row names the wrong files: not "the prelude's apis", which M2 keeps, but the library *component's* entry.
- The one library is compiled worse for the order of its build: 34 numerals of `FortressBuiltin` are not constants (M4). R-1540, a component whose class files depend on when it is compiled, has the same cause, by inference.
- Every compile of a program with a numeral parses the whole library component: 2.2 s of 7.2 s for nine lines (M3). In a suite it is once for each JVM.

**What it will cost.** The unboxing design builds on this side road twice.

- *Bodies.* A caller emits a native helper's call itself where "it can read the callee's body ... in a component whose analysed tree the compile reads, as the numeral fold does" (`representation-design/01-table-and-codegen.md:354`, Q4). The design sees that the caches must record the dependency (`:360`, `:546`). It does not see that today's reader answers by the luck of the cache. An optimization built on it comes and goes with the compile order, and the measurements with it.
- *Layouts.* The design does not name this one. A value object's layout is its parameters' fields and then its body's fields (`:83`). A component that imports the type sees only the api, and the specification lets the component have fields that the api does not state: "may contain method and field declarations not exported by the API" (`Specification/basic/components/source-code.tex:459-460`). The export check also ignores `var` on a value parameter (`scala_src/typechecker/ExportChecker.scala`, `equalParams`). So for `value object U(x: RR64)` with a body field `twice: RR64`, the importer would compute one slot and the component two; and where the component writes `var x`, the importer would compute a slot and the component a box. The two sides would then name different methods.

**The design.** Each component publishes a small **unit summary** beside its api entry, and the repository alone hands it out. It holds what another unit's code may depend on: the layout facts of each exported value type, whether the api states them or not; the helper of each native binding; the numeral coercions' bodies, or their folded form. It is computed from the component's tree before the check. That matters, because `FortressBuiltin` and `FortressLibrary` need each other's. A missing summary is made, or is an error, never a silent `null`. The compiled unit records the summaries that it read, by hash, and the staleness test reads that record.

**The steps**, each green by itself:

1. The numeral fold asks the repository for the coercion bodies, from a summary that holds only them. M1, M2 and M4 become one answer. This closes R-1576, and R-1540 if the inference holds. The byte oracle will show `FortressBuiltin`'s 34 places change and nothing else.
2. The dependency is recorded, and the staleness test reads it.
3. Native bindings and layouts enter the summary, in the rungs that need them (C2a and C6 of `representation-design/00-rungs.md`).

**Size:** 1.5 to 2 rungs for steps 1 and 2. **Risk:** medium: the staleness rules are shared with walk's caches, whose code must keep its answers. **The unboxing work needs it first.** It touches a question that is the curator's (section 6).

### 2. A native binding has no form of its own in the tree

**What is wrong.** The one library holds 591 bindings of the form `builtinPrimitive("...nativeHelpers.Class.method")`. For the compiled path, the parser, not a phase, rewrites each into something else, and the later phases take that apart again:

1. `Parser` calls `BuiltinPrimitiveRewriter`, if a static flag that the newest repository set is on (`compiler/Parser.java:157-158`, `:329`; `Shell.java:101-107`). The body becomes a call through a made-up `import java`. Where the declared type is one that Java cannot tell from another, as `NN32` from `ZZ32`, the call is wrapped in one of fourteen identity helpers. Their names carry the type, as `makeNN32FromZZ32WithSpecialCompilerHackForNN32ResultType`.
2. The repository sees the import and has the singleton `ForeignJava.only` invent an api for the whole helper class (`repository/ForeignJava.java:565-600`).
3. The checker checks the call against the invented api.
4. A wrapper class is generated for the whole helper class, every method, whether it is bound or not.
5. The code generator and the numeral fold find the helper again by cutting up the mangled name at a marker character (`compiler/NamingCzar.java:1928-1943`; `NumeralCoercionFold.foreign`, `:424`).

The architecture review counted the places that decide a binding's *types*, and its rung K5 makes those one. This finding is that the binding itself is lost, and K5 does not bring it back.

**What it has cost.**

- Three open rows are places where the parser's rewrite does not run: a varargs declaration (R-849), a local function (R-865), a component that imports a grammar (R-884). A fourth is its static flag (R-882).
- A binding stops its component if any *other* method of its helper class has a type without a Fortress counterpart. That is how one refused import failed 740 of 2,463 JUnit tests in a shared JVM (R-1299, and probe X's report, section 1.2).
- Each new number type adds two identity helpers, and entries in three tables. The 8- and 16-bit types added eight helpers (`e143d45f00`).

**The design.** The binding stays a binding: a body node that holds the helper's class, method and Java signature, made by one step before the checker, on every function declaration wherever it stands. The checker has one rule for it: each declared type against the Java type, by the table of representations. The code generator has one rule for it, which *is* the native template of P-191: the helper's call on the slots, boxed at the boundary. For library bindings, the invented apis, the identity helpers and the wrapper classes go. `import java` as a feature for programs stays as it is. After the switch-over, no library file uses it: today only the prelude's files do.

**The steps:**

1. The node and the checker's rule, with the code generator still calling today's wrapper. This closes R-849, R-865, R-882 and R-884.
2. The code generator emits the helper's call with its own boxing, and the wrappers of library bindings go.
3. The fourteen identity helpers go, from the library's text and from the tables. This is K5's content, done by deletion.

**Size:** 1.5 to 2 rungs, of which K5's 0.5 is already planned. **Risk:** medium. All 591 bindings pass through it, but every one is exercised by the suites, and the count and distance stages check each declaration. **The unboxing work needs it before the native template (C2a).** Without it, the template is a sixth reader of the mangled name, and `NN32`, `NN64` and `Char` stay boxed until C8, which is the design's own exception for the identity helpers (`00-rungs.md`, C2a's row). P-58 says that the rewrite happens at the parse, so the placement is a question for the curator (section 6).

### 3. The tree that the checker hands on has no stated contract, and nothing checks it

**What is wrong.** One tree serves from the parser to the bytecode. That is sound. But after the check it must satisfy conditions that no file states: every expression has a type; every local name is bound in its scope; every type variable is in scope; every reference names one declaration; no coercion node is left after the desugaring. One assertion exists. It looks for seven leftover node kinds, once, right after the check (`scala_src/useful/STypesUtil.scala:2674`). The phases that build new code after that, for coercions, `case` and getters, are not checked at all.

Because the contract is unstated, one desugarer calls the checker back. `CaseExprDesugarer` rewrites a `case` and hands it to the type checker object of the component, under a comment that says "We are assuming that it is fine to reuse the typechecker in this context. This may be a bad assumption" (`compiler/desugarer/CaseExprDesugarer.java:80-101`). It is a bad assumption: that object has the component's scope, not the function's. For its sake `AnalyzeResult` carries whole checkers from phase to phase (`compiler/AnalyzeResult.java:36-95`).

**What it has cost.** A broken tree shows up as a Java error, often only when the program runs:

- R-1480: `Library/Tuple.fss` does not compile, "T is not in the kind env", because of that call.
- R-1084: a coercion's generated function reads its own parameter as a top-level variable; the program dies with `NoClassDefFoundError`.
- R-498, R-1012, R-1489, R-1430: a pattern's name, or a type variable, out of scope in the finished tree; `NoClassDefFoundError` at run time.

Of the ledger's 11 open rows that name `NoClassDefFoundError`, I count these five as ones that a scope check of the tree would have reported at compile time, at the line. (Counted by reading the rows.)

**What it will cost.** The unboxing rungs decide a representation from an expression's static type. A wrong or missing type on a desugared expression costs nothing today, since every value is one reference. With slots of different widths it becomes a `VerifyError` or a wrong value. This is my judgement; Glasgow Haskell's Core Lint and Swift's SIL verifier exist for this reason.

**The design.**

1. **A tree checker**, one class, that states the contract and checks it: the types present, the scopes of names and type variables, one declaration for each reference, the node kinds allowed after each phase. It runs after TYPECHECK, DESUGAR and OVERLOADREWRITE in the suites and the gate, and behind a property elsewhere. It starts in reporting mode, on the library and the suites. What it reports becomes rows or fixes. Then it refuses.
2. **The `case` rewrite moves before the check**, or writes its own types: it knows them all (the subject's type, the arms' types, `Boolean`). Then the checkers leave `AnalyzeResult`.

**Size:** 0.5 for the tree checker in reporting mode, 1 for what it finds first and for step 2. **Risk:** low: step 1 changes no output. **The unboxing work needs step 1 first**, as its safety net. If a fact about representation is ever added to the tree, this is where it is stated and checked.

### 4. A constant that the fold computed is written back as operators, and recognised again

**What is wrong.** The fold turns `0.25 - 0.75` into the exact number -1/2. The tree has no node for an exact number, so the fold writes the result back as source: prefix minus on `0.5`, and a third as `1 / 3` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java:227-250`). Four consequences follow:

- It needs an operator reference for the minus or the slash, and takes one that the component happens to write somewhere. A component that writes no minus gets no fold (R-956).
- The checker needs that minus too, and gets it from a static map keyed by the component's name (`:122-130`, read at `scala_src/typechecker/STypeChecker.scala:166`). Nothing removes an entry, so a component that writes no minus would get the one of an earlier component of its name in the same JVM. (Read; no run shows it.)
- What kind of numeral a node is, written, negated or folded, is a prefix of its *text*: `(` or `-` (`nodes_util/NumeralNumbers.java`, `kindOf`).
- Every later reader recognises the shapes again: `foldedQuotientAt`, `foldedConstant`, `underMinus`, `foldedNegativeAt`, `literalOperands` and `roundedQuotientAt` (`STypeChecker.scala:579-690`), `numeralTie` (`impls/Functionals.scala:1438`), `CoercionDesugarer.foldsTo`, `CodeGen.numeralTarget`, and walk's `Numerals.java`.

**What it has cost.** Eleven ledger rows are about a folded constant that one place recognises and another does not: five fixed (R-1316, R-1374, R-1376, R-1399, R-1400) and six open (R-956, R-1375, R-1443, R-1451, R-1452, R-1456), five of these with `XXX` tests. The fold came in climb batch 29 and the fixes in batches 39 and 40. One was reverted by its skeptic, because a minus written into the numeral's text also changes what the numeral converts to (R-1443's note). Each fix added a recogniser.

**The design.** One node, an exact constant: numerator, denominator, its kind (integer, quotient, radix point) and its origin (written, negated, folded). The fold answers it. The checker types it where it stands, by one rule, and the code generator emits it from its type. The operator call that a `QQ` default needs is made by the checker, as it makes a coercion's call. Walk evaluates the same node. The recognisers, the static map and the text marks go.

**The steps:** the node, with written numerals moved onto it and their text marks replaced; then the fold's results; then the recognisers deleted, with the six rows closed.

**Size:** 1.5 rungs. **Risk:** medium: the node enters the grammar's tree api as well (`Library/FortressAst.fsi` is generated from the tree's definition), and walk reads it too. **The unboxing work gains from it:** a numeral at an unboxed place becomes one typed constant with no shape to recognise. C1 rewrites the numeral emitters in any case, so it is cheapest before C1.

### 5. A compile's settings and registries are statics of the JVM

**What is wrong.** There is no object that stands for one compile. Its state is spread over static fields:

- *Settings:* twelve flags in `Shell.compileProperties`, the phase list, the library's names (`WellKnownNames`, `Types`), the rewriter's switch. A command sets some and leaves the rest. `walk` turns `use_scala` and `compiled_expr_desugarer` off, and `compile` turns neither on again (`Shell.java:377-402`), so a compile after a walk in one JVM would stop at "The Java version of the type checker is gone now." (Read; the suites avoid it, since they keep the two in separate JVMs.)
- *Settings frozen at class load:* `TopLevelEnv.WELL_KNOWN_APIS` (`:42`), eight names in `DesugarerUtil`, and `Types.ZZ32`, `OBJECT`, `BOOLEAN` and others keep the library that was selected when the class was first touched.
- *Registries:* `ForeignJava.only`, which adds every foreign api that the JVM has seen to every later compile; `PREFIX_MINUS`; `KindEnv.exact` and `NumeralConversion.numberConversions`, sets of tree nodes by identity that never shrink; the temporaries' counters; `Linker`'s state.

A flag also stands in for another question. "Is this the compiled path?" is asked as `getCompiledExprDesugaring()`, by the variance check among others (`compiler/StaticChecker.java:307`, "Hack"). So the phase list reads the same for walk and for a compile, and the flags inside the phases make them differ.

**What it has cost.**

- Seven defects were a leak from one compile into the next: R-547, R-1047, R-1488, the temporaries (`59ce2c00a3`) and the template names (`a0655dde47`), all fixed, and R-1299 and R-882, open. Each fix gave one registry its own key or counter, some in a further static map (`DesugarerUtil.unitCounts`).
- Because no program can ask for "the compile command's own settings", the distance stage learns one of them by matching a regular expression against the *source text* of `Shell.java` (`explorations/coordinator/tools/distance/DistanceMulti.java:80-90`). The count stage sets walk's flags and turns the checker on, so it runs without the variance check and without the typecase and abstract desugarings that the compile command runs (`checker-count/WorldFlip.java:41-46`; read, not run). Both stages also replace `StaticChecker` with a patched copy, to see past its first failing stage.
- The suites give each track a JVM and a caches folder of its own, and a test that poisons its JVM cannot be gated at all (R-1299's note, R-882's note).

**The design.** A `Compilation` object: immutable settings, made by one function for each command, and the registries as its fields. The phases receive it in place of reading statics. The desugarings that differ by path become entries of the path's phase list, not flags inside a phase.

**The steps:**

1. The settings: one constructor for each command, `Shell`'s getters reading the current object, the unread flags deleted (section 4), and the two stages calling the constructor. 0.5 rung.
2. `ForeignJava.only` and `PREFIX_MINUS` made fields of it, or gone by findings 2 and 4. R-1299 closes. 0.5 rung.
3. The library's names: **wait for the switch-over**, which leaves one library and turns them into constants. Threading them through 34 files now would be wasted.

**Size:** 1.5 rungs, half of it only after the switch-over. **Risk:** low, step by step. **The unboxing work gains.** It needs one rule from here now: P-192 puts a *program's* value types into the table of representations. If C1 makes that table a static, one program's `CC64` meets the next one's in the same JVM. The table's program rows must belong to the compile.

### 6. A cache entry does not say what it is an entry of

**What is wrong.** An entry of `analyzed_cache` is the tree as the last phase that ran left it. Its name holds the unit's name and a hash of its path. Nothing in it says which phase it reached, or whether a jar came with it. The entry is a text dump by reflection, and what the dump leaves out is lost without a word.

**What it has cost.**

- `fortress typecheck` and then `fortress compile` of one file writes no jar and exits 0 (R-757, found again as R-1601). The skill teaches the workaround, and warns that a deleted jar is not written again.
- A grammar's template loses its parentheses in the cache, so the first compile of a program passes and the next one, in a new JVM, is refused (R-1468).
- Walk has the same fault: it writes its entry before its overload check, so the refusal comes once, on a cold cache, and never again (R-342).

**The design.** A header on each entry: the phase reached, the library, the settings that change the tree. A reader that needs a later phase than the entry has treats it as stale, and `compile` asks for its jar. For what the dump loses, a test that writes and reads back every unit of the library and compares the two trees, node by node, their infos included.

**Size:** 0.5 rung: the header with R-757, the read-back test with R-1468. R-342 is walk's own 0.25. **Risk:** low. **The unboxing work can do without it**, but it shares the staleness test with step 2 of finding 1, so the two belong in one batch.

I looked at a faster entry format, since the reader takes 1.2 s for the apis (M3), and leave it out: once finding 1 stops the read of the 30 MB tree, what is left is not worth a rung now.

### 7. What an import brings into scope is decided in seven places

**What is wrong.** Which declarations does a name mean in a unit, given its imports, their `except` lists and aliases, and the library's implicit import? Each of these works it out from the import statements again:

1. name binding, `compiler/disambiguator/TopLevelEnv.java:866-985`;
2. the overloading check, `scala_src/typechecker/OverloadingChecker.scala:343-500`, whose comment says "as the disambiguator reads them";
3. the checker's alias lookup, `scala_src/useful/SNodeUtil.scala:44-80`;
4. the coercion lifter, which adds import statements of its own (`compiler/desugarer/CoercionLifter.scala:105-138`);
5. the parser, for grammars (`compiler/Parser.java:212-257`);
6. the repository's dependencies (`GraphRepository.java:938-980`);
7. walk's linker (`interpreter/Driver.java:264-330`).

They compare names in three ways. Name binding compares an `except` list by node, so an operator's fixity counts, and an import list by an operator's text. The checker compares by text, and walk by its own printed form.

**What it has cost.** On the compiled path, R-811 is fixed; R-813 and R-814 are open, each with an `XXX` test. R-813's note says that mending the checker's place alone moves the failure into the code generator, so "a repair is the checker's and the name binding's". On walk, R-1147, R-1267, R-1287, R-1288 and R-1311 are open: it never forms the set that two imports make together.

**The design.** Name binding computes a unit's scope once: for each name, its declarations, each with the api that it came from and whether by name, on demand or implicitly. It is kept on the unit's index, and the others read it. The specification's rules on imports are then in one function that a JUnit test can state.

**The steps:** the scope object, with name binding on it; then the overloading check and the alias lookup, closing R-813 and R-814; then walk's load check, which would make its five rows one fix.

**Size:** 1 rung for the compiled path, 0.5 for walk. **Risk:** medium: programs that load today will be refused, by the rules. **The unboxing work can do without it.** This is a decision made in several places that the review of 2026-12-14 did not reach, since it stands before the code generator.

### 8. A declaration's header is rebuilt field by field, by hand

**What is wrong.** A tree node is immutable, and there is no way to say "this header with other parameters". Each phase takes the header apart and lists all its fields again, eight for a function and nine for a trait. The Scala and Java outside the generated files name `SFnHeader`, `STraitTypeHeader`, `SFnDecl`, `SObjectDecl` and `STraitDecl` with all their fields at 164 places.

**What it has cost.** At one of these places, name binding rebuilds a trait's and an object's header with `Option.<Contract>none()` and `Option.<List<Type>>none()` (`compiler/disambiguator/TypeDisambiguator.java:127-128`, `:155-156`). So every contract and `throws` clause on a trait or an object vanishes, on both paths, without a message (R-781). The team wrote it so. One optional field added to `FieldRef` in run 1 made five hand-written files pass it along, a dead one among them (`0b73ed09d9`).

**The design.** The tree's generator writes one `with...` method for each field, as Scala's `copy` does. New code uses it, and a rung that touches one of the 164 places converts it. R-781's two places are converted first. The checker has a contract check for traits and objects that then runs for the first time.

**Size:** 0.5 rung for the generator and R-781; the rest as places are touched. **Risk:** low for the methods. R-781's fix hands contracts to phases that have never seen one there, so it needs its own tests on both paths. **The unboxing work can do without it.**

## 3. What is sound, and should be left alone

- **The phase chain** (`compiler/phases/`). A plain list of enum values, a small class for each phase, and the same order for both paths. The order is right: names, then grammars, aliases and folding, then types.
- **Rebuilding the index of declarations after every phase.** One component is indexed about 14 times in a compile. It looks like the first thing to fix and is not: 9 of 13,348 samples (M5). An index always matches its tree, which is worth more than the time.
- **One tree from the parser to the bytecode.** Finding 3 asks for a contract on it, not for a second tree. I would not build a lower one before the unboxing work: the design's rules need an expression's static type and its place, and the tree has both.
- **The generated tree and visitors**, and their stable hashes since `d2fe4e1d97`.
- **`TypeAliasExpander`**: one pass, before everything that reads types, for both paths. It is the model for finding 2's step.
- **`SizeConditions`** over the run time's `Naming.sizeOp`: one evaluator for the checker, walk and the loader.
- **The repository's staleness by dates over the api graph, and `implementation.stamp`.** They work. Finding 1 adds one kind of edge to them.
- **The desugaring of loops and comprehensions before the check.** It costs some messages their source form (R-1015), but the library's generators are the language's design, and checking the desugared code is what types them.

## 4. What is dead, and can go

"No caller" means: a search of the class or method name as a whole word, over `ProjectFortress/src`, `src-one`, `astgen`, `build.xml`, `bin/`, both library folders and every test folder, finds only the file itself. Walk is among the files searched.

| what | lines | the search shows |
|---|---|---|
| `compiler/desugarer/AssignmentDesugarer.scala` | 296 | no caller; the live one is `AssignmentAndSubscriptDesugarer`. Run 1 still had to edit it |
| `forAssignment` and `forSubscriptExpr` in `PreDisambiguationDesugaringVisitor` (`:497-637`) and `PreTypeCheckDesugaringVisitor` (`:443-586`) | ~280 | two copies of a third assignment desugaring, behind `getAssignmentPreDesugaring()`, which every command sets to false |
| `forStaticParam`'s second branch and `rewriteStaticParamExtendsClause`, in the first of these | ~25 | behind `getExtendsObjectPreDesugaring()`, always false. The distance stage reads that line of `Shell.java`: change it together |
| the commented `forCaseExpr` in `PreTypeCheckDesugaringVisitor` (`:588-642`) | 55 | a comment |
| `Shell`'s flag `objExpr_desugar`, and the command `typecheck-old` | ~15 | the flag is read nowhere; the command stops at "The Java version of the type checker is gone now." (its row: R-69) |
| `boxedRefMap` in `DesugaringVisitor` | ~40 | its one maker, `Desugarer`, always passes none |
| `compiler/desugarer/DottedMethodRewriteVisitor.java` | 117 | no caller |
| `compiler/ReturnTypeChecker.java` | 47 | no caller |
| `compiler/disambiguator/LocalGetterSetterEnv.java` | 47 | no caller |
| `Disambiguator.expandExports`; `GraphRepository.nodeDependsOnApiNotComponent`, `addComponentComprisesDependencies`, `collectComponentDependencies` | ~40 | private, and called only from comments |
| `scala_src/overloading/OverloadingChecker.scala` | 157 | no caller; every use of the name is the class of the same name in `typechecker/`. Its rules answer `List()` |
| `scala_src/linker/HygienicRenamer.scala` | 293 | nothing constructs it. `MethodSizeJUTest` lists it: remove both |
| `scala_src/useful/KindEnvWalker.scala` | 55 | no caller |
| `nodes_util/HasSomeExtraState.java`, `nodes_util/NodeSpanEquals.java`, `parser_util/ArrowTypeTail.java`, `parser_util/precedence_resolver/SpanGetterVisitor.java` | 157 | no caller |
| `repository/JavaDBRepository.java` | 246 | no caller |
| `compiler/environments/` but `SimpleClassLoader`, with `EnvGenerationPhase` and `ENVGEN` | ~1,180 | in no phase list. Walk calls `SimpleClassLoader` (`interpreter/env/ClosureMaker.java:49`), so that stays. `NamingCzar` reads two name suffixes from it |

About 3,000 lines, half a rung, provable by the byte oracle. `compiler/optimization/Unbox.java` has no caller either, but the representation design takes its role, so it goes with C1. `linker/` does nothing without its `global.map` file, but aliasing is the team's start on linking an api to a component of another name (R-320), so leave it.

## 5. Small defects found on the way

Each is read in the code; no run shows it, except where a measurement is named. No ledger row was added.

1. **R-1576's cause** is finding 1 (M1 against M2), and the row's claim names the wrong files. Its area and reproducer can now be written.
2. **R-852's note is wrong in one step.** It says that `Id`'s `equals` compares the span. `SpanInfo.equals` ignores it (`nodes/SpanInfo.java:46-55`), so the `Set[Id]` drops the second `x` before the check sees it. The repair is the same, a list in place of the set.
3. `CaseExprDesugarer.forCaseClauses` removes the clauses from the tree's own list (`l.remove(0)`), so the checked tree is changed under any other holder of it.
4. `PREFIX_MINUS` is never cleared (finding 4).
5. The count stage checks without the variance check that the compile command runs (finding 5).
6. `MethodSizeJUTest` says that `NodeReader.readNode` runs at "each read of a syntax tree from a cache entry". It runs only with `fortress.astio.astgenserialization`, which is off by default and set nowhere (`nodes_util/ASTIO.java:44`, `:147`).

**Into the other workers' areas**, named only:

- *The checker.* On each reported type error, `STypeChecker.checkExpr` checks the expression twice more, under the comment "Repeat calculation for debugging" (`:559-560`, the team's, 2012). For nested errors that multiplies.
- *The code generator.* Name binding and `OverloadRewriter` hand it names and strings where the checker had chosen a declaration.

## 6. Questions for the curator, as decisions not taken

1. **Whether an exported value type must state its whole layout in its api.** (a) No: the component publishes it in the unit summary, and the language does not change. (b) Yes: a field, or a `var`, that the api does not state is a static error for a `value object`. That is simpler for the compiler, and a change of the specification's export rule. Recommended: (a). Evidence: finding 1, "Layouts".
2. **Whether P-58's sentence "At the parse, before the checker" binds the place of the rewrite.** Finding 2 keeps P-58's form of a binding and its check against the helper's Java signature. It moves the step from the parser to a step before the checker, and drops the synthetic `import java`. Recommended: yes, move it. Evidence: R-849, R-865, R-882 and R-884.
3. **Whether the library's own number types need their coercion's body read at all.** A folded constant at such a type is already converted by the type's name alone (`CoercionDesugarer.foldsTo`); only a numeral as written reads the body, by P-174. Once the table of representations is the one place for these types, both could use it, and finding 1's first step would shrink to the numeral coercions of other components' own types. P-174 has every number type, the library's too, take a numeral through its coercion, so the choice is his. Recommended: decide it with C1.

## 7. The standing report items

**Sentences of the specification made false.** None: no source changed.

**For FACTS**, as hand-overs:

1. *Whether a numeral as written compiles to a JVM constant depends on the presence of a file: the entry of the component that declares its type's coercion, in `analyzed_cache`.* The compiled path. This limits F-347, which states the constant without that condition, and F-354's "two cold compiles". Evidence: M1, M2 and M4; `NumeralCoercionFold.cached`. The choice a later worker gets wrong: reading a missing constant as a fault of the fold, or comparing jars built from different cache states.
2. *A compile of any program with a numeral reads the declaring library component's whole tree: 2.2 s of a 7.2 s compile on the one library.* Evidence: M3, one run at load 4; the share is the point, not the seconds. The choice: looking for a small program's compile time in the checker.

**Commands.** `-Dfortress.astio.logfile=F` in `JAVA_FLAGS` logs each read and write of a cache entry: `R` or `W`, the file, the nanoseconds. It answers in one compile which cache entries a command reads, and what they cost.
