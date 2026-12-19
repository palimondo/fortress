<!-- The entries writer's report for climb batch 42's landing (a2c2e06c7): for each change of owed.md whose writer is entries, what changed in its entry or row and why, then the five sections that the later stages read. -->

# The entries writer's report, climb batch 42

The whole new lines are in `record.apply` and `rows.rewrite`. The old lines are the record at AT (`bde02a523`), as `entries.md` gives them. For each change, the old and the new words of each changed passage are given; a sentence that did not change is not repeated. "Added" lists each sentence that the change adds, with the question of "What an entry is" that keeps it.

## The changes

### Kept: C1, C2, C4, C5, C9, C10, C11, C14, C15, C19, C20, C21, C22, C23, C25, C26, C27, C29, C30, C31, C32, C34, C42, C44, C45
No line. Each entry passes the pass as `owed.md` states it: one subject, its opening covers its claims, each pointer carries its words, its evidence and kind are stated, and nothing is false against its ground.
- C1, F-53, and C9, F-240: the commit stage's figures and the sentences that carry them stay; neither line holds a pointer to a skill or an account of an earlier gate.
- C2 F-119, C10 F-264, C11 F-333, C14 F-356, C15 F-373, C20 F-451, C21 F-456, C22 F-479, C23 F-482, C25 F-490, C26 F-492, C27 F-493, C29 F-503, C31 F-512, C32 F-516, C34 F-523: the gather re-mapped citations only; the claims hold.
- C4 F-140, C5 F-146, C19 F-446, C30 F-507: rewritten by the gather from rungs Z and T; each agrees with its rows (R-675 closed, R-1313 noted) and with F-557.
- C42 F-548, C44 F-550, C45 F-551: new entries in the form; no other entry owns their subjects.

### C3, F-133 split; new entry F-?1 (the pass)
- Moved out of F-133: "When the compiled checker reads the one library, a `case` with no comparison operator, whose clauses' values are typed by a type variable bounded by a `Contains` type or by a union of them, never matches (R-480, the comparison by `=` where the specification gives ∈); over the compiler library the checker picks ∈."
- New entry (F-560 once applied), section "The checker and the one library", as the fix round left it: "**When the compiled checker reads the one library, a `case` expression with no comparison operator never matches where its clauses' values are typed by a type variable bounded by a `Contains` type, or by a union of such types.** Its cause and its repair are R-480's. Evidence: observed once in climb batch 7R rung J's skeptic's probes (`SkCaseGuards*.fss`, gone), and the checker's rule read in the code at `5657631793` (R-480); no test gates it."
- Added: the evidence sentence (question 4); the pointer to R-480 for cause and repair (question 1: the row holds them).
- Meaning: unchanged. The comparison by `=` against ∈, and ∈ over the compiler library, are R-480's text. The open defect at `RangeInternals.fss:1595` stays in F-133, marked as read in the code.

### C6, F-181 (the pass)
- Old opening: "... carries a `where` clause in its own header, and emits nothing for the clause but a trait's or object's size conditions, which it writes into the template's translation data for the class loader (`NamingCzar.addSizeConditions`)."
- New opening: "... carries a `where` clause in its own header." New first body sentence: "It emits nothing for the clause but a trait's or object's size conditions, which it writes into the template's translation data for the class loader (`NamingCzar.addSizeConditions`)."
- Meaning: unchanged.

### C7, F-182 (the pass)
- Old: "A type alias no longer reaches the index builder in a component: it expands before (F-549)."
- New (fix round): the sentence is cut to the history. The first round's pointer, "In a component, a type alias expands before the index builder (F-549, ...)", left the cold reader unable to tell why it stood in an entry on `test` and `property` declarations.
- Meaning: unchanged; F-549 holds the expansion.

### C8, F-222 (the pass)
- Old: "what a negative exponent does there no run shows since that change."
- New: "no run with that refusal in the loader shows what a negative exponent does there."
- Meaning: unchanged.

### C12, F-347 (the pass)
- Old: "(`compiler/codegen/CodeGen.java`, `emitNumeralCoercionSites`; F-554)."
- New: "(`compiler/codegen/CodeGen.java`, `emitNumeralCoercionSites`), since at class-file version 69 a `static final` field is written only in `<clinit>` (F-521, the class-file version)."
- Added: the "since" clause, question 2: it tells a worker why the value goes through `numeral$early$N`.
- Meaning: unchanged.

### C13, F-354 (the pass)
- Cut: "Two exceptions measured earlier are fixed." and the checker's earlier order: "In the checker (R-1487): the checker wrote an overloaded function value's intersection type with its arrows in the order of the reference's overloadings, which the disambiguator takes from the component's index in identity-hash order, so `compiler_tests/XXXOverloadedFnValueCaptured.fss`'s captured `f` was ... or the reverse, ...; the site is ..., not `STypeEnv`, and it lists the arrows".
- New: "The checker's typing of a reference to an overloaded name (`scala_src/typechecker/impls/Functionals.scala`, `declaredBefore`; R-1487) lists the arrows ..." (the rest of that sentence unchanged).
- Old: "In the code generator (R-1488): it numbers a component's task classes within the component, `<component>$task@<N>` from 0 ...". New: "The code generator numbers a component's task classes within the component, from 0 in the order in which it meets them (R-1488; `NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`; the class's name, F-557)".
- Old: "the JVM's verifier fell back for the same seven classes in each, those of F-521; ... at 69 there is no fall-back list, ... (F-521, F-554)." New: "at class-file version 50 the JVM's verifier fell back for the same seven number classes in each, those of F-536; ... at version 69 there is no fall-back list, ... (F-521, the class-file version)."
- Meaning: unchanged. The measured counts (894, 887, 918, not measured on the landed code) stay.

### C16, F-386 (the pass)
- Old: "A getter's or a setter's call goes, as every dotted call, to a conjunct that has the declaration whose arrow the checker records on the field access; a method overloaded across the conjuncts and a generic method compile too."
- New: "A getter's or a setter's call compiles as every dotted call does (F-553, a getter read and a setter assignment as dotted calls). A method overloaded across the conjuncts and a generic method compile too."
- Meaning: unchanged.

### C17, F-406 split, its setter's call into F-553; F-377 repointed (the pass)
- Old opening: "**The code generator compiles two calls on a class's members: a setter's call, at the field's type, and a call that the checker leaves several declarations, through an overload method that the class holds.**"
- New opening: "**The code generator compiles a call that the checker leaves several declarations through an overload method that the class holds.**"
- Moved to F-553: the checker's judging of `c.t := v`, the arrow on `FieldRef`, the value passed at the arrow's domain, the type-variable receiver cast below self's trait (F-377), the examples `c.t := High` and `s.r := self`, and the test `VarFieldAssignedSubtypeRun`. F-553 already held the judging and the arrow; it gains one sentence (C47).
- F-377: "(F-406)" becomes "(F-553, the setter's call)".
- Change of meaning: the opening's "a setter's call, at the field's type" was false since rung C (`0b73ed09d9`), as F-406's own body said. Ground: `rung-checker-dotted-member-path/REPORT.md`, "1. What changed and why".

### C18, F-435 (the pass)
- "and such a pair is read so too" became, with the fix round's corrections: "and the load check reads a pair of such methods with that list too: an extending object reads a nested pair of a generic trait's generic functional methods on their declared domains (its choice among them at a call, F-26). An object's generic method that widens an inherited generic method's bound without `override` is refused at load." Question 1 does not cut them: F-26 points to F-435 for the first and owns the choice at a call; no other entry holds the second. Question 2 keeps both.
- Fix round, for the cold reader: the title's "generic or without static parameters" reads "both generic or both without static parameters", as the limit on a generic beside a plain one (R-1289) bounds it; "share one instance" gains "the second dropped", the base's words; "a call reads no receiver" reads "walk's choice at a call reads no receiver".
- Tests added: `tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, `tests/GenericMethodBoundsMeetWalk.fss`, `tests/GenericTraitFunctionalMethodsNestedWalk.fss` (question 4; each is in the tree).
- Detail added: `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "Defects my programs measured" (question 4).
- Meaning: the base's claims restored. Ground: the base line and W1's report, section 1, which changes no generic reading ("two generic methods' symbolic instances ... are read by `methodPairValid` as before").

### C24 and C49, F-483 with F-555 merged in (the pass)
- Old limit: "a method whose one parameter has a type variable's type is read beside one of two or more parameters with those parameters as one tuple (`atOneParameter`, F-555), so a generic trait's or object's two methods that meet only where its type parameter is a tuple are refused."
- New: F-555's claim as a further claim before the limits: the grouping by `atOneParameter`, its two specification grounds, the refusal 'Invalid overloading of m in object Q' and the acceptance where the bound excludes the pair, the Return Type Rule read as written and R-1544, the sentence on what a later worker would get wrong; F-555's limits joined to F-483's ("in the grouping, varargs declarations are read at their expansions, a method of no parameters is not grouped (R-1439, R-1543), and the Meet Rule's third declarations are read as written"); its test and its two detail sections.
- Meaning: unchanged; F-555's text moved, the restated limit said once.

### C28, F-502 (the pass)
- Old opening: "... and a bytecode optimizer that does not run on today's class files."
- New opening: "... and a bytecode optimizer that failed on the one class of version 50 that it was run on."
- Old evidence: "the optimizer's failures observed once, on one class, by a scratch harness". New: "the optimizer's failures observed once, on one class written at class-file version 50, before every compiled class rose to 69 (F-521), by a scratch harness".
- Change of meaning: narrowed to its one run. Ground: the entry's own evidence, and F-521 (version 69 since rung F).

### C33, C39, C40 and C48, F-521 with F-539, F-540 and F-554 merged in (the pass)
- Old opening: "**The compiled path wrote its class files at class-file version 50 until climb batch 42's rung F, and seven of the one library's number classes loaded only through the verifier fallback; it now writes version 69, with frames that a registry computes without loading a class, and no class falls back.**"
- New opening: F-554's, "**The compiled path writes every class at class-file version 69, and computes each stack-map frame from a registry of class headers that loads no class; no class falls back to the old verifier.**"
- New body: F-554's version constant, its one answer to a join and its frames at a jar's close; F-540's rule, "From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, where at 51 and 52 the same classes load; so each numeral place's field is written in `<clinit>` alone (F-347, a numeral place's one value)."; F-554's wrappers as a pointer, "The native wrappers take the version of the class that they wrap (F-525)."; F-521's kept facts (no fallback at 69, JDK 25's missing option, a raise past 71 needs the loader's ASM replaced, R-1483); F-554's limits, its rule for a later worker, its evidence and detail; F-540's evidence and detail.
- To the history: the base's measurements (the seven classes at 50, `ZZ32`'s failure at 51, JDK 28 EA, 894 classes at 50.0), "R-1477, fixed", F-539's rounds and counts, F-554's numeral-place sentence, which restated F-347.
- Added: the `static final` sentence, question 2: it is why a numeral place keeps a second field, and what a later writer of a `static final` field must keep.
- Meaning: unchanged for what holds now. F-540's false clause, "which the code generator's numeral places make", goes.

### C35, F-525 (the pass)
- Old opening: "**The native wrappers are written at class-file version 69, not 50: `FortressMethodAdapter.visit` passes the helper class's own version through.**" New: "**A native wrapper takes the class-file version of its helper class: `FortressMethodAdapter.visit` passes the helper class's own version through.**"
- Old: "... so a wrapper in `nativewrapper_cache/` takes the version of the JDK that compiled its helper class, not `JVM_BYTECODE_VERSION`, now 69, the version of the code generator and the class loader (F-521); on JDK 25 the wrappers are at 69 too, ..." New: "... hands the input's `version` to the writer, not `JVM_BYTECODE_VERSION`, the version of the code generator and the class loader (F-521). So on JDK 25 the wrappers in `nativewrapper_cache/` are at 69, as the other compiled classes are, and a helper compiled by another JDK gives its wrapper that JDK's version."
- Meaning: unchanged.

### C36, F-532 (the pass)
- Old: "(generated, version 50 then, 69 since climb batch 42's rung F)". New: "(generated)".
- Meaning: unchanged; the limits keep the measurement's version, 50, and the present one, 69.

### C37, F-536 (the pass)
- Old: "the seven number classes of F-521". New: "the seven number classes that fell back, `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32` and `$RR32`".
- Old limits: "today's resolver answers a join by loading and falls back to `Object` for 455 of 510 compile queries and 1,360 of 3,973 run queries ...; ... Its repair landed inside the registry of P-200, which loads nothing (F-554); the 455 of 510 and 1,360 of 3,973 fall-backs to `Object` are the base's."
- New: "at the measured code, the resolver answered every other join by loading, and fell back to `Object` for 455 of 510 compile queries and 1,360 of 3,973 run queries ...; the scratch patch kept all of that, and the suite still passed at 51. The landed registry loads no class (F-521, the class-file version and its registry)."
- Meaning: unchanged; the contradiction goes, the measurement stays bounded to its code.

### C38, F-537 (the pass)
- Old: "Landed as the compiled path's only answer to a join (P-200; F-554), without the prototype's fixed rules for tuples, arrows and unions, so a join with such a loader-made class not yet written answers `Object`."
- New: "A registry built on it landed as the compiled path's one answer to a join (P-200), without those fixed rules (F-521, the class-file version and its registry)."
- Meaning: unchanged; F-521 holds the limit.

### C41, F-547 (the pass)
- Old opening: "... and the class loader refuses an instance whose size is outside its kind or whose type's condition fails." New: "... and the class loader refuses an instance whose type's condition fails."
- New in the body: "it also refuses an instance whose size is outside its kind (F-140, the range of a size)."
- "(the curator's to decide)" after "states it alike" (item 682) and after "any bracketed size" (item 683); "The loader's refusal is a `java.lang.Error` (its form the curator's to decide)." (item 701); "(the design's Step 4)" becomes "(the curator's to decide)" (item 685).
- Meaning: unchanged in what the tree does; the words say whose choices these are. Ground: the review's section 3, item 5.

### C43 and C46, F-549 with F-552 merged in (the pass)
- Added: "The checker's trait table, which looks a trait up by name across the unit and every api, skips an api's alias (`TraitTable.findDeclared`, `scala_src/typechecker/TraitTable.scala`; `one_library_tests/ExportTypeAliasSame`)." Question 2: without it a worker who meets an api's alias in the checker would take it for a defect.
- Old limit: "an alias in a `where` clause is undefined, 'U is undefined.' (R-1537)". New: "an alias in a `where` clause is refused as undefined (R-1537)".
- Detail: the probe's section now also serves the trait table.
- Meaning: unchanged. The `ClassCastException` without the skip is the probe report's detail.

### C47, F-553 (the pass)
- Cut: "where the base's checker accepted the setter's and its code generator stopped,".
- Added, from F-406: "The code generator passes a setter's value at the arrow's domain, also on a receiver typed by a type variable whose bounds hold the setter, cast below self's trait where it has self's type (F-377, the casts of `self`): so `c.t := High`, and `s.r := self` at a type that a `comprises` clause lists, compile and run." Question 2. Test added: `compiler_tests/VarFieldAssignedSubtypeRun`.
- Meaning: unchanged.

### C50, F-556 (the pass)
- Cut: "before the change walk also took `coerce_Box(s: String): Box[\ZZ32\]`, ... where the compiled checker refused it."; "A tree whose caches were filled before the change holds the old names until its build changes the stamp and empties them."; "compiled through the gate's step 7 once it joins" twice.
- Meaning: unchanged.

### C51, F-557 (the pass)
- Cut: "outside the tree, the perf probes' JFR breakdown scripts count a task's frames by `\$task\d+` ..., so a profile of a tree with this change that reuses one matches `\$task@?\d+` there." PLAN.md:138 holds it.
- Meaning: unchanged for the tree.

### C52, F-558 (the pass)
- Cut: ", which the base ran". Meaning: unchanged.

### C53, F-559 (the pass)
- Cut: "Walk, at load, the refusal programs of `ProjectFortress/tests/`." It has no verb; the limits and the evidence give the scope.
- Kept: "such a family's pairs take names of their own", a rule of work that no skill states yet (C143; see "For the skill writer").
- Meaning: unchanged.

### C54, P-102 (the pass): cut only
- Cut: "The `fortress-repo` skill's `references/tests-writing.md` says how to write the test."
- Decision, reach and requirement before and after, in the same words: test first where a Fortress program can observe the goal; work on source code in the original tree; the test written or found, its failure stated and seen, the change made and the pass seen, the test kept, the gate's three runs passing when the work lands. Unchanged.

### C55, P-197 (made false): cut only
- Cut: "Today both paths refuse an alias at the index builder (R-18)." and "; today both paths refuse `x: ℤ32 = 3`, 'ℤ32 is undefined'". The second sentence now ends "... such as `ℤ8` for `ZZ8` (P-196)."
- Decision, before and after: type aliases are built as the Working Draft defines them, with P-196's weighing; the one library declares each number type's double-struck spelling as an alias. Reach: the compiled path and walk, the one library. Requirement: the specification's alias rules. Unchanged.

### C56, P-199 (made false)
- Old: "Today the code generator and the class loader write version 50, ...; seven of the one library's number classes load only so (F-521, R-1477), and the frames fix ... removes all seven (F-536)." New: "The code generator and the class loader wrote version 50, ...; seven of the one library's number classes loaded only so (F-521, R-1477), and the frames fix ... removed all seven (F-536)."
- Old: "which a numeral place's field gets today". New: "which a numeral place's field got".
- Decision, before and after: every class that the compiled path makes at class-file version 69, after the frames fix. Reach: the code generator and the class loader. Requirement: P-176's one value per numeral place holds. Unchanged.

### C57, P-200 (made false)
- Old: "Today the class writer answers such a question by loading both classes, as ASM does; the frames fix (F-536) answers it ... and keeps the loading for every other class, which at run loads a second copy ..., reads bootstrap stubs at compile, and still falls back to `Object` ...". New: "The class writer answered ...; the frames fix (F-536) answered it ... and kept the loading ..., which at run loaded a second copy of each library class it asked about ..., read bootstrap stubs at compile, and still fell back to `Object` ...".
- Decision, before and after: one registry answers every question of two classes' common supertype, with no loading. Reach: the compiled path's class writers and the loader pass. Requirement: the registry replaces the loading. Unchanged.

### C58, P-151 (made false)
- Old title: "**Only the `where`-clause forms that the team wrote down are built: conditional extension, a function's or a method's condition, and `AnyList`'s `comprises` clause.**"
- New title (fix round): "**Only the `where`-clause forms that the team wrote down are built: conditional extension, a function's or a method's condition, `AnyList`'s `comprises` clause, and a size condition or equation where its sizes are numerals.**" No sentence added; the first round's "F-547 holds the size conditions." is gone, and F-547 now says "It builds P-151, the `where` forms built."
- Decision, before: only the three team forms are built. After: those three, and a size condition or equation where its sizes are numerals (Step 1 alone), which the curator decided to build in his words of 2026-12-18 04:59 UTC, "I guess we should build this" (PLAN.md:180); Steps 2 to 4 stay parked on item 685. Reach and requirement: unchanged. This writes his decision of 04:59 into P-151; it is not cut only. See "Questions for the curator".

### C59, F-257 (made false)
- Fix round: "a varargs parameter" stays in the list of pairs not read on declared domains, as the base had it (a varargs pair keeps the parameter check; rung U's report).
- Added before "The message does not decide which pairs load.": "Where both declarations have varargs, the parameter check compares them first at their expansions to the fewest arguments that both reach, 'fails because their parameter lists have the same types at their expansions to 0 arguments'. An own generic of one parameter whose type is a type parameter, beside a declaration without static parameters of two or more parameters, is read at its instance at their tuple where its bound admits that tuple, 'fails the Return Type Rule'." Question 2: a worker keys a refusal test on these words.
- Tests and detail added: `VarargsExpansionsMeetEmptyRefused`, `VarargsExpansionsMeetEmptyNestedRefused`, `ReturnRuleTupleInstanceRefused`; W1's report, section 1, items 3 and 4.
- Change of meaning: as rung W1 (`5456aba7eb`) made it; R-1515 and R-1518 closed.

### C60, C61, C62, F-294, F-297, F-370 (made false)
- Old: "walk compares no component with its api (R-841)" (F-297: "its apis"). New: "walk compares no member of a component with its api (R-841), only its type aliases (F-550, the aliases at export)".
- Change of meaning: narrowed by rung A's alias check on both paths (F-550).

### C63, row 841 (made false)
- Old claim: "walk compares no component with the apis it exports, so ...". New: "walk compares nothing of a component with its exported apis but type aliases, so ..." (the rest unchanged; 295 characters). Status unchanged, `NEGATIVE-VERIFIED`. Fix round: its notes' "Home: P-12's step." cited an entry, which a row may not; it now reads "Home: walk's step, after the switch-over, that runs the compiled checker.", and one path is shortened to keep the notes within 700 characters. Meaning: unchanged.

### C64, F-433 (made false)
- Old: "walk's dotted call does not read a method's own `where` clause there (R-1313);". New: "walk's dotted call does not read a method's own trait constraint there, only its size conditions (R-1313);".
- Change of meaning: narrowed; ground R-1313's note and F-446.

## The fix round

What changed, by the failure or the cold reader's point that asked it. Each "Meaning" above stays true; the changes below keep the meaning unless they say otherwise.

From `check.md`:
- C3, F-560 (direction, form): the body's restatement of R-480 cut to "Its cause and its repair are R-480's."; the evidence names its code states (climb batch 7R rung J's skeptic's probes; the rule read at `5657631793`).
- C18, F-435 (fidelity, subject): "a nested pair of a generic trait's generic functional methods", the base's bound; the choice at a call is F-26's, a pointer.
- C33, P-199 (fidelity): "(F-521, R-1477)" became "(F-536, R-1477)", a pointer only, since F-536 now names the seven classes. No word of the decision changed.
- C46, F-549 (fidelity): "looking for alias handling" became "looking for alias expansion", so that it agrees with the trait table's skip.
- C49, F-483 (form): the sentence on what a later worker would get wrong moved after the limits.
- C58, P-151 (fidelity, twice): the title's fourth form reads "a size condition or equation where its sizes are numerals"; "F-547 holds the size conditions." cut; F-547 gains "It builds P-151, the `where` forms built."
- C59, F-257 (fidelity, twice): "a varargs parameter" restored; the varargs sentence bounded to two declarations that both have varargs; the tuple-instance sentence keeps both conditions of W1's item 4.
- C63, row 841 (direction): "Home: P-12's step." became "Home: walk's step, after the switch-over, that runs the compiled checker." To keep the notes within 700 characters, the path `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildApiEnvironment.java` is shortened to `interpreter/evaluator/BuildApiEnvironment.java`.
- Not in owed.md, F-354 (fidelity): the evidence's "but for `XXXOverloadedFnValueCaptured`'s" gains ", whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above)"; the Detail's "the two exceptions" became "R-1487 and R-1488".
- C41's coverage failure (item 685's Home) is the routing writer's home, not mine.

From `cold-read.md`, reworded or answered:
- F-182: the alias sentence cut (above, C7).
- F-354: "Elsewhere this holds" became "The following also holds".
- F-386: "On the one library this emits `__filter`." became "So the code generator emits the one library's `__filter`, whose `typecase` binder is such a value." (`rung-intersection-receiver/REPORT.md`, lines 3 and 102).
- F-433: the opening's last clause regrouped: "and under walk also by their bounds, at a dotted call and, at a top-level call, between two instances of equal domain."
- F-435: the points above, C18.
- F-483: "the refusal that it owes a tuple instance waits" became "it does not yet refuse such a pair at a tuple instance"; "(with the guard `object Ident`)" cut, a test's detail (question 5).
- F-521: "a writer of the JVM" became "a Fortress class writer in the same JVM".
- F-525: "the wrappers' frames are the ones that ASM computes for them" became "a `CodeGenClassWriter` computes the wrappers' frames (`compiler/nativeInterface/FortressMethodAdapter.java`, read in the code), as F-521 asks of every writer", read at the worktree; "one stored run" became "one run of `CC64MandelbrotStored`".
- F-536: the opening names its state: "In the frames probe's scratch patch, recording ...".
- F-537: "Detail: the report, section 4" names its path; "the cold-order cycles" became "the cycles of a cold build order".
- F-547: each "(the curator's to decide)" became "(a worker's default, the curator's to decide)", and one sentence says "Each such default is built and runs, and the curator's answer may change it."; item 685's reads "(whether it waits, the curator's to decide)"; "states it alike" became "states the same condition"; "unformed" became "that walk did not form at its instance, since its condition fails there".
- F-549: "stops where it stops without it" became "stops at the `bool` parameter, as it does without the alias".
- F-556: "(a refusal at load keyed on walk's words and the checker's)" became "(a refusal at load)"; which words the key holds is the test's detail (question 5).
- F-559: the sentence on the refusal family reworded: "the pair that the test's key must name is the first declared name's; where two refused pairs share one name, walk refuses whichever its own order finds first, whatever the file's order; so such a family's pairs take names of their own."

From `cold-read.md`, left, with the record's reason:
- Terms that the skills lack, which "What an entry is" keeps out of an entry (listed under "Terms"): F-133's "full sequential ranges"; F-181's "opens its value to the size" and "kind environment"; F-182's `[gens]`; F-222's "at binding"; F-347's "the four numbers", "bounded number type" and "rung"; F-354's "stamp", "overloading type" and "schema"; F-406's "principal member"; F-377's and F-406's "fork"; F-435's "key"; F-483's "bridge tie"; F-502's "expanded leaf"; F-532's "rung C6"; F-560's `Contains` type and a `case` without a comparison operator; P-200's "loader pass".
- A gap's detail that only its row holds ("What an entry is": the row holds the gap's error message, cause and workaround): F-133's R-1474 operations and R-661's workaround; F-483's R-1438.
- A report's detail (question 5): F-257's "not found" in the two messages, which "the report gives them whole"; F-297's per-site list; F-532's "legal at the version written".
- POSITIONS text that the tree did not make false, which my brief lets me change only by the sentence that a change names: P-197's "once a probe has tried an implementation", "the Working Draft" and "P-196's weighing"; P-151's unlabelled R-773 and R-774; P-200's "Not taken" sentence; P-199's Why (see "Questions for the curator").
- F-354: its two readings of how to check a compiler change (the tests against the comparison of jars), the trials that "that trial" names, and `CompilerBuiltin` at 241 and 242 classes. The cited sections hold both statements and both counts; no source that I read settles which reading the entry means, so the wording stays, with a question below. Its many subjects are a split that `owed.md` did not ask for; C13's ground calls the entry one subject.
- F-347: the heading's "made once" against the interface case that calls at each evaluation, and "the place's method". The entry's body states the interface case as read in the code; the heading change is a split of its claim that no source in this run grounds.
- F-406: "the class holds"; F-377: "at the conditional's type"; F-222: the checker's 4096 limit; F-370: "on both paths"; F-559: whether walk's own order is stable from run to run. These sentences were not changed by this batch, and the report sections that they cite were not read in this round.
- F-536 and F-521: "whose implementation is X's"; the cold reader read it right (the code of X).

## Not in owed.md

- F-536 takes the names of the seven classes that fell back at version 50. Ground: C33 sends F-521's base measurements to its history, and F-354 and F-536 pointed to F-521 for the seven; F-536 is the probe's measurement that names them. F-354 now points to F-536 for them.
- F-354's sentence on the checker's arrows is rewritten in the present, beyond the one sentence that C13 names: the clause on the old identity-hash order and the captured `f` was the same history as "Two exceptions measured earlier are fixed." Its evidence ("observed in runs before and after ...") stays.
- F-502 and F-347 now point to F-521 for version 69 and the `<clinit>` rule, after the merges of C39, C40 and C48.

## For the skill writer

- `.claude/skills/fortress-repo/references/compiler.md:102`: "Every class file is version 50 (`JVM_BYTECODE_VERSION` in `runtimeSystem/InstantiatingClassloader.java`)" is false against F-521 (version 69, frames from a registry that loads no class).
- `.claude/skills/fortress-repo/references/revival-changes.md:68`: "**Three `where` forms are built (P-151):**" leaves out the size conditions, against P-151's new title and F-547.
- `.claude/skills/fortress-repo/references/compiler.md`, "Running": "Each class's `SourceFile` attribute holds the absolute path of its source file" is false against F-354 (the source's base name, no folder); the cold reader found the conflict.
- `.claude/skills/fortress-repo/references/tests-writing.md`: states no rule that a refusal family's pairs take names of their own; F-559 keeps the rule until a skill states it.

## Terms

- join (two classes' common supertype, as ASM's `getCommonSuperClass` answers it): F-521, F-536, F-537, P-200.
- stamped class (a class that the class loader makes from a template): F-354, F-521, F-536, F-537.
- numeral place (the place of a numeral as written, its one value): F-347, F-521, P-199.
- declared domain and symbolic instance (walk's reading of a generic declaration): F-257, F-435, F-26.
- fall-back verifier (the JVM's old verifier, used below version 51): F-354, F-536, F-521.
- From the cold read: "full sequential range" (F-133); "open a value to its size" and "kind environment" (F-181); `[gens]` (F-182); "refused at binding" (F-222); "the four numbers" of a numeral's coercion and "bounded number type" (F-347); "rung" (F-347, F-532); "overloading type" and "schema" (F-354); "principal member" (F-406); "fork" as a batch plan's design alternative (F-377, F-406, F-294); "key" of a dotted method (F-435, F-405); "bridge tie" (F-483); "expanded leaf" (F-502); a `Contains` type and a `case` without a comparison operator (F-560); "loader pass" (P-200).

## Decisions not taken

- C7: the sentence could go to the history alone; it stays as a pointer with its words, since a reader of F-182 meets aliases through R-18's history.
- C55: the two P-197 clauses could be put in the past as the decision's ground; they are cut, which is fewer words and checkable as cut only.
- C56, C57: the P-199 and P-200 clauses could be cut; they are put in the past, since each states the ground on which the decision was taken.
- C13: F-354 could be rewritten whole in the form (it is 11,000 characters); only the passages that `owed.md` names, and the history beside them, changed.
- C33: the three merges into F-521 are three `merge` lines and one F-521 line in one file. If `record.py apply` refuses more than one block for F-521 in one call, the alternative is to merge F-539 and F-540 into F-554 first, then F-554 into F-521, or to apply in two files.
- C3: the new entry could stand in "Landed semantics" beside F-133; it stands in "The checker and the one library", which holds the compiled checker's readings of the one library.

## Questions for the curator

- P-151 (C58): your words of 2026-12-18 04:59 UTC, "I guess we should build this", decided the build of Step 1, and rung Z built it. The title now lists, as a fourth form, "a size condition or equation where its sizes are numerals". Is that your decision as you would state it?
- P-199: its "Why" cites the measured way, "with the frames fix and 69, and the numeral fields made not final, every compiled track ... pass", while the landed way keeps the fields `static final`, written in `<clinit>` alone (F-347, F-521). The tree did not make the sentence false, since it states the measurement that you decided on. Do you want the Why to name the landed way as well?
- F-354: one sentence says the tests, not a comparison of jars, check that a compiler change left the compiled code as it was; a later one calls the jar comparison the oracle for a behaviour-preserving change. Which is the rule for a worker? The entry keeps both until a source or your word settles it.
- F-547 (C41): four choices now carry "the curator's to decide": a condition met only where a clause around it states it alike (item 682), a size's exponent as any bracketed size (item 683), the loader's refusal as a `java.lang.Error` (item 701), and no condition read by the overloading check (item 685). Each landed at its default; your answer replaces the words with a pointer to your decision.
