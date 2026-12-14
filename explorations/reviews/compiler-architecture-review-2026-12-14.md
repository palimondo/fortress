<!-- Architecture review of the compiled path's code that the representation program's nine batches will touch, at the curator's question whether workers' changes are growing decisions in several places: for each kind of decision (a type's JVM representation and descriptor, a name's mangling, which class an operation's code lands in, how a dispatch arm is chosen and emitted, what the loader rewrites at stamping, how a native binding becomes code, boxing, type-to-class-name mapping, frames and the verifier), where it is decided today and in how many places, with named and sized behaviour-preserving consolidation rungs placed against the rung table (`representation-design/00-rungs.md`), the oracle that proves a rung changes nothing, one trial of that oracle on the unchanged tree, and a proposed standing check for batch reviews. Written on 2026-12-14 by an Opus reviewer launched at the curator's explicit go, from `main` at `6c7b36080f` (whose compiler sources equal those of the base build `/home/user/fortress-base41`, `b8fccfd90d`: `git diff --stat b8fccfd90d HEAD -- ProjectFortress/src ProjectFortress/astgen build.xml Library ProjectFortress/LibraryBuiltin` prints nothing); no source was changed; the counts are read in the code, the oracle trial was run. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# Where the compiler decides things, and what to consolidate before the representation work

## 0. The answer in short

The curator asked whether workers' changes leave decisions in several places. In the code that the representation program will touch, they do, and in places where the representation rungs will add more of the same decision. The worst cases are not the five representation copies that F-519 names. They are:

- **today's flatten**, the spreading of a tuple parameter into one JVM parameter per element (F-378). It is implemented in six places in both layers, and ~107 call sites choose between spread and boxed by passing boolean flags;
- **the "pawn"**, the suffix that keeps a declaration's own method apart from its dispatch method. It is decided at 16 call sites in 10 methods, against four different sets whose keys are written in five formats;
- the built-in representations, which are written in **eleven** places, not five.

Each of these is a decision that rungs C2a, C2b, C3, C4 and L3a extend: unboxed entries, `$u` names, flat tuples. If a rung extends a decision that is copied in several places, it has to extend every copy and keep them agreeing. That is the collapse the curator describes.

The consolidation that the representation program needs comes to about 3.75 rungs:

- **K1**, flatten v0 with descriptors by role (1.5, soft). It needs a batch of its own, **B0**, before B1.
- **K2, K3 and K4** (0.5, 0.25 and 0.5), which ride in B1.
- a wider **C1** (+0.5).
- **K5** (0.5) in B1 or B2.

About 2.75 rungs more are only nice to have, and go to the clean-up pile (section 4.4).

I defined the oracle that proves a consolidation rung changes nothing (section 3). I ran it once on the unchanged tree: 394 compiled entries and 894 stamped classes, all equal between two runs. A one-bit change was detected. Raw jar files always differ, so the comparison has to be done entry by entry.

## 1. The decision-site map

For each kind of decision, this section says where it is decided, how many places decide it, whether two of those places can disagree, and which name-keyed branches P-190, P-192 or P-193 would refuse if they were written today. All counts were read in the code at `6c7b36080f`. No run shows a disagreement unless the text says otherwise.

### 1.1 A type's JVM representation and its box: 11 places

These are F-519's five places:

1. `compiler/optimization/Unbox.java:19-250`. This code is dead.
2. `NamingCzar.payloadObjects` (`compiler/NamingCzar.java:638-656`).
3. `NamingCzar.specialFortressDescriptors` and `specialFortressTypes` (`:557-626`).
4. `FortressMethodAdapter.initializeTables` (`compiler/nativeInterface/FortressMethodAdapter.java:170-199`).
5. `NumeralCoercionFold.REPRESENTATION` (`compiler/codegen/NumeralCoercionFold.java:61-71`), with its api-name set `LIBRARY_APIS` at `:57-58`.

These six places are not among F-519's five:

6. **The run time's own copy:** `runtimeSystem/Naming.java:276-323`, `specialFortressDescriptors` and `specialFortressTypes` keyed by strings. They are read by the loader: `Naming.javaDescForTaggedFortressType` (`:369-377`), `InstantiationMap.java:388` and `InstantiatingClassloader.java:2428`, `:2472`, `:2525`. NamingCzar's comment says so: "This code is duplicated, mostly, in runtime Naming.java" (`NamingCzar.java:589-591`). **The two copies already differ in content:**
   - NamingCzar enters the prelude's `NN32`, `NN64`, `ZZ32Vector` and `StringVector` (`:600-606`). The run-time copy has no `CompilerBuiltin$NN32` or `$NN64` row.
   - The run-time copy has `CompilerBuiltin$Vector`, which NamingCzar lacks (`Naming.java:294-306`).
   - No run shows an effect.
7. **The numeral emitters.** These are chains on the type's bare name:
   - `CodeGen.forIntLiteralExpr` (`compiler/codegen/CodeGen.java:5841-5901`) and `forFloatLiteralExpr` (`:3234-3261`) compare `"ZZ32"`, `"NN32"` and the others.
   - The name comes from `numeralTarget` (`:5792-5799`), which reads `getText()` and ignores the api.
   - The box classes come from NamingCzar's constant pairs `internalFortressXX` and `descFortressXX` (`NamingCzar.java:193-227`, 13 types × 2).
8. **`CodeGen.NUMBER_CONVERSIONS`** (`:9864-9872`): from a type name to the `FZZ` getter and the payload descriptor, used by `convertNumber` (`:9881-9896`).
9. **The literal and condition boxes**, written inline:
   - `Boolean` `make` (`forBooleanLiteralExpr`, `:5913`) and `getValue()Z` (`forIf` `:5761`, `forWhile` `:8415`);
   - `Char` (`forCharLiteralExpr`, `:7092`);
   - `JavaString` (`:7103`);
   - void (`pushVoid` `:8392`, `forTypecase` `:3501`);
   - a size's `ZZ32` (`emitVarargsArray`, `:9410`).
   In all, 33 uses of the box-class constants outside NamingCzar.
10. **The loader's size box:** `MethodInstantiater.visitMethodInsn` (`runtimeSystem/MethodInstantiater.java:236-247`) writes `FZZ32.make(I)` and `makeSize` by a literal class name.
11. **The reverse direction, for native bindings:** two tables that map a Java type to a Fortress type. They are `specialForeignJavaTranslations` (`NamingCzar.java:416-462`, the prelude) and `oneLibraryForeignJavaTranslations` (`:468-497`), plus two descriptor chains (`:330-347`, `:384-388`). Section 1.6 covers this place.

**Can they disagree?** Yes, and nothing checks them against each other:

- None of the places reads another.
- Place 6 already differs from place 3.
- Place 7 reads a type by its bare name, where place 2 checks the api through `inSelectedLibrary` (`NamingCzar.java:662-665`).

**History shows the copies being edited together.** Commit `f6469d96ec` gave the one library its carried types. It edited `NamingCzar.java`, `FortressMethodAdapter.java` and `runtimeSystem/Naming.java` in one commit, together with the `src-one` carrier classes (`git show --stat f6469d96ec`). One new carried type, `JavaRR64ArrayStore`, has rows in four of these places: `NamingCzar.java:495` and `:622`, `Naming.java:317` and `FortressMethodAdapter.java:197`.

**P-193 refuses a new copy:** "no change ... puts knowledge of representations anywhere but that table". Places 6 to 11 are such knowledge outside the table that C1 will build.

### 1.2 A method's descriptor, and today's flatten (tuple spreading): 6 implementations, ~107 choosing call sites

F-378 says that a parameter of a declared tuple type is one JVM parameter for each element. That is a flatten, and the representation design's flatten (document 1, section 4.1) generalises it. Today it is implemented in six places:

1. **NamingCzar.**
   - `jvmTypeDesc`'s `forTupleType` (`NamingCzar.java:1618-1631`): `boxed` false spreads the elements.
   - `jvmSignatureFor` takes a size-1 domain through `jvmTypeDesc`, which spreads (`:1099-1100`, `:1122-1123`). Every other parameter goes through `jvmBoxedTypeDesc`, which boxes (`:1104`, `:1129`).
   - The splice variant boxes each element (`:1149-1180`). Its comment reads "Changing this to do the tuple thing, seems to break 'run'. Why?" (`:1055`).
   - `jvmMethodDesc` is a second visitor, "Clone of above" (`:1710-1772`). Its `forTraitType` ignores static arguments where `jvmTypeDesc`'s handles them (`:1753-1770` against `:1648-1683`).
2. **CodeGen's bridges between the two forms:** `tupleElementsMethods` (`CodeGen.java:1536-1605`) and `tupleElementsBridge` (`:1041-1066`).
3. **The dispatch method:** `OverloadSet.generateCall`'s `tuple_arms` and `element_arms` (`compiler/OverloadSet.java:1510-1551`, `:1609`, `:1930-1940`) and its count of JVM parameters (`:1515-1519`).
4. **The loader's stamping:** `Instantiater.visitMethod` (`runtimeSystem/Instantiater.java:136-205`). Where a single parameter is stamped to a tuple, it adds a spread method and a bridge that makes the tuple.
5. **The loader's translation of descriptors:** `InstantiationMap.getFieldDesc(s, flattening_tuples)` (`:102`) and `unwrap_expanded_tuples_in_arrows`. This flag is overridden at `:234` ("Quit flattening tuples!") and `:343`.
6. **The closure field's two forms:** `Instantiater.visitField` (`:113-124`) and `MethodInstantiater.visitFieldInsn` (`:77-90`), where the comment reads "This is a hack".

The factory's spread of a single tuple parameter is a seventh use (`CodeGen.java:6240-6243`, cited by document 1, section 4.8).

**Which form a position takes is chosen at each call site.** It is chosen by flags: 57 calls of `NamingCzar.jvmTypeDesc` with seven flag shapes, 23 of `jvmBoxedTypeDesc`, 22 of `jvmBoxedTypeName` and 5 of `jvmTypeDescAsTrait`. That is ~107 call lines in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter`. There are another 61 lines of the `jvmSignatureFor` overloads. (A grep of the call shapes; the regex counted 57 `jvmTypeDesc(` call starts.)

**Can they disagree?** Yes. The code shows two answers being computed side by side:

- `extendsClauseToInterfaces` computes `s1 = makeInnerClassName` and `s2 = jvmTypeDesc`.
- Its debug line for a mismatch is commented out.
- It chooses between the two by `specialFortressTypes` (`NamingCzar.java:905-912`).

The representation rungs C2a, C2b, C4 and L3a add flatten for value types and for tuples of them, such as `(ZZ32, CC64)` → `IDD`. They would add a seventh copy unless the six become one function.

### 1.3 A name's mangling: 3 method-name forms, and the pawn at 16 sites

There are three method-name forms:

- **Declarations through `CodeGenClassWriter`.** `visitMethod` and `visitCGMethod` mangle with no erasure suffix (`compiler/codegen/CodeGenClassWriter.java:88-104`). CodeGen declares methods this way 38 times (7 and 31).
- **Declarations through `ManglingClassWriter.visitMethod`.** It appends the erased union content to the name (`ManglingClassWriter.java:78-86`). The loader declares methods this way 33 times.
- **Calls through `ManglingMethodVisitor.visitMethodInsn`.** It appends the erased content (`ManglingMethodVisitor.java:93-107`).

The two signature manglers are near-duplicates: `Naming.mangleMethodSignature(s)` and `(s, erasedContent, erase_UI)` (`runtimeSystem/Naming.java:582-654`). A descriptor that holds a union would be declared by CodeGen under one name and called under another: read in the code, no run shows it.

**The pawn.** `NamingCzar.mangleAwayFromOverload` appends `NON_OVERLOADED_TAG` (`NamingCzar.java:946-949`). It is called at 16 sites in 10 methods:

- `CodeGen`: `generateForwardingFor` (`:910`, `:957`, `:966`), `generateGenericMethod` (`:3847-3848`), `generateFunctionalBody` (`:4215`), `nonCollidingClosureName` (`:4845`), `nonCollidingSingleName` (`:5228`), `assumedArgumentsCall` (`:8645`, `:8686`) and `dumpTraitMethodSigs` (`:10798`).
- `OverloadSet`: `invokeArmAtTemplateParams` (`:1489`), `generateCall` (`:1881`) and two `invokeParticularMethod` methods (`:2704`, `:3008`, `:3019`).

These sites decide against four sets, with keys in five formats:

- `typeLevelOverloadedNamesAndSigs`, keyed by the method's name;
- `topLevelOverloadedNamesAndSigs`, keyed by `mname+sig+schema` (`:5227`), `mname+sig` (`:8637`) and a class name (`:4841`). Its comment reads "KBN - think we mean typeLevelOverloadedNamesAndSigs";
- `getOverloadSubsets()`, keyed by `mname+sig`, a class name (`:3006`) and `name.stringName()+sig` (`:3018`). Its comment reads "Why is this not mname instead of name.stringName?" (`OverloadSet.java:2702`);
- `otherOverloadKeys`, keyed by a generic function's class name (`:1487`).

The sites fall into two groups:

- **Definition sites** decide whether a declaration's method carries the pawn.
- **Call sites** must reach the same answer from another set.

`OverloadSet.oMangle` is the identity function (`:2300-2302`).

Rung C2a's `$u` and `$us` names (document 1, section 4.1) are built from "the boxed name". Rung C3's arms data records each arm's callee name. Both take the pawn decision as given.

### 1.4 Which class an operation's code lands in: 6 forwarder analyses, a write-time filter and the loader

These are the six forwarder analyses:

1. `dumpMethodChaining` (`CodeGen.java:1136-1279`). It has its own `alreadyThere` test, with the comment "DOES THIS HAVE A BUG IN IT? WHAT ABOUT OVERLOADED METHODS?" (`:1243`).
2. `overrideBridges` (`:1392-1447`).
3. `laterSupertraitBridges` (`:1449-1507`).
4. `tupleElementsMethods` (`:1536-1605`).
5. `narrowingBridges` (`:1664-1705`).
6. `dumpOverloadedMethodChaining` (`:1850-2255`), which writes forwarders at `:2026`, `:2191` and `:2206`.

Two more places decide where code lands:

- `forwardToMember` and `forwardToPrincipal` handle a component's imported overloads (`:10491`, `:10527`).
- The loader writes a stamped class's element methods (`Instantiater.java:136-205`).

There are three layers of "is it already there":

- STypesUtil's filters, which the Scala checker supplies (`allMethodsNotReplaced`, `overriddenNotProvided`);
- each analysis's own sets (`viaFirst`, `alreadyIncluded`, `hidden`);
- `CodeGenClassWriter`'s write-time filter, which drops a bridge whose name and descriptor are already written (`CodeGenClassWriter.java:40-52`, `:114-131`).

The bytes, though, go through one funnel. Five of the six analyses emit through `generateForwardingFor` (`:859-990`), and tuples through `tupleElementsBridge`.

**The risk.** Document 1's risk 11 reads: "A rung that forgets one gets an `AbstractMethodError` at the first call". It is real if `$u` twins are added per analysis, and small if they are added in the funnel (section 4.3).

### 1.5 How a dispatch arm is chosen and emitted: one relation, one emitter, several choosers

- **The specificity relation:** one, `OverloadSet.fLessSpecThanG`, over `OverloadingOracle.lteq` (`OverloadSet.java:623-635`).
- **The arm order:** one, a topological sort with `ARM_ORDER` for ties (`:395`, `:503`).
- **The emitter:** one, `generateCall` (`:1495-2008`). Four kinds of overload set reach it from seven call places: `Local`, `AmongApis`, `ForTraitOrObject` and `TraitOrObjectFactory`, called from `CodeGen.java:3094`, `:6487`, `:7295`, `:8701` and `:10472`, from `generateTopLevelOverloads` (`:10601`) and from `FortressForeignAdapter.java:74`.
- **The choosers:**
  - at run time, the arm order;
  - at compile time under type assumptions, `membersUnderAssumptions` and `membersAtOrBelow` (`:2462-2505`), over the same relation;
  - the checker's resolution, which `assumedArgumentsCall` calls directly (`CodeGen.java:8644-8645`);
  - the api cover's chooser, `apiDeclarationAbove` and `coveredApiGenericCallTarget` (`CodeGen.java:2292-2420`), through `ExportChecker.uncoveredAbove`;
  - `laterSupertraitOverloadNames` (`:1763`), which decides which names get a type-level dispatch method (F-490).

This kind is the best factored of the nine. Rung C3 adds "the one choice function" over arms data in the table's run-time core (document 1, section 4.4). It stays one only if the arms data comes from `generateCall`'s own `TypeStructure` arrays, the same objects that emit the `instanceof` tests (`:1140-1225`). It would not stay one if the arms data were built a second time beside them (section 4.3).

### 1.6 How a native binding becomes code: 5 places

1. `BuiltinPrimitiveRewriter` rewrites the body at the parse. It chooses a transfer helper by the declared type's name and the helper's JVM type (`compiler/BuiltinPrimitiveRewriter.java:180-191`).
2. `ForeignJava.java:340` types the wrapper's api through NamingCzar's foreign tables.
3. NamingCzar's foreign tables (place 11 of section 1.1). Six helper names, the `…WithSpecialCompilerHack…` names, are written there twice: once for the prelude (`NamingCzar.java:367-389`) and once for the one library (`:499-510`). They are also matched by `BuiltinPrimitiveRewriter` (18 occurrences of `WithSpecialCompilerHack` in `compiler/`).
4. `FortressMethodAdapter` writes the wrapper's body. It goes from the Java descriptor to the Fortress type, to `jvmTypeDesc`, to the simple class name, to `conversionTable` (`:293-315`, `:317-370`). That is a round trip through three tables, which must agree.
5. `NumeralCoercionFold` runs helpers reflectively at compile time, by its own `REPRESENTATION` (`:61-71`).

**Measured: the wrapper's class-file version is the helper's own.** `FortressMethodAdapter.visit` passes the input's `version` through (`:234-239`):

- the 16 wrappers of the trial's cold prelude folder are version 69;
- so are the 17 of the one library's folder, and the 19 of the base build's `nativewrapper_cache`;
- in the stored stress run, 9 of them were verified by the type-checking verifier and none fell back (section 3.3).

So `JVM_BYTECODE_VERSION` (F-521) is not the compiled path's only version.

P-193 refuses the transfer readings by helper name: they put "NN32 is an `int`" outside the table.

### 1.7 Boxing and unboxing conversions

Boxing and opening are written inline:

- at about 20 sites in `CodeGen` (section 1.1, items 7 to 9);
- in `FortressMethodAdapter`'s table, for 17 carried classes;
- in the loader's size box (`MethodInstantiater.java:236-247`);
- in the tuple `make` of `Instantiater.java:197` and `InstantiatingClassloader.java:1603`, `:2222` and `:2339`.

The value object's factory `make` is generated in one place (`CodeGen.forObjectDeclPrePass`, `:6292`). Document 1, section 2.5, puts "the methods that make and open a box" in the table; items 7 to 10 above are what must read them.

### 1.8 Type-to-class-name mapping: NamingCzar's 7 tables and 2 chains, plus the run time's 2 maps

**NamingCzar's tables:**

1. `specialForeignJavaTranslations`;
2. `oneLibraryForeignJavaTranslations`;
3. `specialFortressDescriptors`;
4. `specialFortressTypes`, which is written together with table 3 by `b()` (`:578-586`);
5. `payloadObjects`;
6. the constant pairs (`:193-227`);
7. the method-name transfer readings, written twice.

**NamingCzar's chains:** the descriptor chain at `:336-344` and the transfer chain at `:372-388`.

**The general rule:** `makeInnerClassName` and `jvmTypeDesc.forTraitType` (`:1648-1683`), with `javaPackageClassForApi`'s `fortress/` prefix for the default library (`:936-942`).

**The run time's two maps:** `runtimeSystem/Naming.java:276-280`.

**A carried built-in type has three JVM names:**

- its descriptor class, which is the payload class (`FRR64`);
- its method class (`FortressLibrary$RR64`, from `payloadObjectClass`, `:703-711`);
- for a carried trait, its interface (`jvmTypeDescAsTrait`, `extendsClauseToInterfaces`).

The name a position uses is chosen at the call site:

- `CodeGen.methodCall` (`:697`) and `castReceiver` (`:9168-9169`);
- `forVarRef` (`:8361`) and `convertNumber` (`:9887`);
- `OverloadSet` (`:1217`);
- `dumpMethodChaining` (`:1145`, `:1155`, `:1768`);
- the RTTI at `:7578-7584`.

### 1.9 What the loader rewrites at stamping, and how it finds its places

The rewrites are in three classes:

- `Instantiater` renames, and adds the tuple element methods of section 1.2;
- `MethodInstantiater`:
  - the `CONST` calls `hash`, `String`, `Nat` and `RTTI` (`:225-253`);
  - the re-choice of a call's opcode (`:256-306`, with `interfaceByClassFile` at `:317-331`);
  - the doubled closure field (`:77-90`);
  - RTTI singletons (`:75-76`);
- `InstantiationMap` substitutes strings.

The loader finds every place by a name marker that the code generator writes through `Naming`'s constants, and each marker is consumed in one place of the loader. The markers and their producers:

- `CONST` calls: `CodeGen.java:4073`, `:8351`, `:9210`, `:10254`; `RTHelpers.java:237-239`;
- `CLOSURE_FIELD_NAME`: `CodeGen.java:5467`, `:5517`, `:9400`; `InitializedStaticField.java:27`;
- `RTTI_SINGLETON`: `CodeGen.java:6575` and five more; `OverloadSet.java:1855`, `:2060`.

Two exceptions are keyed by name: `stem.equals("ConcreteTuple")` (`MethodInstantiater.java:110`) and `tag.equals("Arrow")` (`InstantiationMap.java:272`).

The kind of class to synthesise is dispatched on the class name in one place (`InstantiatingClassloader.java:291-357`). The generic paths reach the one method `readAndExpandGenericThing`, which is L1's hook site (document 2, section 2.4).

**The opcode is chosen twice.** `CodeGen.methodCall` guesses `INVOKEINTERFACE` for a type variable, and `INVOKEVIRTUAL` for a "special" type (`:689-694`). The loader corrects it from the class file. The two decide the same thing at two times.

The loader has no library-name special case today, apart from the rows of section 1.1, place 6, and the `FZZ32` of place 10.

### 1.10 Frames and the verifier

- **The version:** one constant, `JVM_BYTECODE_VERSION` (`InstantiatingClassloader.java:78`), read at every `visit` of CodeGen and the loader. The native wrappers are the exception (section 1.6).
- **Frame computation:** 30 writer constructions each choose their own flags:
  - 16 in CodeGen, with `COMPUTE_FRAMES`;
  - 12 in the loader, with `COMPUTE_MAXS|COMPUTE_FRAMES`;
  - 1 in `OverloadSet` (`:2407`);
  - 1 in `FortressTransformer` (`:43`).
- **The class hierarchy for frames:** one `getCommonSuperClass`, which falls back to `Object` (`ManglingClassWriter.java:38-56`). This is R-1477's cause, in one place.
- **The `fortress.bytecode.verify` check:** written twice, in `CodeGenClassWriter.java:140-143` and `InstantiatingClassloader.java:487-494`.

### 1.11 Cells and generated classes' template parameters

**A mutable cell's transaction-checked read and write** is emitted three times, with 6 `"inATransaction"` emitters:

- `MutableStaticBinding` (`VarCodeGen.java:314-400`), which `MutableFieldVar` extends;
- `LocalMutableVar` (`:464-610`);
- `MutableTaskVarCodeGen` (`:665-790`).

Whether a cell is captured is decided once, in `CodeGen.mutableLocalUses` (`:5918-5959`). It uses `FreeVariables` and the fork predicate.

**A generated class's template parameters and translation data** are built by three copies of the same eight lines:

- tasks, in `delegate` (`:6909-6915`);
- function expressions (`:4979-4986`);
- local functions (`:5135-5141`).

Each takes the free type variables as types only. Rung LT changes the first copy alone (document 2, section 3.7).

## 2. The compact map

| decision | places today | can they disagree | in the path of |
|---|---|---|---|
| a type's representation and box | 11 (F-519's 5 + 6) | yes; the run-time copy already differs | C1, C2a, C8, L1 |
| tuple spread (today's flatten) | 6 implementations; ~107 call sites choose by flag | yes | C2a, C2b, C4, C7b, L3a |
| the pawn (a declaration's own method name) | 16 sites, 10 methods, 4 sets, 5 key formats | yes | C2a (`$u` names), C3 (arms data) |
| method-name mangling | 3 forms, 2 duplicate manglers | yes, for union descriptors | — |
| where code lands (forwarders, bridges) | 6 analyses, 1 write-time filter, the loader, one byte funnel | filtered at write time | C2a, L3a |
| dispatch arm choice and emission | 1 relation, 1 emitter, 5 choosers | the choosers share the relation | C3, L2a |
| loader rewrites | 3 classes, name markers with one producer each | low | L1, L2a, L3a |
| native binding to code | 5 places; transfer names ×3 | yes | C2a's template, C8 |
| type-to-class name | NamingCzar 7 tables + 2 chains; run time 2 maps; 3 names per carried type | yes | C1, C6 |
| frames and verifier | 1 version constant (+ the wrappers' 69); 30 writer constructions; 1 hierarchy fallback | the version, measured | none needed (R-1477 owed) |
| cells | 3 emitters | yes | C2a (rule M), C7a |
| template parameters of generated classes | 3 copies | yes, after LT | LT, L3a |

## 3. The oracle, and its trial

### 3.1 The definition

A consolidation rung is accepted when both of the following hold.

**(a) Same bytes.** BASE is the base build of the rung's base. HEAD is the rung's worktree after `ant compileAll`. For each of them, with `FORTRESS_HOME` set to the tree and every cache in a private folder that starts **empty**:

1. **O-1a, the prelude.** Compile the library order's five components, in order, into `$Q/X-prelude`.
2. **O-1b, the one library.** Compile its fourteen components into `$Q/X-one`, with `FORTRESS_LIBRARY=one FORTRESS_CACHES=$Q/X-one bin/fortress junit ProjectFortress/one_library_tests/OneLibraryComponents.test` (the command of `mg-compiled.sh:14`).
3. **O-1c, the programs.**
   - `explorations/cc64-stress/CC64Mandelbrot.fss` and `CC64MandelbrotStored.fss`, each compiled into a copy of `$Q/X-one`, with its own jar cold.
   - The three quick checks, as `mg-compiled.sh` lays them out (`MG_TREE=X`).
4. **O-2, the stamped classes.** Run CC64Mandelbrot, CC64MandelbrotStored and the three quick checks with `FORTRESS_THREADS=1`, and add these to `JAVA_FLAGS`:
   - `-Dfortress.bytecodes.expanded.directory=$E/X/<prog>`, which writes `expanded.jar` (`InstantiatingClassloader.java:83-88`);
   - `-Xlog:verification=info:file=$E/X/<prog>.verif`.
5. **The comparison.**
   - Every `bytecode_cache` and `nativewrapper_cache` of BASE against HEAD's, with `jarcmp.py` (appendix). It compares each jar by its set of entry names and each entry's bytes, and compares a loose `.class` file as a one-entry jar.
   - Every `expanded.jar`, the same way.
   - The sorted `Fail over` lists of the verifier logs: today the seven of F-521.
   - Each program prints PASS.
   - The verdict: zero differing jars.

**Why not compare jar files byte for byte.** The curator's words, "compare the jars byte for byte", cannot hold for jar files: `ByteCodeWriter.java:33` makes each `JarEntry` with the current time, so two equal compiles give different jar files (section 3.3). The comparison is by entry.

**If O-2 or O-1 differ.** The rung is not a consolidation as it stands. Its worker climbs F-354's ladder:

- `javap -c -p` with the constant-pool indices blanked;
- then the members as a multiset ("order only").

An "order only" difference must be named and justified in the rung's report, or removed.

**(b) The suites green.** The gate, as the batch runs it, on HEAD.

**Optional, wider (a).** After the gate, the suites leave every compiled test's jar in `ProjectFortress/test-caches/*/bytecode_cache` until the next suite starts (`tests-running.md`, lines 34 and 39). Kept for BASE and HEAD, these give a corpus of every compiled test at no cost.

**Cost on this machine.**

- At a load of about 9, the trial's parts took 8 to 10 s (AnyType), 22 to 23 s (CompilerBuiltin), 18 to 26 s (the stored program's compile) and 3 to 4 s (its run). These times come from one shared run and are not kept as measurements.
- The full oracle adds the library order, about 100 to 110 s on an idle machine (`build-and-caches.md`), and `OneLibraryComponents` for each build, about 3 minutes quiet and up to 7.5 under load (`mg-compiled.sh:13-15`).
- About 15 to 30 minutes for both builds.

### 3.2 The trial's corpus, shrunk for the load

The load at start was 7.3 on 4 CPUs, with probe X's suites running beside it. So the trial ran the harness twice, A and B, with one build, the base build `/home/user/fortress-base41` (`b8fccfd90d`), through `old-fortress.sh` and private folders under the scratchpad.

**Corpus:**

- **cold:** AnyType and CompilerBuiltin into an empty folder. `old-fortress.sh` uses a folder that already exists as it is.
- **one library:** a copy of the base build's `caches-one`, with the program's jar removed. So `CC64MandelbrotStored` is compiled cold, and the fourteen library jars are copied and not compared.
- **stamped:** one run of `CC64MandelbrotStored` with the expanded directory set.

**Machine:**

- Intel(R) Xeon(R) Processor @ 2.30GHz, family 6, model 173, cpu MHz 2300.000, 4 CPUs;
- booted 2026-12-14 07:04:07;
- JDK 25 (`/usr/lib/jvm/java-25-openjdk-amd64`);
- `FORTRESS_THREADS=1`.

### 3.3 The result

```
$ nice -n 19 trial.sh /home/user/fortress-base41 <scratch>        # the appendix's script
== compiled jars, cold prelude
same fortress.CompilerBuiltin.jar: 305 entries (241 classes), 0 differ, 0 in one only
TOTAL jars 2, entries 306, classes 242, jars differing 0
== compiled jars, one library (program cold, library copied)
same CC64MandelbrotStored.jar: 72 entries (64 classes), 0 differ, 0 in one only
TOTAL jars 15, entries 3393, classes 2260, jars differing 0
== stamped classes
same expanded.jar: 894 entries (894 classes), 0 differ, 0 in one only
$ python3 -I jarcmp.py cold-A/nativewrapper_cache cold-B/nativewrapper_cache | tail -1
TOTAL jars 16, entries 16, classes 16, jars differing 0
```

**What was really compared.** The cold comparisons are AnyType, CompilerBuiltin and the 16 prelude native wrappers: 322 entries in all. Add the program's 72 entries and the 894 stamped classes, and that makes 1,288 entries compared. The library's jars in the "one library" line were copied into both folders, so their equality proves nothing.

**The comparator.** The raw files differ, and a one-bit change is caught:

```
$ cmp -s cold-A/.../fortress.CompilerBuiltin.jar cold-B/.../fortress.CompilerBuiltin.jar || echo differ
raw jar files differ (zip metadata)
$ python3 -I jarcmp.py neg/a neg/b          # one bit flipped in one class of a copy of the program's jar
DIFFER CC64MandelbrotStored.jar: 72 entries (64 classes), 1 differ, 0 in one only
   differs: CC64MandelbrotStored$maxIter.class
```

**The program and the verifier.**

- The run printed `totals 19046 19046 19046; sum of z.re -470.30029335429936` and `PASS`.
- With `-Xlog:verification=info`, the fall-back list is F-521's seven: `FortressBuiltin$NN32`, `$RR32`, and `FortressLibrary$NN64`, `$RR64`, `$ZZ`, `$ZZ32`, `$ZZ64`.
- All 894 stamped classes are version 50.
- The 17 native wrappers of the one library's folder are version 69. 9 were verified "with new format", and none fell back.

The trial took about 2 minutes from start to end, and the base build was left clean (`git -C /home/user/fortress-base41 status --porcelain` prints nothing).

**What it proves.** The harness has no noise of its own on one build:

- two cold compiles give equal classes, as F-354 has it;
- the stamped classes of two runs at one thread are equal, which F-354 does not cover;
- the comparator catches a change.

It does not prove that two **builds** of equal code give equal classes. F-354 says no run has compared two builds since its fix. The first consolidation rung's oracle is that run.

## 4. The consolidation rungs

Each rung below is behaviour-preserving, verified by section 3's oracle and the suites. The batch rules of `00-rungs.md` hold: a rung cannot build on a rung of its own batch, and two rungs of one batch may not change one declaration.

**Test first.** For each rung, the test written first is a JUnit of the new single function, which fails because the function does not exist. The oracle stands as the proof that nothing else changed. Question 2 of section 7 asks the curator to confirm this form.

### 4.1 Needed: they block or de-risk named representation rungs

**K1, flatten v0: tuple spreading as one descriptor function, and descriptors by role.**

- **What moves.** The six implementations of section 1.2 call one string-level function in the run-time core, which the loader can load (document 1, section 2.5, puts flatten in the table's run-time core). It is "spread a tuple parameter of a declaration's descriptor". The code generator's ~107 flag choices become named roles:
  - a declaration's parameters;
  - a result;
  - a local;
  - a field;
  - a cast target;
  - an interface position.
  
  `jvmMethodDesc`, the clone, is folded into `jvmTypeDesc`. The exceptions of today become explicit roles, not flags: the size-1 domain, a dispatch over joined parameter types that takes the tuple whole, and no spreading inside arrows (`InstantiationMap.java:234`, `:343`).
- **Size:** 1.5 rungs, soft.
- **Must precede:** C2a (B2), whose flatten extends it rather than adding a seventh copy; C2b and C4, where tuples of flat elements meet today's flags; and L3a.
- **Placement: a batch of its own, B0, before B1.** Its ~107 call lines lie in dozens of CodeGen and OverloadSet methods. It would share a declaration with almost any other compiler rung, including K2 (`generateCall`, `generateForwardingFor`) and possibly C1, if C1 changes `jvmTypeDesc`'s visitor. SA can ride in B0 if a planner finds that SA changes no file that K1 changes.
- **Covered by no rung.** C1's five copies do not include it.

**K2, one entry name: the pawn decided once.**

- **What moves.** One function answers whether a declaration's method carries `NON_OVERLOADED_TAG`, from one set with one key format. Its key is the declaration and its instance, not a string. The 16 sites of section 1.3 call it, at the definition and at the call. The four sets become one, or become views of one.
- **Size:** 0.5.
- **Must precede:** C2a, whose `$u` and `$us` names are built from the boxed name, and C3, whose arms data names each callee.
- **Placement: B1.** It shares `generateCall` and `generateForwardingFor` with K1, so it comes after K1. It changes no declaration of C1 as written, nor of C1's widening (below), SA, S1, K3 or K4.

**K3, one template-parameter rule for generated classes.**

- **What moves.** The three copies of section 1.11 become one function: a class name with its static parameters, plus the translation data from a set of static parameters. `delegate`, `forFnExpr` and `localFunctionClosure` call it.
- **Size:** 0.25.
- **Must precede:** LT, which changes the set for tasks. Without K3, LT makes the three copies disagree.
- **Placement.** It shares `delegate` with LT, so either K3 goes in B0 and LT stays in B1, or K3 goes in B1 and LT moves to B2. LT has no dependent before L3a (B5), so the move costs nothing. Recommendation: K3 in B1, LT in B2, which keeps B0 to K1.

**K4, one cell-access emitter.**

- **What moves.** The three copies of the transaction-checked read and write (section 1.11) become one emitter, parameterised by how the cell is reached: a static field, a local or a task's field.
- **Size:** 0.5.
- **Must precede:** C7a (B5), cells of every layout. It also de-risks C2a's rule M, which changes `LocalMutableVar`.
- **Placement: B1.** It touches only `VarCodeGen`'s cell methods. It would share them with K1 if K1's roles reach `VarCodeGen`'s descriptor calls in the same methods, so not in B0 with K1.

**C1, widened: not a new rung, an amendment of C1's row.**

- **What changes.** C1's content says "the five copies read it". It should say "the eleven places read it": section 1.1's places 6 to 10, plus the box-class constant pairs:
  - the run time's maps (`runtimeSystem/Naming.java:276-323`);
  - the numeral emitters and `numeralTarget`;
  - `NUMBER_CONVERSIONS`;
  - the literal and condition boxes;
  - the loader's size box.
- **Why.** Otherwise six copies of the knowledge that P-193 confines to the table survive C1, and C2a's rule G ("a numeral at a flat place: already one JVM constant") edits them one by one.
- **Size:** +0.5, so C1 becomes 1.5.
- **Placement: B1, unchanged.** The added places are `CodeGen`'s literal methods, the static initialiser of `runtimeSystem/Naming` and `MethodInstantiater.visitMethodInsn`'s size branch. None of them is changed by SA, S1, K2, K3 or K4.

**K5, the binding readings through the table.**

- **What moves.**
  - The six transfer-helper names and their readings, written three times (section 1.6), are read from the table's base rows: `NN32` and `Char` as `I`, `NN64` as `J`.
  - The two foreign tables, for the prelude and the one library, read the same rows.
  - `FortressMethodAdapter`'s round trip asks the table directly.
- **Size:** 0.5.
- **Must precede:** the native-binding template at `NN32`, `NN64` and `Char`. By `00-rungs.md`, C2a's row says "at every one-slot type", and C8's row takes `NN32`, `NN64`, `RR32` and `Char` "through every rule". The two rows overlap.
- **Placement.** B1 if a planner finds that SA does not change NamingCzar's foreign readers. SA reads a binding's `E` against Java `Object`, and `Object` → `Any` lives at `NamingCzar.java:450`, `:489`. Otherwise B2, with C2a leaving `NN32`, `NN64` and `Char` to C8.

### 4.2 R-1477's frames fix: owed, placed, not a consolidation

- **What it is.** It changes one declaration, `ManglingClassWriter.FortressClassWriter.getCommonSuperClass` (`ManglingClassWriter.java:38-56`).
- **Needed by no representation rung.** The loader's pass keeps version 50 and writes with `COMPUTE_MAXS` alone (document 2, section 5).
- **Not a consolidation.** It changes the frames of many classes, so the byte oracle cannot verify it.
- **How it is verified.**
  - The verifier's `Fail over` list goes from 7 to 0 (section 3.3's command).
  - The class-file version can then rise, which keeps P-193's Valhalla tail open.
  - The suites stay green.
- **Placement: B2, beside L1.** It shares no declaration with L1, whose hook is in `readAndExpandGenericThing`, and it stays out of B0, so that B0's oracle is clean.

### 4.3 Guidance for the representation rungs, which is not a rung

- **C2a and L3a:** add each unboxed entry's twin of a forwarder in the byte funnel, `generateForwardingFor` and `tupleElementsBridge` (section 1.4), and in the loader's element-method writer. Do not add it in each of the six analyses.
- **C3:** derive the arms data from `generateCall`'s own `TypeStructure` arrays (section 1.5), and route `membersUnderAssumptions` through the one choice function where it applies. Do not build a fifth chooser beside them.

### 4.4 Merely nice: the clean-up pile

These are sized, and no representation rung needs any of them:

| | rung | what | size |
|---|---|---|---|
| N1 | one method plan per class | the six forwarder analyses of section 1.4 feed one list of name, descriptor and body or forward target, written once; the write-time filter then has nothing to drop | 1.5, soft |
| N2 | one class-writer factory and version policy | the 30 writer constructions by named policy; the native wrappers written at `JVM_BYTECODE_VERSION`, not at the helper's 69 (which would change their bytes and verification) | 0.25 |
| N3 | one method-name mangler | `CodeGenClassWriter`, `ManglingClassWriter.visitMethod` and `ManglingMethodVisitor` give one name for one descriptor; the two duplicate `mangleMethodSignature` become one | 0.5 |
| N4 | the call's opcode chosen once | `CodeGen.methodCall`'s guess (`:689-694`) and the loader's correction (`MethodInstantiater.java:256-306`) | 0.25 |
| N5 | union tests out of the mangling layer | `ManglingMethodVisitor.visitTypeInsn` emits a union's `instanceof` and cast (`:122-133`); a semantic decision inside the name mangler | 0.25 |
| N7 | a carried type's three names behind one accessor | the 10 call-site choices of section 1.8; mostly done by C1's api once the payload table is the table | — (C1) |

Total: about 2.75 rungs.

### 4.5 The batches with consolidation

| batch | rungs | consolidation inside |
|---|---|---|
| **B0 (new)** | K1 (SA may ride) | K1 1.5 |
| B1 | SA, C1 (widened), S1, K2, K3, K4, K5 if SA allows | K2 0.5, K3 0.25, K4 0.5, C1 +0.5, K5 0.5 |
| B2 | L1, C2a, S4a, LT (moved from B1), F1477 (R-1477's rung), K5 if not in B1 | — |
| B3 to B9 | as `00-rungs.md` | — |

The representation table's order is unchanged. Its batches run one batch later.

**Needed consolidation:** 3.75 rungs, of which 1.5 is B0's and 2.25 rides in B1 and B2. **Nice:** about 2.75.

## 5. Proposal: a standing check for every batch review

*This is the report's proposal, for the skill writer.*

**Did any rung add a decision site where one already exists?**

For each rung of a batch, count on its base and on its head:

- `mangleAwayFromOverload(` call sites;
- `new (CodeGen|Mangling)ClassWriter(` constructions;
- uses of NamingCzar's box-class constants outside NamingCzar;
- payload-class names as string literals outside `NamingCzar`, `runtimeSystem/Naming` and `FortressMethodAdapter`;
- `WithSpecialCompilerHack` occurrences;
- `getText().equals("` and `toString().equals("` in `compiler/codegen`, `OverloadSet`, `NamingCzar` and `runtimeSystem`;
- copies of `listInDelimiters(Naming.LEFT_OXFORD, fvts`;
- `"inATransaction"` emitters in `VarCodeGen`.

Today's counts are 16, 30, 33, 6, 18, 6, 3 and 6 (section 7, "Commands").

Also list each new `Map` or array literal, and each `if`/`switch` chain keyed by a type's, class's or function's name, in `compiler/` and `runtimeSystem/`.

The verdict:

- A count that grows, or a new keyed table or chain, is a finding.
- The rung either routes the decision through the site that this review's map names, or the review sends it back.
- A rung that removes a site lowers the count, and the map is updated.

## 6. The standing report items

**Defects.** None measured. Read in the code, no run shows it:

- A descriptor that holds a union would be declared by `CodeGenClassWriter` without the erasure suffix (`CodeGenClassWriter.java:88-104`) and called with it (`ManglingMethodVisitor.java:93-107`).
- The run time's map lacks `CompilerBuiltin$NN32` and `$NN64` and has `$Vector`, against NamingCzar's rows (`runtimeSystem/Naming.java:294-306`; `NamingCzar.java:593-607`).
- `numeralTarget` reads a type's bare name, without its api (`CodeGen.java:5792-5799`), where `payloadObjectRow` checks the api.

No ledger row is added: the brief keeps defects to runs.

**Sentences of the specification made false.** None: no source changed.

**Decisions.**

1. **The oracle compares jar entries, not jar files.** The alternative was the curator's wording, files byte for byte. The evidence: `ByteCodeWriter.java:33`, and `cmp` of two equal compiles' jars differs (section 3.3).
2. **The trial's corpus was shrunk.** The load was 7.3 to 9.5 on 4 CPUs with probe X's suites running. The library jars of the one-library part were copied rather than compiled cold. The alternatives were to wait, or to run the full corpus. The brief allows the shrink.
3. **The trial script and comparator are given verbatim in the appendix, and not committed as a tool.** The brief names two files to commit. The first consolidation rung can commit them under `explorations/coordinator/tools/`. It will need one hook in `mg-compiled.sh`, which fixes `JAVA_FLAGS` (`mg-compiled.sh:115`, `:143`), to pass the expanded directory for the quick checks.
4. **K1 and K2 are separate rungs in separate batches**, rather than one rung of 2. They share `generateCall` and `generateForwardingFor`, so they cannot share a batch. Kept apart, each is small enough to review.
5. **NamingCzar's tables were counted as seven tables and two chains.** `specialFortressDescriptors` and `specialFortressTypes` count as two maps, though one function writes them; the constant pairs count as one table. No decision of the curator covers how to count.
6. **C1's extra places are an amendment of C1's row, not a new rung**, as the brief asks: do not duplicate C1.

**Points to report.**

- **The decision-site counts:** sections 1 and 2.
- **The rungs, their sizes and their places:** section 4.
- **The oracle's definition and its trial:** section 3. Zero differences in 1,288 compared entries, and a one-bit change caught.
- **What must precede B1:** one batch, B0, holding K1 (1.5 rungs), with K2, K3, K4, C1's widening and K5 riding in B1 and B2.

**For FACTS.** These are hand-overs; the brief does not let me write FACTS.

1. **The compiled path's built-in representations are written in eleven places, not five.** F-519 is incomplete: it lists five.
   - **The fact:** the eleven are F-519's five, plus `runtimeSystem/Naming.java:276-323` (whose rows already differ from NamingCzar's), the numeral emitters keyed by bare type name (`CodeGen.java:3234-3261`, `:5792-5901`), `CodeGen.NUMBER_CONVERSIONS` (`:9864-9872`), the inline literal and condition boxes (33 uses of NamingCzar's box-class constants outside NamingCzar), the loader's size box (`MethodInstantiater.java:236-247`), and NamingCzar's two foreign tables with the transfer readings by helper name.
   - **Limits:** read in the code at `6c7b36080f`; no run shows a disagreement.
   - **The choice a later worker gets wrong:** C1 written against F-519's five leaves six copies.
   - **Detail:** this report, section 1.1.
2. **Today's flatten, the tuple spread of F-378, is implemented in six places across the code generator and the loader, and ~107 call sites choose spread or boxed by flags.**
   - **Limits:** read in the code; no run shows a disagreement.
   - **The choice a later worker gets wrong:** a rung adds flatten for value types as a seventh copy.
   - **Detail:** section 1.2.
3. **Whether a declaration's method carries `NON_OVERLOADED_TAG` is decided at 16 call sites in 10 methods of `CodeGen` and `OverloadSet`, against four sets whose keys have five formats.**
   - **Limits:** read in the code.
   - **The choice a later worker gets wrong:** a `$u` entry named at its definition site and its call site by different sets.
   - **Detail:** section 1.3.
4. **The native wrappers in `nativewrapper_cache` are written at the helper class's own class-file version, 69 under JDK 25, not at `JVM_BYTECODE_VERSION` (50).**
   - **Evidence:** `FortressMethodAdapter.visit` passes the input's version through (`FortressMethodAdapter.java:234-239`). Measured:
     - all 19 wrappers in the base build's cache, 16 in a cold prelude folder and 17 in a one-library folder are major version 69;
     - in a run of `CC64MandelbrotStored` on the base build `b8fccfd90d`, 9 were verified by the type-checking verifier, with none falling back.
   - **Limits:** JDK 25.
   - **The choice a later worker gets wrong:** taking F-521's "one constant" as the whole compiled path.
   - **Detail:** sections 1.6 and 3.3.
5. **Two runs of one compiled program by one build at `FORTRESS_THREADS=1` stamp the same classes, byte for byte.**
   - **Evidence:** 894 classes of `CC64MandelbrotStored` on the one library, base build `b8fccfd90d`, two runs.
   - **Limits:** one program, one thread, one build; four threads and two builds were not run.
   - **The choice a later worker gets wrong:** distrusting a before-and-after comparison of `expanded.jar` as noisy.
   - **Detail:** section 3.3. This extends F-354, which covers compiled jars only.
6. **Two compiles of one source give jar files that differ as files and equal entry by entry.** `ByteCodeWriter.java:33` writes no fixed entry time. Measured in section 3.3. Any comparison of compiled output must compare entries.

**Commands.**

- `jarcmp.py DIR_A DIR_B` (appendix): compares every jar, and every loose `.class` file, under two folders, entry by entry. It exits 1 on a difference.
- `trial.sh BASE SCRATCH` (appendix): the trial.
- The verifier's fall-back list: `grep 'Fail over' F | sed 's/.*for: //' | sort` over a `-Xlog:verification=info:file=F` run.
- A class file's major version: `python3 -c "import struct;d=open(P,'rb').read(8);print(struct.unpack('>H',d[6:8])[0])"`.
- The decision-site counts of section 5 are the greps in the session's transcript. The first consolidation rung should commit them as a script beside `jarcmp.py`.

**Rules for the skills.**

1. Compare compiled or stamped output by jar entries, never by jar files: the entries carry the time of writing (`ByteCodeWriter.java:33`).
2. Include `nativewrapper_cache`'s loose class files in any comparison of a compile's output: the compiler writes them too.
3. `old-fortress.sh` uses a private folder that already exists as it is. So an empty folder made first gives a cold compile by the base build, with nothing written under the base build (`old-fortress.sh`, lines 38-43; `git status` of the base build stayed clean).

**Questions for the curator** (decisions not taken).

1. **A batch B0 before B1, holding K1**, so that the representation table's batches each run one batch later, with their order unchanged. The alternative: fold K1 into B1 and push C1, and with it L1 and C2a, one batch later. That costs the same batch and mixes the byte oracle with behaviour-changing rungs. Recommended: B0. Evidence: section 4.1.
2. **The test-first form of a consolidation rung:** a JUnit of the new single function, failing first because the function is absent, plus the oracle as the proof that nothing else changed. The alternative: the oracle alone, which has no failing test, against the skill's "write the test before the fix". Recommended: the JUnit plus the oracle.
3. **Whether F-519 is rewritten from five places to eleven, and C1's row widened by 0.5**, or the six extra places become a rung C1b after C1. Recommended: widen C1, since P-193 asks for one table. Evidence: section 1.1.

## Appendix: the trial script and the comparator, verbatim

`jarcmp.py`:

```python
#!/usr/bin/env python3
# jarcmp.py DIR_A DIR_B : compare every jar under DIR_A with the jar of the same relative path under DIR_B,
# entry by entry: the set of entry names, then each entry's bytes (zip timestamps and order ignored).
# A loose .class file (the native wrappers' cache) is compared as a one-entry jar.
# Prints one line per jar and a total; exits 1 on any difference.
import sys, os, zipfile, hashlib
a, b = sys.argv[1], sys.argv[2]
def jars(d):
    out = {}
    for root, _, files in os.walk(d):
        for f in files:
            if f.endswith('.jar') or f.endswith('.class'):
                p = os.path.join(root, f); out[os.path.relpath(p, d)] = p
    return out
def entries(p):
    if p.endswith('.class'):
        return {os.path.basename(p): hashlib.sha256(open(p,'rb').read()).hexdigest()}
    with zipfile.ZipFile(p) as z:
        return {i.filename: hashlib.sha256(z.read(i.filename)).hexdigest() for i in z.infolist() if not i.is_dir()}
ja, jb = jars(a), jars(b)
bad = 0; tot_e = 0; tot_cls = 0
for name in sorted(set(ja) | set(jb)):
    if name not in ja or name not in jb:
        print(f"ONLY-IN-{'A' if name in ja else 'B'} {name}"); bad += 1; continue
    ea, eb = entries(ja[name]), entries(jb[name])
    only = sorted(set(ea) ^ set(eb))
    diff = sorted(k for k in set(ea) & set(eb) if ea[k] != eb[k])
    ncls = sum(1 for k in ea if k.endswith('.class'))
    tot_e += len(ea); tot_cls += ncls
    status = 'same' if not only and not diff else 'DIFFER'
    print(f"{status} {name}: {len(ea)} entries ({ncls} classes), {len(diff)} differ, {len(only)} in one only")
    for k in diff[:20]: print(f"   differs: {k}")
    for k in only[:20]: print(f"   in one only: {k}")
    if status != 'same': bad += 1
print(f"TOTAL jars {len(set(ja)|set(jb))}, entries {tot_e}, classes {tot_cls}, jars differing {bad}")
sys.exit(1 if bad else 0)
```

`trial.sh` (run with `nohup nice -n 19`; `progs/` held a copy of `explorations/cc64-stress/CC64MandelbrotStored.fss`):

```bash
#!/bin/bash
# One trial of the oracle on an unchanged tree: the same build runs the harness twice (A, B); every
# compared entry must be equal.  Usage: trial.sh <base-build> <scratch>
set -u
B=$1; S=$2
OLD=/home/user/fortress/explorations/coordinator/tools/old-fortress.sh
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_THREADS=1 TMPDIR=$S/jtmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$S/jtmp"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY
mkdir -p $S/jtmp
for R in A B; do
  # (1) cold compiles of the prelude's first two components into an empty private caches folder
  rm -rf $S/cold-$R; mkdir -p $S/cold-$R
  for c in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin; do
    t0=$(date +%s); $OLD $B $S/cold-$R compile $B/ProjectFortress/$c.fss > $S/log-cold-$R-$(basename $c).txt 2>&1
    echo "cold-$R $c exit=$? $(( $(date +%s)-t0 ))s"
  done
  # (2) the stored stress program on the one library: the library's jars warm (a copy of the base
  #     build's caches-one), the program's jar cold, then one run with the loader's stamped classes saved
  rm -rf $S/one-$R $S/exp-$R; cp -a $B/default_repository/caches-one $S/one-$R; mkdir -p $S/exp-$R
  rm -f $S/one-$R/bytecode_cache/CC64MandelbrotStored.jar
  cd $S/progs
  t0=$(date +%s); FORTRESS_LIBRARY=one $OLD $B $S/one-$R compile CC64MandelbrotStored.fss > $S/log-one-$R-compile.txt 2>&1
  echo "one-$R compile exit=$? $(( $(date +%s)-t0 ))s"
  t0=$(date +%s); FORTRESS_LIBRARY=one JAVA_FLAGS="$JAVA_FLAGS -Dfortress.bytecodes.expanded.directory=$S/exp-$R" \
     $OLD $B $S/one-$R run CC64MandelbrotStored > $S/log-one-$R-run.txt 2>&1
  echo "one-$R run exit=$? $(( $(date +%s)-t0 ))s"
  cd $S
done
echo "== compiled jars, cold prelude"; python3 -I $S/jarcmp.py $S/cold-A/bytecode_cache $S/cold-B/bytecode_cache
echo "== compiled jars, one library (program cold, library copied)"; python3 -I $S/jarcmp.py $S/one-A/bytecode_cache $S/one-B/bytecode_cache
echo "== stamped classes"; python3 -I $S/jarcmp.py $S/exp-A $S/exp-B
```
