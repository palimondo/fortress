# Cold read of record-landing/clean.txt

The file read: `explorations/compile-ladder/climb-batch-42/record-landing/clean.txt`, 35 entries (30 FACTS, 4 POSITIONS, one unnumbered `F-?1`).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and for terms `references/compiler.md`, `interpreter.md`, `library.md`, `records.md` and `tests-writing.md`. Nothing else was read.

Two places where the skill that every worker reads disagrees with the entries (a worker who reads both is left to choose):

- `references/compiler.md`, "What the code generator does", says "Every class file is version 50", with seven number classes loading through the verifier fall-back. F-521, F-525, P-199 say every class is now written at 69 with no fall-back.
- `references/compiler.md`, "Running", says "Each class's `SourceFile` attribute holds the absolute path of its source file". F-354 says the attribute is the source's base name, with no folder.

---

### F-133 "The one library's scalar ranges are over `ZZ32` alone, plain and strided, and a mapped range is indexed by `ZZ32`"

- **Established:** In the one library, every scalar range is over `ZZ32`: plain ranges and strided ranges (`a:b:c`) alike. A mapped range is indexed by `ZZ32`, and its elements can be of any type. This carries out P-77. Under walk, a range that reaches `ZZ32`'s minimum or maximum has the right size and elements with no overflow, strided ranges included, also where `hi - lo` would overflow `ZZ32`.
- **Conditions:** Under walk, a strided range like that still raises `IntegerOverflow` in some operations (R-1474). A strided range is declared `Range[\ZZ32\]`, which is not a generator, so the compiled checker refuses `seq(a:b:c)` (R-661). The compiler's prelude has no strided range at all (R-514), and its range `IN` and `=` always answer `false` (R-479, R-481). Under walk, `map` on a sequential range gives a `SimpleMappedSeqIndexed`, and its `reverse` gives a `SimpleMappedIndexed` over the range's reverse (`mapped(7,5,3,1)` for `seq(0:6:2).map(fn x => x + 1).reverse`).
- **Consequence:** Write no range over another integer type. In compiled code, do not put a strided range inside `seq(...)`. Use the form `seq((0 # n).reverse)` instead, as `SUFFIX_SUM` does. Do not rely on range `IN` or `=` under the prelude. A parallel loop or reduction over a long strided range whose span overflows `ZZ32` can overflow in the split. That is an open defect, read at `Library/RangeInternals.fss:1595` and shown by no run.
- **Evidence:** the four gating tests, `RangeDeclarations.fss` for the mapped reverse, and `IntegerOrderNumerals.fss` for `SUFFIX_SUM` under walk; detail in four reports.
- **Could not resolve:**
  - "some of its operations" (R-1474): the entry does not say which operations still overflow. A worker must open the row. Unclear wording.
  - "R-661, with its workaround": I cannot tell whether the workaround is the `.reverse` form given next or another one that the row holds. Unclear wording.
  - "the full sequential ranges' `map`": I could not tell what a "full" sequential range is, or which ranges this excludes. The skill mentions `FullRange` only as an open range's type. This could be a language concept I lack or unclear wording.
  - The heading says the compiled path has no strided range, but in fact only the compiler's prelude ("the compiler library") lacks one. I cannot tell whether the one library's strided range, compiled with `FORTRESS_LIBRARY=one`, runs apart from the `seq` refusal. Unclear wording.
  - The entry covers five subjects: the `ZZ32` boundaries, the `seq` refusal, the mapped reverse, the prelude's gaps and the midpoint defect. A query by title finds only the first.

### F-181 "The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header"

- **Established:** The code generator accepts a `where` clause in a declaration's own header. It emits nothing for the clause, except a trait's or object's size conditions. It writes those into the template's translation data, which the class loader reads (`NamingCzar.addSizeConditions`). Only the checker enforces the clause's constraints.
- **Conditions:** A function or method with a contract is refused (R-701). A trait's or object's contract never reaches the code generator, because the disambiguator drops it (R-781). A `where` clause on an `extends` entry is covered by F-255 instead. A trait whose `comprises` clause lists a type at a `where`-clause size, as `NatParam` does, compiles, and its call runs (F-456). A member whose body a listed generic type gives compiles too (F-384). A function's or method's own clause that introduces a `where`-clause variable compiles, but the compiled call dies (R-867).
- **Consequence:** Do not expect compiled code to check a function's or method's constraints at run time: only the checker reads them. Do not write a contract in compiled code. A call that needs a `where`-clause variable (`where [\nat n\]`) cannot run compiled yet.
- **Evidence:** five `compiler_tests/` files, `XXXFunctionContractCodeGeneration`, the `NatOpenRun` pair and the `XXXWhereVariableCallCompiled` pair; report sections 1, 2 and 5.
- **Could not resolve:**
  - "a call that opens its value to the size": I read this as a call that binds the size variable to a fresh size when it passes such a value, using `compiler.md`'s "fresh size" for a `comprises`-clause variable. "Opens" is not defined. Unclear wording, near a concept the skill only touches.
  - "Where a generic type that such a clause lists gives a member's body ... through the kind environment": I cannot tell what "gives a member's body" means (the listed type defines the member? inherits it?), and "kind environment" is defined nowhere. This is a language or implementation concept I lack.
  - The `NatOpenRun` pair has no folder given. I cannot tell whether it is in `compiler_tests/` or `one_library_tests/`.

### F-182 "Both paths refuse a `test` declaration of the form `test Id[gens] = Expr` and a `property` declaration, in the index builder that both paths run"

- **Established:** At top level, `IndexBuilder` (`scala_src/typechecker/IndexBuilder.scala`) meets a `TestDecl` or `PropertyDecl` with an internal error, `bug("Not yet implemented: ...")`. Both paths run the index builder, so both refuse these declarations. Inside an object, a `test` declaration does not even parse. A function with the `test` modifier is a different form, and it runs under `fortress test` (R-120).
- **Conditions:** The `property` refusal was observed at top level under walk and under `compile` (R-122). The `test` declaration's refusal was observed under walk, but on the compiled path it was only read in the shared code (R-121). Each row holds its case's messages, including the forms inside an object.
- **Consequence:** Write no `test Id[gens] = Expr` and no `property` declaration. For a test, use a function with the `test` modifier and run it with `fortress test`.
- **Evidence:** R-121 and R-122; `explorations/aliases-units-report.md`, "Q1.3 Probes".
- **Could not resolve:**
  - "In a component, a type alias expands before the index builder (F-549 ...)": I cannot see why this sentence is in an entry about `test` and `property` declarations. Perhaps the index builder once met aliases too. As written, it is unrelated. Unclear wording.
  - "`[gens]`": I read it as generators in brackets, as `library.md` writes a clause form. The entry does not say so.
  - The heading says "Both paths refuse" the `test` declaration, but the compiled-path half was not run, only read. The body says so; the heading does not.

### F-222 "Walk computes a power in a size exactly, as the compiled path does"

- **Established:** Under walk, a power in a size expression, such as a static `2^n`, is computed exactly, with no overflow or truncation, as on the compiled path. Walk refuses a negative exponent, which can only come from a static parameter.
- **Conditions:** A power outside the kind of the parameter that receives it is refused "at binding", like any size out of range (F-140). On the compiled path, the class loader refuses a computed size outside its kind. No run shows what a negative exponent does in the loader.
- **Consequence:** A worker can rely on exact size powers under walk. What a negative exponent does on the compiled path is unknown: test it before relying on it.
- **Evidence:** `tests/NatArithPowerWalk` and `NatPower*Walk`; report sections 3 and 6.
- **Could not resolve:**
  - "refused at binding": I cannot tell which binding (a static argument bound at a call? at an instantiation?), on which path, or when (load or run). Unclear wording.
  - "can come only from a static parameter": I read this as a written negative exponent being refused earlier or not parsing. The entry does not say which.
  - The entry does not mention the checker's own limit. `compiler.md` says the checker refuses a size power above exponent 4096, except of 0, 1 or -1. So "as the compiled path does" may hold only below that limit. Unclear wording.

### F-347 "A place of a numeral as written, on the compiled path, is one value, made once"

- **Established:** On the compiled path, each source place where a numeral is written has one value, made once. Where folding the place type's numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant. Otherwise it is a `static final` field `numeral$coercion$N` of the component class, written only in `<clinit>`. Its value is made first into a private field `numeral$early$N`, so a read before `<clinit>` reaches that point still finds it. At class-file version 69, a `static final` field can be written only in `<clinit>` (F-521).
- **Conditions:** Where the place's type names a type parameter, the class loader makes a static field per instantiation, filled at the first evaluation by a synchronized method. Inside a JVM interface (a trait's class), the place calls the coercion at every evaluation. That was read in `CodeGen.genericNumeralPlace` and met in no run. The fold covers only a fragment of the language: constants, bound names, natives over the built-in representations, and calls inside the fragment. The coercion method (`coerce✎T№natural` or `coerce✎T№point`) is compiled once in the declaring component, and any component calls it. A number that the checker typed at a bounded number type is converted from its `ZZ` (F-407). The component class is initialized in a root task before `run` (F-348).
- **Consequence:** Do not make a numeral's place field non-final or write it outside `<clinit>`. Expect a coercion's side effects once per place, not once per evaluation, except in a trait's interface, where they run at each evaluation.
- **Evidence:** `NumeralCoercionFoldJUTest`, two `library_tests`, four `compiler_tests`; two report sections.
- **Could not resolve:**
  - "the coercion's method of the four numbers as `ZZ` values" and "A number of the four": I cannot tell which four numbers these are. `library.md` gives `NaturalNumeral[\n, r, v\]` three numbers and `RadixPointNumeral[\n, m, r, v\]` four, and the entry's own example `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` takes three. This is a language concept I lack, or unclear wording.
  - "bounded number type": not defined. I guess it means a fixed-width type such as `ZZ32`, as opposed to `ZZ`. This is a language concept I lack.
  - "the place's method": I cannot tell whether each place gets a method of its own, or this means the coercion's method. Unclear wording.
  - "a program type's minus on a negative constant runs once with it": I read this as the negation of a numeral at a program's own type also running only once. Unclear wording.
  - "the rung that built it": "rung" is not defined in the skill. From the paths, I read it as a step of the compile ladder.
  - The heading says "made once", but the interface case remakes the value at each evaluation. The heading overclaims.
  - Possible conflict with P-199. P-199's "Why" credits "the numeral fields made not final", but this entry says the field is `static final`. See P-199.

### F-354 "Two cold compiles of one source by one build of the compiler give the same class files ..."

- **Established:** One build of the compiler, compiling one source cold twice, writes the same class files. This holds whatever else the JVM compiled before and wherever the source sits on disk. Two runs of one compiled program make ("stamp") the same instantiated classes. The causes that were removed:
  - The checker's list of arrows for a reference to an overloaded name is in declaration order: file base name, line, column, then the printed arrow (R-1487).
  - Task classes are numbered per component, from 0 (R-1488).
  - The desugarer's temporaries are numbered per compilation unit.
  - A DSL template's hygiene binders (`k-gN`) are numbered per unit's expansion.
  - No generated name holds a folder: `SourceFile` holds the base name, and `Naming.withoutFolders` strips place names.
  - Dispatch tests, forwarders, closure-table fields, narrowing bridges, generic finders and dispatch inference are written in fixed orders, each with its JUnit test.
  - Where two overloads share a JVM signature, dispatch goes over the less specific member's set (R-1484).
- **Conditions:** Shown under the default identity hashes, `-XX:hashCode=0` and `=3`. Some sources of variation are known only by reading the code, with no run:
  - The reference's own overloadings and `STypeEnv`'s binding keep identity order. No bytes are shown to depend on them.
  - A span across two files would put both file names in a closure's class name.
  - `PLACE_ORDER` compares absolute file names, so a tie between a program's declaration and the library's follows where the program sits on disk.
  - Closure-table ties keep set order.
  - `ARM_ORDER` fixes the order of arms that neither is more specific than the other.
  
  Jars must be compared entry by entry, never as files, because `ByteCodeWriter` puts the current time in each `JarEntry`. After R-1484's fix, `XXXOverloadedFnValueCaptured`'s classes still differed between hash modes. The loader's output (`expanded.jar`) was reproducible over two runs at one thread. Its counts: 894 stamped classes at version 50, 887 with the frames fix alone, 918 with the probe's registry, and the landed registry's count is not measured.
- **Consequence:**
  - Make a new counter for generated classes per component, shared by the component's `CodeGen`s, never static.
  - Make a desugarer's or template expansion's counter per unit, never per JVM.
  - Pass a name made from a declaration's place through `Naming.withoutFolders`.
  - Sort any loop over a set of `Functional`s, triples of them or `TypeStructure`s before it writes bytes.
  - To show that a behaviour-preserving compiler change changed no class, compare jars entry by entry (`jarcmp.py`), before and after, for cold compiles, native wrappers and stamped classes.
- **Evidence:** cold compiles at `5b42143876` of `CompilerBuiltin` (241 classes) and the fourteen one-library jars (2,194 classes), with no class differing; a trial at `6c7b36080f` on base `b8fccfd90d`; comparisons after R-1484 at `6445e57a9b` over `RangeInternals`, `FortressLibrary`, `CompilerBuiltin` and 53 `compiler_tests` jars; probe Y (32 of 590 classes differed before R-996); eleven report sections.
- **Could not resolve:**
  - Two readings of how to check a compiler change. One sentence says "the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was". A later one says "Together these are the oracle that a behaviour-preserving change of the compiler changed no class: same entries before and after". I cannot tell whether a worker must compare jars or rely on the order tests. Unclear wording.
  - "Elsewhere this holds under the default identity hashes ...": I cannot tell what "elsewhere" is set against. It might mean every other order, or the parts not covered above. Unclear wording.
  - "its overloading type and schema", and the clause "which the code generator names a reference with written static arguments by": "overloading type" and "schema" are not defined, and the clause's grammar takes several readings. This is a checker concept I lack, plus unclear wording.
  - "the dispatch method dispatches over the less specific member's set of members, which holds the other's": I cannot tell what a member's "set of members" is. Unclear wording.
  - "measured once, two cold compiles ..., one under each hash mode": two compiles but three hash modes, so I cannot tell which two were used. Unclear wording.
  - "Limits of that trial": the entry names several trials (`5b42143876`, `6c7b36080f`, `6445e57a9b`), and I cannot tell which claims "that trial" limits. Unclear wording.
  - `CompilerBuiltin` is 241 classes in two places and 242 in another. I cannot tell whether that is a different build or a slip.
  - "but for `XXXOverloadedFnValueCaptured`'s": I read "but for" as "except", so its classes do vary. The entry gives no row for this, and I cannot tell whether it is an open defect. "the two exceptions" and "the checker's exception's cause, fix" are not named. Unclear wording.
  - "stamp" and "stamped classes" are not defined in the skill. From context, I read them as classes that the class loader instantiates from templates.
  - The heading's "wherever the source sits" is qualified in the body by `PLACE_ORDER`'s dependence on absolute file names, read in the code only.
  - The entry is far longer than one subject. It covers compile determinism, loader determinism, the oracle procedure and its trials, and the verifier fall-back counts. A worker cannot easily find the rule they need.
  - It conflicts with the skill: `compiler.md` says `SourceFile` holds the absolute path.

### F-386 "A dotted call on a value whose static type is an intersection in which no conjunct lies below the others compiles as a call on the conjunct that has the declaration the checker chose"

- **Established:** Such an intersection comes from a call typed by an intersection of return types (F-408), or from a `typecase` binder whose arm type is neither below nor above the selector's type. For a dotted call on such a value, the code generator casts the receiver to the conjunct that holds the checker's chosen declaration. Where several conjuncts qualify, it takes the most specific, else the first in the intersection's order. The value's own method then runs, as under walk. Overloaded methods across the conjuncts and generic methods compile too.
- **Conditions:** Where the conjuncts are two instances of one generic trait (`List[\E\] ∩ List[\T\]`), the choice changes no answer. That is by reading only: the exclusion rule (P-43) means such a value exists only where `E = T`, and no test calls such a method. The checker refuses a method of a type parameter's bound where a conjunct is that parameter (R-1072). A generic declaration instantiated at an intersection type dies at load (R-559). Getters and setters follow F-553.
- **Consequence:** A worker can compile dotted calls on such intersection values. Avoid instantiating a generic at an intersection type. Call a bound's method on the selector, not on the binder.
- **Evidence:** `compiler_tests/CoverageReturnMethodCall.test`, `TypecaseBinderMethodCall.test`; report sections 1 and 5.
- **Could not resolve:**
  - "On the one library this emits `__filter`.": I cannot tell what "this" is. It could be that this change lets the code generator emit the function `__filter`, which it failed on before. Or it could be that `__filter` holds such a call. Unclear wording.

### F-406 "The code generator compiles a call that the checker leaves several declarations through an overload method that the class holds"

- **Established:** Where the checker leaves several candidate declarations for a call, to be chosen at run time, the code generator writes the overload method that the call names. That method's set is split with its principal member (`CodeGen.for_RewriteFnOverloadDecl`). Where the call's arrow is not the principal member's, the code generator adds a forwarding method at the call's signature (`CodeGen.forwardToPrincipal`). The following now compile and run:
  - `num(R)` beside a trait's `num(self)`;
  - a call on `self` in such a trait;
  - a call that one declaration takes directly and another only through a coercion.
  
  The one library's `FortressLibrary` holds `numerator{...}` and `denominator{...}` overload methods.
- **Conditions:** Both the written overload method and the forwarder are a worker's design choice (fork M2 of `CLIMB-BATCH-35.md`). The alternative not taken was to make each call through the trait.
- **Consequence:** Expect overload methods and forwarders in compiled classes for such calls. A change to this design is open to a worker's judgement, not bound by a decision of the curator.
- **Evidence:** `compiler_tests/FunctionalMethodComprisedObject`, `ComprisesSelfAbstractFunctionalMethodCall`, `CoercionAnyOverloadRungC`; report sections 1 and 5.
- **Could not resolve:**
  - "its set split with its principal member": "principal member" is not defined. I cannot tell how it is chosen (the most general? the first declared?). This is an implementation concept I lack.
  - "the class holds": I cannot tell which class: the component's class, or the class of the trait or object. Unclear wording.
  - "fork M2": the skill uses "fork" only for running as parallel tasks (`compiler.md`). Here it means a design alternative in a batch plan. I resolved that from context; the term is overloaded.
  - "`numerator{...}`": I read the braces as a mangled name for the overload method. Not explained.

### F-377 "The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter"

- **Established:** `CodeGen.castToTypeBelow` casts a value that has `self`'s type (the checker's `TraitSelfType` with a non-empty list, from a `comprises` clause or a self-type parameter) to a declared trait type or type variable strictly below its trait. It casts at these places:
  - a one-argument call's argument;
  - a typed binding and an assignment;
  - a method's returned value;
  - each arm of a conditional or `case`;
  - the conditional's type;
  - a function expression's and a local function's result, including a typecase whose arms all have `self`'s type.
  
  So `den(self)`, `twin(self): S = self`, `mx(...)` and the one library's `QQ` and `StandardTotalOrder` `MIN`/`MAX` verify and run. A default body that returns `self` at the self-type parameter also runs where the parameter is an object type.
- **Conditions:**
  - Pairs holding `self` (`MINMAX`'s shape) need no cast, because the tuple type is an interface.
  - A one-element union from an all-`self` typecase is cast.
  - Only `self` is read this way: a variable declared at the trait is refused where a listed type is expected.
  - A typecase that mixes `self` with another value gets no cast (R-1070).
  - A trait that lists a type at a `where`-clause variable gets no cast (read only).
  - No cast is added where `extends` already makes the type a subtype.
  - Two casts that the verifier does not need are added by a worker's choice: one at a declared trait type below `self`'s trait, and one at a `self` arm where the conditional stands at a trait type.
- **Consequence:** Do not remove the casts at these places. A mixed typecase with `self` in one arm, or a `where`-variable listing, may still fail verification.
- **Evidence:** ten `compiler_tests`; four report sections.
- **Could not resolve:**
  - "at each arm of a conditional or a `case` expression, at the conditional's type": I cannot tell what casting "at the conditional's type" adds beyond casting each arm. It might mean casting the whole conditional's value. Unclear wording.
  - "fork K1": the same overloaded use of "fork" as in F-406.

### F-435 "Walk's load check reads an object's dotted methods with their receivers, and two of them, generic or without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules"

- **Established:** At load, walk's `Constructor` builds, for each name, a check set of `Overload.MethodOverload`s, with the receiver first among the parameter types. This is how the specification's Meet Rule for Dotted Methods reads them. Where the parameter-by-parameter check does not accept a pair, `OverloadedFunction.methodPairValid` judges it:
  - If one domain is inside the other, the pair is judged by the No Duplicates and Return Type Rules.
  - If neither is inside the other, the pair is valid where a method whose receiver is below both covers the overlap.
  - Otherwise the pair is refused, 'fails the Meet Rule'.
  
  Walk reads an object's generic functional method with a parameter list without `self`. An extending object reads a generic trait's two generic functional methods on their declared domains and dispatches among them. An object's generic method that widens an inherited generic method's bound without `override` is refused at load.
- **Conditions:**
  - A generic dotted method beside a plain one is read parameter by parameter, receiver included (R-1289).
  - Two of one key and one domain share one instance (F-405, R-1268).
  - A generic object is checked at its first instance, and a generic trait that no object extends is not checked at all (R-1269).
  - Two of one key whose overlap a third covers are refused (R-1270).
  - Two inherited declarations of one signature never meet (R-735).
  - A trait's own and an inherited dotted method are compared only in an extending object (R-1552).
  - A call reads no receiver (R-1550, R-1271).
- **Consequence:** A library or program edit that adds a dotted method can make walk refuse at load under these rules. Expect some valid sets to be refused and some invalid ones to load, per the rows.
- **Evidence:** six `tests/*.fss`; three report sections.
- **Could not resolve:**
  - "two of them, generic or without static parameters": I cannot tell whether this means a pair where both are generic or both are plain, or any pair where each is one or the other. The limit "a generic dotted method beside a plain one is read position by position" suggests the first reading, but the heading does not say so. Unclear wording.
  - "and such a pair is read so too": I cannot tell which pair (two generic functional methods?) and what "so" refers to (without `self`?). Unclear wording.
  - "two of one key (F-405)": "key" is not defined in the skill or the entry. This is an implementation concept I lack. "share one instance" can be read as one instance object built for both, or as one being dropped.
  - "a call reads no receiver": I cannot tell whether dispatch at a call ignores the receiver's type, or whether the load check does not model calls. Unclear wording.

### F-483 "A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements"

- **Established:** In the compiled overloading check, `OverloadingChecker.toMethodArrows` builds a dotted method's signature as follows:
  - It puts the receiver in front of the parameters, after the type's static arguments are substituted.
  - It spreads a single parameter of a tuple type with two or more elements, with no varargs or keywords, into its elements (`tupleParamSpread`).
  - It reads a self-typed trait's receiver at the plain trait type, and keeps the self type for the exclusion test only (P-157). A trait with a `comprises` clause keeps its self type (R-1438).
  
  So `m(x: I)` with `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods. A method whose one parameter has a type variable's type, beside a method of two or more parameters, is compared with the other's parameters grouped as one tuple, for specificity, Meet, exclusion and coverage (`atOneParameter`). A dotted call's argument is one tuple, and a generic declaration is read over all its instances. So `m(x: T)` in `object Q[\T\]` beside a two-parameter `m` is refused where `T`'s bound admits the pair, and accepted where it excludes it. A method's own type parameter makes the other declaration more specific.
- **Conditions:**
  - The Return Type Rule reads such a pair as written, not grouped, so a refusal owed at a tuple instance is missing (R-1544).
  - A parameter of type `()` is not spread (R-1439).
  - In the grouping, varargs are read at their expansions, and a method with no parameters is not grouped (R-1439, R-1543).
  - The Meet Rule's covering declarations are read as written.
- **Consequence:** Do not treat a different parameter count as making two dotted methods exclusive: a one-parameter method at a type variable, or at a tuple type, can overlap a many-parameter one.
- **Evidence:** the refusals in three `compiler_tests` `XXX` files; the members read in `OverloadingChecker.scala`; three report sections.
- **Could not resolve:**
  - "a trait with a `comprises` clause keeps its self type (R-1438)": since it cites a row, I cannot tell whether this is the intended rule or a defect. Unclear wording.
  - "no valid program reaches a bridge tie of the code generator's place order (F-455)": "bridge tie" is not defined, and I cannot see how the refusal prevents it. This is an implementation concept I lack.
  - "the refusal that it owes a tuple instance waits (R-1544)": I read this as a known missing refusal. "Owes" and "waits" make it hard to tell what the checker does today. Unclear wording.
  - "(with the guard `object Ident`)": I cannot tell what a "guard" is here: a control case inside the test, or a separate test. Unclear wording.

### F-502 "The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that failed on the one class of version 50 that it was run on"

- **Established:** The team left three traces of unboxing:
  - The table `compiler/optimization/Unbox.java` maps unboxable kinds (primitives, singletons, unboxed fields, `comprises` of unboxables) to JVM representations. It says nothing of generics, instantiation or arrays, and nothing calls it (F-129).
  - A comment at `CodeGen.java:6282`: "when we unbox, this will be type-dependent".
  - The optimizer `compiler/asmbytecodeoptimizer/` inlines native wrappers, removes box/unbox pairs by abstract interpretation and writes `optimizedbytecode_cache`. Its tests are off (F-185). On one class:
    - `Inlining` threw a `NullPointerException`: it reads the prelude jars by a relative path, and inlines only `CompilerBuiltin` and `CompilerLibrary` calls.
    - `AbstractInterpretation` threw a stack overflow error.
    - `DefUseChains` marked nothing boxed, and its removal is commented out.
    - The class written back failed `CheckClassAdapter`.
  
  The loader's empty `if (false)` stub ("all the magic expando-stuff") predates generic instantiation, and nothing ties it to unboxing (inferred). The specification's future-work appendix summarises a missing note about headerless `value` types. No source states a design in which the loader unboxes.
- **Conditions:** The optimizer was tried once, on one class at version 50, before the raise to 69, with a scratch harness.
- **Consequence:** An unboxing pass cannot build on the team's optimizer as it stands. No team design binds where unboxing goes.
- **Evidence:** reading of code and git history; one run by `perf-probes/unboxing-sliceH/TeamOptHarness.java`; two report sections.
- **Could not resolve:**
  - "the expanded leaf of `Matrix.mul` at `RR64`": I cannot tell what an "expanded leaf" is: a stamped class of a leaf method, or the leaf of a recursive multiply. This is an implementation concept I lack.

### F-521 "The compiled path writes every class at class-file version 69, and computes each stack-map frame from a registry of class headers that loads no class; no class falls back to the old verifier"

- **Established:** One constant, `JVM_BYTECODE_VERSION = Opcodes.V25`, sets version 69 for both the code generator's and the loader's writers. `FortressClassWriter.getCommonSuperClass` answers every join by ASM's rule over headers. It reads them from:
  - the class under construction;
  - any class that a writer in this JVM has begun;
  - the class's file (the jar being written, the component's cache jar, or the class path);
  - for a stamped name, its template's header through `Instantiater`.
  
  An unknown name answers `Object`. At compile, each class of a jar is held until the jar closes, and its frames are computed again then. From version 53, a `static final` field can be written only in `<clinit>` (F-347). Native wrappers take their helper's version (F-525). A bad frame is a `VerifyError` at load, with no fall-back, and JDK 25 has no option to turn the fall-back off. A raise past 71 needs a newer ASM in the loader (R-1483).
- **Conditions:** A join with an arrow, tuple or union class that the loader makes and that no writer has begun answers `Object`; the probe's fixed rules for these were not landed. `testSystem`, `testSpecData` and the CC64 stress programs were not run, so the stamped counts are not measured on this code.
- **Consequence:**
  - A new writer that computes frames must be a `ManglingClassWriter` or a `CodeGenClassWriter`, never a plain ASM `ClassWriter` with `COMPUTE_FRAMES`, which loads classes.
  - A value that a method other than `<clinit>` fills cannot be a `static final` field.
  - The change gives every program the same effect and keys no library code.
- **Evidence:** `StackMapJoinJUTest` (red on the base, green on the patch); `testFast`'s five tracks; 72 of 72 atomic runs; step 7's 408 of 408; three microGPT compiled checks; 0 "Fail over" lines in 1,787 JVM logs; equal cold compiles of 14 + 5 jars; observed at `059a990bb5` plus the patch on JDK 25.0.5.1; the 51/52/53 boundary from the frames probe; the option's refusal by a command; four report sections.
- **Could not resolve:**
  - "observed at `059a990bb5` plus the patch, whose implementation is `cc98657cc4`'s": I cannot tell whether `cc98657cc4` is the landed commit with code identical to the patch. Unclear wording.
  - "every class that a writer of the JVM has begun": I read this as any class writer running in this JVM. The phrase could also mean the JVM's own writers.
  - It conflicts with the skill: `compiler.md` still says every class file is version 50 and seven classes load through the fall-back. A worker who reads both cannot tell which is current. The entry is clear; the skill is stale.

### F-525 "A native wrapper takes the class-file version of its helper class"

- **Established:** `FortressMethodAdapter.visit` passes the helper class's own version to the wrapper's writer, not `JVM_BYTECODE_VERSION`. On JDK 25, the wrappers in `nativewrapper_cache/` are at 69, like the other compiled classes. A helper compiled by another JDK gives its wrapper that JDK's version.
- **Conditions:** ASM computes the wrappers' frames. In one stored run, 9 of the one library's 17 wrappers were verified by the type-checking verifier with no fall-back, and the other 8 were not logged as loaded.
- **Consequence:** Raising `JVM_BYTECODE_VERSION` does not change the wrappers' version. That version follows the JDK that compiled the helpers.
- **Evidence:** one trial at `6c7b36080f` on base `b8fccfd90d`, JDK 25: the wrappers in three folders (16, 17 and 19) all at 69; the verification log of `CC64MandelbrotStored`; the pass-through read in the code; review section 1.6.
- **Could not resolve:**
  - "the wrappers' frames are the ones that ASM computes for them": I cannot tell whether that is ASM's default `ClassWriter`, which loads classes and so breaks F-521's rule for new writers, or the registry. Unclear wording, with a possible conflict with F-521.
  - "one stored run": I read it as a run of `CC64MandelbrotStored`. Unclear wording.
  - The evidence is from base `b8fccfd90d`, when generated classes were still at 50, but the entry says the wrappers are at 69 "as the other compiled classes are". That holds now but not at the measured base. Not wrong, but easy to misread.

### F-532 "A program's own value object's compiled class becomes a JDK 28 preview value class by four changes ..."

- **Established:** Four changes to the compiled class of `CC64MandelbrotStored`'s `CC64` make it a JDK 28 EA value class that runs the program to `PASS`:
  - version 72.65535;
  - `ACC_SUPER` cleared (read as `ACC_IDENTITY` at that version);
  - `ACC_STRICT_INIT` on each instance field;
  - field writes moved before `super()`.
  
  Its three superclasses (`FortressBuiltin$Object$DefaultTraitMethods`, `AnyType$Any$DefaultTraitMethods`, `FValue`) become abstract value classes, with version 72.65535 and `ACC_SUPER` cleared, and identity subclasses of them stay legal. Each change, left out alone, gives a named error: the strict flag a `ClassFormatError`, the write order a `VerifyError`, an identity superclass an `IncompatibleClassChangeError`. The version and the flag were not left out alone.
- **Conditions:**
  - One class, by a scratch rewrite (`ToValue.java`), not by the code generator.
  - Stamped classes left at 50.
  - The converted class must be first on the class path, because the loader refuses version 72 in a component jar (R-1483).
  - `FORTRESS_THREADS=1`.
  - Measured at `2114edecbe`, before the raise to 69.
- **Consequence:** If rung C6 writes a value object's fields before `super()`, a later conversion only needs flags and the version. That this is legal at the version written is inferred.
- **Evidence:** the `PASS`, the three errors and the verification log at `2114edecbe` on `28-ea+28-2339`; report section 4.2.
- **Could not resolve:**
  - "rung C6 (`representation-design/00-rungs.md`)": the rung is not described in the entry, so I cannot tell what C6 is beyond writing fields before `super()`. That is outside the skill.
  - "(legal at the version written: inferred, no run)": I read this as "writing fields before `super()` is legal at version 69", inferred. It could also mean legal at 72.65535. Unclear wording.

### F-536 "Recording the class under construction in `ManglingClassWriter.getCommonSuperClass` removes the seven verifier fall-backs, and the one library's classes then load at class-file version 51"

- **Established:** A 78-line scratch patch recorded the class under construction (name, access, superclass, interfaces) at `visit`, and answered a join by name where that class was one side; other classes were still loaded. With it and the version raised from `V1_6` to `V1_7` (50 to 51):
  - `testOneLibrary` passed 243 of 243, where without the patch 83 fail at 51 with `VerifyError: Bad return type`;
  - `testQuick`'s three tracks passed;
  - the fall-backs went from 7 (and 4 in `CC64Mandelbrot`) to 0.
  
  Exactly 8 compiled classes changed: the seven number classes and `FlatString$FlatString`. `CC64MandelbrotStored` then stamps 887 classes, the same bytes as before, against 894. The old verifier loaded the other seven (inferred from their names).
- **Conditions:** At that code, the resolver still loaded classes for other joins, and answered `Object` for 455 of 510 compile queries and 1,360 of 3,973 run queries. Not run at 51: `testSystem`, the misc track, `testSpecData`, atomic runs, microGPT; nothing above 51. The landed registry differs (F-521).
- **Consequence:** A byte oracle after the frames fix counts 887 stamped classes for `CC64MandelbrotStored`, not 894. This is the measurement behind P-199's precondition.
- **Evidence:** the probe's runs at `7462ce4ef5` (code of `b8fccfd90d`), JDK 25.0.5.1, with two scratch patches; report section 3. The change names no library code.
- **Could not resolve:**
  - "at `7462ce4ef5`, whose implementation is `b8fccfd90d`'s": the same phrase as in F-521. I read it as "code identical to `b8fccfd90d`". Unclear wording.
  - The entry describes a probe's scratch state that did not land as such. I could tell that from "the landed registry loads no class", but a worker skimming the heading might take it as the tree's current behaviour.

### F-537 "A frames registry that loads nothing answers every run query of the one-library suite, and at compile all but 27 of 474 once each jar's frames are computed again as it closes"

- **Established:** The probe's prototype registry answers a join without loading. It reads, in order:
  1. the class under construction;
  2. classes that a writer in the JVM has begun;
  3. headers from bytecode-cache jars and the class path;
  4. stamped names, through `Instantiater`'s header, with fixed rules for tuples, arrows and unions.
  
  It answered every run query, and all but 27 of 474 compile queries. The 27: 15 forward references to components compiled later, 6 inside templates (which the loader recomputes), and 6 tuple RTTI names. Where an interface's supertypes cannot all be read, it answers `Object`, which the verifier accepts for an interface. The suite passed 243 of 243 at 51 in this mode, and the landed registry passes it at 69.
- **Conditions:** Costs:
  - a second pass over each jar's classes;
  - a JVM-lifetime registry that can go stale;
  - cycles in the cold build order;
  - more classes stamped at verification (918 against 887).
  
  The landed registry (P-200) has none of the fixed rules (F-521).
- **Consequence:** Expect `Object` answers for loader-made arrow, tuple and union classes in the landed code. Adding the fixed rules is possible future work. In a long-running JVM, the registry can go stale.
- **Evidence:** the probe's runs at `7462ce4ef5`, JDK 25.0.5.1; "the report, section 4".
- **Could not resolve:**
  - "Detail: the report, section 4": no path is given. I infer `perf-probes/frames-probe/REPORT.md` from F-536, but the entry does not stand alone here. Unclear wording.
  - "the cold-order cycles": I cannot tell whether these are the same as the 15 forward references, or something more. Unclear wording.

### F-547 "Each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals ... and the class loader refuses an instance whose type's condition fails"

- **Established:** One evaluator, `nodes_util/SizeConditions.java`, shared by the compiled checker and walk, computes each size condition and equation of a `where` clause exactly, once its sizes are numerals.
  - **The checker** decides at a call whose static arguments it infers, at a type's use and at every coercion. A condition still open at a call or coercion is met only where an enclosing clause states it the same way. At a type's use, it is left to the instance.
  - **Walk** decides at each instance. It forms no member whose condition fails there, and leaves such a member out of its name's overloads.
  - **The class loader** reads a type's conditions from their postfix spelling in the template's translation data, decides each through `Naming.sizeOp` and `Naming.sizeCompare`, and refuses an instance whose condition fails, or whose size is outside its kind (F-140), with a `java.lang.Error`.
  
  ASCII `<=` and `>=` parse in a `where` clause, and an exponent may be any bracketed size.
- **Conditions:**
  - A call with written static arguments is not decided by the checker (R-1539).
  - A constraint on a `bool` parameter is decided by neither path (R-1538).
  - The overloading check reads no condition.
  - Under walk, a call of an inherited functional method that is unformed at its instance fails as "no overload matching".
- **Consequence:** A size condition is enforced statically at inferred calls and coercions, and dynamically at instances, on both paths. Do not rely on the checker for calls with written static arguments, or for `bool` constraints.
- **Evidence:** five walk tests and their refusals; `compiler_tests/SizeConditionsCompiled`, `SizeLoaderConditionCompiled`, `NatArithBeyondRun`, `XXXSizeCondition*RefusedCompiled`; four report sections.
- **Could not resolve:**
  - "(the curator's to decide)", four times: after the open-condition rule, the loader's `Error`, the ASCII operators and exponent, and the overloading check reading no condition. I cannot tell whether each describes built behaviour awaiting the curator's ratification, or an open question where the behaviour may change. A worker cannot tell whether to rely on them. Unclear wording.
  - "a clause around it states it alike": I read this as "the enclosing declaration's `where` clause states the same condition, by its written form". It could also mean an equivalent condition. Unclear wording.
  - "unformed": I read it from context as "left out because its condition fails at that instance". Not defined.
  - "postfix spelling": I read it as postfix notation. Fine from context.

### F-549 "Type aliases expand once, in the pre-type-checking desugaring that both paths run, so no later phase meets an alias in a component"

- **Established:** `compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer`, expands every top-level alias at each use, with or without static parameters (type, `nat`, `int`, `opr`). It drops a component's alias declarations, and keeps an api's, expanded, for importers to bind and expand. It refuses:
  - a recursive alias;
  - two overloads that differ only by an alias (as a duplicate);
  - an alias that is not a trait type where only a trait type may stand (`extends`, `excludes`, `comprises`, a bound, a `catch`);
  - an alias whose name another type declaration of the unit has.
  
  The disambiguator, which runs earlier, reads an alias in an `extends` clause through `TypeAliasExpander.instance`. The checker's trait table skips an api's alias.
- **Conditions:** An alias in a `where` clause is refused as undefined (R-1537). An alias with a `bool` parameter expands, after which the compiled path fails wherever it would without the alias (R-763, R-764). The checker's `walkTraitTypeInner` alias arm is not reached in any run.
- **Consequence:** To fix alias behaviour, look in `TypeAliasExpander`, not the checker or the code generator.
- **Evidence:** seven `tests/TypeAlias*` files; three report sections.
- **Could not resolve:**
  - "the compiled path then stops where it stops without it": I read this as "the bool-parameter limits of R-763 and R-764 apply to the expanded form", but the sentence takes some decoding. Unclear wording.
  - "its component or api": clear. No blocking item; this entry is clear.

### F-553 "The compiled checker judges a getter read and a setter assignment as the dotted calls that they are ..."

- **Established:** The compiled checker treats `x.v` as a call of `x`'s getters `v` with `()`, and `x.v := e` as a call of its setters with `e`. Both go through `checkDottedCall`, the entry that judges every dotted call. So:
  - Ties are refused ('Ambiguous getter read T.v' / 'setter assignment T.v').
  - A receiver type assumption that selects an abstract declaration is refused, a setter's included.
  - The chosen arrow is recorded on `FieldRef.overloadingType`, which `DesugaringVisitor` copies into the method call, and the code generator calls that declaration, also for the owner among an intersection's conjuncts.
  
  A setter's value is passed at the arrow's domain, also through a type variable's bounds, and cast below `self`'s trait (F-377). The overloading check treats getters and setters as dotted methods, each kind its own set, so the Meet Rule refuses two inherited getters or setters with no meet. The one library declares `holds` and `isEmpty` at the needed meets.
- **Conditions:**
  - A getter or listed-type method on `self` in a trait with a `comprises` clause is refused (R-1071).
  - A dotted call or setter through two bounds with differing parameter types at unrelated receivers is accepted (R-1535).
  - Walk loads two inherited getters with no meet and runs the first in the `extends` clause (R-735).
  - A call with no arrow is typed by its argument's static type. By reading, no getter or setter call reaches that branch.
- **Consequence:** Fix a getter or setter defect in the dotted-call machinery. There is no separate getter picker or owner pick in the code generator.
- **Evidence:** seven `compiler_tests` and three walk tests; the probe's runs (`PROTOTYPE.md`, "The finish"); two report sections.
- **Could not resolve:**
  - "the eight 2D and 3D open, extent, left and right range objects for it": I read "for it" as "to satisfy the Meet Rule". Fine from context.
  - No blocking item; this entry is clear.

### F-556 "A coercion that the desugarer lifts is a top-level function named `coerce✎T` ..."

- **Established:** A lifted coercion is a top-level function named `coerce✎T`: the word `coerce`, the mark U+270E and the type's name. The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`. `NodeUtil.isLiftedCoercion` recognizes a lifted coercion by that prefix alone. The code generator, the checker (`CoercionOracle`) and walk (`Coercions.java`) all read the constant. The compiled overloading check also checks names with the prefix, so a type's coercions are still checked as an overloading: `object K` with `coerce(s: S)` and `coerce(t: T)` over unrelated `S` and `T` is refused, 'Invalid overloading of coerce✎K ...'. No identifier can hold U+270E, so a program's own `coerce_X` is a plain function that converts nothing. The compiled methods carry the mark too (`coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)`).
- **Conditions:** It holds on walk and on both compiled libraries.
- **Consequence:** Recognize lifted coercions only through the constant. A program's function named like a coercion is not one.
- **Evidence:** `tests/OwnFunctionNamedLikeCoercionWalk`, `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk`, `NumeralCoercionFoldJUTest`, `compiler_tests/XXXCoercionTieUncovered`; two report sections.
- **Could not resolve:**
  - "(a refusal at load keyed on walk's words and the checker's)": I cannot tell how a walk test under `tests/` can key on the checker's words, or what refusal it records for a program whose function "converts nothing". Unclear wording.
  - "so a type's coercions are still checked as an overloading on both paths": the message quoted is the compiled checker's. I cannot tell what walk's refusal says. Minor.

### F-557 "Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take"

- **Established:** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the per-component task number. A type's class is `<component>$<name>`, so an object `task0` (`X$task0`) and the first task class (`X$task@0`) cannot clash. A function expression's class uses `$fn@` the same way. The loader's expansion rules are unaffected by `@`.
- **Conditions:** The unused `gensymArrowClassName(String)` (`$implementation<N>`) holds no `@` (read only).
- **Consequence:** A new generated class name must hold a character that no identifier holds. A reader of task class names matches `$task@`.
- **Evidence:** `one_library_tests/ObjectNamedLikeTaskClass`; report sections 1 to 3.
- **Could not resolve:** nothing. Clear.

### F-558 "A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard ..."

- **Established:** The code generator writes a static `main()V`, the springboard, only into a component that exports `Executable`, and that method calls `run`. `MainWrapper.main` finds it by name, no parameters, `void` result and `static`, after class initialization (F-348). A program's own `main()` compiles to `static FVoid main()`. No compiled Fortress function returns `void`, so the descriptor picks out the springboard.
- **Conditions:** `fortress run` of a component that does not export `Executable` fails with `NoSuchMethodException: X.main()V`, even if it declares its own `main()`.
- **Consequence:** A runnable compiled program must export `Executable`. Look up the entry point by its full descriptor, not by name and parameters alone.
- **Evidence:** `one_library_tests/OwnMainBesideRun`; report sections 1 and 2.
- **Could not resolve:** nothing. Clear.

### F-559 "Walk's load check stops at its first refusal ..."

- **Established:** Walk's load check reports only its first refusal. Across names, that is the first declared name whose overload set breaks a rule. Within one name's set, it is the first pair in walk's internal order, not declaration order.
- **Conditions:** Measured on top-level functions of several names in one component, and on one operator's set (a top-level operator plus three `opr`-parameter instances). Not tried: dotted methods, sets across components, or instance-time sets against load-time sets.
- **Consequence:** In a test program with several refused pairs, the `load_exception_contains` key matches the first declared name's pair. If two refused pairs share one name, which one walk reports depends on its internal order, so give each pair its own name.
- **Evidence:** `tests/NoDuplicatesShapesRefused.test` (keyed on `v`; a copy with `w` first is refused at `w`); `tests/OprParamOverloadRefused.test` (keyed on O2, in four orders) at `cc98657cc4`'s code; report section 3.
- **Could not resolve:**
  - "the pair that walk's key names": I read "walk's key" as the test's `load_exception_contains` key, not something of walk's. Unclear wording.
  - "so two pairs of one name hold walk to whichever walk's order finds, whatever the file's order": the grammar is hard ("hold walk to"). I recovered the meaning above, but with effort. Unclear wording.
  - "a pair of walk's own order": I cannot tell whether that order is stable from run to run. `interpreter.md` says walk's ambiguity message order varies between runs. Unclear wording.

### P-102 "Test first, a pragmatic practice"

- **Decided:** Work on source code in the original tree starts from its goal. Where a Fortress program can observe the goal, the worker first writes or finds the test that observes it, states how it will fail, sees it fail that way, makes the change and sees it pass. The test stays in the suite. Where no program can observe the goal, no test is invented, and the worker says what shows the goal met.
- **Applies:** Source code of the original tree, judged by sense rather than the rule's letter. Edits of the specification or documentation are not source code and need no test.
- **Requires:**
  - The test and the fix may share a commit.
  - `ant testFast`, `ant testSystem` and `ant testSpecData` (P-124) must pass when the work lands, though not after every edit.
- **Unfinished:** nothing.
- **Could not resolve:** nothing. Clear.

### P-197 "Type aliases are to be built as the Working Draft defines them, with P-196's weighing of the specified types, once a probe has tried an implementation"

- **Decided:** The curator adopts the Working Draft's type aliases: `type IntList = List[\ZZ64\]`, optionally with static parameters, never recursive, making no new type, expanded before type checking. He adopts them despite the team's 2012 restart commenting the section out with no stated reason. His reason: the project should test the team's design by building it and measuring, and either confirm it or abandon it on measured facts. The one library declares each number type's double-struck spelling as an alias (`ℤ32` for `ZZ32`, `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32`, `ℝ64`), and each later number type gets one too (`ℤ8` for `ZZ8`).
- **Applies:** All type aliases. The specification's binary chapter uses them (`type Byte = BinaryWord[\3\]`).
- **Requires:**
  - Build aliases to the Working Draft's section.
  - Weigh the representation work against the whole specified design (P-196).
  - Give every new number type its double-struck alias.
- **Unfinished:** From this entry alone: the build itself, gated on "once a probe has tried an implementation". From F-549 in the same file, aliases are built and expanded in `TypeAliasExpander`, so the condition looks met. The alias of each later number type remains.
- **Could not resolve:**
  - "once a probe has tried an implementation": the heading reads as a future condition. I cannot tell from P-197 alone whether it is met. F-549 says a probe and a rung built it. Unclear wording, since a position describes the present.
  - "the Working Draft": the entry cites `Specification/basic/types-vals-vars.tex` for the alias section, but says the 2012 restart commented that section out. F-294 uses "Working Draft" for `Specification-1.0-frozen/`. I cannot tell which tree's text is the authority, or whether the section in `Specification/` is live again. Unclear wording.
  - "P-196's weighing of the specified types": P-196 is not in this file. "Weighing" is half explained by the closing "Why". I cannot tell what weighing the aliases need. Unclear wording, and it depends on an entry not given.
  - "The one library declares the double-struck spelling ...": I cannot tell whether this is a present fact (already declared) or part of the decision (to be declared). Unclear wording.

### P-199 "The compiled path writes every class that it makes at class-file version 69, JDK 25's, once the frames fix has removed the verifier's fall-backs"

- **Decided:** Every class that the compiled path makes is written at version 69, JDK 25's version. The code generator and the loader wrote 50, the last version with the old verifier's fall-back. Seven number classes needed that fall-back until the frames fix removed it (F-536). Version 69 opens `invokedynamic` and method-handle constants (51), interface default and static methods (52) and dynamic constants (55). Valhalla needs more. Because version 53 forbids writing a `static final` outside `<clinit>`, how a numeral place keeps its value changes, and P-176's one value per place still holds.
- **Applies:** Every class of the compiled path: the generated classes and the loader's. The precondition, the fall-backs removed, is met per F-521 and F-536.
- **Requires:** Do not keep 50. Do not choose 51, or a version per class. A worker can use features up to version 69.
- **Unfinished:** Nothing stated. Valhalla's later version is outside this decision.
- **Could not resolve:**
  - "with the frames fix and 69, and the numeral fields made not final, every compiled track ... pass[es]": F-347 says the numeral place's field is a `static final` written only in `<clinit>`, made first into a private early field. I cannot tell whether the measured way (not final) differs from the landed way (final in `<clinit>`), and if so, whether the "Why" still holds for the landed way. Unclear wording, or a conflict between entries.
  - "the frames fix, which answers a join with the class under construction from that class's own header": that describes F-536's scratch fix. The landed fix is the registry (P-200, F-521). I cannot tell which fix the precondition names. Minor.
  - It conflicts with the skill: `compiler.md` still says version 50 and "Raise the version only in the change that fixes those frames", as if the raise had not happened.

### P-200 "The compiled path computes stack-map frames without loading classes: one registry answers every question of two classes' common supertype, in place of ASM's loading"

- **Decided:** One registry that loads no class answers every common-supertype question for frames, replacing ASM's loading. It was built right after the frames fix. The frames fix alone answered only for the class under construction. It still loaded other classes, which at run put a second copy of library classes in the system loader, and it fell back to `Object` for most queries. The registry answers every run query and all but 27 of 474 compile queries (F-537). The loader pass, whose design forbids loading while it writes, also needs it, and at 69 there is no fall-back for wrong frames.
- **Applies:** Every frame computation of the compiled path: the code generator and the loader.
- **Requires:**
  - Do not reintroduce ASM's loading, now or later.
  - Accept the costs: a second pass over each jar, a JVM-lifetime registry kept current, the cold build order's forward references, and more classes loaded by the verifier (918 against 887).
- **Unfinished:** Keeping the registry current in long-running JVMs. The loader pass is a future consumer. Per F-521, the fixed rules for loader-made arrow, tuple and union classes are not in the code.
- **Could not resolve:**
  - "the loader pass": not defined in the skill. The entry cites `representation-design/02-loader-pass.md`, section 2.2. I read it as a planned pass in the class loader that rewrites classes, but I lack the concept.
  - "Not taken: loading as ASM does, now or until the loader pass needs the registry": this reads as two rejected alternatives, (a) loading now and (b) loading until the loader pass arrives. It is understandable after a second read. Minor.

### P-151 "Only the `where`-clause forms that the team wrote down, and size conditions, are built ..."

- **Decided:** Of the `where`-clause forms, only these are built:
  - conditional extension: a type extends a parent only where the condition holds, and its members are checked under it;
  - a function's or method's condition on its own static parameters, which bounds them;
  - `AnyList comprises List[\E\] where [\E\]`, made live, which clears the type error of `AnyList`'s `||`, with `addLeft` and `addRight` moving into `List` (F-251);
  - size conditions and equations (F-547).
  
  `SUM`'s fusion with `MAX`/`MIN` stays. A method's `where` condition clears four of its six type errors. For the other two, the team's commented-out generic `distribute` is "the fix measured" (F-242).
- **Applies:** Every `where` clause. No other form (no new feature with little team design) is to be built, unless it is on the critical path to running fast compiled.
- **Requires:** Build only the listed forms, and do not remove the `SUM`/`MAX`/`MIN` fusion.
- **Unfinished:**
  - R-773: scope members to the condition, since a member checked under it stays callable where it fails.
  - R-774: walk's half of conditional extension.
  - The two remaining fusion type errors.
  - F-181 holds the code generator's half, which emits nothing for the clause.
- **Could not resolve:**
  - "the team's commented-out generic `distribute` is the fix measured (F-242 holds the measurement: as the team wrote it, it only moves them)": I cannot tell whether `distribute` is the adopted fix, or a measured candidate that fails as written. Unclear wording.
  - "R-773: ... R-774: ...": the rows follow "Why" with no label. I read them as the unfinished work, but they could be read as limits that stay. Unclear wording.
  - "where it is on the critical path to running fast compiled": I cannot tell who judges that. Minor.

### F-257 "Under walk, a pair of declarations that the load check refuses after it reads the pair on its declared domains is refused in the name of the rule that the pair breaks"

- **Established:** Walk's load check reads a pair on its declared domains in these cases:
  - two own-generics;
  - two generic traits' functional methods;
  - a plain declaration beside a generic trait's functional method (F-252);
  - a generic beside a plain one (F-27);
  - an own generic beside a generic trait's functional method (F-318);
  - a plain one inside an own generic at object types (F-375);
  - two generic dotted methods' symbolic instances, each with its receiver (F-435).
  
  A pair that the parameter check orders is read only by the No Duplicates Rule (F-274). A refusal after such a reading names the rule: "fails the Return Type Rule:", "fails the Meet Rule:", or "fails because their parameter lists have the same types". The other pairs keep the parameter check's message (e.g., "at least one pair of parameters must have excluding types"): different lengths, an error while instances are read, other kinds, or explicit instantiations (`XXXGenericOverload2`). Two varargs declarations are compared first at their shortest common expansion. An own generic with one type-parameter parameter beside a many-parameter declaration is read at its instance at their tuple. The message does not decide which pairs load.
- **Conditions:** Walk's reading is narrower than the rules. R-539 and R-779 are valid pairs that walk refuses, and R-1270 is a valid set of three generic dotted methods that walk refuses.
- **Consequence:** In a `load_exception_contains` key, match the rule's words for pairs read on declared domains, and the old message for the others. Do not read a rule message as proof that the pair breaks that rule (see the rows).
- **Evidence:** eleven gating tests named by rule; two report sections.
- **Could not resolve:**
  - "The first two contain the words 'not found' because walk's reading is narrower than the rules": I cannot tell which words of the two messages say "not found", or why being narrower puts them there. Perhaps the messages say a covering meet or an instance was "not found". Unclear wording.
  - "own generic": I read it as a declaration with static parameters of its own, as against a generic trait's method. That matches `interpreter.md`. Fine.

### F-294 "The specification's export rule asks a component to declare each field and method of an api's trait or object, and to give a body to each method that the api does not declare `abstract`"

- **Established:** The revised export rule (`Specification/basic/components/source-code.tex`, "Export Statements") asks the component to declare every field and method of an api's trait or object, and to give a body to each method that the api does not mark `abstract`. An abstract method is declared at its header, with or without a body. A non-abstract method needs a body even where the trait's `comprises` types all define it: the box `revival-export-bodiless` removes item 2 of the Working Draft's hidden note, and keeps items 3 and 4. The Working Draft asked no declaration of an abstract method. The revision follows P-158. `apis.tex` stays as it is. The compiled export check refuses a bodiless method for a non-abstract api method ('due to different method'). Walk compares no members (R-841), only aliases (F-550). The compiled check departs from the text in two ways:
  - It accepts a value parameter written `var` in the component, which the team's parser refuses in an api (R-838). The text is to state this exception (R-844).
  - It asks the same header, return type included, for a non-abstract method, where the rule takes a narrower return type (R-1348).
  
  It also refuses an undeclared, non-private, bodiless trait member (box `revival-export-unexported-abstract`).
- **Conditions:** The note lets a declaration at a wider parameter type satisfy the api's. The text states that for top-level functions only, while the compiled check matches methods exactly. Whether the text states the note's rule for methods is the curator's to decide (fork A1; R-1348, R-834).
- **Consequence:**
  - Give a body to every non-abstract api method in the component.
  - Match the header exactly, including the return type.
  - Expect walk to accept what the compiled check refuses.
  - The `var` exception still has to be written into the specification (R-844).
- **Evidence:** reading of the source; the method refusal seen in a probe (`owed-three/REPORT.md`, section 3); `compiler_tests/XXXApiFunctionalMethodOfComprisedObject` (rightly refused); two report sections.
- **Could not resolve:**
  - "the Working Draft's hidden draft note on the export rule": I cannot tell what a "hidden" note is (a LaTeX note not rendered? a commented block?) or where it is. The specification conventions are outside my reading. This is a concept I lack.
  - "which the Appendix I entry's Effect names": I read it as the specification's change log entry, from `records.md`'s mention of Appendix I. Fine.
  - The heading states the rule, but most of the body is about the compiled check's departures and open questions. A worker who looks the entry up by its heading would not expect that.

### F-297 "The compiled export check asks the component to declare each member that its api writes `abstract`, at the api's header, with a body or without one"

- **Established:** `equalListMembers` counts every api member and matches an abstract one through `equalAbstractMember` (`equalFnHeaders(..., true)`). A missing member gives 'missing members of the trait/object in the component', and another header gives 'different method'. An abstract getter is also met by a component field of that name and type that is neither `hidden` nor `private`. F-282 covers how a getter meets an api field.
- **Conditions:** Walk compares nothing but type aliases (R-841, F-550).
- **Consequence:** Declare each abstract api member in the component at the api's header. A field can stand for an abstract getter.
- **Evidence:** five `compiler_tests` and the distance stage's per-site list; two report sections.
- **Could not resolve:**
  - "the distance stage's per-site list": the skill defines the distance stage but not a per-site list. I cannot tell how it gates this. Minor.
  - Otherwise clear.

### F-370 "The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it"

- **Established:** Where a component's declaration leaves out a type, the compiled checker takes it from the exported api's declaration. This covers function and method parameters and return types, object value parameters, fields and top-level variables. A method is covered only where the api's declaration of its own trait or object lists it. A function that leaves out its return type takes it from the one api declaration with the same parameter types, compared as the export check compares them; an untyped parameter matches any type. A varargs parameter is kept as written. With no match or several, it takes nothing, so the result does not depend on hash order (F-232). Without an api, a method's parameter takes the type of the one abstract declaration that it implements (F-469). Otherwise an untyped parameter is refused (F-266; R-405).
- **Conditions:** An object's untyped value parameter crashes the checker with a Java exception (R-1032; its repair the curator's to decide). Walk compares nothing but aliases (R-841, F-550). No test gates the whole, only the return type.
- **Consequence:** A component may leave its types to its api. Do not leave an object's value parameter untyped. Write the type where more than one api declaration could match.
- **Evidence:** a run that printed the same lines with and without written types, compiled and under walk; reading of `ApiTypeExtractor.scala`; `compiler_tests/OmittedReturnTypeFromApi`, `OmittedMethodReturnTypeFromApi`; two report sections.
- **Could not resolve:**
  - "So a component may leave all its types to its api on both paths": walk does not type-check, so I read "on both paths" as "the program runs on both". Minor.
  - Otherwise clear.

### F-433 "A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments ..."

- **Established:** A call with written static arguments considers only the declarations whose static parameters fit them, by number and kind. A plain declaration of the name is therefore never a candidate. The compiled checker types top-level and dotted calls this way. Walk runs them this way (`OverloadedFunction`'s factory; `DottedMethodApplication.genericOverloadsAt`). For example, with `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` takes the generic instance. At a dotted call, walk also leaves out the generic methods whose bounds the arguments break. Of two instances with equal domains, it runs the one whose declaration lies strictly inside the other, and it refuses a single method whose bound is broken ('a bound is not met'). The specification assumes that written arguments are substituted into the declarations that they instantiate (`overloading.tex:149-151`).
- **Conditions:** Departures:
  - The compiled run time runs the plain declaration where its checker typed the generic instance (R-1257).
  - Walk runs a plain functional method at a call of a functional method with written static arguments (R-1290).
  - Walk's dotted call ignores a method's own trait constraint, and reads only its size conditions (R-1313).
  - At a top-level call, walk reads bounds only between instances of equal domain (choosing by bounds, then by declared-inside), and runs a lone declaration's instance outside its bound (R-1467). The compiled checker refuses such a call (F-70).
  - The library relies on R-1467's laxity at a tuple type (`Set.fss:86`, `:110`), and the compiled checker refuses `Set.fss:86` (R-1466). `ReflectTest.fss:175` writes a tuple type for a bound that no tuple meets.
  
  Tried only with one plain and one generic declaration at a type argument. Not tried with `nat`, with several generic kinds, or under `FORTRESS_LIBRARY=one`.
- **Consequence:** Do not count on a plain declaration answering a call with written static arguments. Compiled output today can differ from the checker's typing (R-1257). Walk's laxity about bounds hides library calls that the compiled checker refuses.
- **Evidence:** runs at `0920e46a3b`: the compiled 'Right-hand side has type Any' refusals; walk prints 'generic' and the compiled run prints 'plain'; walk's bounds tests; the specification read; four report sections.
- **Could not resolve:**
  - The heading's last clause: "and under walk by their bounds, at a dotted call, and at a top-level call where two instances have equal domains". I can group it as (a) walk reads bounds at a dotted call, and at a top-level call only between equal-domain instances, or as (b) the whole rule holds only at a dotted call and at such a top-level call. The body supports (a), but the heading takes both readings. Unclear wording.
  - "a walk top-level call that writes a static argument ... runs a lone declaration's instance outside its bound": I read "lone" as "the name's only declaration". Fine.

### F-?1 "When the compiled checker reads the one library, a `case` expression with no comparison operator never matches where its clauses' values are typed by a type variable bounded by a `Contains` type, or by a union of such types"

- **Established:** With `FORTRESS_LIBRARY=one`, a `case` expression without an explicit comparison operator compares by `=` where its clause values are typed by a type variable bounded by a `Contains` type, or a union of such types. The specification gives `∈` there (R-480), so such a `case` never matches. With the compiler's prelude, the checker picks `∈`.
- **Conditions:** Only under the one library, and only for clause values of that type shape.
- **Consequence:** In code compiled against the one library, do not rely on a default-operator `case` over such values. Write the comparison operator, or test membership explicitly.
- **Evidence:** probes of "a rung's skeptic", and reading of the checker's code (R-480). No test gates it. No report section is cited.
- **Could not resolve:**
  - "F-?1": the entry has no number. I read it as a new entry still to be numbered.
  - "a `case` expression with no comparison operator": the skill does not explain that Fortress's `case` takes an optional comparison operator, or that the default is `=` or `∈` by the clause value's type. I inferred the rule from this entry alone. This is a language concept I lack.
  - "a `Contains` type": not in the skill. I read it as a library trait for types with membership (`∈`/`IN`). This is a language concept I lack.
  - "the checker compares by `=`": the checker does not compare values. I read this as "the checker chooses `=` as the operator that the compiled code calls". Unclear wording.
  - "probes of a rung's skeptic": I cannot tell which rung, and there is no detail pointer. The evidence does not stand on its own.

---

## Summary

Of 35 entries, 5 read clear (F-549, F-553, F-557, F-558, P-102), 2 more have only a minor item (F-297, F-370), and the other 28 have at least one phrase that I could not resolve. The heaviest blocks are in F-354 (conflicting oracle statements, several unnamed trials and exceptions, too many subjects), F-347 ("the four numbers"), F-547 (four uses of "the curator's to decide" whose status is unclear), P-197 (a condition worded as future, and which Working Draft) and P-199 (numeral fields "made not final" against F-347's `static final`). Two statements in the skill's `references/compiler.md` contradict F-521/P-199 (version 50) and F-354 (`SourceFile` holds the absolute path).
