# Cold read: `tmp/side-loaded-facts/checker/clean.txt`

Read with `CLAUDE.md`, `SKILL.md` and look-ups in the skill's `references/` (not `revival-changes.md`, not `sources.md`). Nothing else was opened. All eight entries are facts.

"Lack" marks a concept that I could not find in what I may read. "Wording" marks a phrase that is unclear or can be read two ways. "Resolved" marks a phrase that stopped me, but that the entry, a sibling entry or the skill settled.

## F-587: repeated checks of an operand

- **Established:** The compiled checker visits the same sub-expression several times when it sits in nested loose juxtapositions, or in an unparenthesised chain of one operator: once for itself and once more for each enclosing level. In `a (a (a a))` an operand with k juxtapositions around it is checked k+1 times. In a chain of nine `+`, the innermost sum is checked nine times. The growth is linear in the depth, not exponential.
- **Conditions:** Seen for loose juxtapositions of numbers and for a `+` chain. A nested `+` in parentheses is checked once. In `g(g(a))` the function is checked twice at any depth. Not tried: other tight juxtapositions, subscripts, reductions, function expressions.
- **Consequence:** The repeated checks are no exponential blow-up in these forms, and over `FortressLibrary` they cost only a small constant factor (an expression about 1.3 checks on average, a reference to a function or operator about 1.8). So a worker who looks for the checker's time does not expect a large gain from removing them, and does not carry the "linear" claim over to the untried forms. The entry leaves this conclusion to the reader: it names no choice that would go wrong.
- **Evidence:** Counts in the checker of commit `e95e207f4e`, one run each. No test. Detail in the named report section.
- **Could not resolve:**
  - "loose juxtaposition", "tight juxtaposition": lack, minor. The skill explains juxtaposition and says that whitespace counts, but does not use "loose" or "tight". I took loose as written with a space, `a b`, and tight as without one, `g(a)`.
  - Whether a loose juxtaposition that applies a function, as `f (f (f a))`, is covered: wording, minor. The title says "nested loose juxtapositions" without a restriction, the body says "of numbers", and the list of what was not tried names only tight forms.

## F-588: what the compiled check of a component reads

- **Established:** To check a component, the compiled checker reads the cache entries of the apis only. It reads no other component's tree and no jar. So the verdict does not depend on whether the library components' trees and jars are in the caches, nor on whether the apis come from the caches or are analysed in the same run. Components that use each other can be checked in any order. The code generator is the stage that reads other components: their published facts and their class headers.
- **Conditions:** The compared programs import nothing. A program that imports an api of its own was seen in one trace only. All runs were against the compiler's prelude, none against the one library. The claim about the one library's `FortressBuiltin` and `FortressLibrary` is read in the code.
- **Consequence:** Do not plan an order of compiles for the sake of the check. The entry promises this for the check, and points to F-630 for the code generator.
- **Evidence:** One trace of `fortress typecheck` and compiles of about 700 programs of `compiler_tests/`, at `e95e207f4e`; the code for the order. No test.
- **Could not resolve:**
  - "(read in the code, `GraphRepository.factsOf`)" as the ground for "need no order to be checked in": wording, minor. By its name, `factsOf` gives the facts that the code generator asks for, so I do not see how it shows that the *check* needs no order. Perhaps the method has the other component checked on demand, but the entry does not say so.
  - "class headers": resolved. `compiler.md` uses the term where a class file is read without loading the class.

## F-590: a tree read back from the caches

- **Established:** Writing a syntax tree to the caches and reading it back loses nothing in the tree: every field is the same, apart from the node's random number `uid` and the fields that hold a hash, which the comparison left out. The code generator makes the same class files from a tree read back as from one just checked, against both libraries, also where one kept answer of the checker is shared by several places of the tree.
- **Conditions:** The comparison covered trees after the compile's phases (prelude and one library) and after walk's phases (grammars and `FortressLibrary` too). The exception is about code, not about the round trip: what the check remembers outside the tree is not in a kept tree. The one known case is a component whose tree names a type that the checker opened from a value, whose bound is only in the check's memory. For it, `GraphRepository` has the component checked again and does not make code from the kept tree.
- **Consequence:** If a first compile and a later one differ, do not blame the text form of the cache entries; look for something that the check keeps outside the tree. Whoever adds such a thing, and has the code generator need it, must provide for kept trees. A round-trip test must start from a freshly made tree, not from one that was itself read out of a filled caches folder.
- **Evidence:** Trees compared by reflection, and class files of the compiled test folders and of the gate's one-library list, observed in runs. The second check of a component with an opened type is read in the code. Tests: `TreeReadBackJUTest` (trees after walk's phases only) and `ComponentFactsJUTest`. No gated test makes the comparison for trees after the compile's phases.
- **Could not resolve:**
  - "a type ... that the checker opened from a value (F-251, a type opened for one call)": lack. The gloss repeats the word "opened". I read it from general type theory: the checker gives an unknown static argument of a value's type a fresh name with a bound, for one call. The skill's parts that I may read have no such term. The consequence can be followed without it.
  - "the tree kept in its store (F-589)": wording, minor. "Store" is not a term of the skill, F-589 stands without a gloss, and the rest of the entry says "caches". I could not tell whether the store is the caches folder, or something of `GraphRepository`'s that also holds trees in memory. I took it as the caches.
  - "gets the same code after a check for its facts as from its source": wording, minor. I read it as: the component was checked earlier only because another component's code needed its facts, and is compiled afterwards. This needs F-588 or F-630 beside it.
  - "the repository": resolved. It is the class `GraphRepository`, named at the end of the sentence, and not the git repository.

## F-591: four cache folders that serve nothing

- **Established:** `environment_cache`, `presyntax_cache` and `syntax_cache` are created in each caches folder and stay empty. `optimizedbytecode_cache` is created only by the team's bytecode optimizer, which no `fortress` command runs. Each belonged to an idea of the team: walk's compiled name tables, syntax trees before and after grammar expansion, and the optimizer's jars.
- **Conditions:** Holds as the tree stands. The reader of `environment_cache` runs only under the property `fortress.test.compiled.environments`, which is off by default, and the phase `ENVGEN` that would fill the folder is in no phase list. Three scripts, `bin/runOpt`, `bin/debugOpt` and `bin/runOptCollect`, still read the optimizer's folder. The optimizer failed on the one class that it was run on.
- **Consequence:** Do not look for what fills these folders. Do not delete them, or their code, as dead before the idea behind each is studied (P-210).
- **Evidence:** Read in the code, and in git history for the two syntax caches. That three stay empty and the fourth is not made was observed in runs at `e95e207f4e`.
- **Could not resolve:** nothing.
- **Beside the text:** `references/build-and-caches.md`, "The caches", still describes `environment_cache/` as "another cache of walk's", as if it were in use. A worker who has both gets two accounts.

## F-596: how long the checker's memory lasts

- **Established:** The checker's remembered answers about types are not reused from one file to the next. Only the checked tree of the whole file is kept. Even within the compile of one file, the type check, the overloading check, the check for abstract methods, the desugarer and the code generator each start with a trait table of their own. Within a stage, an answer that read no static parameter in scope is kept in the trait table, and any other in the type analyzer of its scope. A type's normal form and a formula's reduction are always kept in the analyzer.
- **Conditions:** The compiled path. Beyond its own file, a compile checks only what has no kept tree yet: the apis that it reads, and a component of which its code needs a fact. The statement about the small program is one run of a ten-line program from empty caches, against the one library.
- **Consequence:** A one-line edit has its whole file checked again, and an edit of an api also every file that depends on that api. A new memo helps only within one of the five stages, so do not expect a gain across stages or files. For a small program from empty caches, the time to save lies in the check of the apis.
- **Evidence:** Read in the code. The work for the apis was counted at `e95e207f4e`, one run. No test.
- **Could not resolve:**
  - "a subtype or exclusion answer, a judgement on two types (F-586)": wording. Subtyping and exclusion are themselves judgements on two types, so I could not tell what the second item adds. F-621 glosses F-586 as "the memo of judgements on two types" and uses it for the comparison of two declarations, which suggests that it is a third kind of answer. This entry alone does not show it.
  - "A type's normal form and a formula's reduction": lack. I take the formula as a constraint on type variables, simplified. Neither term is in the parts that I may read, and "reduction" is there a Fortress construct (`SUM`). The point, where these answers are kept, is clear without it.
  - "(F-235, the rule for a new memo)": wording, minor. The entry names a rule and does not state it. Whoever adds a memo has to print F-235.
  - "trait table", "type analyzer": lack, minor. The skill does not define them. From the entry: the table of a file's declared types, one for each stage, and the object that answers questions about types within one scope of static parameters.
  - "in the store (F-589)": the same doubt as in F-590.
  - "a component of which its code needs a fact (F-630)": resolved only through F-588 and F-619, which gloss F-630 as what a component publishes. Here the number has no gloss, and "fact" could be taken for an entry of FACTS.

## F-619: which tree states the facts that other components need

- **Established:** A compile rewrites a component's tree phase by phase. Only the last tree, after OVERLOADREWRITE, the one that the code generator receives, says everything about the component that the class files of another component may need. Earlier trees lack parts. Before the check, a numeral coercion's body and a field written without a type have no types. After the check, getters are not methods yet and inserted coercions are nodes of their own, so about one in seven of the publishable bodies of `CompilerBuiltin` cannot be read before DESUGAR. Before OVERLOADREWRITE, a call of a native operation names an import's alias, not the helper's class, method and descriptor, and the tree does not say which component's operator a call reaches. The compiler reads the facts in the phase PUBLISH, right after OVERLOADREWRITE (`compiler/FactsPublisher.java`).
- **Conditions:** Counted for the prelude's `CompilerBuiltin` only; the field seen in one small program. Today only one kind of fact is used, the body of a function or method, and only the folding of numerals asks for it. The call of a native operation and the layout of a value type are later uses, designed and not built; the layout also needs a new kind of fact.
- **Consequence:** Read a new kind of fact off the tree in PUBLISH. Do not take a native helper's name from the tree that `fortress typecheck` or `fortress desugar` leaves, nor a field's type from a tree before the check.
- **Evidence:** Runs of a probe, whose publisher today's was made from; the phase PUBLISH read in the code. No test.
- **Could not resolve:**
  - "the folding of numerals asks for it": wording, minor. The skill knows a phase that folds numerals before the check (INTEGERLITERALFOLDING). Here the class files take the fact, so the asker seems to be a folding in the code generator. The entry does not say which it is.
  - "in the probe's design": wording, minor. No probe has been named at this point. Only the evidence, near the end, identifies it.
  - The title: resolved at the second reading. "Each fact that another component's class files take from a component" has two components in one clause, and I had to find out which one publishes and which one takes.

## F-621: when a comparison of two declarations makes new type analyzers

- **Established:** `OverloadingOracle.lteq` compares two declarations by their domains. If neither has static parameters, the comparison is one subtype question in the analyzer at hand. If at least one has, `subtypeEDGeneric` gives the static parameters of both fresh names and makes new analyzers, whose own memos start empty. These share with others only the answers that depend on no static parameter in scope, through the trait table. The answer for the pair is remembered in its scope, so the cost falls on the first comparison there.
- **Conditions:** Applies to pairs with at least one generic declaration. The cost in the code that runs for every call is inferred and not measured. The measured figure, about a fifth of the checker's work, is for the questions about two generic declarations in the overloading check of the library.
- **Consequence:** In checker code that runs for every call, do not ask the oracle about every pair with a generic declaration; ask only where the answer is needed. `STypesUtil.reachedOverloadings` is the model: it decides most calls without comparing the declarations that were not chosen with each other. Plain pairs are cheap.
- **Evidence:** Read in the code; the cost for every call is inferred from it. Detail in two reports.
- **Could not resolve:**
  - "In the overloading check of the library": wording, minor. The prelude or the one library is not said. I assumed the one library.
  - "only where one of them has static parameters": resolved. The later "in which either has static parameters" shows that it means at least one.
  - "type analyzer", "trait table": the same lack as in F-596, minor. This entry says enough of what an analyzer does, and `(F-65)` has no gloss, but the sentence before it gives the content.

## F-626: equal nodes at different places

- **Established:** `equals` and `hashCode` of the generated syntax-tree classes compare content only. Two nodes with the same content at different places of the source are equal. Left out is every field that `Fortress.ast` marks `ignoreForEquals`, among them the source position, the parentheses, an expression's type and the `lifted` mark of static parameters and arguments.
- **Conditions:** Holds for all generated node classes. It was observed in a run for a variable reference only; for the other nodes it is read in the code.
- **Consequence:** A hash map or set keyed by a node merges like nodes of different places, also when their types differ. Key it by identity where places must stay apart, as `numberConversions` in `CoercionOracle.scala` does. Where `lifted` matters, compare it separately. A map of this kind once gave a closure the static parameters of another with the same text.
- **Evidence:** A small Java program, `NodeEq.java`, for the variable reference; the code for the rest.
- **Could not resolve:**
  - "`TypeSchemaAnalyzer.syntacticEqGeneric` therefore compares that by itself": wording, minor. "That" is `lifted`, and "by itself" can mean "separately" or "on its own account, without being asked". Both readings lead to the same action.

## Summary

| Entry | Result |
|---|---|
| F-587 | clear; "loose" and "tight" not in the skill; whether loose function application is covered is open |
| F-588 | clear; `factsOf` as the ground for "no order" not followed |
| F-590 | clear in its consequence; "opened" type (lack), "store" and "a check for its facts" not explained |
| F-591 | clear |
| F-596 | main point clear; "a judgement on two types" beside "a subtype or exclusion answer" not resolved; normal form and formula's reduction (lack), "store" |
| F-619 | clear at the second reading; which folding of numerals asks, and "the probe" before it is named |
| F-621 | clear; which library the figure of a fifth is for |
| F-626 | clear |
