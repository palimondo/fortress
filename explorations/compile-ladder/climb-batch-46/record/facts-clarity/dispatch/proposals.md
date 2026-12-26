<!-- The writer's proposals for the chunk "dispatch" of the re-sort mode (F-664, F-667, F-668, F-455, F-473, F-377, F-385, F-640, F-669, F-672), 2026-12-26: for each entry where each claim of plan.md stands now, what changed in meaning, and the sentences added, each with its source. The new lines stand in clean.txt and proposals.apply. -->

# Proposals for the chunk "dispatch"

All ten entries get a new line. None is merged, split or removed. One ledger row is rewritten (R-1472), and none is added. The writer ran nothing: each change rests on a read of the code of `main`, a report, a row, or one of the small runs of the check.

**The second round** follows `cold-read.md` and `check.md`. Each section has its changes under "Second round", each with its source as I read it again. "Run 1" to "run 6" are the runs of `check.md`, "What small runs settled", made at `f65be402a1`.

The new lines stand in `proposals.apply` and, alone, in `clean.txt`, in the order of the sections below. They are not repeated here. Their lengths in characters:

| Entry | Old | New |
|---|---|---|
| F-664 | 1,292 | 1,715 |
| F-667 | 2,113 | 3,293 |
| F-668 | 2,015 | 2,290 |
| F-455 | 4,580 | 6,123 |
| F-473 | 3,326 | 3,414 |
| F-377 | 3,117 | 2,494 |
| F-385 | 1,634 | 2,468 |
| F-640 | 3,155 | 4,081 |
| F-669 | 2,170 | 2,200 |
| F-672 | 2,068 | 2,568 |
| All | 25,470 | 30,646 |

The growth is the corrected limits of F-667 and F-455, the reason in F-385, the wordings of the second round, and in nine entries the clause that says that the curator has not decided a choice. Each added sentence is listed under its entry, with the decision that it changes or the kind of evidence that it names.

The map does not know these entries, so there is no fate to follow or to leave. I took each settlement of `assessment.md`, and read the source again wherever the meaning changes.

**One form in all entries.** A choice of a worker's has the words "a worker's choice, which the curator has not decided", as `record.md` gives them, so that a search finds each. F-385 has them too since the second round, with "a default of a batch's plan" after them. Sentences such as "The route is read in the code" name the kind of evidence, which each entry owes.

## The row

**R-1472** takes the half sentence of F-672 on what a descriptor for a union of three has to answer. I read the row whole. It has 1,182 bytes, and its notes 697.

- "A factory for an array closes it, with all in `RTTI.unionMembers`" goes on with the reason. F-672 said "or the call runs the less specific declaration in silence". The row says "the wrong declaration": by `RTTI.runtimeSupertypeOf`, a descriptor with no members at all makes the call run the less specific one, and one with a part of its members could make it run a more specific one that does not fit. Both are read in the code, and no run shows either.
- "one of three comparison objects" is now "one of several". The body in `Library/RangeInternals.fss` names four: `Unordered`, `GreaterThan`, `EqualTo` and `LessThan`. The message in the claim has three descriptors. I did not find why, so the notes give no number.
- To make room, the notes no longer repeat `LeftScalarRange.FORWARD_CMP` and `Union$RTTIc.factory`, which the claim names.

The row names no entry and no decision. Its other sentences agree with `src/Union.java`, `MethodInstantiater.rttiReference`, `perf-probes/runtime-alone/REPORT.md` ("10. For the record") and the list of step 7.

## The entries

### F-664

**Meaning:** narrower in one place. The old opening said "as a function call holds its own". A function call holds the declarations that it can reach, and of the chosen one only the arrow type (`STypesUtil.rewriteApplicand`; `perf-probes/entry/REPORT.md`, 5.2, step 4).

**Where each claim stands:**

- C1: the opening, without the comparison. The body's first limit says how a function call differs.
- C2, C3: the first two sentences of the body.
- C4: removed. A reader meets it when a dotted call's declaration is looked up by its name. `Method.nameAtCalls` answers for a field's getter and setter as for any method, so the reader calls it and decides the same. `ChosenDeclarationJUTest` holds that the two names differ. No skill, plan or other entry holds the two methods' names. F-553, the one entry that cites F-664, means C1 and C5.
- C5: "How it works". C6: kept. C7: the second limit, without "yet".
- C8, C9: evidence and detail.

**Sentences added:**

- The limit on a call of a function or an operator. Whoever turns function calls to the declaration by its name (steps 4 and 5) would otherwise look for a name that the tree does not hold. Source: `STypesUtil.rewriteApplicand`, `SExprUtil.addOverloadings`.
- The mark of the choice: `perf-probes/entry/REPORT.md`, 8.3, decision 2. Its head says "The curator can overturn them".

**Second round,** wording:

- The schema is "its generic arrow type with each static parameter, its trait's too, replaced by its bound". Source: `Functionals.schemaAtBounds`, `FnNameInfo.normalizedSchema`. The limit on the code generator says "these two types" for it and the arrow type.
- An assignment's `FieldRef` is the one at its left side. Source: `Operators.scala`, where the setter's `chosenMethod` is written.
- The test covers method calls, field reads and assignments. Source: the test's `holds` calls.

### F-667

**Meaning:** narrower in two places. The old text said that each writer of a method asks `Entry.of`, and that the unboxed form belongs in the entry alone. A class's plan makes its own names and descriptors (`ClassPlan.Member.methodName`, `desc`, `staticDesc`), and `CodeGen.writePlanned` writes the bridges, forwarding methods and abstract methods at them. Source: `perf-probes/class-plan/REPORT.md`, "Where the plan asks `probe/entry`", and the code.

**Where each claim stands:**

- C1: the opening, and "The code that asks it".
- C2, C3: the body, "today" cut. C4, C5, C6: kept, C4 shorter.
- C7, first choice (`writtenIn`): kept. C7, second choice: turned round, as the code asks. A form given to the entry alone misses the bridges.
- C8: the limits. "an operator at an opened size" is a call of a generic function (`CodeGen.openedSizeCall` takes an `FnRef` alone). "the steps that turn them" stands in the detail.
- C9, C10: evidence and detail. The test's gloss says what it holds.

**What comes in:** F-455 C12, how a dotted call names a finder. The opening says in which JVM method a declaration's code stands, so a reader who searches for how a call names it comes here. The sentence is part of the limit on dotted calls.

**Sentences added:**

- The plan, `forwardToMember`, `forwardToPrincipal`, and the three kinds of value among the limits. A worker on the unboxing decides by them where a second form has to be written. Source: `ClassPlan.Member`; `CodeGen.pushFnRef`, the comment at its last branch; `CodeGen.forwardToMember`.
- The mark of the choice: `perf-probes/entry/REPORT.md`, 8.3, decision 3.

**Second round,** fidelity and coverage:

- The plan's exception "but for an inherited generic method" is cut: there is none. Source: `ClassPlan.Member.methodName` and `desc` name such a method too, and `OverloadSet.ForTraitOrObject.slot` takes that name.
- "Three kinds of code ask it" is now the list of those who ask, without a number. It adds a call that goes to a covering function (`CodeGen.entryAboveCovered`), the body that an assumed trait gives (`traitBody`), and one that the check did not name: the call inside a method that `forwardToMember` writes (`calledEntry`). That method's own name is still made without the entry, as the limits say.
- "as its declaration does" is back, from F-455 C12. Source: the comment at `genericMethodFinderName`.

### F-668

**Meaning:** unchanged, with one defect more.

**Where each claim stands:**

- C1: the opening says how the method reaches the objects. That the trait's component alone knows of it is the body's first sentence.
- C2: the body. C3, C4, C5: kept, as the two places that look right and are not.
- C6: joined to C3 and C5, which gave the same two choices with their reasons.
- C7: the defects, and R-1264's second shape.
- C8, C9: tests and detail.

**Sentences added:**

- "where one replaces an exported method of a supertrait …" (R-1264). Of the defects at an exported method it is the one that runs a wrong body in silence. A worker who reads a wrong answer there would look for a new fault. Source: the row's second shape; `perf-probes/class-plan/REPORT.md`, "Drafts of new rows".
- The mark of the choice: the same report, "Decisions", 8. The report says of its decisions that none is the curator's.

**Second round:**

- Fidelity: the interface holds the methods that have code, and an abstract one stands in the trait's own. Source: `ClassPlan.takeUnexported`.
- Rule: "with the two other ways" is cut from the mark. The report's alternatives are not the two places that the entry calls wrong.
- Wording: "and a call of it can die" at R-1695. Source: the row, `AbstractMethodError`.

### F-455

**Meaning:** corrected in five places, each from the code or its report.

1. C15, "arms with another number of parameters are planned and not written (R-1310)": they are not in the plan. `ClassPlan.answer` takes a declaration among the more specific ones only where it has as many parameters as the one that is asked. The probe's report still says "the plan holds them".
2. C9, "`CodeGen.writePlanned` writes the entries, and nothing else decides": the dispatch methods are written by `generateTopLevelOverloads` from `CodeGen.dispatched`, and a declaration's own code where it is visited. At an instance the class loader has a say too (F-409, F-378). One small case is left out of the text: a dispatch between a generic and a plain declaration is written by `writePlanned` (`Entry.apart`).
3. C5, "the order of an `extends` clause decides nothing": it does at a method that the api hides (R-1264).
4. C16, "it finds no difference without a known reason": over the suites the tool prints differences as new and ends with the exit code 1. The new text gives the state at `f65be402a1`, from the check's run 1.
5. C15, R-1212: cut. It is a clash of top-level functions, which this limit excludes. F-603 names it.

**Where each claim stands:**

- C1: the opening, with the name `ClassPlan`. C2: kept.
- C3, C4: kept. R-1310 says which more specific declarations are missing.
- C5: kept, each case with its test. The line numbers of `traits.tex` give way to the section, and `basic/overloading.tex` stands beside it.
- C6, C7, C8: "How it works", with "in a slot stands" for "an entry is", since `Entry` is also the class of F-667.
- C9: corrected, above. C10, C11: one claim, how the arms are ordered. The plain oracle's fault stands under "What it means", as the choice that is wrong.
- C12: to F-667, its limit on dotted calls.
- C13, C14: joined.
- C15: limits and defects, apart. C16: evidence. C17: beside the claims. C18: kept.

**Tests cut from C17,** each one more case of a claim that a named test holds: `OverloadThroughLaterSupertraitGeneric`, `MethodNarrowedAtTraitParameter`, `OperatorParameterMethods`, `TraitTableApiTraitCompiled`, `OneLibraryRunMatrixBoundsEquality`, `OneLibraryRunStringIndicesThroughIndexed`, `OneLibraryRunWholeVectorAssign`. A worker who changes the plan runs the tests that use the mechanism and the comparison, and does not choose among 21 names. The tests stay in the gate.

**Sentences added:**

- The class loader's part at an instance. A twin with unboxed parameters has to reckon with both. Source: F-409, F-378.
- The two marks: `perf-probes/class-plan/REPORT.md`, "Decisions", 1; `compile-ladder/rung-one-plan-of-a-class/REPORT.md`, "7. Decisions", 2.

**Second round:**

- Fidelity: what the comparison finds. The first round gave "no difference" over the libraries, where the tool lists 85 under R-1264, and three tests where run 1 finds four. Sources: run 1; `differences.py`, for how it lists and for the exit code; `known.tsv`; the rows R-1762 and R-1824; `before-the-launch.md`, for the last two tests.
- Wording: the slot's name and descriptor are, for an inherited declaration, those at the static arguments that the type gives the declaring trait. Source: `ClassPlan.Member`; the probe's "Decisions", 1.
- Wording: "one analyzer" is now "the conditions of all supertypes taken as holding at once". Source: the comment at `ClassPlan.underItsConditions`; the rung's "7. Decisions", 2. The team's paper has its folder, `Papers/Dispatch/`.
- Evidence: the dispatch that calls itself was seen in runs, `StackOverflowError`. Source: the rung's report, section 4; `REPAIR-review.md`.

### F-473

**Meaning:** wider in one limit. A name that no arrow type receives can die also at a parameter whose type is a type parameter, and not in a tuple alone.

**Where each claim stands:**

- C1: the opening is its first part. Its two cases begin the body.
- C2: kept. C3: "How it works".
- C4: the pointer to F-640, with its two tests.
- C5: the first case. C6: "In both cases a call of the value …", and the mechanism. C8, C9: the second case and the mechanism. C10: kept.
- C7: removed. A reader meets it where a value names a declaration that its api's cover drops. F-677 owns the rule, says that it holds "for the function as a value", and names `entryAboveCovered`. A search for the cover leads there.
- C11, C12: the limits where no arrow type receives the name.
- C13: removed. A reader meets it where a name has declarations of several numbers of arguments and a declared type. The limits are said of names that no arrow type receives, and `OverloadedFnValueArities` holds the case, so the reader declares the type either way.
- C14, C15: "Limits elsewhere". C16, C17: tests and detail.

**Sentence added:** the mark of the choice, `perf-probes/entry/REPORT.md`, 8.3, decision 6.

**Second round:**

- Fidelity: the limit above. Source: R-559's notes, route 3; run 2, in which such a call dies, and runs where one arrow type lies below the others. So the entry says "can die".
- Wording: the value "dispatches among one declaration and those more specific than it", with the choice of that one in a sentence of its own. Source: the comment at `CodeGen.declarationReceivedAt`.
- Wording: the checker gave the reference its arrow types as an intersection. Source: `CodeGen.arrowsOf`, and the comment at `overloadedValue`.
- Wording: the mark begins with "The joining object".

### F-377

**Meaning:** unchanged in what stays. Two things were wrong and are gone. C10 contradicted F-640 at arrow types, tuple types and type variables. C12 gave "Point 1" for the pairs, which are "Point 2".

**Where each claim stands:**

- C1: the opening. C2: the first two sentences of the body.
- C3: cut to the call on `self` whose chosen declaration takes `self` at a listed type, for which F-408 cites this entry. The other places are F-640's, for every value. A reader who writes a default body meets the list. With "wherever an object's type or a type variable is wanted" and F-640, that reader decides the same.
- C4: kept. C5: joined to it, with its test.
- C6: removed. A reader meets it when a default body answers a pair that holds `self`. F-640 says that a tuple is made at the type wanted, so the reader writes the body either way. Run 6 shows that such bodies run on the landed code.
- C7, C8: the limits.
- C9: removed. A reader meets it at an assignment to a field from outside. F-553 owns it, with its cast and the test.
- C10: removed. F-640 says where no cast is needed.
- C11: the tests of the claims that stay. `VarFieldAssignedSubtypeRun` is F-553's. `ComprisesSelfAbstractFunctionalMethodCall` holds calls on `self`, as `ComprisesSelfListedTypeCompiled` does.
- C12: the detail, without the pairs.

**Sentence added:** "The code generator has no rule of its own for `self`". A worker who finds a missing cast of `self` would otherwise look for such a rule, or write one. Source: `Conversion.holds`, which sets the self type aside, and the assessment's read of `CodeGen.addSelf`.

The entry stays apart from F-640: a reader who searches for `self`, `comprises` or the self-type parameter does not find F-640's opening. F-225, F-408 and F-553 cite it for the casts of `self`, and still find them.

**Second round,** wording and one limit:

- At a size, a call of a function on `self` runs without a cast. Source: run 5; F-456.
- A getter or a method of the listed type alone, called on `self`, is refused (R-1071). Who writes a default body would otherwise expect `self.d` to work, since the checker reads `self` as a listed type. Source: the row.

### F-385

**Meaning:** unchanged, with the reason added.

**Where each claim stands:**

- C1: the opening. C2: "How it works".
- C3: the body's second and third sentences, now with the reason.
- C4: said in two sentences. C5: the first limit. C6: kept, since `PLAN.md` cites the entry for it.
- C7: the second limit. C8, C9: evidence and detail.

**Sentences added:**

- What the owner is, why it must not be loaded, and the choice that is wrong. Without them, somebody who edits the place could ask `Class.forName`, which is shorter. Source: `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why", item 3; the comment at `interfaceByClassFile`.
- The mark: the old detail cited "2. The decisions that landed at a default" for this choice, and no word of the entry said so.

**Second round:**

- Rule: the mark has the words of the other nine, so that one search finds it. The check proposed "a choice of a batch's plan, which the curator has not decided", which the search for "a worker's choice" misses.
- Evidence: the load that dies was seen in a run of the old code. Source: `rung-self-arm-closure/REPORT.md`, the run with `ClassCircularityError`.
- Wording: the object's JVM superclass is the class of the trait's default methods, instantiated at the object. Source: the same report, "1. What changed and why", item 3.

### F-640

**Meaning:** corrected in two places.

1. C7: a cast to a type variable whose instance is an arrow or a tuple type passes only a value of just that type (R-1827; run 3).
2. C12: the list of the casts that stay lacked two, the elements of a varargs array and the result in `callAbove`. Source: `perf-probes/place-and-form/REPORT.md`, "4. The function that converts", and the code, which casts the call's result there and not the callee's closure.

**Where each claim stands:**

- C1: the opening, and the body's first sentence. C2 to C6: kept.
- C7: kept, with "also where the value's type is a subtype"; the defect begins the limits.
- C8: removed. A reader meets it when a tuple with a numeral is converted. The comment in `InstantiatingClassloader.generalizedCastTo` says it at the only place where it can be changed, so the reader decides the same.
- C9, C10: kept. C11: three things apart. C12: the limit.
- C13, C14: tests and detail, with the skeptic's section for the class of a task.

**Kept for a receiver:** the claim on the class of a task or a function expression. Its home is F-135 (what a task's class is generic over), which is outside the chunk and says "the enclosing declaration's static parameters that the task uses", without the type wanted. It is kept in F-640 until F-135's chunk lands, then F-135. The applier can cut it by these words:

> The class of a task or of a function expression has to be generic also over the static parameters of a type that it converts a value to, where its own text does not name them (`CodeGen.forkBeside`, `getFreeVars`). Else the class names a `T` that no instance fills, and the run dies, 'NoClassDefFoundError: T$RTTIc'. A task shows this only where it is forked, at two threads and more (`compiler_tests/TaskValueAtTypeVariable`).

**Sentences added:**

- "also where the value's type is a subtype": F-377 said the opposite until now. Source: `Conversion.holds`.
- The defect R-1827. A worker who relies on the cast would think that a type variable is served.
- The mark: `perf-probes/place-and-form/REPORT.md`, "3. The decisions", 5 and 6.

**Second round:**

- Fidelity: "that cast dies" was too wide. A value of the instance's own type passes (run 3), and one of a type below it dies (R-1827). The sentence begins the limits now, since it limits the claim on the casts.
- Coverage: `MethodNeverReturnsCompiled`, which left F-669, stands among the tests. It holds the claim on a call that never returns, for a method and a function.
- Wording: the conversion is a cast of the JVM and no coercion of the language. Source: `Conversion.convert`, `InstantiatingClassloader.generalizedCastTo`; the probe's report, section 4, the table.
- Wording: `ANY` for an arm (`CodeGen.ofArm`); the null type (`Left.type`); `Bottom` (`CodeGen.answered`).
- Wording: "among them", since the code has more casts of the kind, as in `emitFindGenericMethodClosure` and `openedSizeCall`.

### F-669

**Meaning:** unchanged.

**Where each claim stands:**

- C1: the opening, and the body's first sentence. C2: kept.
- C3: its first half is F-636's rule, said in a few words beside the pointer. `Taken.whole` is said here alone, and stays.
- C4: kept, with a limit.
- C5: removed. A reader meets it when a kind of call is added or changed. The opening says "every compiled call", so the reader calls the evaluator either way.
- C6: kept, since F-350 points here for `evalBeside`. Where a group forks is F-350's.
- C7: removed. A reader meets it when operands have effects. F-350 holds it with its test, and F-19 says that the order is open.
- C8, C9: kept.
- C10: the tests of the claims that stay. `MethodNeverReturnsCompiled` goes to F-640; `OneLibraryVarargsOperandsFork` is F-350's.
- C11: kept.

**Sentence added:** the limit on a dotted method with static parameters of its own (R-1764). Without it the sentence "the call names the method from that" is false for these calls. Source: `CodeGen.forMethodInvocation`, which drops the answer there; the row.

F-636 (what a parameter's type makes of its argument) and F-669 (the code that does it) are the behaviour and the mechanism of one thing. F-636 is outside the chunk. Both stay.

No choice is marked. The decisions of `perf-probes/one-evaluator/REPORT.md`, section 3, are on the cast, the fork of a varargs operator's operands, a function's result, the comparison of two types and the last expression of a block. The entry states none of them.

**Second round,** wording:

- What `Taken.at` does with a tuple type and with `()`. Source: F-636; C3 of the old text.
- For an operator with static arguments, `Taken` is made also from its declaration's generic type. Source: `CodeGen.takenBy`.
- The limit R-1764 says what dies: the call, where the method has a varargs parameter. Source: `CodeGen.forMethodInvocation`; the row.

### F-672

**Meaning:** unchanged.

**Where each claim stands:**

- C1: the opening is its first part. The type's text and the template begin the body.
- C2: "How it works". C3: "but for a constructor's". C4, C5: kept.
- C6: kept, with the method in which the mistake would be made.
- C7: the limits, and the defects R-1829 and R-1830 with their symptoms. What a descriptor for a union of three has to answer goes to R-1472's row.
- C8: a bare verdict with R-1831. C9, C10: tests and detail.

**Sentences added:**

- The place of the wrong choice, `STypesUtil.inferStaticParamsHelper`: it says where to look. Source: `compile-ladder/rung-run-time-alone/REPORT.md`, "4. The mend"; `resultAsWritten`, which the method calls.
- The mark: the same report, "5. Decisions", 2.

**Second round:**

- Fidelity: R-1830 has its condition, that the static argument makes the union smaller. Source: the row's claim; run 4. "Such a function" is now "a generic function whose result is such a union".
- Wording: `inferStaticParamsHelper` keeps the result as it is, and is the place where one would reduce it. Source: `resultAsWritten` and its comment.
- Wording: the text of a parameter's type counts as well as the result's. Source: `Naming.mangleMethodSignature` with `erasedContent`.
- Wording: where an intersection has no descriptor, as three places of the intersection (R-559); "as the declaration has it, written or inferred", since the example declares no result.

## For a worker to run

Nothing. The check ran both items of the first round (runs 1 and 6).

## For the coordinator

- `explorations/perf-probes/class-plan/known.tsv` lacks the 20 differences of four tests that run 1 found over the suites. With a line for each of these tests the tool ends with 0 on `main`, and F-455's sentence on them can go. It is a tool's file, outside this chunk.

## Outside the chunk

- F-135 is the home of F-640's claim on the class of a task (above, F-640).
- F-483 cites F-455 for a claim that it no longer holds: `repoint.md`.
- F-636 and F-669 could be read together when F-636's chunk is next open (above, F-669).

## Questions for the curator

None.
