# Cold read of `clean.txt`

Read with: `CLAUDE.md`, the core of the `fortress-repo` skill, and look-ups in its `references/` (without `revival-changes.md` and `sources.md`). No cited entry, report or code was opened.

"Concept" marks a term that I lack and did not find in the skill. "Wording" marks a phrase that can be read two ways or that I had to guess.

## F-587 (repeated checks of nested operands)

- **Established:** The compiled checker type-checks some sub-expressions more than once. An operand inside nested loose juxtapositions, or inside an unparenthesised chain of one operator, is checked once more for each enclosing level. So the count for one operand grows linearly with its depth, and not exponentially. A `+` nested in parentheses is checked once. The function in `g(g(a))` is checked twice, whatever the depth.
- **Conditions:** Seen for nested loose juxtapositions of numbers, chains of `+`, parenthesised `+`, and nested calls. Not tried for tight juxtapositions of functions, subscripts, reductions and function expressions.
- **Consequence:** For the library's main component the cost is a small constant factor (about 1.3 checks for an expression, 1.8 for a reference). So this is no likely source of a large slowdown there. A very long chain or deep nesting could still cost more, and the untried forms may not be assumed to behave the same.
- **Evidence:** Counts in the checker of `e95e207f4e`, one run each. No test. Detail in `perf-probes/checker-library-growth/REPORT.md`, section 4.
- **Could not resolve:**
  - "loose juxtaposition", "tight juxtaposition": concept. The skill says that juxtaposition is an operator and that whitespace counts, but uses neither word. I took loose as written with a space, tight as without one.
  - "the operand at level k is checked k+1 times": wording. The entry does not say whether levels start at 0 or 1, nor from which end. The nine-`+` example fits only if the outermost level is 0.
  - "Not tried: a tight juxtaposition of functions" beside the tried `g(g(a))`: wording. `g(a)` looks to me like a tight juxtaposition of a function, so I cannot say which form is meant as untried.
  - "the checks add up and do not multiply": understood as "linear in depth, not exponential", but it had to be inferred.

## F-588 (what the check of a component reads)

- **Established:** To check a component, the compiled checker uses the apis (from the caches, or analysed in the same run). It never reads another component's syntax tree, nor any jar. So the verdict and the messages are the same whether or not the library components' trees and jars are in the caches.
- **Conditions:** The compared programs import nothing. Only one traced program imported an api of its own. Everything ran against the compiler's prelude, nothing against the one library.
- **Consequence:** Do not plan an order of compiles so that one component's check finds another's results. Components that use each other can be checked in any order. The code generator is the part that does read other components (facts and class headers, F-630).
- **Evidence:** Observed at `e95e207f4e`: a trace of `fortress typecheck`, and compiles of about 700 programs of `compiler_tests/`. No test. Detail in `reviews/disk-caches-2026-12-22/REPORT.md`, 2.1 and 3.1.
- **Could not resolve:**
  - "Components that use each other, as the one library's `FortressBuiltin` and `FortressLibrary` do, therefore need no order": wording. This is stated as settled for the one library, directly after "none against the one library". I read it as an inference from the prelude's runs. The entry does not say so.
  - "class headers": concept, minor. I took it as a class's name, supertypes and method signatures.

## F-590 (a tree read back from the caches)

- **Established:** Writing a syntax tree to the caches and reading it back loses nothing: all fields agree, apart from `uid` and the hash-keeping fields, which were not compared. The code generator makes the same class files from a tree read back as from one just checked.
- **Conditions:** Trees after the compile's phases (prelude and one library) and after walk's phases, with grammars and `FortressLibrary`. Exception: if a component's tree names a type that the checker opened from a value, that type's bound is not in the tree, so the component is checked again and no code is made from the kept tree. No gated test covers trees after the compile's phases.
- **Consequence:** Do not blame the text form of the entries when a first compile and a later one differ. Test a round trip on a freshly made tree, not on one out of a filled caches folder. If a change makes the check remember something new outside the tree that the code generator needs, a kept tree will lack it, so that case has to be handled.
- **Evidence:** `nodes_util/TreeReadBackJUTest` for the trees after walk's phases of `For.fsi` and the apis that it depends on; trees compared by reflection and class files compared, in runs; the opened type only read in the code. Three reports for the detail.
- **Could not resolve:**
  - "a type that the checker opened from a value": concept. The skill does not use the word. The nearest text (`compiler.md`, a `comprises` clause at a `where`-clause variable) says that the checker gives the variable a fresh type or size at a call. I guessed that this is it.
  - "the store": wording. It is neither defined here nor in the skill, which speaks of "the caches" and "entries". I took it as the code that keeps and finds the caches' entries (`GraphRepository`).
  - "and also with the answers that the checker keeps for alike calls (F-633)": wording. I could read it as "the result also holds with that reuse switched on", or as "the kept answers are written and read back too". I chose the first.
  - "is missing from a kept tree": the entry names the danger but not the remedy (put it in the tree, or have such a component checked again as `namesOpenedType` does). Not blocking.

## F-591 (four cache folders that serve nothing)

- **Established:** `environment_cache`, `presyntax_cache` and `syntax_cache` are created in each caches folder and stay empty. `optimizedbytecode_cache` is made only by the team's bytecode optimizer, which no `fortress` command runs and which fails on today's classes. The entry gives what each was for.
- **Conditions:** As the tree is now, with `fortress.test.compiled.environments` off, its default. Seen in runs at `e95e207f4e`.
- **Consequence:** Do not search for what fills them. Do not delete them as dead code before the team's idea behind each has been studied (P-210).
- **Evidence:** Read in the code, and in the git history for the two syntax-tree caches; that they are empty or not made was observed in runs. Two reports for the detail.
- **Could not resolve:** Nothing that blocks. The skill disagrees with the entry: `build-and-caches.md`, "The caches", calls `environment_cache/` "another cache of walk's", as if it were in use. I believed the entry. "walk's compiled name tables" is only roughly clear to me (concept, minor).

## F-596 (nothing the checker remembers outlives one file)

- **Established:** The checker's remembered answers on types last at most for the check of one file, and in fact for one stage of its compile: the type check, the overloading check, the abstract-method check, the desugarer and the code generator each build their own trait table. Only the file's whole checked tree is kept for later runs.
- **Conditions:** Every compile. An edit of one line checks its file again; an edit of an api also checks each file that depends on it. Beyond its own file, a compile checks the apis that it reads, and a component of which it needs a fact, only where no checked tree of them is kept.
- **Consequence:** A new memo saves time only within one stage of one file's compile. Do not expect it to help across files, runs or stages. It belongs in the trait table if its answer reads no static parameter in scope, else in that scope's type analyzer (F-235).
- **Evidence:** Read in the code. The work for the apis counted in one run at `e95e207f4e`. No test. Detail in `reviews/checker-explained-2026-12-22.md`, 5 and 6.
- **Could not resolve:**
  - "trait table", "type analyzer": concept (of the implementation). The skill has the first only inside an error message. From the text: a table of the known traits with answers that hold everywhere, and an object that answers subtype questions within one scope. Enough to follow the entry.
  - "the store": wording, as in F-590.
  - Not blocking: the title says "one file", the last sentence "one of these stages". The second limit is the narrower and more useful one, and it comes last.

## F-619 (only the last tree states the facts)

- **Established:** Class files of one component can need facts of another. Only the tree handed to the code generator, after the phase OVERLOADREWRITE, states all of them. Earlier trees lack types, getters as methods, coercions as calls, or the real target of a native or operator call. Today one kind of fact is used, a function's or method's body, for the folding of numerals. Two more kinds are planned: the Java method behind a native operation, and a value type's fields.
- **Conditions:** Counted for the prelude's `CompilerBuiltin`; the field case seen in one small program.
- **Consequence:** Read a new kind of fact in the phase PUBLISH (`compiler/FactsPublisher.java`), right after OVERLOADREWRITE. Do not take a native helper's name from what `fortress typecheck` or `fortress desugar` leaves, nor a field's type from a tree before the check.
- **Evidence:** Runs of the probe from which today's publisher was made; the phase PUBLISH read in the code. No test. Detail in `perf-probes/component-summary/REPORT.md`, 0 and 1.
- **Could not resolve:**
  - "Today they take one kind of fact": wording. "they" can be the trees, the facts or the class files. I took the other component's class files.
  - "The design names two more for later": wording. No design is named or cited, so I cannot tell which, or whether the curator decided it.
  - "hides about one body in seven": wording. I took it as: in one body in seven, the coercion node wraps the body, so a reader looking for the body's own expression does not find it.
  - "native operation": wording, minor. The skill says "native" and "helper". I took it as a declaration whose body is bound to a Java method.
  - PUBLISH is not in the skill's list of phase names (`compiler.md`: "... DESUGAR, OVERLOADREWRITE and CODEGEN"). I believed the entry.

## F-621 (what a comparison of two declarations costs)

- **Established:** In the checker, comparing two plain declarations for specificity uses the analyzer at hand and costs a memo lookup or one subtype question. If one of them is generic, the comparison renames both sides' static parameters and makes new type analyzers with empty memos, so the steps that read those parameters are computed anew for each pair. The final answer for the pair is remembered in its scope.
- **Conditions:** The cost of a generic pair falls at its first comparison in a scope. No run has measured that cost alone.
- **Consequence:** On code that runs for every call, do not ask the oracle about every pair with a generic declaration. Ask only where the answer is needed, as `STypesUtil.reachedOverloadings` does.
- **Evidence:** Read in the code; the cost is inferred. Detail in `perf-probes/dispatch-functional-methods/REPORT.md`, section 1, and `compile-ladder/rung-checker-answers-asked-once/REPORT.md`, section 1.
- **Could not resolve:**
  - The title against the body: wording. The title says new analyzers "only where one of them has static parameters". The body sends every pair with static parameters or a `where` clause to `subtypeEDGeneric`. So a declaration with a `where` clause and no static parameters makes new analyzers by the body, and none by the title. I trusted the body.
  - "first decides most calls without comparing the other declarations among themselves": wording. Other than which? I took it as other than the declaration that the checker chose for the call.
  - "a path that every call takes": wording, minor. "Path" in this project mostly means walk or the compiled path. Here it is a route through the checker's code.
  - "type analyzer", "trait table": concept, as in F-596. That `lteq` works through `TypeSchemaAnalyzer.subtypeEDInner` is implied and not said.

## F-626 (equality of syntax-tree nodes)

- **Established:** The generated `equals` and `hashCode` of the syntax tree's nodes compare content only. They skip each field marked `ignoreForEquals` in `Fortress.ast`: source position, parentheses, an expression's type, the `lifted` mark, and others. So two like nodes at different places are equal.
- **Conditions:** All generated node classes, for the fields so marked. Seen in a run for a variable reference only.
- **Consequence:** Do not key a hash map or a set by a node where like nodes at different places must stay apart; key it by identity, as `numberConversions` in `CoercionOracle.scala`. Where an ignored field matters, compare it separately.
- **Evidence:** `reviews/evidence/node-equality/NodeEq.java` for a variable reference at two places; read in the code for the other nodes. Detail in `reviews/unused-files-harvest-2026-12-23.md`, section 2, item 11.
- **Could not resolve:** Nothing that blocks. "once gave a closure the static parameters of another" does not say in the entry whether that is repaired. "once" and the pointer to F-657 suggest that it is.
