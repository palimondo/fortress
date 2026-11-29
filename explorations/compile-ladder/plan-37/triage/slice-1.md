<!-- The open rows of the gap ledger's sections 1, 13, 14 and 15, "Syntax: lexing, expressions and declarations", "Syntax extension: grammars, templates and sub-languages", "Contracts, tests and tools" and "Performance and program shape", sorted by the size of their fix, for the batch that clears the small defects, 2026-11-29, by the brief `explorations/compile-ladder/plan-37/triage/brief.md`. -->

# Sections 1, 13, 14 and 15 of the gap ledger, sorted by the size of the fix

The four sections hold 97 open rows (`ledger.py section TITLE`, statuses `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`), read at `f9d6b40514`: 40 in section 1, 36 in section 13, 19 in section 14, 2 in section 15. Counts: small 10, medium 26, large 19, decision 41, goes 1, stale 0.

How `decision` is used here: besides the `CONTESTED` rows and the rows where two of the designers' sources disagree, it holds the design limits that the specification itself makes (row class `design limit`, a cited rule that the tree follows). Such a row records no defect; it changes only if the curator changes the language, so no worker can take it as a fix. Where the row's text carries a smaller defect inside the limit (a diagnostic), the table says so.

Runs made for this table, under walk on the main tree's build at `f9d6b40514`, programs in the session's scratch (each the row's own reproducer, rewritten in a few lines):

- row 8, `value = 3`: 'Syntax Error' at the name.
- row 12, `[\ZZ32\ 1 2 3]`: 'Unmatched delimiters "[\" and "]".'; the specification's own form `[[\ZZ32\] 1 2 3]`, bound untyped: 'Can't infer element type for array construction' (`interpreter/evaluator/LHSEvaluator.java:196`). The form parses (`parser/NoSpaceLiteral.rats:25-39`, `ExprFactory.addStaticArgsToArrayExpr`); walk ignores the static argument.
- row 90, `opr (a: ZZ32)!: ZZ32`: 'Invalid top-level declaration.'
- row 91, `b.f(3)` on a field `f` holding a function: '** bug! The number of parameters (0) does not match with the number of arguments (1).'
- row 119, `ensures { outcome > 0 }` without `provided`: '** bug! Non-top-level reference to imported FortressLibrary.true'.
- row 166, `f(x: ZZ32)[\nat n\]: ZZ32`: 'Syntax Error' at `3:11`, the file name prefixed `null`.
- row 177, `var p = 3`: 'The type of p is required.'
- row 200, `"\'beta'"`: 'Invalid string literal content: \'.
- row 376, `Tag[\(ZZ32 -> ZZ32) -> ZZ32\]()`: 'EvalType: class com.sun.fortress.nodes.BoolBinaryOp is not a subtype of BoolExpr.'
- row 852, `f(x: ZZ32, x: ZZ32): ZZ32 = x`, `f(1, 2)`: prints `2`.
- row 1045, `ProjectFortress/tests/XXXNonValueOfValue.fss` as it is: 'XXXNonValueOfValue.fss:18:41: Variable f is not defined.'; a copy with `other + self.f` in place of `other + f()`: 'O: non-value subtype of value type T', the check that the test is named for.
- row 1114, `b.data^T.asString`: 'Syntax Error'.
- row 1120, `t NOTEQUIV f`: 'Operator NOTEQUIV is not defined.'

Every row run still shows its gap, so no row is stale.

## The table

| row, subject | paths | class | fix, file and function; `XXX` test | checked in the code (small) | row's text |
|---|---|---|---|---|---|
| 4, `f()[i]` is a static error | walk (the compiled path: not stated) | decision | the specification's reassociation rule; no defect | | |
| 6, a reduction as an infix operand needs parentheses | both (parser) | decision | the specification's grammar | | |
| 7, an all-capitals word is an operator word | both | decision | the specification's rule; the looser half is row 193 | | |
| 8, reserved words (`value`, `label`, ...) | both | decision | the specification's list; inside it, the doubled 'Missing label from a label expression.' for a parameter named `label` is a diagnostic defect of medium size, not traced | | |
| 9, two-line `a \|\| b` | both | decision | the specification's lexing of vertical lines | | |
| 11, no varargs object parameters | both | decision | the specification removes them (`objects.tex:66`) | | |
| 12, static arguments in an array literal | walk; the compiled path not run | medium | walk's `forArrayElements` (`Evaluator.java:854`) and `LHSEvaluator.forLValue` (`:170-196`) ignore the `ArrayElements` static arguments; take them as the element type. No `XXX` test | | wrong: the row's spelling `[\T\ ...]` is not the specification's form; `[[\T\] ...]` parses, and the gap is walk's refusal to build it |
| 13, import aliasing | both | large | the `as` spelling in `parser/Compilation.rats` (`AliasedSimpleName`, now near `:250-261`) and an alias binding in both paths' name binding; no `XXX` test | | its line numbers `:308-336` are old |
| 14, no exponent notation | both | decision | the specification's numerals | | |
| 15, `W_1` is a radix numeral | both | decision | the specification's numerals | | |
| 85, a prefix operator inside a juxtaposition | both | decision | the specification's reassociation | | |
| 86, `/\|` lexes as one token | both | decision | the specification's lexing | | |
| 88, tight `w\|hs\|` | both | decision | the specification's fixity table | | |
| 89, `-` and `AND` incomparable | both | decision | the specification's precedence | | |
| 90, `!:` needs a space | both | decision | by its own spec citation `!:` is one operator token, so the tree follows the specification | | wrong: classed `implementation gap`, though its citation makes it the specification's rule |
| 91, `b.f(3)` on a function-valued field gives an internal bug | walk | medium | a diagnostic where walk's method invocation reaches a getter with arguments (the throw is `interpreter/evaluator/values/NonPrimitive.java:216`; the call site not located); no `XXX` test | | |
| 92, a local may not shadow a top-level name | both | decision | the specification's no-shadowing rule | | |
| 143, `_` as an assignment target | both | decision | the specification's `AssignLeft` | | |
| 144, `f(x)^T` is a static error | walk; compiled runs it | decision | the specification's rule; the compiled path's acceptance is held by `compiler_tests/XXXSuperscriptAfterCallRefusedCompiled.test` | | too narrow: does not say that the compiled path departs and has its `XXX` test |
| 147, a parameter named after an inherited method | both | decision | row 92's rule | | |
| 166, static parameters after the value parameters | both | decision | the specification's header grammar; the `null` before the file name is a separate diagnostic defect, seen in rows 12, 166, 177 and 1114 here | | |
| 167, a top-level value named as a static parameter | both | decision | row 92's rule | | |
| 177, `var p = e` refused | both | large | lift `SyntaxChecker.forLocalVarDeclOnly`'s refusal (`parser_util/SyntaxChecker.java:176-181`, as the row says) and give an untyped mutable local a type on both paths: which type a numeral gives a `var` is a design question | | |
| 193, the implementation's operator-word rule is looser than the specification's | both | decision | `NodeUtil.validOp` (`nodes_util/NodeUtil.java:1466-1484`) excludes `AA` and `AA_...`; the specification's "two different letters" would make `FF_EIGHT`, `FF_SIXTEEN` (radix words of numerals, `tests/NumeralTest.fss:57`, `compiler_tests/XXXNumeralRejectedHexPrefix.fss:4`), `QQ_GE`, `ZZ_GE` (`Library/incomplete/basic/Fortress.Number.fsi`) operator words: the operator rule against the radix-word rule | | too wide: the `AA_` exemption serves the radix words, which the row does not say |
| 200, quoted-character and restricted-word string escapes | both | medium | add the specification's escapes to `EscapeSequence` (`parser/Literal.rats:182-196`) with a table of character names; no `XXX` test | | |
| 217, `(*` opens a comment | both | decision | the specification's comments | | |
| 251, no tuple pattern parameters | both | decision | the specification's `PlainParam` | | |
| 257, `[_]` in a grammar's character class | both | decision | the macro language's special characters (`parser/Syntax.rats:395-398`); the specification is silent; P-10 | | |
| 262, `wrapped`, `at` keywords; a local spelled as an import | both | decision | the specification's keywords and no-shadowing rule | | |
| 278, APL glyphs are not operator characters | both | decision | the specification's operator set; the row says adding one changes the language | | |
| 359, a declaration's span runs over the comments after it | both | medium | `createSpan` (`parser/Fortress.rats:145-157`) steps back over spaces only; step back over a trailing comment, or stop the productions consuming it (not traced). Changes spans and location-derived names, so caches and diagnostics; no `XXX` test | | |
| 376, a static argument `(A -> B) -> C` | both | medium | `StaticArg` tries `BoolExpr` first (`parser/MayNewlineHeader.rats:464-492`); extend the lookahead at `:475-477` to a parenthesized domain followed by `->`; no `XXX` test | | |
| 405, untyped value parameters | both | large | parameter type inference, which the specification's revision box asks for and does not describe; `compiler_tests/XXXLocalFunctionUntypedParam*.test` hold part | | |
| 652, keyword parameters | both | large | keyword parameters on both paths; `compiler_tests/XXXKeywordParamOmitted.test` | | |
| 852, duplicate parameter names load | both | decision | `CONTESTED`: the status waits on the curator (the row names no review item); the fix would sit in `checkForShadowingVars` (`ExprDisambiguator.scala:766-783`), whose loop bounds the row notes | | |
| 924, a character past U+FFFF in a character literal | both (parser) | small | accept a surrogate pair in `CharLiteralContent`'s redundant and single-character choices (`parser/Literal.rats:447`, `:453`; the redundant one's check `Integer.parseInt(a2, 16) == ((int) a1)` must compare the code point), and read a two-unit string as one code point in `ExprFactory.makeCharLiteralExpr` (`nodes_util/ExprFactory.java:687-708`), whose `n == 2` case today falls to `Integer.parseInt(s, 16)`. `tests/XXXCharLiteralSupplementary.fss` | `Literal.rats:447` and `:453` read `a1:(!InvalidCharLiteralContent _)`, one Java `char`, as the row says; `makeCharLiteralExpr` branches on `s.length()` 0, 1, else `s.charAt(1) == ' '` else hex. No test asserts the refusal | |
| 925, short names that begin with two hex digits | both (parser) | small | move `UnicodeCharLiteralContent` below the names in `CharLiteralContent` (`parser/Literal.rats:198-200`), or bar `UnicodeHexChar`'s `ErrorProduction2` and `ErrorProduction3` (`:473-482`) where the closing mark does not follow. The first is safe: no listed name is all hexadecimal digits (the eleven that start with two are BETA DELTA beta delta CAPCAP CAP CENTS DEGREES DEL CBRT DASHV). `tests/XXXCharLiteralShortName.fss` | `:198-200` try `EscapeSequence`, then `UnicodeCharLiteralContent`, then the names; `ErrorProduction2` at `:473-477` logs 'fewer than four hexadecimal digits' and commits; `ErrorProduction3` at `:478` also takes two digits. No test asserts the message | |
| 1006, walk refuses a postfix operator after an exponentiation | walk | small | delete the branch that refuses an exponentiation operand in the postfix case of `Evaluator`'s operator application (`interpreter/evaluator/Evaluator.java:971-974`), so `n^2!` evaluates the power and applies the operator. `tests/XXXPostfixAfterExponentiation.fss` | the branch is there at `:971-974`, team code of 2012 with a comment at `:963-964` that reads the specification as refusing `a^b!`; `Specification/basic/operators/juxtameaning.tex:150-151` makes an error only of an exponentiation followed by a subscripting or an exponentiation, as the row says. The other two refusals (`:1261`, `:1269`) are of that rule and stay. No test asserts the message | |
| 1114, a selector after a superscript | both | medium | `PrimaryItem` (`parser/Expression.rats:386-400`) takes no selector after the math items; add one; no `XXX` test | | |
| 1120, `NOTEQUIV`, `NOTSUBSET`, `NOTSUBSETEQ` | both | decision | `CONTESTED`: whether the overview's names are spellings (the overview against the operators appendix) | | |
| 181, a backtick escape in a grammar breaks the preparser | both | medium | pair the backtick of an escape in `PreParserState` (`:256`) or keep it out of `Opening` in `parser/PreCompilation.rats:115`, with row 211; no `XXX` test | | |
| 183, an undelimited `Expr` gap is greedy | both | large | PEG's greed: a design of gap boundaries | | |
| 186, no gap left of `:=` in a template | both | medium | with row 196: the template parser's `AssignLeft` gets a gap's text as null (`TemplateParser.java:116` wraps it); the place not located; no `XXX` test | | |
| 187, `NOT` inside a repeated group does not bound it | both | large | cause not traced (`parser/Syntax.rats:249-287`) | | |
| 196, no gap left of `=` in a template | both | medium | as row 186 | | |
| 202, an `Id` gap only as a call argument | both | medium | substitute a gap inside a `VarRef` in `Transform.forVarRef` (`Transform.java:122-124`); no `XXX` test | | |
| 203, an identifier terminal becomes a keyword everywhere | both | large | `ParserMaker` (`:296-316`) adds every grammar keyword to `FORTRESS_KEYWORDS`; scoping keywords to the sub-language is a design | | |
| 207, a lambda-route name bound once per block | both | decision | the specification's no-shadowing rule | | |
| 210, a phrase without a terminator runs onto the next line | both | large | a design of whitespace in productions (`ComposingSyntaxDefTranslator.java:147-148`) | | |
| 211, the preparser's check stops at `**` | both | medium | anchor `Program = (Token w)+` at the end of file (`parser/PreCompilation.rats:56`); this revives the check that row 181 trips in `syntax_abstraction_tests/Regex.fsi`, so the two go together; no `XXX` test | | |
| 213, an error inside an expansion is reported at the grammar api | both | large | spans of expanded code; the paper's reading against the tree's | | |
| 223, dyadic `⍴`'s run-time rank | walk (APL) | decision | P-10 closes the APL side quest; the repair is a design of the APL grammar | | |
| 229, a use matching no production is not a syntax error | both | large | cause not traced | | |
| 235, a gap is greedy inside a delimited rule | both | decision | PEG's ordered choice, the macro language's semantics; a user-grammar workaround | | |
| 236, a parenthesised-argument rule must stand above the plain one | both | decision | PEG's ordered choice; the row calls rule order "the whole fix" | | not a defect of the tree as written |
| 239, a use of the expander as a juxtaposition operand | both | large | cause not traced | | |
| 242, `_` in an `Id` gap | both | medium | an `Id` gap reads `Id` (`parser/Identifier.rats:52-54`), which has no `_`; accept `BindId`'s `_` there; by reading only; no `XXX` test | | |
| 244, a line break inside a production is required | both | decision | the macro language's meaning of a newline (`ComposingSyntaxDefTranslator.java:147-153`) | | |
| 250, `\` and `.` refuse the backtick escape | both | decision | the macro language's special characters | | |
| 258, walk returns a tuple where `Object` is declared | walk | decision | `CONTESTED`: whether a tuple type lies below `Object`; no POSITIONS entry chooses | | |
| 261, nine uses of the expander in one expression | both | large | cause not traced | | |
| 267, the specification's `syntax` declaration | both | decision | the specification's `ExternalSyntax` against the implemented FOOL'09 `grammar` form | | |
| 268, nine team transformer tests use a dead spelling | both | medium | respell the nine `Syntax...Use.fss` apis to `Expr \|:=` and `<[ ... ]>` (`parser/Syntax.rats:85-92`, `:148-153`, `:186-199`) and decide whether a gated suite runs them; no `XXX` test | | |
| 269, `grammar` only in an api | both | decision | with row 267: the specification's component-level form against the FOOL'09 form | | |
| 271, a nonterminal's AST type needs `import FortressAst` | both | decision | the macro language's imports; the specification is silent; a diagnostic would be medium | | |
| 273, a `*` gap without `**` crashes with a Java cast | both | medium | restore the commented conversion in `ComposingSyntaxDefTranslator.forListDepth` (`:489-504`), or refuse with a Fortress diagnostic; no `XXX` test | | |
| 274, a bound `?` gap is unimplemented | both | medium | restore the commented body of `forOptionDepth` (`ComposingSyntaxDefTranslator.java:508-522`); no `XXX` test | | |
| 275, `case` in a transformer only on `Cons` and `Empty` | both | large | AST-constructor matching in `TemplateVarRewriter` and `Transform.matchClause`, unbuilt | | |
| 286, a template writing the host's `^` drops its right operand | both | large | where the template translator loses the operand is not located | | |
| 287, rule order decides only inside a nonterminal | both | decision | PEG's ordered choice | | |
| 288, a program importing a grammar cannot be compiled | compiled | goes | the switch-over: `Library/FortressAst.fsi` imports `FortressLibrary`, the one library, which the compiled path then reads; under `FORTRESS_LIBRARY=one` such a program gets past this to row 1063's crash | | |
| 290, an expansion arrives unparenthesized | compiled | medium | find where the expansion drops `isParenthesized` (not located; the error is raised at `scala_src/typechecker/impls/Operators.scala:243`); no `XXX` test | | |
| 291, the checker has no rules for template ASTs | compiled | large | checker cases for `TemplateGap` and `_SyntaxTransformation` | | |
| 702, each grammar run leaves a 5.8 MB parser directory | both | small | in `RatsUtil.getTempDir` (`syntax_abstractions/rats/RatsUtil.java:138-145`), register a shutdown hook that deletes the directory made by `IOUtil.createAndMarkTempDirectory` with its files. No `XXX` test; a harness test cannot see the JVM's temporary directory after the run, so the test is a JUnit test or a script | `getTempDir` is at `:138-145` as the row says, its only caller `RatsParserGenerator.java:31`; nothing prints or asserts the directory. The skill's passage on parser directories (`build-and-caches.md`) and `explorations/experiment/env.sh:13-21` would then drop | |
| 1063, the checker crashes on an `Id` gap bound as a parameter | compiled, `FORTRESS_LIBRARY=one` | medium | the checker of a grammar api's template (`TypeWellFormedChecker.scala:75`, `StaticChecker.checkApis`) meets an `Id` gap's null name; skip or substitute template gaps there; no `XXX` test | | |
| 1117, `AplCore.fss` passes a function to `fill` | walk | small | write `tabulate` for `fill` where the argument is a function in `explorations/apl/base/AplCore.fss` (outside the original tree): `:52`, `:54`, `:77`, `:350`, `:1053`, `:1071`. Reproducer `explorations/apl/rung-1/Rung1.fss` | the six sites are there; P-10 has closed the side quest, so the gain is only that the rung programs run again, and they may stop on a later change | too narrow: `fill` with a function also stands in `explorations/apl/rung-1/` (`AplT.fss`, `r01_native.fss`, `r02a_rankover.fss`, `r06_hostops.fss`, `r07_edge.fss`, `r08_edge.fss`, `r09_reduce.fss`), `rung-3/t02_gram.fss` and `rung-5/v02_term.fss` |
| 62, Fortify's double subscript `x_h[t]` | tools | medium | Fortify's subscript rendering (`Fortify/fortify.el`); not located | | |
| 63, Fortify puts `opr ^(a, b)`'s parameters in a superscript | tools | medium | Fortify's superscript rendering; not located | | |
| 66, Fortify renders `M1` in roman | tools | small | in `fortress-render-identifier-no-underscores-or-primes`, case (b)'s guard `(>= (length basename) 2)` becomes `(> (length basename) 2)` (`Fortify/fortify.el:881`). Fortify has no test suite: the check is a probe with its `.tex` output | the guard is at `:881-882` as the row says, case (a)'s at `:873`; renders of two-character names such as `M1` or `W1` in typeset files change, among them the specification's examples if they hold such names | |
| 67, `bin/fortress`'s default heap | both | decision | `bin/fortress:28-29` sets `-Xmx256m -Xss32m` without `JAVA_FLAGS`; the row says nothing needs changing; raising the team's default is a choice | | it records a usage note, not a defect |
| 119, a bare `ensures` crashes the desugarer | walk | small | in `DesugarerVisitor.translateEnsures` (`interpreter/rewrite/DesugarerVisitor.java:1576-1603`), where `e.getPre()` is none, make the block `r` alone, without the `provided` binding that refers to `FortressLibrary.true` (`:1594-1598`). No `XXX` test | the substitution is at `:1595-1598`, `_pre.unwrap(ExprFactory.makeVarRef(sp, WellKnownNames.fortressLibrary(), "true"))`; the one caller is `:827`. `tests/nestedOutcome.fss` and `contracts1.fss` write `provided`, so they do not change | |
| 121, the generator form of a test declaration | walk | medium | `TestDecl` in `Shell.walkTests` and `Shell.walk`, and the object-member parse (`parser/OtherDecl.rats:117`); no `XXX` test | | |
| 122, `property` declarations | both | large | specified, not built (`IndexBuilder.scala:189`, `:349`) | | |
| 123, `TestSuite` does not ship | walk | medium | declare the test object in the library from the team's draft (`Library/incomplete/basic/Fortress.Standard.fss:52`); no `XXX` test | | |
| 532, `ReflectiveQuickCheckTest` near the comparison runner's limit | walk (tool) | small | raise `timeout -k 10 600` in `explorations/coordinator/tools/count-run/count-run.sh:57` (outside the original tree). No test | the limit is at `:57` as the row says; the runner's output for the two unstable tests stops being cut; no committed result changes | |
| 639, no interpreter test can hold a failing check's message | walk | decision | the harness's rule (`tests/unit_tests/FileTests.java:382-385`) fails any output holding "fail"; a key that allows it is a change of the team's harness | | |
| 745, `ReflectTest` fails in one JVM of the whole folder | walk | large | mechanism not traced | | |
| 757, `compile` after `typecheck` writes no jar | compiled | medium | `GraphRepository`'s staleness (`repository/GraphRepository.java:283`, `isStale` `:614`) takes a fresh analysis as done; also check the jar; no `XXX` test | | |
| 781, the disambiguator drops trait and object contracts and `throws` | both | medium | pass them through in `TypeDisambiguator` (`compiler/disambiguator/TypeDisambiguator.java:112-113`, `:137-138`), then both paths check and evaluate them (rows 118, 352, 701); no `XXX` test | | |
| 986, `Generator2Demo` overflows on some random data | walk | decision | the team's demo assumed wrapping arithmetic; changing its data (`demos/Generator2Demo.fss:61-62`) or its products' type (`:121`) is a change of a team program | | |
| 1002, Fortify puts a postfix declaration's static parameters in the exponent | tools | medium | Fortify's superscript rendering; not located | | |
| 1004, `XXXAtomicNestedReadsKeptWalk` passes by a race | walk | medium | make `tests/XXXAtomicNestedReadsKeptWalk.fss` lose an update every run (row 985's defect) | | |
| 1045, `XXXNonValueOfValue` fails before its check | walk | small | in `tests/XXXNonValueOfValue.fss:18`, write `other + self.f` for `other + f()`, and give the test its `load_exception_contains=non-value subtype of value type T` key as a plain test (or delete it beside `NonValueBelowValueTypeWalk`). The test is the team's | run: the copy with `self.f` stops with 'O: non-value subtype of value type T'; the original with 'Variable f is not defined.' The test's verdict changes from an expected failure to a pass | |
| 1069, `ArrayStoreJUTest`'s four tasks at a barrier can time out | compiled (runtime JUnit) | medium | the case's pool and barrier (`compiler/runtimeValues/ArrayStoreJUTest.java:197-219`); cause not settled | | |
| 1116, `testUntil` and `testCruiseControl` run `OneLibraryJUTest` without its selection | build | small | add `<exclude name="**/OneLibraryJUTest.class"/>` to the fileset of `testUntil` (`build.xml:1335-1345`) and of `testCruiseControl` (`build.xml:1409-1418`), as the misc track has at `:1295`. No test: a build file | the two filesets include `**/*JUTest.class` at `:1336` and `:1410` with no such exclude; no gate step runs these targets | |
| 641, compiled code checks `inATransaction()` at every mutable access | compiled | large | a design of the code generator's transaction checks (`compiler/codegen/VarCodeGen.java`) | | |
| 1079, `array1` makes the classes of all eight number types | compiled | large | a design of `array1`'s dispatch (`Library/FortressLibrary.fss:2845-2856`); not reproducible on main yet (rows 994, 1091) | | |

## The small rows, by the file their fix edits

- `ProjectFortress/src/com/sun/fortress/parser/Literal.rats`: 924 (with `nodes_util/ExprFactory.java`), 925.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`: 1006.
- `ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java`: 119.
- `ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsUtil.java`: 702.
- `ProjectFortress/tests/XXXNonValueOfValue.fss` (and a `.test` key): 1045.
- `build.xml`: 1116.
- `Fortify/fortify.el`: 66.
- `explorations/coordinator/tools/count-run/count-run.sh`: 532.
- `explorations/apl/base/AplCore.fss`: 1117.

## The rows found stale

None. Each row run above still shows its gap; the rows not run have code at the places they cite, or an `XXX` test that holds them.

## The rows whose text is wrong or too wide

- 12: the spelling `[\T\ ...]` is not the specification's form; `[[\T\] ...]` parses, and walk refuses it for want of an element type.
- 13: the line numbers of `AliasedSimpleName` are old.
- 90: classed `implementation gap`, though its own citation makes `!:` one token by the specification.
- 144: does not say that the compiled path accepts `f(x)^T`, held by `XXXSuperscriptAfterCallRefusedCompiled`.
- 193: does not say that the `AA_` exemption keeps radix words such as `FF_SIXTEEN` out of the operator words, which the specification's rule would make operators.
- 236: records a rule of PEG grammars, not a defect of the tree.
- 67: records a usage note, not a defect.
- 1117: names `AplCore.fss` alone; the rung programs pass functions to `fill` too.
